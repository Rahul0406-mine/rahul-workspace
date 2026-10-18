# test-idle.ps1: tests the live idle wrap-up scripts (.claude/hooks) on a scratch copy, never the real chats/.
# claude.exe is replaced by stub-claude.cmd. Run:
#   powershell -NoProfile -ExecutionPolicy Bypass -File Building/idle-wrap-up-fix/tests/test-idle.ps1

param([string]$Scratch = (Join-Path $env:TEMP 'claude\idle-test'))

$ErrorActionPreference = 'Continue'
$here = $PSScriptRoot
$stage = Split-Path $here -Parent

if (Test-Path $Scratch) { Remove-Item $Scratch -Recurse -Force }
$ws = Join-Path $Scratch 'ws'
$hooks = Join-Path $ws '.claude\hooks'
$chats = Join-Path $ws 'chats'
New-Item -ItemType Directory -Force $hooks, $chats | Out-Null
Copy-Item (Join-Path (Split-Path $stage -Parent | Split-Path -Parent) '.claude\hooks\*.ps1') $hooks

$env:IDLE_WRAPUP_CLAUDE = Join-Path $here 'stub-claude.cmd'
$env:IDLE_STUB_LOG = Join-Path $Scratch 'stub-calls.jsonl'
$env:IDLE_WRAPUP_TIMEOUT_SECONDS = '20'
Remove-Item Env:IDLE_WRAPUP_RUNNING -ErrorAction SilentlyContinue

# Windows PowerShell 5.1: a single object has no .Count, so every list below is wrapped in @().
$script:results = @()

function New-Chat([string]$Name, [string]$Sid) {
    $d = Join-Path $chats $Name
    New-Item -ItemType Directory -Force $d | Out-Null
    [System.IO.File]::WriteAllText((Join-Path $d 'session.yaml'), "id: $Sid`nstarted: 2026-10-11T00:00:00`ntitle:`nscope: workspace`nstatus: open`n")
    return $d
}
function Invoke-Hook([string]$Script, $Obj) {
    $json = $Obj | ConvertTo-Json -Compress -Depth 5
    $out = $json | powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $hooks $Script)
    return (@($out) -join "`n")
}
function Get-Waiters([string]$Sid) {
    @(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*idle-wait.ps1*' -and $_.CommandLine -like "*$Sid*" })
}
function Wait-For([scriptblock]$Cond, [int]$Seconds) {
    $end = (Get-Date).AddSeconds($Seconds)
    while ((Get-Date) -lt $end) { if (& $Cond) { return $true }; Start-Sleep -Milliseconds 500 }
    return [bool](& $Cond)
}
function Read-Json([string]$Path) {
    if (-not (Test-Path $Path)) { return $null }
    try { return ([System.IO.File]::ReadAllText($Path) | ConvertFrom-Json) } catch { return $null }
}
function Read-Log([string]$Dir) {
    $f = Join-Path $Dir 'idle-wrap-up.log'
    if (-not (Test-Path $f)) { return @() }
    return @(Get-Content $f | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json })
}
function Get-StubCalls([string]$Folder) {
    if (-not (Test-Path $env:IDLE_STUB_LOG)) { return @() }
    return @(Get-Content $env:IDLE_STUB_LOG | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json } | Where-Object { $_.args -like "*$Folder*" })
}
function Check([string]$Name, [bool]$Ok, [string]$Detail = '') {
    $script:results += [pscustomobject]@{ test = $Name; pass = $Ok; detail = $Detail }
    $mark = if ($Ok) { 'PASS' } else { 'FAIL' }
    Write-Host "$mark  $Name  $Detail"
}
function Stop-Event([string]$Sid) { @{ session_id = $Sid; hook_event_name = 'Stop' } }
function Prompt-Event([string]$Sid) { @{ session_id = $Sid; hook_event_name = 'UserPromptSubmit'; prompt = 'hi' } }

# 1. Two replies in a row: one waiter, deadline moved.
$env:IDLE_WRAPUP_MINUTES = '5'
$d1 = New-Chat 'c1' 'sid-one'
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-one') | Out-Null
$t1 = Read-Json (Join-Path $d1 'idle-timer.json')
Start-Sleep -Seconds 2
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-one') | Out-Null
$t2 = Read-Json (Join-Path $d1 'idle-timer.json')
$w = @(Get-Waiters 'sid-one')
Check '1 one waiter per chat' ($w.Count -eq 1 -and $t1 -and $t2 -and $t1.waiter_pid -eq $t2.waiter_pid) "waiters=$($w.Count)"
Check '1 deadline moved' ($t1 -and $t2 -and ([datetime]$t2.deadline -gt [datetime]$t1.deadline)) "$($t1.deadline) -> $($t2.deadline)"

