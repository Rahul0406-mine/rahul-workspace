# orchestrate-inject.ps1: UserPromptSubmit hook for orchestration.
# When this chat's orchestrate.yaml says "orchestrate: on", adds a short reminder of the orchestrator rules to the prompt.
# Full rules: .claude/orchestration.yaml.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

if (Test-Headless) { exit 0 }

$in = Read-HookInput
if (-not $in) { exit 0 }
$dir = Get-ChatDir $in.session_id
if (-not $dir) { exit 0 }

$cfg = Get-OrchestrateConfig $dir
if (-not $cfg.on) { exit 0 }

$agents = Get-ActiveAgents $dir
$types = @($agents | ForEach-Object { [string]$_.agent_type } | Where-Object { $_ })
$typeText = if ($types.Count) { ($types -join ', ') } else { 'none' }

$task = if ($cfg.task) { $cfg.task } else { 'no task set' }
$plan = if ($cfg.plan) { $cfg.plan } else { 'none' }
$warn = [int]($cfg.worker_warning_tokens / 1000)
$block = [int]($cfg.worker_block_tokens / 1000)
$cap = [int]($cfg.orchestrator_tokens / 1000)

$ctx = "Orchestration is on for $task (plan $plan). Rules: .claude/orchestration.yaml. Running workers: $($agents.Count) ($typeText). " +
    "Per step: brief from .claude/templates/worker-brief.template.yaml into Building/$task/briefs/, one executor at a time, readers may run in parallel, review gate before ticking, state.yaml after each step. " +
    "Caps: worker ${warn}K warning and ${block}K block, orchestrator ${cap}K."

$out = @{ hookSpecificOutput = @{ hookEventName = 'UserPromptSubmit'; additionalContext = $ctx } }
[Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
exit 0
