# test-route-report.ps1: checks hooks/route-report.ps1 in a sandbox workspace.
# Run: powershell -NoProfile -File test-route-report.ps1

. (Join-Path $PSScriptRoot 'test-lib.ps1')

$sb = New-Sandbox
try {
    $hook = Join-Path $sb.Hooks 'route-report.ps1'
    $log = Join-Path $sb.ChatDir 'models.jsonl'
    $seen = Join-Path $sb.ChatDir 'models.reported'
    $enc = New-Object System.Text.UTF8Encoding $false
    $stop = @{ session_id = $sb.SessionId; hook_event_name = 'Stop' }

    function Set-Log([string[]]$Rows) {
        Remove-Item -LiteralPath $seen -Force -ErrorAction SilentlyContinue
        [System.IO.File]::WriteAllText($log, (($Rows -join "`n") + "`n"), $enc)
    }
    function Get-Message($R) { if ($R.Stdout.Trim()) { return (($R.Stdout | ConvertFrom-Json).systemMessage) } else { return '' } }

    $launchA = '{"time":"2026-10-18T10:00:00","event":"launched","agent":"reader","model":"claude-sonnet-5-5","source":"reported","job":"read the notes","agent_id":"a1","background":true}'
    $launchB = '{"time":"2026-10-18T10:00:01","event":"launched","agent":"executor","model":"claude-opus-5-5","source":"reported","job":"build the file","agent_id":"a2","background":true}'
    $finishA = '{"time":"2026-10-18T10:05:00","event":"finished","agent_id":"a1","agent":"reader","peak_context":50000,"last_context":50000}'
    $launchNoEvent = '{"time":"2026-10-18T10:00:02","agent":"reviewer","model":"haiku","source":"call","job":"check the file"}'

    # Launch and finish of the same worker: one run, not running any more, no duplicate part
    Set-Log @($launchA, $finishA)
    $r = Invoke-Hook $hook $stop
    $m = Get-Message $r
    Assert-True 'launch plus finished row: the job is listed once' ($r.ExitCode -eq 0 -and $m -match 'Sonnet 5\.5, read the notes' -and $m -notmatch 'runs:')
    Assert-True 'launch plus finished row: the worker is not counted as still running' ($m -notmatch 'still running')

    # A background worker without a finished row is still running
    Set-Log @($launchA, $launchB, $finishA)
    $r = Invoke-Hook $hook $stop
    $m = Get-Message $r
    Assert-True 'two launches, one finished: one worker still running' ($m -match '1 in background, still running' -and $m -match 'Opus 5\.5, build the file \(1 in background, still running\)')
    Assert-True 'two launches, one finished: the finished row adds no model part' (($m -split ' \| ').Count -eq 3)

    # Rows without an event field are read as before
    Set-Log @($launchNoEvent)
    $r = Invoke-Hook $hook $stop
    Assert-True 'a row without an event field is listed' ((Get-Message $r) -match 'Haiku, check the file')

    # Only a finished row is new: no message, but the row counts as seen
    Set-Log @($launchA)
    [void](Invoke-Hook $hook $stop)
    [System.IO.File]::AppendAllText($log, $finishA + "`n", $enc)
    $r = Invoke-Hook $hook $stop
    Assert-True 'only a finished row is new: no message' ($r.ExitCode -eq 0 -and -not $r.Stdout.Trim())
    Assert-True 'only a finished row is new: it is marked as seen' ((Get-Content -LiteralPath $seen -Raw).Trim() -eq '2')

    # A background launch with no finished row anywhere in the log is still running
    Set-Log @($launchB)
    $r = Invoke-Hook $hook $stop
    Assert-True 'a launch without a finished row says still running' ((Get-Message $r) -match 'still running')
} finally {
    Remove-Sandbox $sb
}
Show-Summary
