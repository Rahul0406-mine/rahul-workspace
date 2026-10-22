# log-io.ps1: PostToolUse hook.
# Appends every file read to reads.jsonl and every file write to changes.jsonl in this chat's folder.
# Shell commands are logged by their description only, never the full command (it can carry secrets).
# A worker's lines also carry agent_id and agent_type; lines from the main session are unchanged.
# It is also the backstop for the guard (guard-pre.ps1), which can stall past its timeout and let a call through.
# This hook has a 60 second timeout. After a worker write or shell call it runs the same worker and route checks;
# on a breach it adds a breach row to hook-events.jsonl and tells the worker. On the next main session call it tells
# the main session once about every breach not yet reported. With no breach row the main path never loads guard-lib.ps1.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

# The automatic idle wrap-up runs on a fork with its own session id; do nothing there.
if (Test-Headless) { exit 0 }

$in = Read-HookInput
if (-not $in) { exit 0 }
$dir = Get-ChatDir $in.session_id -Create
if (-not $dir) { exit 0 }

$tool = $in.tool_name
$inp = $in.tool_input
$time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss')

function Add-WorkerFields($Entry) {
    if ($in.agent_id) { $Entry['agent_id'] = [string]$in.agent_id; $Entry['agent_type'] = [string]$in.agent_type }
    return $Entry
}

function Write-Backstop([string]$Message) {
    $out = @{ hookSpecificOutput = @{ hookEventName = 'PostToolUse'; additionalContext = $Message } }
    [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
}

switch -Regex ($tool) {
    '^(Read|Grep|Glob)$' {
        $target = $inp.file_path
        if (-not $target) { $target = $inp.path }
        if ($inp.pattern) { $target = "$target pattern=$($inp.pattern)" }
        Add-JsonLine (Join-Path $dir 'reads.jsonl') (Add-WorkerFields ([ordered]@{ time = $time; tool = $tool; path = "$target".Trim() }))
    }
    '^(Write|Edit|MultiEdit|NotebookEdit)$' {
        $target = $inp.file_path
        if (-not $target) { $target = $inp.notebook_path }
        Add-JsonLine (Join-Path $dir 'changes.jsonl') (Add-WorkerFields ([ordered]@{ time = $time; tool = $tool; path = $target }))
    }
    '^(Bash|PowerShell)$' {
        $desc = $inp.description
        if (-not $desc) { $desc = 'command (no description)' }
        Add-JsonLine (Join-Path $dir 'changes.jsonl') (Add-WorkerFields ([ordered]@{ time = $time; tool = $tool; description = $desc }))
    }
}

if ($in.agent_id) {
    # Worker call: the backstop check, for the tools that can change something.
    if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell)$') {
        . (Join-Path $PSScriptRoot 'guard-lib.ps1')
        $reason = Get-WorkerBreachReason $in
        if ($reason) {
            $row = [ordered]@{ hook = 'log-io'; event = 'breach'; agent_id = [string]$in.agent_id; agent_type = [string]$in.agent_type; tool = [string]$tool }
            if ($tool -match '^(Bash|PowerShell)$') {
                $desc = $inp.description
                if (-not $desc) { $desc = 'command (no description)' }
                $row['description'] = [string]$desc
            } else {
                $target = $inp.file_path
                if (-not $target) { $target = $inp.notebook_path }
                $row['path'] = [string]$target
            }
            $row['reason'] = $reason
            Add-HookEvent $dir $row
            Write-Backstop "WORKSPACE BACKSTOP: this call broke a workspace rule and the guard did not stop it in time. $reason Do not repeat it or try another way. Name this path in your final answer so the orchestrator can undo it."
        }
    }
} else {
    # Main session call: tell it once about breaches not yet reported. Cheap exit when there is no breach row.
    $events = Join-Path $dir 'hook-events.jsonl'
    if ((Test-Path -LiteralPath $events) -and (Select-String -LiteralPath $events -Pattern '"event":"breach"' -SimpleMatch -Quiet)) {
        . (Join-Path $PSScriptRoot 'guard-lib.ps1')
        $rows = Get-UnreportedBreaches -ChatDir $dir -MarkReported
        if ($rows.Count -gt 0) { Write-Backstop (Format-BreachMessage $rows) }
    }
}
exit 0
