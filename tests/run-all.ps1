# run-all.ps1: runs every harness test file in this folder and prints one total line per file and a grand total.
# Each file runs in this shell with & (no child console, no window); a file's PASS and FAIL lines are counted from its output.
# Exits 1 when any case fails, a file is missing, or a file exits with a non-zero code.
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File Building/harness-v2/tests/run-all.ps1
# Run placed: powershell -NoProfile -ExecutionPolicy Bypass -File tests/run-all.ps1

$ErrorActionPreference = 'Continue'
$here = $PSScriptRoot
$files = @(
    'test-guard-rules.ps1', 'test-plan-approval.ps1', 'test-permission-words.ps1', 'test-close-check.ps1', 'test-prohibited-cases.ps1', 'test-place-harness.ps1', 'test-worker-registry.ps1',
    'old-guard\test-guard-pre.ps1', 'old-guard\test-records-route.ps1', 'old-guard\test-worker-guard.ps1',
    'old-guard\test-worker-context-watch.ps1', 'old-guard\test-main-hooks.ps1', 'old-guard\test-backstop.ps1',
    'old-records\run-tests.ps1'
)
$totalPass = 0
$totalFail = 0
$missing = 0
foreach ($f in $files) {
    $path = Join-Path $here $f
    if (-not (Test-Path -LiteralPath $path)) { Write-Output "MISSING $f"; $missing++; continue }
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    $global:LASTEXITCODE = 0
    if ($f -like 'old-records*') {
        $sandbox = Join-Path $env:TEMP ('old-records-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
        $out = & $path -Sandbox $sandbox *>&1 | Out-String -Stream
    } else {
        $out = & $path *>&1 | Out-String -Stream
    }
    $code = $LASTEXITCODE
    $sw.Stop()
    # Case sensitive, so a summary line such as "Passed 16, failed 0" is not counted as a case.
    $pass = @($out | Where-Object { $_ -cmatch '^PASS\b' }).Count
    $failLines = @($out | Where-Object { $_ -cmatch '^FAIL\b' })
    # A file that stops early prints fewer PASS lines and no FAIL; its exit code is the only sign, so it counts as one failure.
    if ($code -ne 0 -and $failLines.Count -eq 0) { $failLines = @("FAIL $f exited with code $code and printed no FAIL line") }
    $totalPass += $pass
    $totalFail += $failLines.Count
    Write-Output ("{0} pass {1} fail {2} ({3} s)" -f $f, $pass, $failLines.Count, [Math]::Round($sw.Elapsed.TotalSeconds))
    foreach ($l in $failLines) { Write-Output "  $l" }
}
Write-Output "Total pass $totalPass fail $totalFail missing $missing"
if ($totalFail -gt 0 -or $missing -gt 0) { exit 1 }
exit 0
