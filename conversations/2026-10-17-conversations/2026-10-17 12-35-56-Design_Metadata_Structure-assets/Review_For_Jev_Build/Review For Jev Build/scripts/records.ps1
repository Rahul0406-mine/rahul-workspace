# records.ps1: the shared records lock, new decision and parked ids, real clock times, and the
# chat sweep. Shared records (HANDOFF.md, decisions.jsonl, parked.jsonl, workspace.yaml) are written
# only while this chat holds the lock; records-guard.ps1 blocks other writes, records-release.ps1
# frees the lock at the end of each reply.
#
# Usage (from the workspace root):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts/records.ps1 <command> [options]
#
#   lock [-Wait <seconds>]   take the records lock (waits up to 90 seconds by default)
#   unlock                   free it
#   status                   who holds it
#   now                      the current time, for any time written to a file
#   add-decision             JSON object on stdin (or -File <path>), without id; appends with the next DEC id, prints it
#   add-parked               same for parked.jsonl and PARK ids
#   stamp-handoff            set HANDOFF.md "updated" to now
#   wrapped                  mark this chat wrapped: session.yaml "wrapped", state.yaml "ended" and "updated"
#   recent [-Days 2] [-Max 6]   wrapped chats, newest first, with summary, next and open questions
#   sweep [-MoveEmpty]       chats that did work and never wrapped up; with -MoveEmpty, blank folders
#                            older than one day move to archive/chats-empty/
#
# The chat is found by -SessionId, else IDLE_WRAPUP_SESSION (idle run), else CLAUDE_CODE_SESSION_ID.

param(
    [Parameter(Position = 0)][string]$Command,
    [string]$SessionId,
    [string]$File,
    [int]$Wait = 90,
    [int]$Days = 2,
    [int]$Max = 6,
    [int]$IdleMinutes = 60,
    [switch]$MoveEmpty,
    [string]$LogDir = (Join-Path $env:USERPROFILE '.claude\projects\E--Workspace')
)

$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
. (Join-Path $PSScriptRoot '..\.claude\hooks\chat-lib.ps1')

if (-not $SessionId) { $SessionId = Get-HookSessionId $null }

function Fail([string]$Message) { [Console]::Error.WriteLine($Message); exit 1 }

function Show-Holder($h) {
    if (-not $h) { return 'free' }
    return "held by chat $($h.chat) (session $($h.session_id)) since $(([datetime]$h.time).ToString('HH:mm:ss'))"
}

function Require-Lock {
    if (-not (Test-RecordsLockHeld $SessionId)) {
        Fail "The records lock is not held by this chat ($(Show-Holder (Get-RecordsLockHolder))). Run: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/records.ps1 lock"
    }
}

function Set-YamlLine([string]$Text, [string]$Key, [string]$Value, [string]$After) {
    # Replaces "key: ..." or inserts it after the line of key $After (or at the end).
    $line = "${Key}: $Value"
    if ($Text -match "(?m)^$([regex]::Escape($Key)):") { return [regex]::Replace($Text, "(?m)^$([regex]::Escape($Key)):.*?(?=\r?$)", $line) }
    if ($After -and $Text -match "(?m)^$([regex]::Escape($After)):.*$") {
        $m = [regex]::Match($Text, "(?m)^$([regex]::Escape($After)):.*?(?=\r?$)")
        return $Text.Insert($m.Index + $m.Length, "`n$line")
    }
    return $Text.TrimEnd() + "`n$line`n"
}

