# chat-start.ps1: SessionStart hook (DEC-031).
# startup: create this chat's folder, session.yaml and state.yaml.
# compact / resume: print this chat's state.yaml and plan.md so they are injected into context.

$ErrorActionPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

$in = Read-HookInput
$sid = $in.session_id
if (-not $sid) { $sid = $env:CLAUDE_CODE_SESSION_ID }
$source = $in.source
if (-not $source) { $source = 'startup' }

$dir = Get-ChatDir $sid -Create
if (-not $dir) { exit 0 }
$name = Split-Path $dir -Leaf
$rel = "chats/$name/"
$sessionFile = Join-Path $dir 'session.yaml'
$stateFile = Join-Path $dir 'state.yaml'

if (-not (Test-Path $sessionFile)) {
    $now = (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss')
    Write-Text $sessionFile @"
id: $sid
started: $now
title:            # set with scripts/save-conversation.ps1 -Slug <title> (or /wrap-up); renames the folder
projects: []      # job-hunt, content-creation, none
tasks: []
status: open      # open | closed
tokens:           # written by scripts/save-conversation.ps1
"@
}
if (-not (Test-Path $stateFile)) {
    Write-Text $stateFile @"
# This chat's own state. Claude overwrites it after each step.
current:          # name of the plan in progress
plans: []         # - {name, file: plan-<name>.md, project, status: in_progress|done|dropped}
step:
done: []
next: []
open_questions: []
decisions: []     # DEC ids agreed in this chat
parked: []        # PARK ids raised in this chat
updated:
"@
}

if ($source -eq 'compact' -or $source -eq 'resume') {
    $state = [System.IO.File]::ReadAllText($stateFile, [System.Text.Encoding]::UTF8)
    $out = "CHAT STATE RESTORED ($source). Chat folder: $rel`nContinue from this state. Do not re-read the workspace.`n`n--- state.yaml ---`n$state"
    if ($state -match '(?m)^current:\s*([^\s#]+)') {
        $planFile = Join-Path $dir ("plan-" + $Matches[1] + ".md")
        if (Test-Path $planFile) {
            $out += "`n--- plan-$($Matches[1]).md ---`n" + [System.IO.File]::ReadAllText($planFile, [System.Text.Encoding]::UTF8)
        }
    }
    [Console]::Out.Write($out)
} else {
    [Console]::Out.Write("Chat folder: $rel (session.yaml, state.yaml). Once the chat's subject is clear, set its title with scripts/save-conversation.ps1 -Slug <title> (or /wrap-up). Save each approved plan as plan-<name>.md and update state.yaml after each step.")
}
