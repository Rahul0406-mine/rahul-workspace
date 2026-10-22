# idle-arm.ps1: Stop hook. After each reply, sets this chat's idle deadline (default 55 minutes,
# set IDLE_WRAPUP_MINUTES to change). If the chat is still idle at the deadline, idle-wait.ps1
# runs /wrap-up. One waiting process per chat: a live waiter only gets its deadline moved.
# idle-cancel.ps1 ends the waiter when Rahul sends a prompt or the session ends.
# Why: the prompt cache lasts one hour; wrapping up before it expires is cheap.
# No idle wrap-up while workers run; the next reply after they finish arms it again.

$ErrorActionPreference = 'SilentlyContinue'
$lib = Join-Path $PSScriptRoot 'chat-lib.ps1'
if (-not (Test-Path $lib)) { $lib = 'E:\Workspace\.claude\hooks\chat-lib.ps1' }
. $lib

# The headless wrap-up run fires this hook too; never arm from it.
if (Test-Headless) { exit 0 }

$in = Read-HookInput
if (-not $in -or -not $in.session_id) { exit 0 }
$dir = Get-ChatDir $in.session_id
if (-not $dir) { exit 0 }

$running = Get-ActiveAgents $dir
if ($running.Count -gt 0) { Stop-IdleWaiter $dir; exit 0 }

$minutes = if ($env:IDLE_WRAPUP_MINUTES) { [double]$env:IDLE_WRAPUP_MINUTES } else { 55 }
$deadline = (Get-Date).AddMinutes($minutes).ToString('o')
$timer = Join-Path $dir 'idle-timer.json'

$t = Read-JsonFile $timer
if ($t -and $t.session_id -eq $in.session_id -and (Get-IdleWaiter $t.waiter_pid)) {
    Write-Text $timer ([ordered]@{ session_id = $in.session_id; deadline = $deadline; waiter_pid = [int]$t.waiter_pid } | ConvertTo-Json -Compress)
    exit 0
}

$wait = Join-Path $PSScriptRoot 'idle-wait.ps1'
$p = Start-Process powershell -WindowStyle Hidden -PassThru -ArgumentList @(
    '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$wait`"", '-SessionId', $in.session_id
)
if ($p) {
    Write-Text $timer ([ordered]@{ session_id = $in.session_id; deadline = $deadline; waiter_pid = $p.Id } | ConvertTo-Json -Compress)
}
exit 0
