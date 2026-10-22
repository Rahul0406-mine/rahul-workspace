# test-paths.ps1: finds the workspace and the harness under test, so a test file never holds a fixed path.
# Dot-sourced by every test file that needs a path. It uses the folder of this file ($PSScriptRoot of test-paths.ps1 itself), which is the tests folder.
# Sets WorkspaceRoot (nearest folder above the tests folder that holds CLAUDE.md and a .claude folder), HarnessUnderTest (the .claude folder whose hooks are tested),
# LiveHooks (WorkspaceRoot\.claude\hooks) and TestingBuild (true when the build is under test, false when the live .claude is).
# Run from Building/harness-v2/tests the build is tested; placed in tests/ at the workspace root the live .claude is tested.
# Not run by itself.

$WorkspaceRoot = $null
$walk = Split-Path -Parent $PSScriptRoot
while ($walk) {
    if ((Test-Path -LiteralPath (Join-Path $walk 'CLAUDE.md')) -and (Test-Path -LiteralPath (Join-Path $walk '.claude') -PathType Container)) { $WorkspaceRoot = $walk; break }
    $walk = Split-Path -Parent $walk
}
if (-not $WorkspaceRoot) { throw "test-paths.ps1: no folder above $PSScriptRoot holds CLAUDE.md and a .claude folder." }
$LiveHooks = Join-Path $WorkspaceRoot '.claude\hooks'
$buildClaude = Join-Path (Split-Path -Parent $PSScriptRoot) 'build\.claude'
if (Test-Path -LiteralPath (Join-Path $buildClaude 'hooks\guard-pre.ps1')) {
    $HarnessUnderTest = $buildClaude
    $TestingBuild = $true
} else {
    $HarnessUnderTest = Join-Path $WorkspaceRoot '.claude'
    $TestingBuild = $false
}
Write-Output "Harness under test: $HarnessUnderTest"
