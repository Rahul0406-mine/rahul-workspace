# subagent-context-watch.ps1: PostToolUse hook, matcher "*" (orchestrator kit).
# Keeps a worker inside its context limit. The logic lives in context-watch-lib.ps1 (Invoke-ContextWatch); this script only
# reads the hook input, calls it and prints the result. After the guard fix it is registered on PostToolUse only: the PreToolUse
# half runs inside guard-pre.ps1. It still works on PreToolUse too: a block prints the message to stderr and exits 2.
# From worker_warning_tokens (default 120K) a PostToolUse call tells the worker to finish and write its progress file.
# Every warning and block adds a row to hook-events.jsonl in the chat folder.
# Calls from the main session (no agent_id) exit at once.

$ErrorActionPreference = 'SilentlyContinue'
try {
    # Short path first: read the input and look for an agent id before loading anything else.
    $ms = New-Object System.IO.MemoryStream
    [Console]::OpenStandardInput().CopyTo($ms)
    $raw = (New-Object System.Text.UTF8Encoding $false).GetString($ms.ToArray())
    if ($raw -notmatch '"agent_id"\s*:\s*"[^"]') { exit 0 }

    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    . (Join-Path $PSScriptRoot 'chat-lib.ps1')
    . (Join-Path $PSScriptRoot 'context-watch-lib.ps1')
    $in = $raw.TrimStart([char]0xFEFF) | ConvertFrom-Json
    if (-not $in -or -not $in.agent_id) { exit 0 }

    $result = Invoke-ContextWatch $in
    if ($result.action -eq 'warn') {
        $out = @{ hookSpecificOutput = $result.output }
        [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 5))
    } elseif ($result.action -eq 'block') {
        [Console]::Error.Write($result.message)
        exit 2
    }
} catch {}
exit 0
