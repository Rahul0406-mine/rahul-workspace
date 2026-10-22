# test-orchestrate-inject.ps1: tests for the orchestrate-inject.ps1 prompt hook. Each case runs in a temp sandbox.

. (Join-Path $PSScriptRoot 'test-lib.ps1')

$sb = New-Sandbox
$sid = $sb.SessionId
$hook = Join-Path $sb.Hooks 'orchestrate-inject.ps1'
$enc = New-Object System.Text.UTF8Encoding $false
$switch = Join-Path $sb.ChatDir 'orchestrate.yaml'
$onText = "orchestrate: on`ntask: demo-task`nplan: plan-demo.md`nworker_warning_tokens: 120000`nworker_block_tokens: 135000`norchestrator_tokens: 400000`n"

try {
    # No file: no output.
    $r = Invoke-Hook $hook @{ session_id = $sid; hook_event_name = 'UserPromptSubmit' }
    Assert-True 'no orchestrate.yaml gives no output' ($r.ExitCode -eq 0 -and -not $r.Stdout.Trim())

    # Off: no output.
    [System.IO.File]::WriteAllText($switch, "orchestrate: off`ntask: demo-task`n", $enc)
    $r = Invoke-Hook $hook @{ session_id = $sid; hook_event_name = 'UserPromptSubmit' }
    Assert-True 'off gives no output' ($r.ExitCode -eq 0 -and -not $r.Stdout.Trim())

    # On: text with task, plan and caps.
    [System.IO.File]::WriteAllText($switch, $onText, $enc)
    $r = Invoke-Hook $hook @{ session_id = $sid; hook_event_name = 'UserPromptSubmit' }
    $ctx = $null
    try { $ctx = ($r.Stdout | ConvertFrom-Json).hookSpecificOutput.additionalContext } catch {}
    Assert-True 'on exits 0 with UserPromptSubmit output' ($r.ExitCode -eq 0 -and $ctx)
    Assert-True 'on text names the task' ($ctx -like '*Orchestration is on for demo-task*')
    Assert-True 'on text names the plan' ($ctx -like '*(plan plan-demo.md)*')
    Assert-True 'on text names the rules file' ($ctx -like '*Rules: .claude/orchestration.yaml.*')
    Assert-True 'on text shows the caps' ($ctx -like '*worker 120K warning and 135K block, orchestrator 400K.*')
    Assert-True 'on with no workers says zero' ($ctx -like '*Running workers: 0 (none).*')

    # On with two running workers.
    $agents = '[{"agent_id":"a1","agent_type":"reader","started":"' + (Get-Date).ToString('o') + '"},{"agent_id":"a2","agent_type":"executor","started":"' + (Get-Date).ToString('o') + '"}]'
    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'active-agents.json'), $agents, $enc)
    $r = Invoke-Hook $hook @{ session_id = $sid; hook_event_name = 'UserPromptSubmit' }
    $ctx = $null
    try { $ctx = ($r.Stdout | ConvertFrom-Json).hookSpecificOutput.additionalContext } catch {}
    Assert-True 'two workers: count is named' ($ctx -like '*Running workers: 2 (*')
    Assert-True 'two workers: types are named' ($ctx -like '*reader*' -and $ctx -like '*executor*')

    # Missing chat folder: exit 0, no output.
    $r = Invoke-Hook $hook @{ session_id = 'no-such-session'; hook_event_name = 'UserPromptSubmit' }
    Assert-True 'missing chat folder exits 0 with no output' ($r.ExitCode -eq 0 -and -not $r.Stdout.Trim())
} finally {
    Remove-Sandbox $sb
}

Show-Summary
