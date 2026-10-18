# records-guard.ps1: PreToolUse hook on Edit, Write, NotebookEdit, Bash and PowerShell.
# Blocks a write to a shared record (HANDOFF.md, decisions.jsonl, parked.jsonl, workspace.yaml at the
# workspace root) unless this chat holds the records lock, so two chats never overwrite each other.
# Reads pass. Copies under Building/, archive/ or chats/ pass. Exit code 2 blocks and tells Claude why.

$ErrorActionPreference = 'SilentlyContinue'
$lib = Join-Path $PSScriptRoot 'chat-lib.ps1'
if (-not (Test-Path $lib)) { $lib = 'E:\Workspace\.claude\hooks\chat-lib.ps1' }
. $lib

$in = Read-HookInput
if (-not $in) { exit 0 }
$records = @('HANDOFF.md', 'decisions.jsonl', 'parked.jsonl', 'workspace.yaml')
$tool = [string]$in.tool_name
$hit = $null

if ($tool -in @('Edit', 'Write', 'NotebookEdit', 'MultiEdit')) {
    $p = [string]$in.tool_input.file_path
    if (-not $p) { $p = [string]$in.tool_input.notebook_path }
    if ($p) {
        try { $full = [System.IO.Path]::GetFullPath($p) } catch { $full = $p }
        foreach ($r in $records) {
            if ($full -ieq (Join-Path $Workspace $r)) { $hit = $r }
        }
    }
} elseif ($tool -in @('Bash', 'PowerShell')) {
    $cmd = [string]$in.tool_input.command
    # Output that goes nowhere is not a write.
    $clean = [regex]::Replace($cmd, '\d?>&\d|\d?>\s*(/dev/null|\$null|NUL)\b|2>', ' ')
    $writes = '>|\bsed\s+-i|\bperl\s+-p?i|\btee\b|\bmv\b|\bcp\b|\brm\b|Set-Content|Add-Content|Out-File|Move-Item|Copy-Item|Remove-Item|WriteAll|AppendAll|\.write\(|open\([^)]*[''"][wa]'
    if ($clean -match $writes) {
        foreach ($m in [regex]::Matches($cmd, '[^\s''"`;|&()<>]*(?<![\w-])(HANDOFF\.md|decisions\.jsonl|parked\.jsonl|workspace\.yaml)')) {
            if ($m.Value -notmatch '(?i)(Building|archive|chats|scratchpad|Temp)[/\\]') { $hit = $m.Groups[1].Value }
        }
    }
}

if (-not $hit) { exit 0 }
$sid = Get-HookSessionId $in
if (Test-RecordsLockHeld $sid) { exit 0 }

$h = Get-RecordsLockHolder
$who = if ($h) { "It is held by chat $($h.chat) since $(([datetime]$h.time).ToString('HH:mm:ss')); wait and retry." } else { 'It is free.' }
[Console]::Error.WriteLine("[records-guard] Blocked: $hit is a shared record and this chat does not hold the records lock. $who Take it with: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/records.ps1 lock ; then re-read $hit before editing (another chat may have changed it). New decision or parked ids come only from records.ps1 add-decision or add-parked. The lock is freed when this reply ends.")
exit 2
