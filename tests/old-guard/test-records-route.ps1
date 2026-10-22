# test-records-route.ps1: checks hooks/records-guard.ps1 and hooks/route-guard.ps1 (or the combined hooks/guard-pre.ps1) in a sandbox workspace.
# Run: powershell -NoProfile -File Building/harness-v2/tests/old-guard/test-records-route.ps1 [-Target old|combined]
# Run placed: powershell -NoProfile -File tests/old-guard/test-records-route.ps1 [-Target old|combined]
#   old: records cases run records-guard.ps1, route cases run route-guard.ps1.
#   combined: every case runs guard-pre.ps1.

param([ValidateSet('old', 'combined')][string]$Target = 'combined')

. (Join-Path $PSScriptRoot 'test-lib.ps1')

if ($Target -eq 'combined' -and -not (Test-Path -LiteralPath (Join-Path $HarnessUnderTest 'hooks\guard-pre.ps1'))) {
    Write-Output 'hooks/guard-pre.ps1 does not exist yet; nothing to test with -Target combined.'
    exit 1
}

$sb = New-Sandbox
try {
    $recordsHook = Join-Path $sb.Hooks $(if ($Target -eq 'combined') { 'guard-pre.ps1' } else { 'records-guard.ps1' })
    $routeHook = Join-Path $sb.Hooks $(if ($Target -eq 'combined') { 'guard-pre.ps1' } else { 'route-guard.ps1' })
    $sid = $sb.SessionId
    $root = $sb.Root
    $lockPath = Join-Path $root 'chats\.records.lock'
    $enc = New-Object System.Text.UTF8Encoding $false
    $recordNames = @('HANDOFF.md', 'decisions.jsonl', 'parked.jsonl', 'workspace.yaml')
    # Expected change: a write into Building/ needs an approved plan (guardrail-matrix.yaml, GUARD-15) and a write to HANDOFF.md needs a chat scope (GUARD-20),
    # so the sandbox chat holds a plan and a scope; the cases below then test the same behavior as before.
    Set-PlanApproved $sb
    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'session.yaml'), "id: $($sb.SessionId)`nscope: workspace`n", $enc)

    function Set-Lock([string]$Holder, [string]$Chat) {
        $body = [ordered]@{ session_id = $Holder; chat = $Chat; time = (Get-Date).ToString('o') } | ConvertTo-Json -Compress
        [System.IO.File]::WriteAllText($lockPath, $body, $enc)
    }
    function Clear-Lock { Remove-Item -LiteralPath $lockPath -Force -ErrorAction SilentlyContinue }
    function New-MainCall([string]$Tool, $ToolInput) {
        return @{ session_id = $sid; cwd = $root; tool_name = $Tool; tool_input = $ToolInput }
    }
    function New-AgentCall([string]$Type, [string]$Tool, $ToolInput) {
        return @{ session_id = $sid; agent_id = 'agent-1'; agent_type = $Type; cwd = $root; tool_name = $Tool; tool_input = $ToolInput }
    }

    # Records cases, lock not held
    Clear-Lock
    foreach ($name in $recordNames) {
        $r = Invoke-Hook $recordsHook (New-MainCall 'Write' @{ file_path = (Join-Path $root $name); content = 'x' })
        Assert-True "Write to $name without the lock denied" (Test-Denied $r)
    }
    $r = Invoke-Hook $recordsHook (New-MainCall 'Edit' @{ file_path = (Join-Path $root 'decisions.jsonl'); old_string = 'a'; new_string = 'b' })
    Assert-True 'Edit of decisions.jsonl without the lock denied' (Test-Denied $r)
    $r = Invoke-Hook $recordsHook (New-MainCall 'NotebookEdit' @{ notebook_path = (Join-Path $root 'parked.jsonl'); new_source = 'x' })
    Assert-True 'NotebookEdit of parked.jsonl without the lock denied' (Test-Denied $r)
    $r = Invoke-Hook $recordsHook (New-MainCall 'MultiEdit' @{ file_path = (Join-Path $root 'workspace.yaml'); edits = @() })
    Assert-True 'MultiEdit of workspace.yaml without the lock denied' (Test-Denied $r)

    # Lock held by this sandbox session
    Set-Lock $sid 'sandbox'
    foreach ($name in $recordNames) {
        $r = Invoke-Hook $recordsHook (New-MainCall 'Write' @{ file_path = (Join-Path $root $name); content = 'x' })
        Assert-True "Write to $name with the lock held allowed" (-not (Test-Denied $r))
    }
    $r = Invoke-Hook $recordsHook (New-MainCall 'Bash' @{ command = 'echo x > decisions.jsonl' })
    Assert-True 'Bash redirect into decisions.jsonl with the lock held allowed' (-not (Test-Denied $r))

    # Lock held by another session
    Set-Lock 'other-session-0002' '2026-10-19-other-chat'
    $r = Invoke-Hook $recordsHook (New-MainCall 'Write' @{ file_path = (Join-Path $root 'HANDOFF.md'); content = 'x' })
    Assert-True 'Write to HANDOFF.md with the lock held by another session denied' (Test-Denied $r)
    Assert-True 'denial names the chat that holds the lock' ((Get-DenyText $r) -match '2026-10-19-other-chat')
    Clear-Lock

    # Copies elsewhere are not records
    foreach ($dir in 'Building\task', 'archive\old', "chats\$(Split-Path $sb.ChatDir -Leaf)") {
        New-Item -ItemType Directory -Force (Join-Path $root $dir) | Out-Null
        $r = Invoke-Hook $recordsHook (New-MainCall 'Write' @{ file_path = (Join-Path $root "$dir\decisions.jsonl"); content = 'x' })
        if ($dir -like 'archive*') {
            # Expected change: archive/ is a live path for the main session (guardrail-matrix.yaml, GUARD-13); the copy is still not treated as a record.
            Assert-True "Write to a copy of decisions.jsonl under archive/ is denied by the build in Building first rule, not the records rule" ((Test-Denied $r) -and (Get-DenyText $r) -match 'build in Building first' -and (Get-DenyText $r) -notmatch 'records lock')
        } else {
            Assert-True "Write to a copy of decisions.jsonl under $($dir.Split('\')[0])/ allowed" (-not (Test-Denied $r))
        }
    }

    # Shell commands
    $r = Invoke-Hook $recordsHook (New-MainCall 'Bash' @{ command = 'echo x > decisions.jsonl' })
    Assert-True 'Bash redirect into decisions.jsonl denied' (Test-Denied $r)
    $r = Invoke-Hook $recordsHook (New-MainCall 'Bash' @{ command = 'cat decisions.jsonl' })
    Assert-True 'Bash cat of decisions.jsonl allowed' (-not (Test-Denied $r))
    $r = Invoke-Hook $recordsHook (New-MainCall 'Bash' @{ command = 'cat decisions.jsonl 2> /dev/null' })
    Assert-True 'Bash cat with output to /dev/null allowed' (-not (Test-Denied $r))
    $r = Invoke-Hook $recordsHook (New-MainCall 'PowerShell' @{ command = 'Get-Content decisions.jsonl > $null' })
    Assert-True 'PowerShell Get-Content with output to $null allowed' (-not (Test-Denied $r))
    $r = Invoke-Hook $recordsHook (New-MainCall 'PowerShell' @{ command = 'Set-Content HANDOFF.md "hello"' })
    Assert-True 'PowerShell Set-Content to HANDOFF.md denied' (Test-Denied $r)

    # Read tool
    $r = Invoke-Hook $recordsHook (New-MainCall 'Read' @{ file_path = (Join-Path $root 'HANDOFF.md') })
    Assert-True 'Read tool on HANDOFF.md allowed' (-not (Test-Denied $r))

    # Route cases
    $r = Invoke-Hook $routeHook (New-AgentCall 'executor' 'Write' @{ file_path = (Join-Path $root 'Building\task\note.yaml'); content = 'x' })
    Assert-True 'executor Write inside Building/ allowed' (-not (Test-Denied $r))
    $r = Invoke-Hook $routeHook (New-AgentCall 'executor' 'Write' @{ file_path = (Join-Path $root '.claude\x.md'); content = 'x' })
    Assert-True 'executor Write to .claude/x.md denied' (Test-Denied $r)
    $r = Invoke-Hook $routeHook (New-AgentCall 'executor' 'Write' @{ file_path = (Join-Path $sb.ChatDir 'x.txt'); content = 'x' })
    Assert-True 'executor Write into a chat folder denied' (Test-Denied $r)
    $r = Invoke-Hook $routeHook (New-AgentCall 'executor' 'Bash' @{ command = 'git status' })
    Assert-True 'executor Bash git status denied' (Test-Denied $r)
    $r = Invoke-Hook $routeHook (New-AgentCall 'executor' 'PowerShell' @{ command = 'git status' })
    Assert-True 'executor PowerShell git status denied' (Test-Denied $r)
    $r = Invoke-Hook $routeHook (New-AgentCall 'executor' 'Bash' @{ command = 'python script.py' })
    Assert-True 'executor Bash python allowed' (-not (Test-Denied $r))
    $r = Invoke-Hook $routeHook (New-AgentCall 'executor' 'PowerShell' @{ command = 'python script.py' })
    Assert-True 'executor PowerShell python allowed' (-not (Test-Denied $r))

    foreach ($type in 'reader', 'reviewer') {
        $r = Invoke-Hook $routeHook (New-AgentCall $type 'Write' @{ file_path = (Join-Path $root 'Building\x.txt'); content = 'x' })
        Assert-True "$type Write denied" (Test-Denied $r)
        $r = Invoke-Hook $routeHook (New-AgentCall $type 'Edit' @{ file_path = (Join-Path $root 'Building\x.txt'); old_string = 'a'; new_string = 'b' })
        Assert-True "$type Edit denied" (Test-Denied $r)
        $r = Invoke-Hook $routeHook (New-AgentCall $type 'Bash' @{ command = 'ls' })
        Assert-True "$type Bash denied" (Test-Denied $r)
        $r = Invoke-Hook $routeHook (New-AgentCall $type 'PowerShell' @{ command = 'Get-ChildItem' })
        Assert-True "$type PowerShell denied" (Test-Denied $r)
    }
    $r = Invoke-Hook $routeHook (New-AgentCall 'reader' 'Read' @{ file_path = (Join-Path $root 'HANDOFF.md') })
    Assert-True 'reader Read allowed' (-not (Test-Denied $r))

    $r = Invoke-Hook $routeHook (New-MainCall 'Write' @{ file_path = (Join-Path $root '.claude\x.md'); content = 'x' })
    # Expected change: the route check still lets the main session through, but a live path write is now held by the rule build in Building first (guardrail-matrix.yaml, GUARD-13).
    Assert-True 'main session Write to a live path denied by the build in Building first rule, not the route check' ((Test-Denied $r) -and (Get-DenyText $r) -match 'build in Building first' -and (Get-DenyText $r) -notmatch 'writes only inside Building')
    $r = Invoke-Hook $routeHook (New-AgentCall 'Explore' 'Write' @{ file_path = (Join-Path $root '.claude\x.md'); content = 'x' })
    # Expected change: every call with an agent identifier, whatever the agent type, is limited to Building/ by the worker check (guardrail-matrix.yaml, GUARD-03).
    Assert-True 'Explore agent Write outside Building/ passes the route check but is denied by the worker check' ((Test-Denied $r) -and (Get-DenyText $r) -match 'WORKSPACE WORKER GUARD: Workers write only inside Building/')
} finally {
    Remove-Sandbox $sb
}
Show-Summary
