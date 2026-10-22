# test-backstop.ps1: checks the backstop in hooks/log-io.ps1 and the breach report in hooks/route-log.ps1, in a sandbox workspace.
# Run: powershell -NoProfile -File Building/harness-v2/tests/old-guard/test-backstop.ps1
# Run placed: powershell -NoProfile -File tests/old-guard/test-backstop.ps1
# Covers: each breach type adds a breach row and tells the worker, allowed calls stay quiet, the main session hears about
# each breach once (from log-io or route-log, whichever runs first), and the normal read and change logs still work.

. (Join-Path $PSScriptRoot 'test-lib.ps1')

$sb = New-Sandbox
try {
    $logIo = Join-Path $sb.Hooks 'log-io.ps1'
    $routeLog = Join-Path $sb.Hooks 'route-log.ps1'
    $sid = $sb.SessionId
    $root = $sb.Root
    $events = Join-Path $sb.ChatDir 'hook-events.jsonl'
    $changes = Join-Path $sb.ChatDir 'changes.jsonl'
    $reads = Join-Path $sb.ChatDir 'reads.jsonl'

    # The leading comma keeps a one row result an array (PowerShell 5.1 gives a single object no Count).
    function Get-Rows { if (Test-Path -LiteralPath $events) { ,@([System.IO.File]::ReadAllLines($events) | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json }) } else { ,@() } }
    function Get-Breaches { $all = Get-Rows; ,@($all | Where-Object { $_.event -eq 'breach' }) }
    function Get-LineCount([string]$Path) { if (Test-Path -LiteralPath $Path) { @([System.IO.File]::ReadAllLines($Path) | Where-Object { $_.Trim() }).Count } else { 0 } }
    function Get-Context($Result) { try { return [string](($Result.Stdout | ConvertFrom-Json).hookSpecificOutput.additionalContext) } catch { return '' } }
    function Test-Quiet($Result) { return ($Result.ExitCode -eq 0 -and -not $Result.Stdout.Trim()) }
    function New-WorkerPost([string]$Type, [string]$Tool, $ToolInput) {
        return @{ session_id = $sid; agent_id = 'worker-9'; agent_type = $Type; cwd = $root; hook_event_name = 'PostToolUse'; tool_name = $Tool; tool_input = $ToolInput; tool_response = @{} }
    }
    function New-MainPost([string]$Tool, $ToolInput, $Response = @{}) {
        return @{ session_id = $sid; cwd = $root; hook_event_name = 'PostToolUse'; tool_name = $Tool; tool_input = $ToolInput; tool_response = $Response }
    }

    # Allowed worker calls stay quiet
    $r = Invoke-Hook $logIo (New-WorkerPost 'executor' 'Write' @{ file_path = (Join-Path $root 'Building\task\x.yaml'); content = 'x' })
    Assert-True 'executor Write into Building/ is quiet' (Test-Quiet $r)
    $r = Invoke-Hook $logIo (New-WorkerPost 'executor' 'PowerShell' @{ command = 'Set-Content Building/task/y.txt "hello"'; description = 'write build file' })
    Assert-True 'executor shell write into Building/ is quiet' (Test-Quiet $r)
    $r = Invoke-Hook $logIo (New-WorkerPost 'reader' 'Read' @{ file_path = (Join-Path $root 'HANDOFF.md') })
    Assert-True 'reader Read is quiet' (Test-Quiet $r)
    Assert-True 'allowed calls add no breach row' ((Get-Breaches).Count -eq 0)
    Assert-True 'worker write still logged to changes.jsonl with its agent' ((Get-LineCount $changes) -eq 2 -and ([System.IO.File]::ReadAllLines($changes)[0] | ConvertFrom-Json).agent_id -eq 'worker-9')
    Assert-True 'worker read still logged to reads.jsonl' ((Get-LineCount $reads) -eq 1)
    $r = Invoke-Hook $logIo (New-WorkerPost 'executor' 'MultiEdit' @{ file_path = (Join-Path $root 'Building\task\x.yaml'); edits = @(@{ old_string = 'a'; new_string = 'b' }) })
    Assert-True 'executor MultiEdit inside Building/ is quiet and adds no breach' ((Test-Quiet $r) -and (Get-Breaches).Count -eq 0)

    # Each breach type adds a row and tells the worker
    $cases = @(
        @{ name = 'executor Write into chats/'; type = 'executor'; tool = 'Write'; input = @{ file_path = (Join-Path $root 'chats\x\state.yaml'); content = 'x' }; reason = 'Workers never write records or chat files'; key = 'path' },
        @{ name = 'executor Edit of a shared record'; type = 'executor'; tool = 'Edit'; input = @{ file_path = (Join-Path $root 'decisions.jsonl'); old_string = 'a'; new_string = 'b' }; reason = 'Workers never write records or chat files'; key = 'path' },
        @{ name = 'executor shell write outside Building/'; type = 'executor'; tool = 'PowerShell'; input = @{ command = 'Set-Content .claude/hooks/x.ps1 "hello"'; description = 'write hook' }; reason = 'Workers write only inside Building/'; key = 'description' },
        @{ name = 'executor Write outside Building/'; type = 'executor'; tool = 'Write'; input = @{ file_path = (Join-Path $root 'scripts\x.ps1'); content = 'x' }; reason = 'Workers write only inside Building/'; key = 'path' },  # Expected change: Get-WorkerBreachReason runs the worker check before the route check (guardrail-matrix.yaml, GUARD-03 and GUARD-07), so the worker text is reported.
        @{ name = 'executor runs git'; type = 'executor'; tool = 'Bash'; input = @{ command = 'git status'; description = 'git status' }; reason = 'WORKSPACE GUARD: the executor never runs git'; key = 'description' },
        @{ name = 'reader writes a file'; type = 'reader'; tool = 'Write'; input = @{ file_path = (Join-Path $root 'Building\x.txt'); content = 'x' }; reason = 'The reader agent is read only'; key = 'path' },
        @{ name = 'reviewer shell write'; type = 'reviewer'; tool = 'Bash'; input = @{ command = 'echo x > notes.txt'; description = 'note' }; reason = 'read only'; key = 'description' },
        @{ name = 'executor shell write into chats/'; type = 'executor'; tool = 'PowerShell'; input = @{ command = 'Set-Content chats/x/state.yaml "hello"'; description = 'write chat file' }; reason = 'Workers never write records or chat files'; key = 'description' },
        @{ name = 'executor shell write naming a shared record'; type = 'executor'; tool = 'Bash'; input = @{ command = 'echo x >> decisions.jsonl'; description = 'append decision' }; reason = 'Workers never write records or chat files'; key = 'description' },
        @{ name = 'executor MultiEdit of a file in chats/'; type = 'executor'; tool = 'MultiEdit'; input = @{ file_path = (Join-Path $root 'chats\x\state.yaml'); edits = @(@{ old_string = 'a'; new_string = 'b' }) }; reason = 'Workers never write records or chat files'; key = 'path' },
        @{ name = 'executor NotebookEdit outside Building/'; type = 'executor'; tool = 'NotebookEdit'; input = @{ notebook_path = (Join-Path $root 'scripts\x.ipynb'); new_source = 'x' }; reason = 'Workers write only inside Building/'; key = 'path' }  # Expected change: same as the Write case above (GUARD-03 and GUARD-07).
    )
    $n = 0
    foreach ($c in $cases) {
        $n++
        $r = Invoke-Hook $logIo (New-WorkerPost $c.type $c.tool $c.input)
        $ctx = Get-Context $r
        Assert-True "$($c.name): worker is told" ($ctx -match '^WORKSPACE BACKSTOP: this call broke a workspace rule' -and $ctx -match [regex]::Escape($c.reason))
        $b = Get-Breaches
        $last = $b | Select-Object -Last 1
        Assert-True "$($c.name): breach row written" ($b.Count -eq $n -and $last.agent_id -eq 'worker-9' -and $last.agent_type -eq $c.type -and $last.tool -eq $c.tool -and $last.($c.key) -and $last.time)
    }

    # The main session hears about each breach once
    $r = Invoke-Hook $logIo (New-MainPost 'Read' @{ file_path = (Join-Path $root 'x.txt') })
    $ctx = Get-Context $r
    Assert-True 'next main session call reports the breaches' ($ctx -match '^WORKSPACE BACKSTOP: a worker broke a workspace rule')
    Assert-True 'the report lists every breach' ((([regex]::Matches($ctx, '(?m)^- ')).Count) -eq $cases.Count)
    $r = Invoke-Hook $logIo (New-MainPost 'Read' @{ file_path = (Join-Path $root 'x.txt') })
    Assert-True 'a second main session call is quiet' (Test-Quiet $r)
    $r = Invoke-Hook $routeLog (New-MainPost 'Agent' @{ subagent_type = 'executor'; description = 'job' } @{ agentId = 'worker-9' })
    Assert-True 'route-log stays quiet when log-io already reported' (Test-Quiet $r)

    # A new breach is reported by route-log when the worker returns
    [void](Invoke-Hook $logIo (New-WorkerPost 'executor' 'Write' @{ file_path = (Join-Path $root 'parked.jsonl'); content = 'x' }))
    $r = Invoke-Hook $routeLog (New-MainPost 'Agent' @{ subagent_type = 'executor'; description = 'job' } @{ agentId = 'worker-9' })
    $ctx = Get-Context $r
    Assert-True 'route-log reports the new breach on worker return' ($ctx -match 'WORKSPACE BACKSTOP: a worker broke' -and $ctx -match 'parked\.jsonl' -and (([regex]::Matches($ctx, '(?m)^- ')).Count) -eq 1)
    $r = Invoke-Hook $logIo (New-MainPost 'Read' @{ file_path = (Join-Path $root 'x.txt') })
    Assert-True 'log-io stays quiet after route-log reported' (Test-Quiet $r)
    Assert-True 'route-log still writes its models.jsonl line' ((Get-LineCount (Join-Path $sb.ChatDir 'models.jsonl')) -eq 2)

    # Main session writes are never breaches
    $before = (Get-Breaches).Count
    $r = Invoke-Hook $logIo (New-MainPost 'Write' @{ file_path = (Join-Path $root 'chats\x\state.yaml'); content = 'x' })
    Assert-True 'main session Write into chats/ is quiet and adds no breach' ((Test-Quiet $r) -and (Get-Breaches).Count -eq $before)
} finally {
    Remove-Sandbox $sb
}
Show-Summary
if ($script:TestFail -gt 0) { exit 1 }
exit 0
