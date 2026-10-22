# test-place-harness.ps1: tests for scripts/place-harness.ps1 (build copy: build/scripts/place-harness.ps1).
# Builds a sandbox in the temporary folder, runs each case, deletes the sandbox, exits 1 on any failure.
# Locked files are held open from this test with [System.IO.File]::Open.
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File Building/harness-v2/tests/test-place-harness.ps1
# Run placed: powershell -NoProfile -ExecutionPolicy Bypass -File tests/test-place-harness.ps1

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'test-paths.ps1')
$placeScript = Join-Path (Split-Path -Parent $PSScriptRoot) 'build\scripts\place-harness.ps1'
if (-not (Test-Path -LiteralPath $placeScript)) { $placeScript = Join-Path $WorkspaceRoot 'scripts\place-harness.ps1' }
$sandbox = Join-Path $env:TEMP ('place-harness-test-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force $sandbox | Out-Null

$script:pass = 0
$script:fail = 0
$script:caseNumber = 0
$script:held = @()

function Report([string]$Name, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass++; Write-Host "PASS $Name $Detail" } else { $script:fail++; Write-Host "FAIL $Name $Detail" }
}

function Write-Text([string]$Path, [string]$Text) {
    New-Item -ItemType Directory -Force (Split-Path -Parent $Path) | Out-Null
    [System.IO.File]::WriteAllText($Path, $Text)
}

function New-Case([bool]$ExistingLive = $true) {
    # One sandbox case: a manifest folder with new files and a root with old live files. The manifest lists the guard first
    # and a library last, so the script has to reorder them.
    $script:caseNumber++
    $case = Join-Path $sandbox ("case$script:caseNumber")
    $manifestDir = Join-Path $case 'staged'
    $root = Join-Path $case 'root'
    New-Item -ItemType Directory -Force $manifestDir, $root | Out-Null
    $names = [ordered]@{
        'guard-pre.ps1'  = '.claude/hooks/guard-pre.ps1'
        'plan-approval.ps1' = '.claude/hooks/plan-approval.ps1'
        'guardrails.json' = '.claude/harness/guardrails.json'
        'guard-lib.ps1'  = '.claude/hooks/guard-lib.ps1'
        'chat-lib.ps1'   = '.claude/hooks/chat-lib.ps1'
    }
    $rows = @()
    foreach ($n in $names.Keys) {
        $to = $names[$n]
        Write-Text (Join-Path $manifestDir ('build/' + $to)) "new $n"
        if ($ExistingLive) { Write-Text (Join-Path $root $to) "old $n" }
        $rows += [ordered]@{ from = 'build/' + $to; to = $to }
    }
    $manifest = Join-Path $manifestDir 'manifest.json'
    [System.IO.File]::WriteAllText($manifest, (ConvertTo-Json -InputObject $rows))
    return [pscustomobject]@{ dir = $manifestDir; root = $root; manifest = $manifest }
}

function Invoke-Place($Case, [switch]$DryRun) {
    $global:LASTEXITCODE = 0
    if ($DryRun) { $out = & $placeScript -Manifest $Case.manifest -Root $Case.root -DryRun *>&1 | Out-String }
    else { $out = & $placeScript -Manifest $Case.manifest -Root $Case.root *>&1 | Out-String }
    $code = $LASTEXITCODE
    # The newest results file, not the first by name: an earlier run can leave an older one in the same folder.
    $resultsFile = Get-ChildItem -LiteralPath $Case.dir -Filter 'place-results-*.json' -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTimeUtc, Name -Descending | Select-Object -First 1
    $results = @()
    # The extra ForEach-Object unrolls the array that Windows PowerShell 5.1 returns as one object.
    if ($resultsFile) { $results = @(Get-Content -LiteralPath $resultsFile.FullName -Raw | ConvertFrom-Json | ForEach-Object { $_ }) }
    return [pscustomobject]@{ output = $out; code = $code; results = $results; resultsFile = $resultsFile }
}

function Hold-Open([string]$Path, [System.IO.FileShare]$Share) {
    $fs = [System.IO.File]::Open($Path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, $Share)
    $script:held += $fs
}

function Release-All {
    foreach ($fs in $script:held) { $fs.Dispose() }
    $script:held = @()
}

function Get-Status($Run, [string]$To) {
    $row = $Run.results | Where-Object { $_.to -eq $To } | Select-Object -First 1
    if ($row) { return [string]$row.status }
    return ''
}

function Get-Text([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return $null }
    return [System.IO.File]::ReadAllText($Path)
}