# 2. Prompt sent: waiter ended, timer gone.
Invoke-Hook 'idle-cancel.ps1' (Prompt-Event 'sid-one') | Out-Null
$gone = Wait-For { @(Get-Waiters 'sid-one').Count -eq 0 } 5
Check '2 prompt ends waiter' ($gone -and -not (Test-Path (Join-Path $d1 'idle-timer.json')))

# 3. SessionEnd with reason clear: waiter ended, timer gone.
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-one') | Out-Null
$armed = @(Get-Waiters 'sid-one').Count -eq 1
Invoke-Hook 'idle-cancel.ps1' @{ session_id = 'sid-one'; hook_event_name = 'SessionEnd'; reason = 'clear' } | Out-Null
$gone = Wait-For { @(Get-Waiters 'sid-one').Count -eq 0 } 5
Check '3 session end ends waiter' ($armed -and $gone -and -not (Test-Path (Join-Path $d1 'idle-timer.json')))

# 4. Stub success: done written, one log line, session.yaml unchanged, forked and capped run.
$env:IDLE_WRAPUP_MINUTES = '0.1'
$env:IDLE_STUB_MODE = 'success'
$d4 = New-Chat 'c4' 'sid-four'
$before = (Get-FileHash (Join-Path $d4 'session.yaml')).Hash
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-four') | Out-Null
$ok = Wait-For { Test-Path (Join-Path $d4 'idle-wrap-up.done') } 40
Start-Sleep -Seconds 3
$log = @(Read-Log $d4)
$call = @(Get-StubCalls 'chats/c4/')
Check '4 success writes done' $ok
Check '4 one log line, ok' ($log.Count -eq 1 -and $log[0].ok -eq $true) "lines=$($log.Count)"
Check '4 session.yaml unchanged' ($before -eq (Get-FileHash (Join-Path $d4 'session.yaml')).Hash)
Check '4 lock and timer cleared' (-not (Test-Path (Join-Path $d4 'idle-wrap-up.lock')) -and -not (Test-Path (Join-Path $d4 'idle-timer.json')))
Check '4 forked, capped, idle mode, headless' ($call.Count -eq 1 -and $call[0].args -like '*--fork-session*' -and $call[0].args -like '*--no-session-persistence*' -and $call[0].args -like '*--max-budget-usd 2*' -and $call[0].args -like '*/wrap-up idle chats/c4/*' -and $call[0].headless -eq '1') "$($call[0].args)"
Check '4 prompt arrives as one argument' (@($call[0].argv) -contains '/wrap-up idle chats/c4/')
$msg = Invoke-Hook 'idle-cancel.ps1' (Prompt-Event 'sid-four')
Check '4 next prompt told done' ($msg -like '*wrapped up automatically*' -and -not (Test-Path (Join-Path $d4 'idle-wrap-up.done')))

# 5. Stub error: failed written, never done; next prompt told failed.
$env:IDLE_STUB_MODE = 'error'
$d5 = New-Chat 'c5' 'sid-five'
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-five') | Out-Null
$ok = Wait-For { Test-Path (Join-Path $d5 'idle-wrap-up.failed') } 40
$log = @(Read-Log $d5)
Check '5 error writes failed, not done' ($ok -and -not (Test-Path (Join-Path $d5 'idle-wrap-up.done')))
Check '5 log says why' ($log.Count -eq 1 -and $log[0].ok -eq $false -and $log[0].reason -like '*exit code 1*') "$($log[0].reason)"
$msg = Invoke-Hook 'idle-cancel.ps1' (Prompt-Event 'sid-five')
Check '5 next prompt told failed' ($msg -like '*FAILED*')

