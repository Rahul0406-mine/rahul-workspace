# test-guard-pre.ps1: checks what only the combined hook hooks/guard-pre.ps1 does, in a sandbox workspace.
# Run: powershell -NoProfile -File Building/harness-v2/tests/old-guard/test-guard-pre.ps1
# Run placed: powershell -NoProfile -File tests/old-guard/test-guard-pre.ps1
# Covers: several rules on one call give one deny and one row, the first rule in order wins, main session calls pass
# quickly with no output, the worker launch rules, and broken input never blocks.
# The per rule cases live in the ported suites, run with -Target combined.

. (Join-Path $PSScriptRoot 'test-lib.ps1')

$sb = New-Sandbox
try {
    $hook = Join-Path $sb.Hooks 'guard-pre.ps1'
    $sid = $sb.SessionId
    $root = $sb.Root
    $events = Join-Path $sb.ChatDir 'hook-events.jsonl'
    # Expected change: a write into Building/ needs an approved plan (guardrail-matrix.yaml, GUARD-15), so the sandbox chat holds one.
    Set-PlanApproved $sb

    # The leading comma keeps a one row result an array (PowerShell 5.1 gives a single object no Count).
    function Get-Rows { if (Test-Path -LiteralPath $events) { ,@([System.IO.File]::ReadAllLines($events) | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json }) } else { ,@() } }
    function Test-Passed($Result) { return ($Result.ExitCode -eq 0 -and -not $Result.Stdout.Trim()) }
    function Get-DenyCount($Result) { return ([regex]::Matches([string]$Result.Stdout, '"permissionDecision"\s*:\s*"deny"')).Count }
    function New-WorkerCall([string]$Type, [string]$Tool, $ToolInput) {
        return @{ session_id = $sid; agent_id = 'worker-1'; agent_type = $Type; cwd = $root; tool_name = $Tool; tool_input = $ToolInput }
    }
    function New-MainCall([string]$Tool, $ToolInput, [string]$ToolUseId = 'toolu_default') {
        return @{ session_id = $sid; cwd = $root; transcript_path = (Join-Path $root "proj\$sid.jsonl"); tool_name = $Tool; tool_input = $ToolInput; tool_use_id = $ToolUseId }
    }

    # Several rules on one call: one deny, one row, first rule in order wins
    $before = (Get-Rows).Count
    $r = Invoke-Hook $hook (New-WorkerCall 'executor' 'Write' @{ file_path = (Join-Path $root 'HANDOFF.md'); content = 'x' })
    Assert-True 'executor Write to the handoff file without the lock gives exactly one deny' ((Get-DenyCount $r) -eq 1)
    # Expected change: the worker checks run before the records check (guardrail-matrix.yaml, GUARD-04), so the worker rule wins and the row names the route guard.
    Assert-True 'worker rule wins over the records rule when both fire' ((Get-DenyText $r) -match 'WORKSPACE GUARD: the executor writes only inside Building/')
    $rows = Get-Rows
    Assert-True 'one call with several rules writes one row' ($rows.Count -eq $before + 1 -and $rows[-1].hook -eq 'route-guard' -and $rows[-1].agent_id -eq 'worker-1')

    $r = Invoke-Hook $hook (New-WorkerCall 'reader' 'Write' @{ file_path = (Join-Path $root 'chats\x\state.yaml'); content = 'x' })
    Assert-True 'reader Write into chats/ gives exactly one deny' ((Get-DenyCount $r) -eq 1)
    Assert-True 'route rule wins over the worker rule for a reader' ((Get-DenyText $r) -match 'The reader agent is read only')
    Assert-True 'its row names the route guard' ((Get-Rows)[-1].hook -eq 'route-guard')

    $r = Invoke-Hook $hook (New-WorkerCall 'executor' 'Write' @{ file_path = (Join-Path $root 'chats\x\state.yaml'); content = 'x' })
    Assert-True 'executor Write into chats/ is denied by the route rule (outside Building/)' ((Get-DenyCount $r) -eq 1 -and (Get-DenyText $r) -match 'WORKSPACE GUARD: the executor writes only inside Building/')

    $r = Invoke-Hook $hook (New-WorkerCall 'executor' 'PowerShell' @{ command = 'Set-Content chats/x/state.yaml "hello"' })
    Assert-True 'executor shell write into chats/ is denied by the worker rule' ((Get-DenyCount $r) -eq 1 -and (Get-DenyText $r) -match 'WORKSPACE WORKER GUARD: Workers never write records or chat files')

    # Main session calls: no output, quick
    $before = (Get-Rows).Count
    $r = Invoke-Hook $hook (New-MainCall 'Read' @{ file_path = (Join-Path $root 'HANDOFF.md') })
    Assert-True 'main session Read passes with no output' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-MainCall 'Write' @{ file_path = (Join-Path $root 'Building\task\x.yaml'); content = 'x' })
    Assert-True 'main session Write into Building/ passes with no output' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-MainCall 'PowerShell' @{ command = 'Get-Content HANDOFF.md' })
    Assert-True 'main session read of a record through the shell passes' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'general-purpose'; prompt = 'x' })
    Assert-True 'main session general-purpose launch passes when orchestration is off' (Test-Passed $r)
    Assert-True 'passing calls write no row' ((Get-Rows).Count -eq $before)

    # Timing: best of three, so one slow process start on a loaded machine does not fail the case.
    $times = foreach ($i in 1..3) {
        $sw = [System.Diagnostics.Stopwatch]::StartNew()
        [void](Invoke-Hook $hook (New-MainCall 'Read' @{ file_path = (Join-Path $root 'x.txt') }))
        $sw.Stop(); $sw.Elapsed.TotalMilliseconds
    }
    $best = ($times | Measure-Object -Minimum).Minimum
    Write-Output ("     main session Read pass through, best of three: {0:N0} ms" -f $best)
    Assert-True 'main session Read passes through in under 1 second' ($best -lt 1000)
    $timed = @(
        @{ name = 'Write'; call = { New-MainCall 'Write' @{ file_path = (Join-Path $root 'Building\task\x.yaml'); content = 'x' } } },
        @{ name = 'Edit'; call = { New-MainCall 'Edit' @{ file_path = (Join-Path $root 'Building\task\x.yaml'); old_string = 'a'; new_string = 'b' } } },
        @{ name = 'Bash'; call = { New-MainCall 'Bash' @{ command = 'echo hello > Building/task/x.txt' } } },
        @{ name = 'PowerShell'; call = { New-MainCall 'PowerShell' @{ command = 'Set-Content Building/task/x.txt "hello"' } } }
    )
    foreach ($t in $timed) {
        $payload = & $t.call
        $times = foreach ($i in 1..3) {
            $sw = [System.Diagnostics.Stopwatch]::StartNew()
            [void](Invoke-Hook $hook $payload)
            $sw.Stop(); $sw.Elapsed.TotalMilliseconds
        }
        $best = ($times | Measure-Object -Minimum).Minimum
        Write-Output ("     main session {0} pass through, best of three: {1:N0} ms" -f $t.name, $best)
        Assert-True "main session $($t.name) that touches no record passes through in under 1 second" ($best -lt 1000)
    }

    # Main session calls that name a record still reach the records guard
    $r = Invoke-Hook $hook (New-MainCall 'Write' @{ file_path = (Join-Path $root 'HANDOFF.md'); content = 'x' })
    Assert-True 'main session Write to the handoff file without the lock is denied' ((Get-DenyCount $r) -eq 1 -and (Get-DenyText $r) -match 'WORKSPACE GUARD: shared records need the records lock\. Blocked: HANDOFF\.md')
    $r = Invoke-Hook $hook (New-MainCall 'Bash' @{ command = 'echo x >> decisions.jsonl' })
    Assert-True 'main session shell redirect into decisions.jsonl without the lock is denied' ((Get-DenyCount $r) -eq 1 -and (Get-DenyText $r) -match 'WORKSPACE GUARD: shared records need the records lock\. Blocked: decisions\.jsonl')
    # The sandbox root stands in for E:\Workspace: the records guard compares against the workspace folder of the call.
    $r = Invoke-Hook $hook (New-MainCall 'Write' @{ file_path = ($root + '\handoff.md'); content = 'x' })
    Assert-True 'main session Write to handoff.md in lower case without the lock is denied' ((Get-DenyCount $r) -eq 1 -and (Get-DenyText $r) -match 'WORKSPACE GUARD: shared records need the records lock\. Blocked')
    $r = Invoke-Hook $hook (New-MainCall 'Edit' @{ file_path = (($root.ToLower() -replace '\\', '/') + '/Decisions.jsonl'); old_string = 'a'; new_string = 'b' })
    Assert-True 'main session Edit of Decisions.jsonl in mixed case without the lock is denied' ((Get-DenyCount $r) -eq 1 -and (Get-DenyText $r) -match 'WORKSPACE GUARD: shared records need the records lock\. Blocked')
    $r = Invoke-Hook $hook (New-MainCall 'MultiEdit' @{ file_path = ($root.ToUpper() + '\WORKSPACE.YAML'); edits = @(@{ old_string = 'a'; new_string = 'b' }) })
    Assert-True 'main session MultiEdit of WORKSPACE.YAML in upper case without the lock is denied' ((Get-DenyCount $r) -eq 1 -and (Get-DenyText $r) -match 'WORKSPACE GUARD: shared records need the records lock\. Blocked')
    $r = Invoke-Hook $hook (New-MainCall 'Write' @{ file_path = ($root + '\Building\notes-handoff-draft.md'); content = 'x' })
    Assert-True 'main session Write to a draft note whose name contains handoff stays allowed' (Test-Passed $r)

    # The record names in the short path match the list in guard-lib.ps1
    $preText = [System.IO.File]::ReadAllText($hook)
    $m = [regex]::Match($preText, '\$recordNames\s*=\s*@\(([^)]*)\)')
    $preNames = @([regex]::Matches($m.Groups[1].Value, "'([^']+)'") | ForEach-Object { $_.Groups[1].Value })
    $libText = [System.IO.File]::ReadAllText((Join-Path $sb.Hooks 'guard-lib.ps1'))
    $m = [regex]::Match($libText, '\$script:GuardRecords\s*=\s*@\(([^)]*)\)')
    $libNames = @([regex]::Matches($m.Groups[1].Value, "'([^']+)'") | ForEach-Object { $_.Groups[1].Value })
    Assert-True 'record names in guard-pre.ps1 equal GuardRecords in guard-lib.ps1' ($preNames.Count -gt 0 -and (($preNames -join '|') -eq ($libNames -join '|')))

    # Launch rules with orchestration on
    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'orchestrate.yaml'), "orchestrate: on`ntask: test`n", (New-Object System.Text.UTF8Encoding $false))
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'general-purpose'; prompt = 'x' } 'toolu_l1')
    Assert-True 'general-purpose launch denied when orchestration is on' ((Get-DenyCount $r) -eq 1 -and (Get-DenyText $r) -match 'Blocked type: general-purpose')
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ prompt = 'x' } 'toolu_l2')
    Assert-True 'launch with no type counts as general-purpose and is denied' ((Get-DenyText $r) -match 'Blocked type: general-purpose')
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'reader'; prompt = 'x' } 'toolu_l3')
    Assert-True 'reader launch passes' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'executor'; prompt = 'x' } 'toolu_l4')
    Assert-True 'first executor launch passes' (Test-Passed $r)
    $r = Invoke-Hook $hook (New-MainCall 'Agent' @{ subagent_type = 'executor'; prompt = 'x' } 'toolu_l5')
    # Expected change (harness closeout, worker registry job): with only a pending row the deny names the waiting launch.
    Assert-True 'second executor launch denied while the first runs' ((Get-DenyText $r) -match 'One executor runs at a time|has not started yet')
    $r = Invoke-Hook $hook (New-MainCall 'Task' @{ subagent_type = 'Explore'; prompt = 'x' } 'toolu_l6')
    Assert-True 'Explore launch through Task passes' (Test-Passed $r)

    # Broken input never blocks
    $r = Invoke-Hook $hook '{"tool_name":"Write", broken'
    # Expected change: a protected action (a write) with broken input is blocked, reads pass (harness-architecture.md, "Protected actions fail closed, reads fail open"; guardrail-matrix.yaml malformed-input rule).
    Assert-True 'broken JSON for a write exits 0 with one deny' ($r.ExitCode -eq 0 -and (Get-DenyCount $r) -eq 1)
    $r = Invoke-Hook $hook '{"tool_name":"Read", broken'
    Assert-True 'broken JSON for a read exits 0 with no output' (Test-Passed $r)
    $r = Invoke-Hook $hook ''
    # Expected change (step 17 round 2, job 17h): input with no readable tool name fails closed, so empty input is denied.
    Assert-True 'empty input exits 0 with one deny' ($r.ExitCode -eq 0 -and (Get-DenyCount $r) -eq 1)
} finally {
    Remove-Sandbox $sb
}
Show-Summary
if ($script:TestFail -gt 0) { exit 1 }
exit 0