function Get-ScriptFunctionText([string[]]$Names) {
    # The source text of named functions in the place script, so a case can run them with a stand-in for one command.
    $parsed = [System.Management.Automation.Language.Parser]::ParseFile($placeScript, [ref]$null, [ref]$null)
    $found = $parsed.FindAll({ param($node) $node -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $Names -contains $node.Name }, $true)
    return (($found | ForEach-Object { $_.Extent.Text }) -join "`n")
}

function Invoke-CopyOne($Case, [string]$HashStandIn, [string]$Backup = '') {
    # Runs Copy-One from the place script on the chat-lib file of a case, with Get-FileHash replaced by the stand-in.
    $definitions = Get-ScriptFunctionText @('Get-FreeName', 'Test-IsIoError', 'Test-TargetInUse', 'Test-SourceReadable', 'Restore-OldCopy', 'Copy-One')
    $item = [pscustomobject]@{
        from = 'build/.claude/hooks/chat-lib.ps1'; to = '.claude/hooks/chat-lib.ps1'
        source = Join-Path $Case.dir 'build/.claude/hooks/chat-lib.ps1'; target = Join-Path $Case.root '.claude/hooks/chat-lib.ps1'; hash = ''; backup = $Backup
    }
    $status = & {
        Invoke-Expression $definitions
        Invoke-Expression $HashStandIn
        Copy-One $item
    }
    return [pscustomobject]@{ status = [string]($status | Select-Object -Last 1); item = $item }
}