# 6. Stub hang: ended at the timeout, failed written.
$env:IDLE_STUB_MODE = 'hang'
$env:IDLE_WRAPUP_TIMEOUT_SECONDS = '5'
$d6 = New-Chat 'c6' 'sid-six'
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-six') | Out-Null
$ok = Wait-For { Test-Path (Join-Path $d6 'idle-wrap-up.failed') } 40
$log = @(Read-Log $d6)
Start-Sleep -Seconds 2
$hung = @(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*stub-claude.ps1*' })
Check '6 hang ends at timeout' ($ok -and $log.Count -eq 1 -and $log[0].reason -like '*timeout*') "$($log[0].reason)"
Check '6 hung process ended' ($hung.Count -eq 0) "left=$($hung.Count)"
$env:IDLE_WRAPUP_TIMEOUT_SECONDS = '20'

# 7. Locks: stale ones are taken over, a live one blocks a second run.
$env:IDLE_STUB_MODE = 'success'
$d7a = New-Chat 'c7a' 'sid-seven-a'
[System.IO.File]::WriteAllText((Join-Path $d7a 'idle-wrap-up.lock'), ('{"pid":999999,"time":"' + (Get-Date).ToString('o') + '"}'))
$d7b = New-Chat 'c7b' 'sid-seven-b'
[System.IO.File]::WriteAllText((Join-Path $d7b 'idle-wrap-up.lock'), '2026-10-10T22:48:24.7976291+05:30')
$d7c = New-Chat 'c7c' 'sid-seven-c'
[System.IO.File]::WriteAllText((Join-Path $d7c 'idle-wrap-up.lock'), ('{"pid":' + $PID + ',"time":"' + (Get-Date).ToString('o') + '"}'))
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-seven-a') | Out-Null
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-seven-b') | Out-Null
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-seven-c') | Out-Null
$okA = Wait-For { Test-Path (Join-Path $d7a 'idle-wrap-up.done') } 40
$okB = Wait-For { Test-Path (Join-Path $d7b 'idle-wrap-up.done') } 20
Start-Sleep -Seconds 5
Check '7 lock of a dead process taken over' $okA
Check '7 old-format stuck lock taken over' $okB
Check '7 live lock blocks a second run' (@(Read-Log $d7c).Count -eq 0 -and @(Get-StubCalls 'chats/c7c/').Count -eq 0 -and -not (Test-Path (Join-Path $d7c 'idle-wrap-up.done')))

# 8. Folder renamed while waiting: found by id, runs in the new folder.
$env:IDLE_WRAPUP_MINUTES = '0.15'
$d8 = New-Chat 'c8' 'sid-eight'
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-eight') | Out-Null
Start-Sleep -Seconds 1
Rename-Item $d8 'c8-renamed'
$d8r = Join-Path $chats 'c8-renamed'
$ok = Wait-For { Test-Path (Join-Path $d8r 'idle-wrap-up.done') } 40
$log = @(Read-Log $d8r)
Check '8 rename while waiting' ($ok -and $log.Count -eq 1 -and $log[0].folder -eq 'chats/c8-renamed/' -and -not (Test-Path $d8)) "$($log[0].folder)"

# 9. Headless flag: chat hooks create and change nothing.
$env:IDLE_WRAPUP_RUNNING = '1'
$s1before = (Get-FileHash (Join-Path $d1 'session.yaml')).Hash
Invoke-Hook 'chat-start.ps1' @{ session_id = 'sid-nine'; source = 'startup'; hook_event_name = 'SessionStart' } | Out-Null
Invoke-Hook 'log-io.ps1' @{ session_id = 'sid-nine'; hook_event_name = 'PostToolUse'; tool_name = 'Read'; tool_input = @{ file_path = 'x' } } | Out-Null
Invoke-Hook 'chat-save.ps1' @{ session_id = 'sid-one'; hook_event_name = 'SessionEnd'; reason = 'other' } | Out-Null
Invoke-Hook 'idle-arm.ps1' (Stop-Event 'sid-one') | Out-Null
$newDirs = @(Get-ChildItem $chats -Directory | Where-Object { $_.Name -like '*sid-nin*' })
Check '9 headless makes no chat folder' ($newDirs.Count -eq 0) "dirs=$($newDirs.Count)"
Check '9 headless leaves session.yaml alone' ($s1before -eq (Get-FileHash (Join-Path $d1 'session.yaml')).Hash)
Check '9 headless does not arm' (-not (Test-Path (Join-Path $d1 'idle-timer.json')))
Remove-Item Env:IDLE_WRAPUP_RUNNING

# Control: without the flag, chat-start does make the folder (proves test 9 tests something).
Invoke-Hook 'chat-start.ps1' @{ session_id = 'sid-nine'; source = 'startup'; hook_event_name = 'SessionStart' } | Out-Null
Check '9 control: normal start makes the folder' (@(Get-ChildItem $chats -Directory | Where-Object { $_.Name -like '*sid-nin*' }).Count -eq 1)

# Clean up any waiter left by a failed test.
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*idle-wait.ps1*' -and $_.CommandLine -like '*sid-*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }

$failed = @($script:results | Where-Object { -not $_.pass })
Write-Host ""
Write-Host "$($script:results.Count - $failed.Count) of $($script:results.Count) passed"
if ($failed.Count) { exit 1 } else { exit 0 }
