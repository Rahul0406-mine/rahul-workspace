# route-inject.ps1: UserPromptSubmit hook for the model role router.
# When this chat's route.yaml says "route: on", adds the rules from .claude/routing.yaml to the prompt.
# Warns instead when the rules file is missing, and when the main session is not on Opus.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

if (Test-Headless) { exit 0 }

$in = Read-HookInput
if (-not $in) { exit 0 }
$dir = Get-ChatDir $in.session_id
if (-not $dir) { exit 0 }

$switch = Read-TextFile (Join-Path $dir 'route.yaml')
if ((Get-YamlValue $switch 'route') -ne 'on') { exit 0 }

$rules = Read-TextFile (Join-Path $Workspace '.claude\routing.yaml')
if ($rules) {
    # Comment lines are for Rahul; leave them out of the prompt.
    $rules = (($rules -split "\r?\n") | Where-Object { $_ -notmatch '^\s*#' -and $_.Trim() }) -join "`n"
    $ctx = "Model role router is on for this chat. Follow these rules:`n$rules"
} else {
    $ctx = 'Model role router is on, but .claude/routing.yaml is missing. Tell Rahul in one line and work on the main model.'
}

# The thinker role assumes Opus. If the main session runs another model, Rahul should know.
if ($in.transcript_path -and (Test-Path -LiteralPath $in.transcript_path)) {
    $tail = (Get-Content -LiteralPath $in.transcript_path -Tail 400 -Encoding UTF8) -join "`n"
    $found = [regex]::Matches($tail, '"model":"(claude-[^"]+)"')
    if ($found.Count) {
        $main = $found[$found.Count - 1].Groups[1].Value
        if ($main -notmatch 'opus') { $ctx += "`nThe main session runs $main, not Opus. Say so to Rahul in one line at the top of the reply; planning and review then run on $main, or he restarts with claude --model opus." }
    }
}

$out = @{ hookSpecificOutput = @{ hookEventName = 'UserPromptSubmit'; additionalContext = $ctx } }
[Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
exit 0
