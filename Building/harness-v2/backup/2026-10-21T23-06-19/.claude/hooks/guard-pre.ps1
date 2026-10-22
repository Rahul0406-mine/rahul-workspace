# guard-pre.ps1: the one PreToolUse hook, matcher "*", timeout 60.
# Replaces records-guard.ps1, route-guard.ps1, worker-guard.ps1 and the PreToolUse half of subagent-context-watch.ps1.
# Why: four hook processes per call stalled under load past the 10 second timeout, and Claude Code lets a call through
# when a hook times out. One process with a 60 second timeout is started less often and has room to finish.
# Order, stopping at the first reason: the worker checks first (route, worker, launch, then the context watch for a call from a
# worker; a block becomes the reason, an allow keeps its pending estimate), then the records check, then the protected chat files
# check (permissions.json, plan-approved, plan-pending, pending-warnings.json), then the rule engine that reads .claude/harness/guardrails.json.
# A call to ExitPlanMode deletes the chat's plan-approved and plan-pending files and is allowed, so each plan is approved on its own.
# It is handled before the missing library check, so it works with a library missing (without chat-lib.ps1 the chat folder is found by scanning chats/*/session.yaml).
# Fail closed: when the input does not parse (with no readable tool name, or a protected one), a guard library is missing or does not load, or guardrails.json is missing,
# broken or has no rules, the protected actions (writes, shell,
# browser click, type, form and upload, Agent, Task, any call from a worker) are blocked with a plain reason; every read passes.
# A reason prints one deny and adds a row to hook-events.jsonl in the chat folder (the context watch writes its own block row).
# The rules live in guard-lib.ps1, guardrails.json and context-watch-lib.ps1; this script only reads, orders and prints.
# Short path: a call from the main session exits before any library loads when no check can apply. A read needs the engine only
# when its input names Obsidian, .claude, archive or repos; a write or shell call always goes to the engine.
# Any other error inside this hook never blocks. A stall longer than the timeout still fails open; the backstop in log-io.ps1 covers that.

