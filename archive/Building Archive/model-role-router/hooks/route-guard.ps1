# route-guard.ps1: PreToolUse hook for the model role router.
# Enforces the role agents' limits, which their instructions alone cannot guarantee:
#   executor writes files only inside Building/ and never runs git;
#   reader and reviewer never write or run commands.
# Calls from the main session and from other agents pass untouched.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

$in = Read-HookInput
if (-not $in) { exit 0 }
$agent = $in.agent_type
if (-not $in.agent_id -or $agent -notin @('reader', 'executor', 'reviewer')) { exit 0 }

$tool = $in.tool_name
$inp = $in.tool_input
$reason = $null

if ($agent -in @('reader', 'reviewer')) {
    if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell)$') { $reason = "The $agent agent is read only." }
} else {
    if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit)$') {
        $target = $inp.file_path
        if (-not $target) { $target = $inp.notebook_path }
        $full = [System.IO.Path]::GetFullPath($(if ([System.IO.Path]::IsPathRooted($target)) { $target } else { Join-Path $in.cwd $target }))
        $building = [System.IO.Path]::GetFullPath((Join-Path $Workspace 'Building')) + '\'
        if (-not $full.StartsWith($building, [System.StringComparison]::OrdinalIgnoreCase)) { $reason = "The executor writes only inside Building/. Blocked: $full" }
    }
    if ($tool -match '^(Bash|PowerShell)$' -and "$($inp.command)" -match '(^|[\s;&|(])git(\.exe)?\s') { $reason = 'The executor never runs git; git is Rahul''s.' }
}

if ($reason) {
    $out = @{ hookSpecificOutput = @{ hookEventName = 'PreToolUse'; permissionDecision = 'deny'; permissionDecisionReason = $reason } }
    [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
}
exit 0