try {
    # normal-placement-in-order-with-hashes-matching
    $c = New-Case
    $r = Invoke-Place $c
    $order = @($r.results | ForEach-Object { $_.to })
    $expected = @('.claude/hooks/guard-lib.ps1', '.claude/hooks/chat-lib.ps1', '.claude/hooks/plan-approval.ps1', '.claude/harness/guardrails.json', '.claude/hooks/guard-pre.ps1')
    $orderOk = ($order -join '|') -eq ($expected -join '|')
    # Libraries keep manifest order (guard-lib then chat-lib), other files next, guard last.
    $hashesOk = $true
    foreach ($row in $r.results) {
        $src = Join-Path $c.dir ('build/' + $row.to)
        $dst = Join-Path $c.root $row.to
        if ((Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash -ne (Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash -or $row.hash -ne (Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash) { $hashesOk = $false }
    }
    $allPlaced = (@($r.results | Where-Object { $_.status -eq 'placed' }).Count -eq 5)
    $lineOrderOk = $r.output.IndexOf('guard-lib.ps1') -lt $r.output.IndexOf('plan-approval.ps1') -and $r.output.IndexOf('plan-approval.ps1') -lt $r.output.IndexOf('guard-pre.ps1')
    Report 'normal-placement-in-order-with-hashes-matching' ($orderOk -and $hashesOk -and $allPlaced -and $lineOrderOk -and $r.code -eq 0) "(exit $($r.code))"

    # backups-exist-for-replaced-files
    $backupRoot = Join-Path $c.dir 'backup'
    $stampDir = Get-ChildItem -LiteralPath $backupRoot -Directory -ErrorAction SilentlyContinue | Select-Object -First 1
    $okBackup = $false
    if ($stampDir) {
        $okBackup = (Get-Text (Join-Path $stampDir.FullName '.claude/hooks/chat-lib.ps1')) -eq 'old chat-lib.ps1' -and
            (Get-Text (Join-Path $stampDir.FullName '.claude/hooks/guard-pre.ps1')) -eq 'old guard-pre.ps1' -and
            $stampDir.Name -match '^\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}$'
    }
    Report 'backups-exist-for-replaced-files' ([bool]$okBackup)

    # new-file-with-no-live-copy-is-placed-without-backup
    $c = New-Case $false
    $r = Invoke-Place $c
    Report 'new-files-are-placed-and-nothing-is-backed-up' ($r.code -eq 0 -and (Get-Text (Join-Path $c.root '.claude/hooks/guard-pre.ps1')) -eq 'new guard-pre.ps1' -and -not (Test-Path (Join-Path $c.dir 'backup')))

    # missing-source-copies-nothing
    $c = New-Case
    Remove-Item -LiteralPath (Join-Path $c.dir 'build/.claude/hooks/plan-approval.ps1') -Force
    $r = Invoke-Place $c
    $untouched = (Get-Text (Join-Path $c.root '.claude/hooks/chat-lib.ps1')) -eq 'old chat-lib.ps1' -and (Get-Text (Join-Path $c.root '.claude/hooks/guard-pre.ps1')) -eq 'old guard-pre.ps1' -and (Get-Text (Join-Path $c.root '.claude/hooks/guard-lib.ps1')) -eq 'old guard-lib.ps1'
    Report 'missing-source-copies-nothing' ($untouched -and $r.code -eq 1 -and $r.output -match 'plan-approval.ps1' -and $r.output -match 'missing' -and -not (Test-Path (Join-Path $c.dir 'backup')))

    # locked-library-is-renamed-then-copied
    $c = New-Case
    $lockedLib = Join-Path $c.root '.claude/hooks/chat-lib.ps1'
    Hold-Open $lockedLib ([System.IO.FileShare]::Read -bor [System.IO.FileShare]::Delete)
    try { $r = Invoke-Place $c } finally { Release-All }
    $aside = Get-Text ($lockedLib + '.locked-old')
    Report 'locked-library-is-renamed-then-copied' ((Get-Status $r '.claude/hooks/chat-lib.ps1') -eq 'placed after rename' -and (Get-Text $lockedLib) -eq 'new chat-lib.ps1' -and $aside -eq 'old chat-lib.ps1' -and (Get-Status $r '.claude/hooks/guard-pre.ps1') -eq 'placed' -and $r.code -eq 0 -and $r.output -match 'placed after rename')

    # second-rename-gets-a-number
    Write-Text $lockedLib 'old again'
    Hold-Open $lockedLib ([System.IO.FileShare]::Read -bor [System.IO.FileShare]::Delete)
    try { $r = Invoke-Place $c } finally { Release-All }
    Report 'second-rename-gets-a-number-and-keeps-the-first' ((Test-Path ($lockedLib + '.locked-old')) -and (Get-Text ($lockedLib + '.locked-old2')) -eq 'old again' -and (Get-Text ($lockedLib + '.locked-old')) -eq 'old chat-lib.ps1' -and (Get-Status $r '.claude/hooks/chat-lib.ps1') -eq 'placed after rename')

    # library-that-cannot-be-renamed-stops-the-guard
    $c = New-Case
    $lockedLib = Join-Path $c.root '.claude/hooks/chat-lib.ps1'
    Hold-Open $lockedLib ([System.IO.FileShare]::None)
    try { $r = Invoke-Place $c } finally { Release-All }
    Report 'library-that-cannot-be-renamed-stops-the-guard' ((Get-Status $r '.claude/hooks/chat-lib.ps1') -eq 'failed' -and (Get-Status $r '.claude/hooks/guard-pre.ps1') -eq 'skipped' -and (Get-Status $r '.claude/hooks/plan-approval.ps1') -eq 'skipped' -and
        (Get-Text (Join-Path $c.root '.claude/hooks/guard-pre.ps1')) -eq 'old guard-pre.ps1' -and $r.output -match 'library failed' -and $r.code -eq 1)

    # failed-other-file-still-skips-the-guard
    $c = New-Case
    $lockedOther = Join-Path $c.root '.claude/hooks/plan-approval.ps1'
    Hold-Open $lockedOther ([System.IO.FileShare]::None)
    try { $r = Invoke-Place $c } finally { Release-All }
    Report 'failed-other-file-still-skips-the-guard' ((Get-Status $r '.claude/hooks/plan-approval.ps1') -eq 'failed' -and (Get-Status $r '.claude/hooks/guard-pre.ps1') -eq 'skipped' -and (Get-Status $r '.claude/hooks/chat-lib.ps1') -eq 'placed' -and (Get-Status $r '.claude/harness/guardrails.json') -eq 'placed' -and
        (Get-Text (Join-Path $c.root '.claude/hooks/guard-pre.ps1')) -eq 'old guard-pre.ps1' -and $r.code -eq 1)

    # dry-run-writes-nothing
    $c = New-Case
    $r = Invoke-Place $c -DryRun
    $untouched = (Get-Text (Join-Path $c.root '.claude/hooks/chat-lib.ps1')) -eq 'old chat-lib.ps1' -and (Get-Text (Join-Path $c.root '.claude/hooks/guard-pre.ps1')) -eq 'old guard-pre.ps1'
    $files = @(Get-ChildItem -LiteralPath $c.dir -Recurse -File | Where-Object { $_.Name -like 'place-results-*' -or $_.FullName -like '*\backup\*' })
    Report 'dry-run-writes-nothing-and-prints-the-order' ($untouched -and $files.Count -eq 0 -and $r.code -eq 0 -and $r.output -match 'Dry run' -and $r.output.IndexOf('guard-lib.ps1') -lt $r.output.IndexOf('guard-pre.ps1'))

    # target-outside-root-is-refused
    $c = New-Case
    [System.IO.File]::WriteAllText($c.manifest, (ConvertTo-Json -InputObject @([ordered]@{ from = 'build/.claude/hooks/chat-lib.ps1'; to = '..\escaped.txt' })))
    $r = Invoke-Place $c
    Report 'target-outside-root-is-refused' ($r.code -eq 1 -and -not (Test-Path (Join-Path (Split-Path -Parent $c.root) 'escaped.txt')))

    # an-unreadable-source-never-renames-the-target
    $c = New-Case
    $lockedSource = Join-Path $c.dir 'build/.claude/hooks/chat-lib.ps1'
    $liveLib = Join-Path $c.root '.claude/hooks/chat-lib.ps1'
    Hold-Open $lockedSource ([System.IO.FileShare]::None)
    try { $r = Invoke-Place $c } finally { Release-All }
    $noAside = -not (Test-Path ($liveLib + '.locked-old'))
    Report 'unreadable-source-with-a-free-target-does-not-rename' ((Get-Status $r '.claude/hooks/chat-lib.ps1') -eq 'failed' -and $noAside -and (Get-Text $liveLib) -eq 'old chat-lib.ps1' -and $r.code -eq 1)
    $c = New-Case
    $lockedSource = Join-Path $c.dir 'build/.claude/hooks/chat-lib.ps1'
    $liveLib = Join-Path $c.root '.claude/hooks/chat-lib.ps1'
    Hold-Open $lockedSource ([System.IO.FileShare]::None)
    Hold-Open $liveLib ([System.IO.FileShare]::Read -bor [System.IO.FileShare]::Delete)
    try { $r = Invoke-Place $c } finally { Release-All }
    Report 'unreadable-source-with-a-target-in-use-does-not-rename' ((Get-Status $r '.claude/hooks/chat-lib.ps1') -eq 'failed' -and -not (Test-Path ($liveLib + '.locked-old')) -and (Get-Text $liveLib) -eq 'old chat-lib.ps1')

    # failed-copy-puts-the-old-file-back-and-keeps-the-bad-copy-aside
    $hashThrows = 'function Get-FileHash { param($LiteralPath, $Algorithm) throw ''hash step failed'' }'
    $hashDiffers = 'function Get-FileHash { param($LiteralPath, $Algorithm) [pscustomobject]@{ Hash = $LiteralPath } }'
    foreach ($case in @(@('hash-step-throws', $hashThrows), @('hash-mismatch', $hashDiffers))) {
        $c = New-Case
        $liveLib = Join-Path $c.root '.claude/hooks/chat-lib.ps1'
        Hold-Open $liveLib ([System.IO.FileShare]::Read -bor [System.IO.FileShare]::Delete)
        try { $run = Invoke-CopyOne $c $case[1] } finally { Release-All }
        $restored = (Get-Text $liveLib) -eq 'old chat-lib.ps1' -and (Get-Text ($liveLib + '.failed-new')) -eq 'new chat-lib.ps1' -and -not (Test-Path ($liveLib + '.locked-old'))
        Report ("$($case[0])-after-a-rename-restores-the-old-file") ($run.status -eq 'failed' -and $restored) "(status: $($run.status))"
    }
    # Without a rename the bad new copy is still moved aside, and nothing is deleted.
    $c = New-Case
    $liveLib = Join-Path $c.root '.claude/hooks/chat-lib.ps1'
    $run = Invoke-CopyOne $c $hashThrows
    Report 'hash-step-throws-without-a-rename-gives-failed-and-keeps-the-bad-copy-aside' ($run.status -eq 'failed' -and (Get-Text ($liveLib + '.failed-new')) -eq 'new chat-lib.ps1') "(status: $($run.status))"
    # Without a rename, the backup copy is put back so the library is never left missing.
    $c = New-Case
    $liveLib = Join-Path $c.root '.claude/hooks/chat-lib.ps1'
    $backupCopy = Join-Path $c.dir 'chat-lib-backup.ps1'
    Copy-Item -LiteralPath $liveLib -Destination $backupCopy
    $run = Invoke-CopyOne $c $hashDiffers $backupCopy
    Report 'hash-mismatch-without-a-rename-puts-the-backup-back' ($run.status -eq 'failed' -and (Get-Text $liveLib) -eq 'old chat-lib.ps1' -and (Get-Text ($liveLib + '.failed-new')) -eq 'new chat-lib.ps1') "(status: $($run.status))"

    # backups-and-results-are-never-overwritten
    $c = New-Case
    $sentinels = @()
    foreach ($offset in 0..3) {
        $s = (Get-Date).AddSeconds($offset).ToString('yyyy-MM-ddTHH-mm-ss')
        Write-Text (Join-Path $c.dir "backup/$s/.claude/hooks/chat-lib.ps1") 'sentinel backup'
        Write-Text (Join-Path $c.dir "place-results-$s.json") 'sentinel results'
        $sentinels += $s
    }
    $r = Invoke-Place $c
    $backupsKept = $true
    foreach ($s in $sentinels) { if ((Get-Text (Join-Path $c.dir "backup/$s/.claude/hooks/chat-lib.ps1")) -ne 'sentinel backup' -or (Get-Text (Join-Path $c.dir "place-results-$s.json")) -ne 'sentinel results') { $backupsKept = $false } }
    $newBackups = @(Get-ChildItem -LiteralPath (Join-Path $c.dir 'backup') -Directory | Where-Object { $_.Name -match '^\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}-\d+$' })
    $newBackupOk = ($newBackups.Count -eq 1) -and ((Get-Text (Join-Path $newBackups[0].FullName '.claude/hooks/chat-lib.ps1')) -eq 'old chat-lib.ps1')
    $newResults = @(Get-ChildItem -LiteralPath $c.dir -Filter 'place-results-*.json' -File | Where-Object { $_.Name -match '-\d+\.json$' -and $_.Name -match 'T\d{2}-\d{2}-\d{2}-\d+\.json$' })
    Report 'backup-folder-and-results-file-get-a-number-when-the-name-exists' ($backupsKept -and $newBackupOk -and $newResults.Count -eq 1 -and $r.results.Count -eq 5 -and $r.code -eq 0) "(backups $($newBackups.Count), results $($newResults.Count))"

    # backup-path-comes-from-the-cleaned-target
    $c = New-Case
    $rows = @([ordered]@{ from = 'build/.claude/hooks/chat-lib.ps1'; to = 'sub\..\.claude\hooks\chat-lib.ps1' })
    [System.IO.File]::WriteAllText($c.manifest, (ConvertTo-Json -InputObject $rows))
    $r = Invoke-Place $c
    $stampDir = Get-ChildItem -LiteralPath (Join-Path $c.dir 'backup') -Directory -ErrorAction SilentlyContinue | Select-Object -First 1
    $cleanBackup = $stampDir -and (Get-Text (Join-Path $stampDir.FullName '.claude/hooks/chat-lib.ps1')) -eq 'old chat-lib.ps1'
    Report 'backup-path-is-built-from-the-cleaned-target' ([bool]$cleanBackup -and $r.code -eq 0 -and (Get-Text (Join-Path $c.root '.claude/hooks/chat-lib.ps1')) -eq 'new chat-lib.ps1')

    # first-library-failure-skips-the-other-libraries
    $c = New-Case
    $firstLib = Join-Path $c.root '.claude/hooks/guard-lib.ps1'
    Hold-Open $firstLib ([System.IO.FileShare]::None)
    try { $r = Invoke-Place $c } finally { Release-All }
    Report 'first-library-failure-skips-the-other-libraries' ((Get-Status $r '.claude/hooks/guard-lib.ps1') -eq 'failed' -and (Get-Status $r '.claude/hooks/chat-lib.ps1') -eq 'skipped' -and (Get-Text (Join-Path $c.root '.claude/hooks/chat-lib.ps1')) -eq 'old chat-lib.ps1' -and (Get-Status $r '.claude/hooks/guard-pre.ps1') -eq 'skipped' -and $r.code -eq 1)

    # newest-results-file-is-the-one-read
    $c = New-Case
    $oldName = Join-Path $c.dir 'place-results-0000-00-00T00-00-00.json'
    [System.IO.File]::WriteAllText($oldName, '[]')
    (Get-Item -LiteralPath $oldName).LastWriteTime = (Get-Date).AddDays(-1)
    $r = Invoke-Place $c
    Report 'newest-results-file-is-the-one-read' ($r.results.Count -eq 5 -and $r.resultsFile.Name -ne 'place-results-0000-00-00T00-00-00.json')
}
finally {
    Release-All
    Remove-Item -LiteralPath $sandbox -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host "Passed $script:pass, failed $script:fail"
if ($script:fail -gt 0) { exit 1 }
exit 0
