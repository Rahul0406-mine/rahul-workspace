# idle-wait.ps1: started by idle-arm.ps1 in the background, one per chat. Sleeps until the
# deadline in the chat's idle-timer.json (re-read every few minutes, since each reply moves it),
# then runs /wrap-up headless on a fork of the chat, so the chat's own history is not touched.
# Limits: 2 dollar cap, 15 minute timeout. "done" is written only when the run succeeds.
# Skipped when the chat was already wrapped after its last change. The run holds the records lock
# (chat-lib.ps1) from start to end, so it never writes HANDOFF or the records at the same time as another chat.

param([string]$SessionId)

$ErrorActionPreference = 'SilentlyContinue'
$lib = Join-Path $PSScriptRoot 'chat-lib.ps1'
if (-not (Test-Path $lib)) { $lib = 'E:\Workspace\.claude\hooks\chat-lib.ps1' }
. $lib

if (-not $SessionId) { exit 0 }
$budgetUsd = '2'
$timeoutSec = if ($env:IDLE_WRAPUP_TIMEOUT_SECONDS) { [int]$env:IDLE_WRAPUP_TIMEOUT_SECONDS } else { 900 }
$claudeExe = if ($env:IDLE_WRAPUP_CLAUDE) { $env:IDLE_WRAPUP_CLAUDE } else { 'claude' }

# Give idle-arm.ps1 time to record this process id in the timer.
Start-Sleep -Seconds 3

while ($true) {
    # Found by session id every time, so a renamed folder is still found.
    $dir = Get-ChatDir $SessionId
    if (-not $dir) { exit 0 }
    $timer = Join-Path $dir 'idle-timer.json'
    $t = Read-JsonFile $timer
    if (-not $t -or [int]$t.waiter_pid -ne $PID) { exit 0 }
    $left = ([datetime]$t.deadline - (Get-Date)).TotalSeconds
    if ($left -le 0) { break }
    Start-Sleep -Seconds ([int][Math]::Ceiling([Math]::Min($left, 300)))
}

$info = Get-ChatInfo $dir $null
if (Test-ChatWrapped $info) {
    Remove-Item -LiteralPath $timer -Force
    exit 0
}

if (-not (Enter-IdleLock $dir)) { exit 0 }
Remove-Item -LiteralPath $timer -Force

$rel = 'chats/' + (Split-Path $dir -Leaf) + '/'
$log = Join-Path $dir 'idle-wrap-up.log'
$entry = [ordered]@{
    started = (Get-Date).ToUniversalTime().ToString('o'); finished = $null
    ok = $false; reason = $null; result = $null; cost_usd = $null; folder = $rel
}

try {
    $until = (Get-Date).AddMinutes(5)
    while (-not (Enter-RecordsLock $SessionId)) {
        if ((Get-Date) -ge $until) { throw "records lock busy for 5 minutes ($((Get-RecordsLockHolder).chat))" }
        Start-Sleep -Seconds 10
    }
    $env:IDLE_WRAPUP_RUNNING = '1'
    $env:IDLE_WRAPUP_SESSION = $SessionId
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $claudeExe
    $psi.Arguments = "-p --resume $SessionId `"/wrap-up idle $rel`" --fork-session --no-session-persistence " +
        "--max-budget-usd $budgetUsd --output-format json --permission-mode acceptEdits " +
        "--allowedTools Read Edit Write Glob Grep `"Bash(powershell -NoProfile -ExecutionPolicy Bypass -File scripts/records.ps1:*)`""
    $psi.WorkingDirectory = $Workspace
    $psi.UseShellExecute = $false
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $psi.CreateNoWindow = $true
    $proc = [System.Diagnostics.Process]::Start($psi)
    if (-not $proc) { throw "could not start $claudeExe" }
    $outTask = $proc.StandardOutput.ReadToEndAsync()
    $errTask = $proc.StandardError.ReadToEndAsync()

    if (-not $proc.WaitForExit($timeoutSec * 1000)) {
        & taskkill /PID $proc.Id /T /F 2>&1 | Out-Null
        $entry.reason = "timeout after $timeoutSec seconds"
    } else {
        $proc.WaitForExit()
        $out = $outTask.Result
        $r = $null
        try { $r = $out | ConvertFrom-Json } catch {}
        if ($r) {
            $entry.result = $r.result
            $entry.cost_usd = $r.total_cost_usd
        }
        if ($proc.ExitCode -ne 0) {
            $entry.reason = "exit code $($proc.ExitCode)" + $(if ($r.subtype) { ", $($r.subtype)" } else { '' })
        } elseif (-not $r) {
            $entry.reason = 'output was not JSON'
            $entry.result = ("$out " + $errTask.Result).Trim()
        } elseif ($r.is_error -or $r.subtype -ne 'success') {
            $entry.reason = "run reported an error ($($r.subtype))"
        } else {
            $entry.ok = $true
        }
    }
} catch {
    $entry.reason = "$_"
} finally {
    $entry.finished = (Get-Date).ToUniversalTime().ToString('o')
    Add-JsonLine $log $entry
    if ($entry.ok) {
        Write-Text (Join-Path $dir 'idle-wrap-up.done') (([ordered]@{ time = $entry.finished } | ConvertTo-Json -Compress))
        $save = Join-Path $Workspace 'scripts\save-conversation.ps1'
        if (Test-Path $save) { & powershell -NoProfile -ExecutionPolicy Bypass -File $save -SessionId $SessionId -Quiet | Out-Null }
    } else {
        Write-Text (Join-Path $dir 'idle-wrap-up.failed') (([ordered]@{ time = $entry.finished; reason = $entry.reason } | ConvertTo-Json -Compress))
    }
    $null = Exit-RecordsLock $SessionId
    Remove-Item -LiteralPath (Join-Path $dir 'idle-wrap-up.lock') -Force
}
