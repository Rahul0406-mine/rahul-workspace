# idle-cancel.ps1: UserPromptSubmit and SessionEnd hook. Ends this chat's idle waiter and deletes
# its timer, so no wrap-up runs on a chat Rahul is using, has closed or has cleared.
# On a prompt it also tells Claude what the idle wrap-up did while Rahul was away.

$ErrorActionPreference = 'SilentlyContinue'
$lib = Join-Path $PSScriptRoot 'chat-lib.ps1'
if (-not (Test-Path $lib)) { $lib = 'E:\Workspace\.claude\hooks\chat-lib.ps1' }
. $lib

if (Test-Headless) { exit 0 }

$in = Read-HookInput
if (-not $in -or -not $in.session_id) { exit 0 }
$dir = Get-ChatDir $in.session_id
if (-not $dir) { exit 0 }

Stop-IdleWaiter $dir
if ($in.hook_event_name -ne 'UserPromptSubmit') { exit 0 }

$lock = Join-Path $dir 'idle-wrap-up.lock'
$done = Join-Path $dir 'idle-wrap-up.done'
$failed = Join-Path $dir 'idle-wrap-up.failed'
if ((Test-Path $lock) -and -not (Test-IdleLockStale $lock)) {
    [Console]::Out.Write("[idle-wrap-up] This chat was idle and is being wrapped up right now. Tell Rahul to wait a minute before going on.")
} elseif (Test-Path $failed) {
    $f = Read-JsonFile $failed
    Remove-Item $failed -Force
    [Console]::Out.Write("[idle-wrap-up] The automatic wrap-up FAILED while Rahul was away ($($f.reason)). Nothing is confirmed saved. Tell Rahul, and run /wrap-up before /clear.")
} elseif (Test-Path $done) {
    Remove-Item $done -Force
    [Console]::Out.Write("[idle-wrap-up] This chat was wrapped up automatically after being idle (see idle-wrap-up.log in the chat folder). Tell Rahul it is safe to /clear (new task) or /compact (same task); continuing here re-sends the whole chat.")
}
exit 0