function Add-Record([string]$Name, [string]$Prefix) {
    Require-Lock
    $raw = if ($File) { [System.IO.File]::ReadAllText($File, [System.Text.Encoding]::UTF8) } else { [Console]::In.ReadToEnd() }
    $raw = $raw.Trim()
    try { $obj = $raw | ConvertFrom-Json } catch { Fail "Not valid JSON: $_" }
    if (-not ($obj -is [pscustomobject])) { Fail 'Give one JSON object.' }
    if ($raw -match "[\r\n]") { $raw = $obj | ConvertTo-Json -Compress -Depth 8 }
    $raw = [regex]::Replace($raw, '"id"\s*:\s*"[^"]*"\s*,\s*', '')
    $path = Join-Path $Workspace $Name
    $archive = Join-Path $Workspace ('archive\records\' + [System.IO.Path]::GetFileNameWithoutExtension($Name) + '-archive.jsonl')
    $maxId = 0
    foreach ($f in @($path, $archive)) {
        if (-not (Test-Path -LiteralPath $f)) { continue }
        foreach ($m in [regex]::Matches([System.IO.File]::ReadAllText($f, [System.Text.Encoding]::UTF8), "`"id`"\s*:\s*`"$Prefix-(\d+)`"")) {
            $n = [int]$m.Groups[1].Value; if ($n -gt $maxId) { $maxId = $n }
        }
    }
    $id = '{0}-{1:D3}' -f $Prefix, ($maxId + 1)
    $head = "{`"id`": `"$id`", "
    if ($raw -notmatch '"date"\s*:') { $head += "`"date`": `"$((Get-Date).ToString('yyyy-MM-dd'))`", " }
    $line = $head + $raw.Substring(1).TrimStart()
    try { $null = $line | ConvertFrom-Json } catch { Fail "Built line is not valid JSON: $line" }
    $existing = if (Test-Path -LiteralPath $path) { [System.IO.File]::ReadAllText($path, [System.Text.Encoding]::UTF8) } else { '' }
    $sep = if ($existing -and -not $existing.EndsWith("`n")) { "`n" } else { '' }
    [System.IO.File]::AppendAllText($path, $sep + $line + "`n", $Utf8)
    Write-Output $id
}

switch ($Command) {
    'lock' {
        $until = (Get-Date).AddSeconds($Wait)
        while (-not (Enter-RecordsLock $SessionId)) {
            if ((Get-Date) -ge $until) { Fail "Records lock busy: $(Show-Holder (Get-RecordsLockHolder)). Try again in a minute." }
            Start-Sleep -Seconds 2
        }
        Write-Output "Records lock taken by this chat at $(Get-NowText). Re-read HANDOFF.md and any record before editing it."
    }
    'unlock' {
        if (Exit-RecordsLock $SessionId) { Write-Output 'Records lock freed.' } else { Write-Output "Not held by this chat ($(Show-Holder (Get-RecordsLockHolder)))." }
    }
    'status' { Write-Output (Show-Holder (Get-RecordsLockHolder)) }
    'now' { Write-Output (Get-NowText) }
    'add-decision' { Add-Record 'decisions.jsonl' 'DEC' }
    'add-parked' { Add-Record 'parked.jsonl' 'PARK' }
    'stamp-handoff' {
        Require-Lock
        $p = Join-Path $Workspace 'HANDOFF.md'
        $t = [System.IO.File]::ReadAllText($p, [System.Text.Encoding]::UTF8)
        $now = (Get-Date).ToString('yyyy-MM-ddTHH:mm')
        Write-Text $p ([regex]::Replace($t, '(?m)^updated:.*?(?=\r?$)', "updated: $now", 1))
        Write-Output "HANDOFF updated: $now"
    }
    'wrapped' {
        $dir = Get-ChatDir $SessionId
        if (-not $dir) { Fail "No chat folder for session $SessionId." }
        $now = Get-NowText
        $sf = Join-Path $dir 'session.yaml'; $st = Join-Path $dir 'state.yaml'
        Write-Text $sf (Set-YamlLine (Read-TextFile $sf) 'wrapped' $now 'status')
        $s = Set-YamlLine (Read-TextFile $st) 'ended' $now 'updated'
        Write-Text $st (Set-YamlLine $s 'updated' $now '')
        Write-Output "Chat chats/$(Split-Path $dir -Leaf)/ marked wrapped at $now."
    }
    'recent' {
        $list = @(Get-RecentChats (Get-AllChats $LogDir) $SessionId $Days $Max)
        if (-not $list.Count) { Write-Output "No wrapped chats in the last $Days days."; break }
        Write-Output "Recent chats (newest first):"
        foreach ($c in $list) { Format-ChatLines $c | ForEach-Object { Write-Output $_ } }
    }
    'sweep' {
        $chats = @(Get-AllChats $LogDir)
        $open = @(Get-UnwrappedChats $chats $SessionId $IdleMinutes)
        if ($open.Count) {
            Write-Output "Chats that did work and never wrapped up (wrap them only on Rahul's yes):"
            foreach ($c in $open) { Format-ChatLines $c | ForEach-Object { Write-Output $_ } }
        } else { Write-Output 'No unwrapped chats.' }
        if ($MoveEmpty) {
            $moved = @(Move-EmptyChats $chats $SessionId)
            if ($moved.Count) { Write-Output ("Moved {0} empty chat folders to archive/chats-empty/: {1}" -f $moved.Count, ($moved -join ', ')) }
        }
    }
    default { Fail 'Commands: lock, unlock, status, now, add-decision, add-parked, stamp-handoff, wrapped, recent, sweep.' }
}
exit 0