$ErrorActionPreference = 'SilentlyContinue'
try {
    # Short path first: read the input and decide from the raw text whether any check can apply, before loading anything else.
    # This list must match $script:GuardRecords in guard-lib.ps1 (test-guard-rules.ps1 checks that the two are equal).
    $recordNames = @('HANDOFF.md', 'decisions.jsonl', 'parked.jsonl', 'workspace.yaml')
    $ms = New-Object System.IO.MemoryStream
    [Console]::OpenStandardInput().CopyTo($ms)
    $raw = (New-Object System.Text.UTF8Encoding $false).GetString($ms.ToArray()).TrimStart([char]0xFEFF)
    # The transcript path and the folder of the call hold ".claude" on every call, so they are left out of the name scan.
    $scan = [regex]::Replace($raw, '"(transcript_path|cwd)"\s*:\s*"(?:\\.|[^"\\])*"', '')
    $rawTool = if ($scan -match '"tool_name"\s*:\s*"([^"]*)"') { $Matches[1] } else { '' }
    $fromWorker = $scan -match '"agent_id"\s*:\s*"[^"]'
    $trimmed = $raw.Trim()
    $wellFormed = $trimmed.StartsWith('{') -and $trimmed.EndsWith('}')
    if (-not $fromWorker -and $wellFormed) {
        # Input with no tool name takes the full path, where it is denied as unreadable.
        $needed = (-not $rawTool) -or $rawTool -match '^(Agent|Task|Skill|ExitPlanMode)$'
        $isRead = $rawTool -match '^(Read|Grep|Glob)$'
        $isWrite = $rawTool -match '^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell)$'
        if (-not $needed -and ($isRead -or $isWrite)) {
            $names = @('Obsidian', '.claude', 'archive', 'repos')
            # A write or shell call always goes to the engine: the live path, git and em dash rules apply to every one.
            if ($isWrite) { $needed = $true }
            # The match ignores case because the guards compare file paths ignoring case.
            foreach ($name in $names) { if ($scan.IndexOf($name, [System.StringComparison]::OrdinalIgnoreCase) -ge 0) { $needed = $true; break } }
        }
        if (-not $needed -and ($isWrite -or $rawTool -match '(?i)^mcp__.*(click|type|form|upload|fill)')) {
            # A protected action also needs the full path when the rule file is missing, is not valid JSON or has no rules.
            $rulesFile = Join-Path $PSScriptRoot '..\harness\guardrails.json'
            if (-not (Test-Path -LiteralPath $rulesFile)) { $needed = $true }
            else {
                try {
                    $parsedRules = [System.IO.File]::ReadAllText($rulesFile).TrimStart([char]0xFEFF) | ConvertFrom-Json
                    if (-not $parsedRules -or -not $parsedRules.rules -or @($parsedRules.rules).Count -eq 0) { $needed = $true }
                } catch { $needed = $true }
            }
        }
        if (-not $needed) { exit 0 }
    }

    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    try { . (Join-Path $PSScriptRoot 'chat-lib.ps1') } catch {}
    try { . (Join-Path $PSScriptRoot 'guard-lib.ps1') } catch {}
    try { . (Join-Path $PSScriptRoot 'context-watch-lib.ps1') } catch {}

    function Write-Deny([string]$Reason) {
        $out = @{ hookSpecificOutput = @{ hookEventName = 'PreToolUse'; permissionDecision = 'deny'; permissionDecisionReason = $Reason } }
        [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
    }

    # ExitPlanMode is handled before the library check, so a missing library never leaves an old approval standing. It is never blocked.
    # The chat folder comes from Get-ChatDir; when chat-lib.ps1 is missing, the session id from the raw input is looked up in chats/*/session.yaml.
    if ($rawTool -eq 'ExitPlanMode') {
        $planDir = $null
        $sid = if ($scan -match '"session_id"\s*:\s*"([^"]*)"') { $Matches[1] } else { '' }
        if (-not $sid) { $sid = $env:CLAUDE_CODE_SESSION_ID }
        if (Get-Command 'Get-ChatDir' -CommandType Function -ErrorAction SilentlyContinue) {
            $hookIn = $null
            try { $hookIn = $raw | ConvertFrom-Json } catch {}
            $planSid = if (Get-Command 'Get-HookSessionId' -CommandType Function -ErrorAction SilentlyContinue) { Get-HookSessionId $hookIn } else { $sid }
            $planDir = Get-ChatDir $planSid
        } elseif ($sid) {
            foreach ($d in @(Get-ChildItem -LiteralPath (Join-Path $PSScriptRoot '..\..\chats') -Directory)) {
                $sf = Join-Path $d.FullName 'session.yaml'
                if ((Test-Path -LiteralPath $sf) -and (Select-String -LiteralPath $sf -SimpleMatch "id: $sid" -Quiet)) { $planDir = $d.FullName; break }
            }
        }
        if ($planDir) {
            Remove-Item -LiteralPath (Join-Path $planDir 'plan-approved'), (Join-Path $planDir 'plan-pending') -Force -ErrorAction SilentlyContinue
        }
        exit 0
    }

    # A library that is missing or does not load would drop every block without a word, so the protected actions are blocked
    # instead. The protected list is written out here because Test-ProtectedTool lives in guard-lib.ps1; keep the two equal.
    $libFunctions = @('Get-ChatDir', 'Get-HookSessionId', 'Add-HookEvent', 'Remove-PlanApproved', 'Remove-PlanPending', 'Get-RouteGuardReason', 'Get-WorkerGuardReason',
        'Get-LaunchGuardReason', 'Get-RecordsGuardReason', 'Get-ProtectedChatFileReason', 'Get-Guardrails', 'Get-EngineReason', 'Test-ProtectedTool', 'Invoke-ContextWatch')
    $missingLib = @($libFunctions | Where-Object { -not (Get-Command $_ -CommandType Function -ErrorAction SilentlyContinue) })
    if ($missingLib.Count -gt 0) {
        if ($fromWorker -or $rawTool -match '^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell|Agent|Task)$' -or $rawTool -match '(?i)^mcp__.*(click|type|form|upload|fill)') {
            Write-Deny 'WORKSPACE GUARD: a guard library in .claude/hooks is missing or broken, so protected actions are blocked until Rahul fixes it. Reads still pass.'
        }
        exit 0
    }

    $in = $null
    try { $in = $raw | ConvertFrom-Json } catch {}
    # JSON that is not an object with a tool name ("hello", 42) is unreadable too.
    if ($in -and ($in -isnot [System.Management.Automation.PSCustomObject] -or -not [string]$in.tool_name)) { $in = $null }
    if (-not $in) {
        # Malformed input: no check can run, so the protected actions are blocked, and so is input with no readable tool name.
        if (-not $rawTool -or (Test-ProtectedTool $rawTool ([bool]$fromWorker))) {
            Write-Deny 'WORKSPACE GUARD: the hook input could not be read, so protected actions are blocked until it can. Reads still pass.'
        }
        exit 0
    }
    $in | Add-Member -NotePropertyName hook_event_name -NotePropertyValue 'PreToolUse' -Force

    $reason = $null
    $hook = $null
    $row = $null
    $logged = $false
    $checks = @(
        @{ hook = 'route-guard'; run = { Get-RouteGuardReason $in } },
        @{ hook = 'worker-guard'; run = { Get-WorkerGuardReason $in } },
        @{ hook = 'worker-guard'; run = { Get-LaunchGuardReason $in } }
    )
    foreach ($c in $checks) {
        try { $found = & $c.run } catch { $found = $null }
        if ($found) { $reason = [string]$found; $hook = $c.hook; break }
    }

    if (-not $reason -and $in.agent_id) {
        try { $watch = Invoke-ContextWatch $in } catch { $watch = $null }
        if ($watch -and $watch.action -eq 'block') { $reason = [string]$watch.message; $hook = 'subagent-context-watch'; $logged = $true }
    }

    if (-not $reason) {
        try { $found = Get-RecordsGuardReason $in } catch { $found = $null }
        if ($found) { $reason = [string]$found; $hook = 'records-guard' }
    }

    if (-not $reason) {
        $script:EngineRuleId = $null
        try { $found = Get-ProtectedChatFileReason $in } catch { $found = $null }
        if ($found) { $reason = [string]$found; $hook = 'guardrails'; $row = $script:EngineRuleId }
    }

    if (-not $reason) {
        try {
            $guardrails = Get-Guardrails
            if ($guardrails.broken) {
                if (Test-ProtectedTool ([string]$in.tool_name) ([bool]$in.agent_id)) { $reason = [string]$guardrails.broken; $hook = 'guardrails'; $row = 'guardrails-file' }
            } else {
                $found = Get-EngineReason $in $guardrails.rules
                if ($found) { $reason = [string]$found; $hook = 'guardrails'; $row = $script:EngineRuleId }
            }
        } catch {}
    }

    if ($reason) {
        Write-Deny $reason
        if (-not $logged) {
            $logDir = Get-ChatDir (Get-HookSessionId $in)
            if ($logDir) {
                $event = [ordered]@{ hook = $hook; agent_id = [string]$in.agent_id; agent_type = [string]$in.agent_type; tool = [string]$in.tool_name; reason = $reason }
                if ($row) { $event['row'] = $row }
                Add-HookEvent $logDir $event
            }
        }
    }
} catch {}
exit 0
