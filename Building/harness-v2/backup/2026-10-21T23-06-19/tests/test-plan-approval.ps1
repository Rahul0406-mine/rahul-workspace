# test-plan-approval.ps1: tests for plan-approval.ps1 and the plan approval helpers in chat-lib.ps1.
# Builds a sandbox workspace in the temporary folder, runs each case, deletes the sandbox, exits 1 on any failure.
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File Building/harness-v2/tests/test-plan-approval.ps1
# Run placed: powershell -NoProfile -ExecutionPolicy Bypass -File tests/test-plan-approval.ps1

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'test-paths.ps1')
$buildHooks = Join-Path $HarnessUnderTest 'hooks'
$sandbox = Join-Path $env:TEMP ('plan-approval-test-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$hooks = Join-Path $sandbox '.claude\hooks'
$chats = Join-Path $sandbox 'chats'
$chat = Join-Path $chats '2026-10-20-test'
New-Item -ItemType Directory -Force $hooks, $chat | Out-Null
Copy-Item (Join-Path $buildHooks 'chat-lib.ps1') $hooks
Copy-Item (Join-Path $buildHooks 'plan-approval.ps1') $hooks
[System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`n")

$script:pass = 0
$script:fail = 0
$hookScript = Join-Path $hooks 'plan-approval.ps1'
$approvedFile = Join-Path $chat 'plan-approved'
$pendingFile = Join-Path $chat 'plan-pending'
$changesFile = Join-Path $chat 'changes.jsonl'
$eventsFile = Join-Path $chat 'hook-events.jsonl'

function Invoke-Hook([string]$Json) {
    # Pipes the fixture into the hook; returns the output text, exit code and elapsed milliseconds.
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    # Starts the hook with no console window (a plain child powershell flashes a window on Rahul's screen).
    $psi = New-Object System.Diagnostics.ProcessStartInfo 'powershell.exe', ('-NoProfile -ExecutionPolicy Bypass -File "' + $hookScript + '"')
    $psi.UseShellExecute = $false; $psi.CreateNoWindow = $true
    $psi.RedirectStandardInput = $true; $psi.RedirectStandardOutput = $true; $psi.RedirectStandardError = $true
    $psi.StandardOutputEncoding = New-Object System.Text.UTF8Encoding $false
    $proc = [System.Diagnostics.Process]::Start($psi)
    $errTask = $proc.StandardError.ReadToEndAsync()
    $bytes = (New-Object System.Text.UTF8Encoding $false).GetBytes([string]$Json)
    $proc.StandardInput.BaseStream.Write($bytes, 0, $bytes.Length); $proc.StandardInput.Close()
    $out = $proc.StandardOutput.ReadToEnd() -replace "\r?\n", ''
    $proc.WaitForExit(); $null = $errTask.Result
    $code = $proc.ExitCode
    $sw.Stop()
    return [pscustomobject]@{ output = (@($out) -join ''); code = $code; ms = $sw.ElapsedMilliseconds }
}

function Reset-Chat {
    Remove-Item -LiteralPath $approvedFile, $pendingFile, $changesFile, $eventsFile -Force -ErrorAction SilentlyContinue
}

function Report([string]$Name, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass++; Write-Host "PASS $Name $Detail" } else { $script:fail++; Write-Host "FAIL $Name $Detail" }
}

function New-Fixture([hashtable]$Overrides = @{}) {
    $f = [ordered]@{
        hook_event_name = 'PostToolUse'
        session_id      = 'test-session-1'
        tool_name       = 'ExitPlanMode'
        tool_input      = @{ plan = '# Plan: x' }
        tool_response   = [ordered]@{ plan = '# Plan: x'; isAgent = $false; filePath = 'C:/plans/x.md' }
    }
    foreach ($k in $Overrides.Keys) { $f[$k] = $Overrides[$k] }
    return ($f | ConvertTo-Json -Compress -Depth 5)
}

function Test-Nothing([string]$Name, [string]$Json) {
    Reset-Chat
    $r = Invoke-Hook $Json
    $ok = (-not (Test-Path $approvedFile)) -and (-not (Test-Path $pendingFile)) -and (-not (Test-Path $changesFile)) -and $r.code -eq 0 -and $r.output -eq ''
    Report $Name $ok "(exit $($r.code))"
}

try {
    # approved-exit-plan-mode-writes-pending-file
    Reset-Chat
    $r = Invoke-Hook (New-Fixture)
    $a = $null
    if (Test-Path $pendingFile) { $a = Get-Content -LiteralPath $pendingFile -Raw | ConvertFrom-Json }
    $rows = @()
    if (Test-Path $changesFile) { $rows = @(Get-Content -LiteralPath $changesFile | Where-Object { $_.Trim() }) }
    $ok = $a -and $a.plan_file -eq 'C:/plans/x.md' -and ([string]$a.plan_sha256).Length -eq 64 -and $a.session_id -eq 'test-session-1' -and
        $a.source -eq 'ExitPlanMode PostToolUse, waiting for Rahul to type plan approved' -and $a.time -and $rows.Count -eq 1 -and ($rows[0] | ConvertFrom-Json).tool -eq 'ExitPlanMode' -and (-not (Test-Path $approvedFile)) -and
        $r.code -eq 0 -and $r.output -eq ''
    Report 'approved-exit-plan-mode-writes-pending-file' ([bool]$ok)
    $firstHash = if ($a) { $a.plan_sha256 } else { '' }
    $firstMs = $r.ms

    # rejected-exit-plan-mode-writes-nothing
    Test-Nothing 'rejected-exit-plan-mode-writes-nothing' (New-Fixture @{ hook_event_name = 'PostToolUseFailure'; tool_response = $null; error = "The user doesn't want to proceed with this tool use" })

    # error-result-writes-nothing
    Test-Nothing 'error-result-writes-nothing' (New-Fixture @{ tool_response = "The user doesn't want to proceed with this tool use. The tool use was rejected." })

    # error-flag-result-writes-nothing (a result object carrying is_error)
    Test-Nothing 'error-flag-result-writes-nothing' (New-Fixture @{ tool_response = [ordered]@{ plan = '# Plan: x'; is_error = $true } })

    # empty-plan-writes-nothing
    Test-Nothing 'empty-plan-writes-nothing' (New-Fixture @{ tool_response = [ordered]@{ plan = ''; isAgent = $false; filePath = 'C:/plans/x.md' } })

    # other-tool-writes-nothing
    Test-Nothing 'other-tool-writes-nothing' (New-Fixture @{ tool_name = 'Write' })

    # worker-call-writes-nothing
    Test-Nothing 'worker-call-writes-nothing' (New-Fixture @{ agent_id = 'agent-abc' })

    # unknown-session-writes-nothing
    Reset-Chat
    $before = @(Get-ChildItem $chats -Directory).Count
    $r = Invoke-Hook (New-Fixture @{ session_id = 'no-such-session' })
    $after = @(Get-ChildItem $chats -Directory).Count
    Report 'unknown-session-writes-nothing' ((-not (Test-Path $approvedFile)) -and (-not (Test-Path $pendingFile)) -and (-not (Test-Path $changesFile)) -and $before -eq $after -and $r.code -eq 0 -and $r.output -eq '')

    # malformed-input-exits-zero
    Test-Nothing 'malformed-input-exits-zero' 'not json'

    # top-level-plan-fallback-writes-file
    Reset-Chat
    $r = Invoke-Hook (New-Fixture @{ tool_response = $null; plan = '# Plan: top level' })
    Report 'top-level-plan-fallback-writes-pending-file' ((Test-Path $pendingFile) -and $r.code -eq 0 -and $r.output -eq '')

    # agent-flag-result-writes-nothing (isAgent true with no agent_id)
    Test-Nothing 'agent-flag-result-writes-nothing' (New-Fixture @{ tool_response = [ordered]@{ plan = '# Plan: x'; isAgent = $true; filePath = 'C:/plans/x.md' } })

    # idle-wrap-up-run-writes-nothing
    $env:IDLE_WRAPUP_SESSION = 'test-session-1'
    try { Test-Nothing 'idle-wrap-up-run-writes-nothing' (New-Fixture) } finally { Remove-Item Env:IDLE_WRAPUP_SESSION -ErrorAction SilentlyContinue }

    # text-result-logs-its-shape (approval passed as text: nothing written, one hook event row naming the shape)
    Reset-Chat
    $r = Invoke-Hook (New-Fixture @{ tool_response = 'User has approved your plan.' })
    $ev = @()
    if (Test-Path $eventsFile) { $ev = @(Get-Content -LiteralPath $eventsFile | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json }) }
    Report 'text-result-logs-its-shape' ((-not (Test-Path $approvedFile)) -and (-not (Test-Path $pendingFile)) -and $ev.Count -eq 1 -and $ev[0].hook -eq 'plan-approval' -and $ev[0].tool_response -eq 'text' -and $r.output -eq '')

    # second-submit-replaces-first
    Reset-Chat
    $null = Invoke-Hook (New-Fixture)
    $h1 = (Get-Content -LiteralPath $pendingFile -Raw | ConvertFrom-Json).plan_sha256
    $null = Invoke-Hook (New-Fixture @{ tool_response = [ordered]@{ plan = '# Plan: y'; isAgent = $false; filePath = 'C:/plans/y.md' } })
    $second = Get-Content -LiteralPath $pendingFile -Raw | ConvertFrom-Json
    Report 'second-submit-replaces-first' ($second.plan_sha256 -ne $h1 -and $second.plan_file -eq 'C:/plans/y.md')

    # helpers-remove-and-read
    . (Join-Path $hooks 'chat-lib.ps1')
    Write-PlanApproved $chat ([ordered]@{ time = 'now'; plan_sha256 = 'abc' })
    $got = Get-PlanApproved $chat
    $bytes = [System.IO.File]::ReadAllBytes($approvedFile)
    $noBom = -not ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF)
    Remove-PlanApproved $chat
    Remove-PlanApproved $chat
    Report 'helpers-remove-and-read' ($got.plan_sha256 -eq 'abc' -and $noBom -and $null -eq (Get-PlanApproved $chat))

    # helpers-pending-remove-and-read
    Write-PlanPending $chat ([ordered]@{ time = 'now'; plan_sha256 = 'def' })
    $gotP = Get-PlanPending $chat
    $bytesP = [System.IO.File]::ReadAllBytes($pendingFile)
    $noBomP = -not ($bytesP.Length -ge 3 -and $bytesP[0] -eq 0xEF -and $bytesP[1] -eq 0xBB -and $bytesP[2] -eq 0xBF)
    Remove-PlanPending $chat
    Remove-PlanPending $chat
    Report 'helpers-pending-remove-and-read' ($gotP.plan_sha256 -eq 'def' -and $noBomP -and $null -eq (Get-PlanPending $chat))

    # approved-result-does-not-write-plan-approved
    Reset-Chat
    $r = Invoke-Hook (New-Fixture)
    Report 'approved-result-does-not-write-plan-approved' ((Test-Path $pendingFile) -and (-not (Test-Path $approvedFile)))

    # approved-result-leaves-existing-plan-approved-alone
    Reset-Chat
    [System.IO.File]::WriteAllText($approvedFile, '{"plan_sha256":"keep"}' + "`n")
    $keep = [System.IO.File]::ReadAllText($approvedFile)
    $r = Invoke-Hook (New-Fixture)
    Report 'approved-result-leaves-existing-plan-approved-alone' ((Test-Path $pendingFile) -and (Test-Path $approvedFile) -and [System.IO.File]::ReadAllText($approvedFile) -eq $keep)

    # changes-row-has-new-description
    Reset-Chat
    $r = Invoke-Hook (New-Fixture)
    $row = $null
    if (Test-Path $changesFile) { $row = Get-Content -LiteralPath $changesFile | Where-Object { $_.Trim() } | Select-Object -First 1 | ConvertFrom-Json }
    Report 'changes-row-has-new-description' ($row -and $row.description -eq 'plan submitted, plan-pending written, waiting for Rahul to type plan approved')

    # every-run-leaves-a-hook-events-row (approved, error result, worker report result)
    function Get-RanOutcome {
        if (-not (Test-Path $eventsFile)) { return $null }
        $rows = @(Get-Content -LiteralPath $eventsFile | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json } | Where-Object { $_.event -eq 'plan-approval ran' })
        if ($rows.Count -eq 0) { return $null }
        return [string]$rows[-1].outcome
    }
    Reset-Chat
    $null = Invoke-Hook (New-Fixture)
    Report 'every-run-leaves-a-row (approved)' ((Get-RanOutcome) -eq 'plan-pending written')
    Reset-Chat
    $null = Invoke-Hook (New-Fixture @{ tool_response = [ordered]@{ is_error = $true } })
    Report 'every-run-leaves-a-row (error result)' ((Get-RanOutcome) -eq 'result is error')
    Reset-Chat
    $null = Invoke-Hook (New-Fixture @{ tool_response = [ordered]@{ plan = '# Plan: x'; isAgent = $true; filePath = 'C:/plans/x.md' } })
    Report 'every-run-leaves-a-row (worker report result)' ((Get-RanOutcome) -eq 'result is worker report')

    # runs-under-one-second
    Reset-Chat
    $r = Invoke-Hook (New-Fixture)
    Report 'runs-under-one-second' ($r.ms -lt 1000) "($($r.ms) ms; first approved case $firstMs ms)"
}
finally {
    Remove-Item -LiteralPath $sandbox -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host "Passed $script:pass, failed $script:fail"
if ($script:fail -gt 0) { exit 1 }
exit 0
