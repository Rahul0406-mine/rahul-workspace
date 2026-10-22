# test-worker-registry.ps1: tests for the worker registry in chat-lib.ps1 (Get-ActiveAgents, Test-TranscriptFinished)
# and for the pending launch row in guard-lib.ps1 (Get-LaunchGuardReason).
# Builds a sandbox workspace in the temporary folder, loads the libraries from the sandbox copy, deletes the sandbox, exits 1 on any failure.
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File Building/harness-v2/tests/test-worker-registry.ps1
# Run placed: powershell -NoProfile -ExecutionPolicy Bypass -File tests/test-worker-registry.ps1

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'test-paths.ps1')
$build = $HarnessUnderTest
$liveHooks = $LiveHooks
$sandbox = Join-Path $env:TEMP ('worker-registry-test-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$hooks = Join-Path $sandbox '.claude\hooks'
$harness = Join-Path $sandbox '.claude\harness'
$chat = Join-Path $sandbox 'chats\2026-10-20-test'
New-Item -ItemType Directory -Force $hooks, $harness, $chat | Out-Null
foreach ($f in @('chat-lib.ps1', 'guard-lib.ps1')) { Copy-Item (Join-Path $build "hooks\$f") $hooks }
Copy-Item (Join-Path $liveHooks 'context-watch-lib.ps1') $hooks
Copy-Item (Join-Path $build 'harness\guardrails.json') (Join-Path $harness 'guardrails.json')

$script:pass = 0
$script:fail = 0
$utf8 = New-Object System.Text.UTF8Encoding $false
[System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: registry-test-1`nscope: workspace`n", $utf8)
[System.IO.File]::WriteAllText((Join-Path $chat 'orchestrate.yaml'), "orchestrate: on`ntask: harness-v2`n", $utf8)
$agentsFile = Join-Path $chat 'active-agents.json'

function Report([string]$Name, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass++; Write-Host "PASS $Name $Detail" } else { $script:fail++; Write-Host "FAIL $Name $Detail" }
}

function New-Transcript([string]$Name, [string[]]$Lines, [int]$AgeSeconds) {
    # A worker transcript file with the given lines, last written AgeSeconds ago.
    $path = Join-Path $sandbox $Name
    [System.IO.File]::WriteAllText($path, (($Lines -join "`n") + "`n"), $utf8)
    (Get-Item -LiteralPath $path).LastWriteTime = (Get-Date).AddSeconds(-$AgeSeconds)
    return $path
}

$userLine = '{"type":"user","message":{"role":"user","content":"do the job"}}'
$toolUseLine = '{"type":"assistant","message":{"role":"assistant","stop_reason":"tool_use","content":[{"type":"text","text":"reading"},{"type":"tool_use","id":"t1","name":"Read","input":{}}]}}'
$endTurnLine = '{"type":"assistant","message":{"role":"assistant","stop_reason":"end_turn","content":[{"type":"text","text":"done"}]}}'
$noStopReasonLine = '{"type":"assistant","message":{"role":"assistant","stop_reason":null,"content":[{"type":"text","text":"done"}]}}'
$thinkingOnlyLine = '{"type":"assistant","message":{"role":"assistant","stop_reason":null,"content":[{"type":"thinking","thinking":"working it out"}]}}'
$noStopReasonToolLine ='{"type":"assistant","message":{"role":"assistant","stop_reason":null,"content":[{"type":"tool_use","id":"t2","name":"Read","input":{}}]}}'

function Get-Ids([string]$Dir) { return (@(Get-ActiveAgents $Dir | ForEach-Object { [string]$_.agent_id }) -join ',') }

function Set-Rows($Rows) {
    [System.IO.File]::WriteAllText($agentsFile, ('[' + ((@($Rows) | ForEach-Object { $_ | ConvertTo-Json -Compress }) -join ',') + ']'), $utf8)
}

try {
    . (Join-Path $hooks 'chat-lib.ps1')
    . (Join-Path $hooks 'guard-lib.ps1')
    $started = (Get-Date).AddMinutes(-3).ToString('o')

    # A row whose transcript shows a finished worker is left out when the stop event was missed.
    $path = New-Transcript 'finished-old.jsonl' @($userLine, $toolUseLine, $endTurnLine) 40
    Set-Rows @(@{ agent_id = 'w1'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'end-turn-tail-40-seconds-old-is-left-out' ((Get-Ids $chat) -eq '') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'tool-use.jsonl' @($userLine, $endTurnLine, $toolUseLine) 40
    Set-Rows @(@{ agent_id = 'w2'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'tool-use-tail-40-seconds-old-is-kept' ((Get-Ids $chat) -eq 'w2') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'finished-fresh.jsonl' @($userLine, $endTurnLine) 5
    Set-Rows @(@{ agent_id = 'w3'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'end-turn-tail-5-seconds-old-is-kept' ((Get-Ids $chat) -eq 'w3') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'no-stop-reason.jsonl' @($userLine, $noStopReasonLine) 40
    Set-Rows @(@{ agent_id = 'w4'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'null-stop-reason-text-line-40-seconds-old-is-kept' ((Get-Ids $chat) -eq 'w4') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'no-stop-reason-old.jsonl' @($userLine, $noStopReasonLine) 360
    Set-Rows @(@{ agent_id = 'w4b'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'null-stop-reason-text-line-6-minutes-old-is-left-out' ((Get-Ids $chat) -eq '') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'thinking-only.jsonl' @($userLine, $thinkingOnlyLine) 40
    Set-Rows @(@{ agent_id = 'w4c'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'thinking-only-line-40-seconds-old-is-kept' ((Get-Ids $chat) -eq 'w4c') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'thinking-only-old.jsonl' @($userLine, $thinkingOnlyLine) 360
    Set-Rows @(@{ agent_id = 'w4d'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'thinking-only-line-6-minutes-old-is-kept' ((Get-Ids $chat) -eq 'w4d') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'no-stop-reason-tool.jsonl' @($userLine, $noStopReasonToolLine) 40
    Set-Rows @(@{ agent_id = 'w5'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'assistant-tail-with-tool-use-and-no-stop-reason-is-kept' ((Get-Ids $chat) -eq 'w5') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'user-tail.jsonl' @($endTurnLine, $userLine) 40
    Set-Rows @(@{ agent_id = 'w6'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'user-message-tail-40-seconds-old-is-kept' ((Get-Ids $chat) -eq 'w6') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'blank-tail.jsonl' @($userLine, $endTurnLine, '', '   ') 40
    Set-Rows @(@{ agent_id = 'w7'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'blank-lines-after-end-turn-are-skipped-and-row-is-left-out' ((Get-Ids $chat) -eq '') "(ids: $(Get-Ids $chat))"

    $path = New-Transcript 'broken-tail.jsonl' @($userLine, $endTurnLine, '{"type":"assis') 40
    Set-Rows @(@{ agent_id = 'w8'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'unreadable-last-line-keeps-the-row' ((Get-Ids $chat) -eq 'w8') "(ids: $(Get-Ids $chat))"

    # A large transcript is read from the tail only: the finished line sits after 300 kilobytes of earlier lines.
    $filler = '{"type":"user","message":{"role":"user","content":"' + ('x' * 1000) + '"}}'
    $bigLines = @(1..300 | ForEach-Object { $filler }) + @($endTurnLine)
    $path = New-Transcript 'big.jsonl' $bigLines 40
    Set-Rows @(@{ agent_id = 'w9'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'large-transcript-with-end-turn-tail-is-left-out' ((Get-Ids $chat) -eq '') "(ids: $(Get-Ids $chat))"

    # The older rules stay: a transcript quiet for 21 minutes is left out, a missing transcript on a new row is kept.
    $path = New-Transcript 'quiet.jsonl' @($userLine, $toolUseLine) 1260
    Set-Rows @(@{ agent_id = 'w10'; agent_type = 'reader'; started = $started; transcript = $path })
    Report 'transcript-quiet-for-21-minutes-is-left-out' ((Get-Ids $chat) -eq '') "(ids: $(Get-Ids $chat))"
    Set-Rows @(@{ agent_id = 'w11'; agent_type = 'reader'; started = (Get-Date).AddMinutes(-1).ToString('o'); transcript = (Join-Path $sandbox 'missing.jsonl') })
    Report 'missing-transcript-on-a-new-row-is-kept' ((Get-Ids $chat) -eq 'w11') "(ids: $(Get-Ids $chat))"

    # The finished-worker check lets a retry of the next executor launch pass.
    $path = New-Transcript 'finished-executor.jsonl' @($userLine, $endTurnLine) 40
    Set-Rows @(@{ agent_id = 'w12'; agent_type = 'executor'; started = $started; transcript = $path })
    $launch = [pscustomobject]@{ session_id = 'registry-test-1'; tool_name = 'Agent'; tool_use_id = 'toolu-a'; tool_input = [pscustomobject]@{ subagent_type = 'executor'; description = 'job'; prompt = 'do the job' } }
    $reason = Get-LaunchGuardReason $launch
    Report 'executor-launch-after-finished-executor-allows' ($null -eq $reason) "(reason: $reason)"

    # A pending row from a refused launch: dropped after the drop age, and the message of a fresh one.
    $limits = Get-GuardSection 'launch_limits'
    Report 'pending-drop-seconds-is-20' ([int]$limits.pending_drop_seconds -eq 20) "(value: $($limits.pending_drop_seconds))"
    $launch = [pscustomobject]@{ session_id = 'registry-test-1'; tool_name = 'Agent'; tool_use_id = 'toolu-b'; tool_input = [pscustomobject]@{ subagent_type = 'executor'; description = 'job'; prompt = 'do the job' } }
    Set-Rows @(@{ agent_id = 'pending-old'; agent_type = 'executor'; started = (Get-Date).AddSeconds(-25).ToString('o') })
    $reason = Get-LaunchGuardReason $launch
    Report 'pending-row-25-seconds-old-is-dropped-and-retry-allows' ($null -eq $reason) "(reason: $reason)"

    $launch = [pscustomobject]@{ session_id = 'registry-test-1'; tool_name = 'Agent'; tool_use_id = 'toolu-c'; tool_input = [pscustomobject]@{ subagent_type = 'executor'; description = 'job'; prompt = 'do the job' } }
    $pendingStart = (Get-Date).AddSeconds(-5)
    Set-Rows @(@{ agent_id = 'pending-new'; agent_type = 'executor'; started = $pendingStart.ToString('o') })
    $reason = [string](Get-LaunchGuardReason $launch)
    $expected = "a launch at $($pendingStart.ToString('HH:mm:ss')) has not started yet; if it was refused, retry after"
    Report 'pending-row-5-seconds-old-blocks-with-the-not-started-message' ($reason.Contains($expected) -and $reason -match 'retry after (1[0-9]|20) seconds' -and $reason -notmatch 'runs at a time') "(reason: $reason)"

    $launch = [pscustomobject]@{ session_id = 'registry-test-1'; tool_name = 'Agent'; tool_use_id = 'toolu-d'; tool_input = [pscustomobject]@{ subagent_type = 'executor'; description = 'job'; prompt = 'do the job' } }
    Set-Rows @(@{ agent_id = 'running-1'; agent_type = 'executor'; started = (Get-Date).ToString('o') }, @{ agent_id = 'pending-new'; agent_type = 'executor'; started = (Get-Date).AddSeconds(-5).ToString('o') })
    $reason = [string](Get-LaunchGuardReason $launch)
    Report 'running-worker-and-pending-row-names-the-running-worker' ($reason.Contains('One executor runs at a time')) "(reason: $reason)"
} catch {
    Report 'test-run-completes' $false "(error: $($_.Exception.Message) at line $($_.InvocationInfo.ScriptLineNumber))"
} finally {
    Remove-Item -LiteralPath $sandbox -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host "Passed $($script:pass), failed $($script:fail)"
if ($script:fail -gt 0) { exit 1 }
exit 0
