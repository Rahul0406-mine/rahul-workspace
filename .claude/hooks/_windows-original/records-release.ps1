# records-release.ps1: Stop hook. Frees the records lock when this chat holds it, so the lock never
# outlives one reply. The headless idle run is skipped: idle-wait.ps1 holds and frees its own lock.

$ErrorActionPreference = 'SilentlyContinue'
$lib = Join-Path $PSScriptRoot 'chat-lib.ps1'
if (-not (Test-Path $lib)) { $lib = 'E:\Workspace\.claude\hooks\chat-lib.ps1' }
. $lib

if (Test-Headless) { exit 0 }
$in = Read-HookInput
$sid = Get-HookSessionId $in
if ($sid) { $null = Exit-RecordsLock $sid }
exit 0
