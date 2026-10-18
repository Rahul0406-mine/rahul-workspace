# chat-save.ps1: PreCompact and SessionEnd hook (DEC-032).
# Saves the full transcript into this chat's folder. On SessionEnd also marks the chat closed.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

# The automatic idle wrap-up runs on a fork with its own session id; do nothing there.
if (Test-Headless) { exit 0 }

$in = Read-HookInput
$sid = $in.session_id
if (-not $sid) { exit 0 }

$script = Join-Path $Workspace 'scripts\save-conversation.ps1'
$args2 = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $script, '-SessionId', $sid, '-Quiet')
if ($in.transcript_path) { $args2 += @('-TranscriptPath', $in.transcript_path) }
& powershell @args2 | Out-Null

if ($in.hook_event_name -eq 'SessionEnd') {
    $dir = Get-ChatDir $sid
    if ($dir) {
        $f = Join-Path $dir 'session.yaml'
        if (Test-Path $f) {
            $t = [System.IO.File]::ReadAllText($f, [System.Text.Encoding]::UTF8)
            $t = [regex]::Replace($t, '(?m)^status:.*$', 'status: closed')
            Write-Text $f $t
        }
    }
}
exit 0
