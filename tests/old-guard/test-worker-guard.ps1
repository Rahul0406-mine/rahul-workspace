# test-worker-guard.ps1: checks hooks/worker-guard.ps1 (or the combined hooks/guard-pre.ps1) in a sandbox workspace.
# Run: powershell -NoProfile -File Building/harness-v2/tests/old-guard/test-worker-guard.ps1 [-Target old|combined]
# Run placed: powershell -NoProfile -File tests/old-guard/test-worker-guard.ps1 [-Target old|combined]
#   old: every case runs worker-guard.ps1.
#   combined: every case runs guard-pre.ps1. The records, route and worker checks run in one process, first reason wins, so a case that
#   the worker check alone would deny can be denied by an earlier check; the combined run accepts a deny whose reason comes from any of them.

param([ValidateSet('old', 'combined')][string]$Target = 'combined')

. (Join-Path $PSScriptRoot 'test-lib.ps1')
. (Join-Path $HarnessUnderTest 'hooks\chat-lib.ps1')

$sb = New-Sandbox
try {
    $hook = Join-Path $sb.Hooks $(if ($Target -eq 'combined') { 'guard-pre.ps1' } else { 'worker-guard.ps1' })
    $sid = $sb.SessionId
    $root = $sb.Root

    function Test-Denied($Result) {
        if ($Result.ExitCode -ne 0 -or $Result.Stdout -notmatch '"permissionDecision":"deny"') { return $false }
        if ($Target -eq 'combined') { return ((Get-DenyText $Result) -match 'WORKSPACE WORKER GUARD: |WORKSPACE GUARD: shared records need the records lock\. Blocked|WORKSPACE GUARD: the executor writes only inside Building/|The (reader|reviewer) agent is read only') }
        return ($Result.Stdout -match 'WORKSPACE WORKER GUARD: ')
    }
    function Test-Passed($Result) { return ($Result.ExitCode -eq 0 -and -not $Result.Stdout.Trim()) }
    function New-WorkerCall([string]$Tool, $ToolInput) {
        return @{ session_id = $sid; agent_id = 'worker-1'; agent_type = 'executor'; cwd = $root; tool_name = $Tool; tool_input = $ToolInput }
    }
    function New-MainCall([string]$Tool, $ToolInput, [string]$ToolUseId = 'toolu_default') {
        return @{ session_id = $sid; cwd = $root; transcript_path = (Join-Path $root "proj\$sid.jsonl"); tool_name = $Tool; tool_input = $ToolInput; tool_use_id = $ToolUseId }
    }

    # Worker calls
    $r = Invoke-Hook $hook (New-WorkerCall 'Write' @{ file_path = (Join-Path $root 'chats\x\state.yaml'); content = 'x' })
    Assert-True 'worker Write into chats/ denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'Write' @{ file_path = (Join-Path $root 'HANDOFF.md'); content = 'x' })
    Assert-True 'worker Write to the handoff file denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'Write' @{ file_path = (Join-Path $root 'Building\task\note.yaml'); content = 'x' })
    Assert-True 'worker Write into Building/ allowed' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'PowerShell' @{ command = 'Set-Content chats/x/state.yaml "hello"' })
    Assert-True 'worker PowerShell Set-Content in chats/ denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'PowerShell' @{ command = 'Get-Content chats/x/state.yaml' })
    Assert-True 'worker PowerShell Get-Content in chats/ allowed' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'Skill' @{ skill = 'wrap-up' })
    Assert-True 'worker Skill wrap-up denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'Skill' @{ skill = 'study' })
    Assert-True 'worker Skill study allowed' (Test-Passed $r)

    # Shell writes outside Building/
    $rootSlash = $root -replace '\\', '/'
    $r = Invoke-Hook $hook (New-WorkerCall 'PowerShell' @{ command = 'Set-Content .claude/hooks/x.ps1 "hello"' })
    Assert-True 'executor PowerShell Set-Content to .claude/hooks/x.ps1 denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'PowerShell' @{ command = "Set-Content $rootSlash/scripts/x `"hello`"" })
    Assert-True 'executor PowerShell Set-Content to the workspace scripts folder with forward slashes denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'PowerShell' @{ command = ('Set-Content "' + $root.ToUpper() + '\Work\x.txt" "hello"') })
    Assert-True 'executor PowerShell Set-Content to the Work folder in capitals denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'Bash' @{ command = 'echo x > CLAUDE.md' })
    Assert-True 'executor Bash redirect to CLAUDE.md denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'PowerShell' @{ command = 'Set-Content Building/x/y.txt "hello"' })
    Assert-True 'executor PowerShell Set-Content to Building/x/y.txt allowed' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'PowerShell' @{ command = "Set-Content $rootSlash/Building/x/y.txt `"hello`"" })
    Assert-True 'executor PowerShell Set-Content to the absolute Building path allowed' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-WorkerCall 'PowerShell' @{ command = 'Set-Content Building/orchestrator-kit/scripts/y.ps1 "hello"' })
    Assert-True 'executor PowerShell Set-Content to a scripts folder inside Building allowed' (Test-Passed $r)
    $explore = New-WorkerCall 'Bash' @{ command = 'echo x > notes.txt' }
    $explore.agent_type = 'Explore'
    $r = Invoke-Hook $hook $explore
    Assert-True 'Explore Bash "echo x > notes.txt" denied' (Test-Denied $r)
    $exploreFast = New-WorkerCall 'Bash' @{ command = 'echo x > Building/x/notes.txt' }
    $exploreFast.agent_type = 'Explore-fast'
    $r = Invoke-Hook $hook $exploreFast
    Assert-True 'Explore-fast shell write denied' (Test-Denied $r)
    $reader = New-WorkerCall 'PowerShell' @{ command = 'Get-ChildItem Building' }
    $reader.agent_type = 'reader'
    $r = Invoke-Hook $hook $reader
    if ($Target -eq 'combined') { Assert-True 'reader PowerShell Get-ChildItem denied by the route check, which runs before the worker check' (Test-Denied $r) } else { Assert-True 'reader PowerShell Get-ChildItem allowed' (Test-Passed $r) }
    $reader = New-WorkerCall 'PowerShell' @{ command = 'Set-Content Building/x/y.txt "hello"' }
    $reader.agent_type = 'reader'
    $r = Invoke-Hook $hook $reader
    Assert-True 'reader PowerShell Set-Content even inside Building denied' (Test-Denied $r)

    # Every deny writes a row to hook-events.jsonl
    $events = Join-Path $sb.ChatDir 'hook-events.jsonl'
    $rows = if (Test-Path -LiteralPath $events) { @([System.IO.File]::ReadAllLines($events) | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json }) } else { @() }
    $last = $rows | Select-Object -Last 1
    Assert-True 'deny rows are written to hook-events.jsonl' ($rows.Count -ge 5 -and $last.hook -eq $(if ($Target -eq 'combined') { 'route-guard' } else { 'worker-guard' }) -and $last.agent_id -eq 'worker-1' -and $last.agent_type -eq 'reader' -and $last.tool -eq 'PowerShell' -and $last.reason -and $last.time)
    $exploreRow = $rows | Where-Object { $_.agent_type -eq 'Explore' } | Select-Object -First 1
    Assert-True 'deny row names the Explore worker and the Bash tool' ($exploreRow -and $exploreRow.tool -eq 'Bash')
    $before = $rows.Count
    $r = Invoke-Hook $hook (New-WorkerCall 'Write' @{ file_path = (Join-Path $root 'Building\task\note.yaml'); content = 'x' })
    $after = @([System.IO.File]::ReadAllLines($events) | Where-Object { $_.Trim() }).Count
    Assert-True 'an allowed call writes no row' ($after -eq $before)

    # Main session writes are ignored by this hook
    $r = Invoke-Hook $hook (New-MainCall 'Write' @{ file_path = (Join-Path $root 'chats\x\state.yaml'); content = 'x' })
    Assert-True 'main Write to anything allowed' (Test-Passed $r)

    # Worker launches from the main session
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'general-purpose'; prompt = 'x'; description = 'x' })
    Assert-True 'main Agent general-purpose with orchestrate off allowed' (Test-Passed $r)

    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'orchestrate.yaml'), "orchestrate: on`n", (New-Object System.Text.UTF8Encoding $false))
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'general-purpose'; prompt = 'x'; description = 'x' })
    Assert-True 'orchestrate on: general-purpose denied' (Test-Denied $r)
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'reader'; prompt = 'x'; description = 'x' })
    Assert-True 'orchestrate on: reader allowed' (Test-Passed $r)

    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'executor'; prompt = 'x'; description = 'x' } 'toolu_first')
    Assert-True 'orchestrate on: first executor allowed' (Test-Passed $r)
    $agents = Get-ActiveAgents $sb.ChatDir
    Assert-True 'orchestrate on: pending entry written' ($agents.Count -eq 1 -and $agents[0].agent_id -eq 'pending-toolu_first' -and $agents[0].agent_type -eq 'executor')
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'executor'; prompt = 'x'; description = 'x' } 'toolu_second')
    Assert-True 'orchestrate on: second executor denied' (Test-Denied $r)

    $old = [ordered]@{ agent_id = 'pending-toolu_first'; agent_type = 'executor'; started = (Get-Date).AddMinutes(-3).ToString('o') }
    Set-ActiveAgents $sb.ChatDir @($old)
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'executor'; prompt = 'x'; description = 'x' } 'toolu_third')
    Assert-True 'orchestrate on: executor allowed after pending entry is older than 2 minutes' (Test-Passed $r)
    $agents = Get-ActiveAgents $sb.ChatDir
    Assert-True 'orchestrate on: old pending entry dropped, new one written' ($agents.Count -eq 1 -and $agents[0].agent_id -eq 'pending-toolu_third')

    # Real executor entries whose stop event never came
    $sub = Join-Path $root "proj\$sid\subagents"
    New-Item -ItemType Directory -Force $sub | Out-Null
    $transcript = Join-Path $sub 'agent-exec1.jsonl'
    $launch = @{ subagent_type = 'executor'; prompt = 'x'; description = 'x' }

    Set-ActiveAgents $sb.ChatDir @([ordered]@{ agent_id = 'exec1'; agent_type = 'executor'; started = (Get-Date).AddMinutes(-30).ToString('o'); transcript = $transcript })
    [System.IO.File]::WriteAllText($transcript, '{}', (New-Object System.Text.UTF8Encoding $false))
    $r = Invoke-Hook $hook (New-MainCall 'Agent' $launch 'toolu_fresh')
    Assert-True 'real executor entry with a fresh transcript blocks' (Test-Denied $r)

    Set-ActiveAgents $sb.ChatDir @([ordered]@{ agent_id = 'exec1'; agent_type = 'executor'; started = (Get-Date).AddMinutes(-60).ToString('o'); transcript = $transcript })
    (Get-Item -LiteralPath $transcript).LastWriteTime = (Get-Date).AddMinutes(-25)
    $r = Invoke-Hook $hook (New-MainCall 'Agent' $launch 'toolu_quiet')
    Assert-True 'real executor entry with a transcript quiet for 25 minutes allows' (Test-Passed $r)

    Remove-Item -LiteralPath $transcript -Force
    Set-ActiveAgents $sb.ChatDir @([ordered]@{ agent_id = 'exec1'; agent_type = 'executor'; started = (Get-Date).AddMinutes(-6).ToString('o'); transcript = $transcript })
    $r = Invoke-Hook $hook (New-MainCall 'Agent' $launch 'toolu_missing')
    Assert-True 'real executor entry with no transcript file, started 6 minutes ago, allows' (Test-Passed $r)

    # Expected change (step 17 round 2, job 17h): broken input with no readable tool name fails closed with one deny.
    $r = Invoke-Hook $hook '{ this is not json'
    Assert-True 'broken JSON input with no tool name exits 0 with a deny' ($r.ExitCode -eq 0 -and $r.Stdout -match '"permissionDecision"\s*:\s*"deny"')
} finally {
    Remove-Sandbox $sb
}
Show-Summary
