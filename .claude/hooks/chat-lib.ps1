# chat-lib.ps1: shared helpers for the per-chat folder hooks (DEC-031).
# Dot-source it: . (Join-Path $PSScriptRoot 'chat-lib.ps1')

$Workspace = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$ChatsDir = Join-Path $Workspace 'chats'
$Utf8 = New-Object System.Text.UTF8Encoding $false

function Read-HookInput {
    # Claude Code passes the hook event as JSON on stdin.
    try {
        $raw = [Console]::In.ReadToEnd()
        if ($raw -and $raw.Trim()) { return ($raw | ConvertFrom-Json) }
    } catch {}
    return $null
}

function Get-ChatDir([string]$SessionId, [switch]$Create) {
    # Finds the chat folder by the id line in its session.yaml, so the folder can be renamed freely.
    if (-not $SessionId) { return $null }
    if (Test-Path $ChatsDir) {
        foreach ($d in Get-ChildItem $ChatsDir -Directory) {
            $sf = Join-Path $d.FullName 'session.yaml'
            if ((Test-Path $sf) -and (Select-String -LiteralPath $sf -SimpleMatch "id: $SessionId" -Quiet)) { return $d.FullName }
        }
    }
    if (-not $Create) { return $null }
    $short = $SessionId.Substring(0, [Math]::Min(8, $SessionId.Length))
    $dir = Join-Path $ChatsDir ((Get-Date).ToString('yyyy-MM-dd') + "-$short")
    New-Item -ItemType Directory -Force $dir | Out-Null
    return $dir
}

function Rename-ChatDir([string]$Dir, [string]$Title) {
    # Renames chats/<date>-<anything> to chats/<date>-<title>. Returns the new path.
    $leaf = Split-Path $Dir -Leaf
    $date = $leaf.Substring(0, 10)
    $target = Join-Path $ChatsDir "$date-$Title"
    if ($Dir -eq $target) { return $Dir }
    if (Test-Path $target) { $target = "$target-" + (Get-Random -Maximum 999) }
    Rename-Item -LiteralPath $Dir -NewName (Split-Path $target -Leaf)
    return $target
}

function Get-ContextTokens([string]$TranscriptPath) {
    # Current context size = input + cache read + cache write of the last assistant reply.
    if (-not $TranscriptPath -or -not (Test-Path -LiteralPath $TranscriptPath)) { return 0 }
    $fs = [System.IO.File]::Open($TranscriptPath, 'Open', 'Read', 'ReadWrite')
    try {
        $len = $fs.Length; $take = [Math]::Min($len, 400000)
        $fs.Seek($len - $take, 'Begin') | Out-Null
        $buf = New-Object byte[] $take
        [void]$fs.Read($buf, 0, $take)
    } finally { $fs.Close() }
    $lines = [System.Text.Encoding]::UTF8.GetString($buf) -split "`n"
    for ($i = $lines.Count - 1; $i -ge 0; $i--) {
        $l = $lines[$i]
        if ($l -notmatch '"type":"assistant"' -or $l -notmatch '"usage"') { continue }
        try { $e = $l | ConvertFrom-Json } catch { continue }
        $u = $e.message.usage
        if ($u) { return [int]$u.input_tokens + [int]$u.cache_read_input_tokens + [int]$u.cache_creation_input_tokens }
    }
    return 0
}

function Write-Text([string]$Path, [string]$Text) {
    [System.IO.File]::WriteAllText($Path, $Text, $Utf8)
}

function Add-JsonLine([string]$Path, $Object) {
    $line = ($Object | ConvertTo-Json -Compress -Depth 5) + "`n"
    [System.IO.File]::AppendAllText($Path, $line, $Utf8)
}
