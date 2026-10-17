# chat-start.ps1: SessionStart hook (DEC-031).
# startup: create this chat's folder, session.yaml and state.yaml.
# compact / resume: print this chat's state.yaml and plan.md so they are injected into context.
# startup / clear: also print the recent wrapped chats and any chat that did work and never wrapped
# up, and move blank chat folders older than one day to archive/chats-empty/.

$ErrorActionPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

# The automatic idle wrap-up runs on a fork with its own session id; do nothing there.
if (Test-Headless) { exit 0 }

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
projects: []      # job-hunt, content-creation, workspace
scope:            # job-hunt, content-creation, workspace or off-scope; set as soon as the subject is clear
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
summary: []      # 3 to 5 lines: what this chat was about and where it ended; written by /wrap-up
checklist: []    # the current plan's steps: - step: <text> then status: todo | doing | done | dropped
done: []
next: []
open_questions: []
decisions: []     # DEC ids agreed in this chat
parked: []        # PARK ids raised in this chat
updated:          # real clock time from scripts/records.ps1 now
ended:            # written by scripts/records.ps1 wrapped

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
    $out = "Chat folder: $rel (session.yaml, state.yaml). Once the chat's subject is clear, set its title with scripts/save-conversation.ps1 -Slug <title> (or /wrap-up). Save each approved plan as plan-<name>.md and update state.yaml after each step."
    try {
        $logDir = Join-Path $env:USERPROFILE '.claude\projects\E--Workspace'
        $chats = @(Get-AllChats $logDir)
        $recent = @(Get-RecentChats $chats $sid)
        if ($recent.Count) {
            $out += "`n`nRecent chats (newest first; HANDOFF holds project state, these hold what each chat did):"
            foreach ($c in $recent) { $out += "`n" + ((Format-ChatLines $c) -join "`n") }
        }
        $open = @(Get-UnwrappedChats $chats $sid)
        if ($open.Count) {
            $out += "`n`n[unwrapped] These chats did work and never wrapped up. Tell Rahul in your first reply and wrap them only on his yes (see /wrap-up, wrapping another chat):"
            foreach ($c in $open) { $out += "`n" + ((Format-ChatLines $c) -join "`n") }
        }
        $moved = @(Move-EmptyChats $chats $sid)
        if ($moved.Count) { $out += "`n`nMoved $($moved.Count) empty chat folders to archive/chats-empty/." }
    } catch {}
    [Console]::Out.Write($out)
}
