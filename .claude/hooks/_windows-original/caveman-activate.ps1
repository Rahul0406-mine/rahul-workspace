# caveman SessionStart hook (PowerShell port of E:\.claude\hooks\caveman-activate.js, 2026-10-09).
# Node is not installed on this PC, so the original .js hook cannot run.
# Prints the caveman ruleset (SKILL.md minus frontmatter) as session context.

$ErrorActionPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$skill = Join-Path $PSScriptRoot '..\skills\caveman\SKILL.md'
$body = ''
if (Test-Path $skill) {
    $raw = [System.IO.File]::ReadAllText($skill, [System.Text.Encoding]::UTF8)
    $body = [regex]::Replace($raw, '^---[\s\S]*?---\s*', '')
    $body = [regex]::Replace($body, '<!--[\s\S]*?-->\s*', '')
}
if (-not $body) {
    $body = 'Respond terse like smart caveman. All technical substance stay. Only fluff die. Off only: "stop caveman" / "normal mode".'
}

[Console]::Out.Write("CAVEMAN MODE ACTIVE, level: full`n`n" + $body)
