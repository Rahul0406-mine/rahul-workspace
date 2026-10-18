# log-io.ps1: PostToolUse hook (DEC-031).
# Appends every file read to reads.jsonl and every file write to changes.jsonl in this chat's folder.
# Shell commands are logged by their description only, never the full command (it can carry secrets).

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

switch -Regex ($tool) {
    '^(Read|Grep|Glob)$' {
        $target = $inp.file_path
        if (-not $target) { $target = $inp.path }
        if ($inp.pattern) { $target = "$target pattern=$($inp.pattern)" }
        Add-JsonLine (Join-Path $dir 'reads.jsonl') ([ordered]@{ time = $time; tool = $tool; path = "$target".Trim() })
    }
    '^(Write|Edit|NotebookEdit)$' {
        $target = $inp.file_path
        if (-not $target) { $target = $inp.notebook_path }
        Add-JsonLine (Join-Path $dir 'changes.jsonl') ([ordered]@{ time = $time; tool = $tool; path = $target })
    }
    '^(Bash|PowerShell)$' {
        $desc = $inp.description
        if (-not $desc) { $desc = 'command (no description)' }
        Add-JsonLine (Join-Path $dir 'changes.jsonl') ([ordered]@{ time = $time; tool = $tool; description = $desc })
    }
}
exit 0
