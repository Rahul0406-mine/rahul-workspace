# subagent-context-watch.ps1: PreToolUse and PostToolUse hook, matcher "*" (orchestrator kit).
# Keeps a worker inside its context limit. The hook tracks a projected context size: the last known
# size from the worker transcript (base) plus what the tool calls of the current reply are expected
# to add (pending). Several reads in one reply all see the same small transcript, so each call is
# estimated before it runs. From worker_warning_tokens (default 120K) a PostToolUse call tells the
# worker to finish and write its progress file. When the projected size reaches worker_block_tokens
# (default 135K) a PreToolUse call blocks every tool except writing a progress file.
# Orchestrated chats use the limits in orchestrate.yaml; other chats use 120K and 150K. Reader, reviewer, Explore and
# Plan workers cannot write files, so at the block limit every tool is blocked and they are told to answer at once.
# Every warning and block adds a row to hook-events.jsonl in the chat folder.
# State per worker: <chat folder>/agent-context/<agent_id>.json as {base, pending, calls}.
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
    $in = $raw.TrimStart([char]0xFEFF) | ConvertFrom-Json
    if (-not $in -or -not $in.agent_id) { exit 0 }

    # Orchestrated chats use their configured limits; every other chat uses 120K and 150K and is never blocked below them.
    $warn = 120000
    $block = 150000
    $dir = Get-ChatDir $in.session_id
    if ($dir) {
        $cfg = Get-OrchestrateConfig $dir
        if ($cfg.on) {
            $warn = $cfg.worker_warning_tokens
            $block = $cfg.worker_block_tokens
        }
        $stateDir = Join-Path $dir 'agent-context'
    } else {
        $stateDir = Join-Path $env:TEMP 'agent-context'
    }
    New-Item -ItemType Directory -Force $stateDir | Out-Null
    $stateName = ([string]$in.agent_id) -replace '[^\w\.-]', '_'
    $stateFile = Join-Path $stateDir ($stateName + '.json')
    $event = [string]$in.hook_event_name
    $toolId = [string]$in.tool_use_id
    $ti = $in.tool_input

    function Get-CallEstimate($Call) {
        # Expected tokens one tool call adds to the context.
        $t = $Call.tool_name
        $i = $Call.tool_input
        if ($t -eq 'Read') {
            $path = [string]$i.file_path
            if (-not $path -or -not (Test-Path -LiteralPath $path -PathType Leaf)) { return 1500 }
            $ext = [System.IO.Path]::GetExtension($path).TrimStart('.').ToLowerInvariant()
            if ($ext -in @('png', 'jpg', 'jpeg', 'gif', 'webp', 'bmp')) { return 2000 }
            if ($ext -eq 'pdf') {
                $pages = 0
                foreach ($part in ([string]$i.pages -split ',')) {
                    $m = [regex]::Match($part.Trim(), '^(\d+)(?:\s*-\s*(\d+))?$')
                    if (-not $m.Success) { continue }
                    if ($m.Groups[2].Success) { $pages += [Math]::Max(1, [int]$m.Groups[2].Value - [int]$m.Groups[1].Value + 1) } else { $pages += 1 }
                }
                if ($pages -gt 0) { return $pages * 3000 }
                return 20000
            }
            # Text: only the lines the Read tool would return (offset and limit, else the first 2000), each counted up to
            # 2000 characters plus its line break, read through a stream that stops early.
            $skip = 0; $take = 2000
            if ($i.offset -and [int]$i.offset -gt 1) { $skip = [int]$i.offset - 1 }
            if ($i.limit -and [int]$i.limit -gt 0) { $take = [int]$i.limit }
            $chars = 0
            $reader = New-Object System.IO.StreamReader($path, (New-Object System.Text.UTF8Encoding $false), $true)
            try {
                $n = 0
                while ($skip -gt 0 -and $null -ne $reader.ReadLine()) { $skip-- }
                while ($n -lt $take) {
                    $line = $reader.ReadLine()
                    if ($null -eq $line) { break }
                    $chars += [Math]::Min($line.Length, 2000) + 1
                    $n++
                }
            } finally { $reader.Dispose() }
            return [int]($chars / 4)
        }
        if ($t -in @('Grep', 'Glob')) { return 1500 }
        if ($t -in @('Bash', 'PowerShell')) { return 2000 }
        if ($t -in @('WebFetch', 'WebSearch')) { return 6000 }
        if ($t -in @('Write', 'Edit', 'MultiEdit')) {
            $len = 0
            if ($i.content) { $len += ([string]$i.content).Length }
            if ($i.new_string) { $len += ([string]$i.new_string).Length }
            foreach ($e in @($i.edits)) { if ($e.new_string) { $len += ([string]$e.new_string).Length } }
            return [int]($len / 4)
        }
        return 1000
    }

    # Types that cannot write files get the answer-only message and have every tool blocked.
    $agentType = [string]$in.agent_type
    $readOnly = ($agentType -in @('reader', 'reviewer', 'Explore', 'Plan')) -or ($agentType -like '*Explore*')

    $result = @{ action = 'allow'; message = $null; event = $null }
    Use-AgentsMutex ([string]$in.session_id) {
        $base = 0; $pending = 0; $calls = @{}
        $saved = Read-JsonFile $stateFile
        if ($saved) {
            $base = [int]$saved.base
            $pending = [int]$saved.pending
            if ($saved.calls) { foreach ($p in $saved.calls.PSObject.Properties) { $calls[$p.Name] = [int]$p.Value } }
        }

        $actual = Get-ContextTokens (Get-WorkerTranscriptPath $in)
        if ($actual -gt $base) { $base = $actual; $pending = 0; $calls = @{} }

        if ($event -eq 'PostToolUse') {
            $cost = 0
            if ($null -ne $in.tool_response) { $cost = [int](([string]($in.tool_response | ConvertTo-Json -Compress -Depth 8)).Length / 4) }
            if ($toolId -and $calls.ContainsKey($toolId)) { $pending += $cost - $calls[$toolId]; $calls.Remove($toolId) } else { $pending += $cost }
            if ($pending -lt 0) { $pending = 0 }
            $size = $base + $pending
            if ($size -ge $warn -and $size -lt $block) {
                $k = [int]($size / 1000); $b = [int]($block / 1000)
                $result.action = 'warn'
                if ($readOnly) {
                    $result.message = "WORKSPACE CONTEXT WATCH: this worker is at ${k}K of its ${b}K limit. Finish the part you are on and return your answer soon, ending it with your progress (done so far, next, open doubts). At ${b}K every tool is blocked."
                } else {
                    $result.message = "WORKSPACE CONTEXT WATCH: this worker is at ${k}K of its ${b}K limit. Finish the part you are on, write your progress file now, and return soon. At ${b}K every tool except the progress file write is blocked."
                }
                if ($dir) { $result.event = [ordered]@{ hook = 'subagent-context-watch'; agent_id = [string]$in.agent_id; agent_type = [string]$in.agent_type; event = 'warning'; size = $size; limit = $warn } }
            }
        } elseif ($event -eq 'PreToolUse') {
            $est = Get-CallEstimate $in
            $projected = $base + $pending + $est
            $isProgress = $false
            if ($in.tool_name -in @('Write', 'Edit') -and $ti.file_path) {
                $p = ([string]$ti.file_path) -replace '\\', '/'
                if (($p.Contains('/progress/') -and $p.EndsWith('.yaml')) -or $p.EndsWith('progress.yaml')) { $isProgress = $true }
            }
            if (($projected -ge $block -or $actual -ge $block) -and (-not $isProgress -or $readOnly)) {
                $k = [int]($projected / 1000); $b = [int]($block / 1000); $e = [Math]::Round($est / 1000, 1)
                $result.action = 'block'
                if ($readOnly) {
                    $result.message = "WORKSPACE CONTEXT WATCH: this worker is over its context limit (${k}K of ${b}K). Stop now and return your final answer; end it with your progress (done so far, next, open doubts) because you cannot write files."
                } else {
                    $result.message = "WORKSPACE CONTEXT WATCH: this worker is over its context limit (${k}K of ${b}K). This call would add about ${e}K. Every tool is now blocked except writing your progress file. Write it now (done so far, files written, next, open doubts), then return your final answer saying the step is incomplete."
                }
                if ($dir) { $result.event = [ordered]@{ hook = 'subagent-context-watch'; agent_id = [string]$in.agent_id; agent_type = [string]$in.agent_type; event = 'block'; size = $projected; limit = $block } }
            } else {
                $pending += $est
                if ($toolId) { $calls[$toolId] = $est }
            }
        }

        $json = ([ordered]@{ base = $base; pending = $pending; calls = $calls } | ConvertTo-Json -Compress -Depth 5)
        Write-Text $stateFile $json
    }

    if ($result.event) { Add-HookEvent $dir $result.event }
    if ($result.action -eq 'warn') {
        $out = @{ hookSpecificOutput = [ordered]@{ hookEventName = 'PostToolUse'; additionalContext = $result.message } }
        [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 5))
    } elseif ($result.action -eq 'block') {
        [Console]::Error.Write($result.message)
        exit 2
    }
} catch {}
exit 0
