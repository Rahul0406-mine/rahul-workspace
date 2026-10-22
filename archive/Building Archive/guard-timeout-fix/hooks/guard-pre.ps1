# guard-pre.ps1: the one PreToolUse hook, matcher "*", timeout 60.
# Replaces records-guard.ps1, route-guard.ps1, worker-guard.ps1 and the PreToolUse half of subagent-context-watch.ps1.
# Why: four hook processes per call stalled under load past the 10 second timeout, and Claude Code lets a call through
# when a hook times out. One process with a 60 second timeout is started less often and has room to finish.
# Order, stopping at the first reason: records guard, route guard, worker guard, launch guard; then, for a call from a worker
# with no reason yet, the context watch (a block becomes the reason; an allow keeps its pending estimate).
# A reason prints one deny and adds a row to hook-events.jsonl in the chat folder (the context watch writes its own block row).
# The rules live in guard-lib.ps1 and context-watch-lib.ps1; this script only reads, orders and prints.
# Short path: a main session call that is not Agent, Task or Skill and names no record exits before any library loads.
# Any error inside this hook never blocks. A stall longer than the timeout still fails open; the backstop in log-io.ps1 covers that.

$ErrorActionPreference = 'SilentlyContinue'
try {
    # Short path first: read the input and decide from the raw text whether any check can apply, before loading anything else.
    # A call from the main session can only meet the records guard (a record name on a writing tool) or the launch guard
    # (Agent, Task) or the Skill check; every other main session call exits here without loading a library.
    # This list must match $script:GuardRecords in guard-lib.ps1 (test-guard-pre.ps1 checks that the two are equal).
    $recordNames = @('HANDOFF.md', 'decisions.jsonl', 'parked.jsonl', 'workspace.yaml')
    $ms = New-Object System.IO.MemoryStream
    [Console]::OpenStandardInput().CopyTo($ms)
    $raw = (New-Object System.Text.UTF8Encoding $false).GetString($ms.ToArray())
    $fromWorker = $raw -match '"agent_id"\s*:\s*"[^"]'
    if (-not $fromWorker) {
        $needed = $raw -match '"tool_name"\s*:\s*"(Agent|Task|Skill)"'
        if (-not $needed -and $raw -match '"tool_name"\s*:\s*"(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell)"') {
            # The match ignores case because the records guard compares file paths ignoring case.
            foreach ($name in $recordNames) { if ($raw.IndexOf($name, [System.StringComparison]::OrdinalIgnoreCase) -ge 0) { $needed = $true; break } }
        }
        if (-not $needed) { exit 0 }
    }

    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    . (Join-Path $PSScriptRoot 'chat-lib.ps1')
    . (Join-Path $PSScriptRoot 'guard-lib.ps1')
    . (Join-Path $PSScriptRoot 'context-watch-lib.ps1')
    $in = $raw.TrimStart([char]0xFEFF) | ConvertFrom-Json
    if (-not $in) { exit 0 }
    $in | Add-Member -NotePropertyName hook_event_name -NotePropertyValue 'PreToolUse' -Force

    $reason = $null
    $hook = $null
    $checks = @(
        @{ hook = 'records-guard'; run = { Get-RecordsGuardReason $in } },
        @{ hook = 'route-guard'; run = { Get-RouteGuardReason $in } },
        @{ hook = 'worker-guard'; run = { Get-WorkerGuardReason $in } },
        @{ hook = 'worker-guard'; run = { Get-LaunchGuardReason $in } }
    )
    foreach ($c in $checks) {
        try { $found = & $c.run } catch { $found = $null }
        if ($found) { $reason = [string]$found; $hook = $c.hook; break }
    }

    $logged = $false
    if (-not $reason -and $in.agent_id) {
        try { $watch = Invoke-ContextWatch $in } catch { $watch = $null }
        if ($watch -and $watch.action -eq 'block') { $reason = [string]$watch.message; $hook = 'subagent-context-watch'; $logged = $true }
    }

    if ($reason) {
        $out = @{ hookSpecificOutput = @{ hookEventName = 'PreToolUse'; permissionDecision = 'deny'; permissionDecisionReason = $reason } }
        [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
        if (-not $logged) {
            $logDir = Get-ChatDir (Get-HookSessionId $in)
            if ($logDir) {
                Add-HookEvent $logDir ([ordered]@{ hook = $hook; agent_id = [string]$in.agent_id; agent_type = [string]$in.agent_type; tool = [string]$in.tool_name; reason = $reason })
            }
        }
    }
} catch {}
exit 0
