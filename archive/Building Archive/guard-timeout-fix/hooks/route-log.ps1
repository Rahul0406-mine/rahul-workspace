# route-log.ps1: PostToolUse hook (matcher Agent) for the model role router.
# Appends one line per agent run to models.jsonl in this chat's folder: time, agent, model, where
# the model came from, the job, the tokens used and whether it runs in the background.
# Logs whether routing is on or off, so every agent run is reported.
# The finish line with tokens and transcript comes from worker-registry.ps1.
# Also the backstop report: unreported worker breaches (see log-io.ps1) are printed to the main session once.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

if (Test-Headless) { exit 0 }

$in = Read-HookInput
if (-not $in) { exit 0 }
$dir = Get-ChatDir $in.session_id -Create
if (-not $dir) { exit 0 }

$inp = $in.tool_input
$resp = $in.tool_response
$agent = $inp.subagent_type
if (-not $agent) { $agent = 'general-purpose' }

# Model: the model Claude Code reports it ran, then the call's own setting, then the agent file.
$model = $resp.resolvedModel
$source = 'reported'
if (-not $model) { $model = $inp.model; $source = 'call' }
if (-not $model) {
    $source = 'agent file'
    foreach ($f in @((Join-Path $Workspace ".claude\agents\$agent.md"), (Join-Path $HOME ".claude\agents\$agent.md"))) {
        if (-not (Test-Path -LiteralPath $f)) { continue }
        $m = [regex]::Match((Read-TextFile $f), '(?m)^model:\s*(\S+)')
        if ($m.Success) { $model = $m.Groups[1].Value; break }
    }
}
if (-not $model -or $model -eq 'inherit') { $model = 'main'; $source = 'inherits main' }

$row = [ordered]@{
    time   = (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss')
    event  = 'launched'
    agent  = $agent
    model  = $model
    source = $source
    job    = "$($inp.description)"
}
if ($resp.agentId) { $row.agent_id = [string]$resp.agentId }
if ($resp.totalTokens) { $row.tokens = [int]$resp.totalTokens }
if ($resp.status -eq 'async_launched' -or $inp.run_in_background) { $row.background = $true }

# Agents launched in parallel finish together; retry so no line is lost to a busy file.
$path = Join-Path $dir 'models.jsonl'
$line = ($row | ConvertTo-Json -Compress -Depth 5) + "`n"
for ($i = 0; $i -lt 20; $i++) {
    try {
        $fs = [System.IO.File]::Open($path, 'Append', 'Write', 'None')
        $bytes = $Utf8.GetBytes($line)
        $fs.Write($bytes, 0, $bytes.Length); $fs.Close(); break
    } catch { Start-Sleep -Milliseconds 100 }
}

# Backstop: tell the main session once about breaches the guard missed (log-io.ps1 does the same on any main session call).
$events = Join-Path $dir 'hook-events.jsonl'
if ((Test-Path -LiteralPath $events) -and (Select-String -LiteralPath $events -Pattern '"event":"breach"' -SimpleMatch -Quiet)) {
    . (Join-Path $PSScriptRoot 'guard-lib.ps1')
    $rows = Get-UnreportedBreaches -ChatDir $dir -MarkReported
    if ($rows.Count -gt 0) {
        $out = @{ hookSpecificOutput = @{ hookEventName = 'PostToolUse'; additionalContext = (Format-BreachMessage $rows) } }
        [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
    }
}
exit 0
