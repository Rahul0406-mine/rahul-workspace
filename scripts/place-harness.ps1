# place-harness.ps1: places a set of built files onto their live paths in a safe order, so a locked live file can
# never leave the guard placed without its libraries. On 2026-10-21 chat-lib.ps1 was locked, the new guard-pre.ps1 was
# placed without its helper and blocked every write until the file was copied by hand.
#
# What it does:
#   1. Reads a manifest (a JSON array of objects {from, to}). from is relative to the folder that holds the manifest,
#      to is relative to -Root.
#   2. Checks that every from file exists. If any is missing it lists them and copies nothing.
#   3. Backs up every existing target into <manifest folder>/backup/<yyyy-MM-ddTHH-mm-ss>/<to path> (a number is added to
#      the folder name when it exists; a backup is never overwritten).
#   4. Copies in this order: the libraries (chat-lib.ps1, guard-lib.ps1, context-watch-lib.ps1), then every other file,
#      then guard-pre.ps1 last. When a target is in use (the copy fails with an IOException and the target cannot be opened
#      for writing), it is renamed to <name>.locked-old (a number is added when that name exists) and the copy is tried
#      again. Then the SHA256 of source and target are compared. After a failed second copy, a failed hash step or a hash
#      mismatch, the bad new copy is renamed to <name>.failed-new and the .locked-old file (or, with no rename, the backup copy) is put back at the target name.
#   5. If a library fails, the other libraries and every file after them are skipped, guard-pre.ps1 included. If any other file fails,
#      guard-pre.ps1 is still skipped: the guard goes last and only onto a complete set.
#   6. Prints one line per file (placed, placed after rename, failed, skipped) and writes
#      <manifest folder>/place-results-<time>.json with from, to, status and hash.
#   Nothing is ever deleted, including .locked-old files. -DryRun prints the order and checks only; it writes nothing.
#
# Usage (from the workspace root):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts/place-harness.ps1 -Manifest <manifest.json> [-Root <folder>] [-DryRun]
#
# Exit code: 0 when every file was placed, 1 otherwise. No new windows are started.

param(
    [Parameter(Mandatory = $true)][string]$Manifest,
    [string]$Root = 'E:\Workspace',
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'

$libraryNames = @('chat-lib.ps1', 'guard-lib.ps1', 'context-watch-lib.ps1')
$guardName = 'guard-pre.ps1'

$manifestPath = (Resolve-Path -LiteralPath $Manifest).Path
$manifestDir = Split-Path -Parent $manifestPath
$rootFull = [System.IO.Path]::GetFullPath($Root).TrimEnd('\')
$stamp = Get-Date -Format 'yyyy-MM-ddTHH-mm-ss'

# The extra ForEach-Object unrolls the array that Windows PowerShell 5.1 returns as one object.
$entries = @(Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json | ForEach-Object { $_ })
$items = @()
foreach ($e in $entries) {
    $items += [pscustomobject]@{
        from      = [string]$e.from
        to        = [string]$e.to
        source    = [System.IO.Path]::GetFullPath((Join-Path $manifestDir ([string]$e.from)))
        target    = [System.IO.Path]::GetFullPath((Join-Path $rootFull ([string]$e.to)))
        name      = [System.IO.Path]::GetFileName([string]$e.to)
        status    = ''
        hash      = ''
        backup    = ''
    }
}

# Order: libraries, other files, guard last. Within each group the manifest order is kept.
$libraries = @($items | Where-Object { $libraryNames -contains $_.name })
$guards = @($items | Where-Object { $_.name -eq $guardName })
$others = @($items | Where-Object { ($libraryNames -notcontains $_.name) -and $_.name -ne $guardName })
$ordered = @($libraries) + @($others) + @($guards)

function Get-FreeName([string]$Base, [string]$Ending = '', [string]$Joiner = '') {
    # Base plus ending, or base plus joiner plus a number plus ending when that name exists. Nothing is ever overwritten.
    $candidate = $Base + $Ending
    $k = 1
    while (Test-Path -LiteralPath $candidate) { $k++; $candidate = $Base + $Joiner + $k + $Ending }
    return $candidate
}

function Write-Results {
    if ($DryRun) { return }
    $rows = @($ordered | ForEach-Object { [ordered]@{ from = $_.from; to = $_.to; status = $_.status; hash = $_.hash } })
    # Results from an earlier run in the same second are kept: a number is added to the name.
    $path = Get-FreeName (Join-Path $manifestDir "place-results-$stamp") '.json' '-'
    [System.IO.File]::WriteAllText($path, (ConvertTo-Json -InputObject $rows -Depth 4), (New-Object System.Text.UTF8Encoding $false))
}

# A target outside -Root is refused before anything is copied.
$outside = @($ordered | Where-Object { -not $_.target.StartsWith($rootFull + '\', [System.StringComparison]::OrdinalIgnoreCase) })
if ($outside.Count -gt 0) {
    Write-Output 'STOP: these targets are outside the root, nothing was copied:'
    foreach ($o in $outside) { Write-Output "  $($o.to)" }
    exit 1
}

# Every source must exist before anything is copied.
$missing = @($ordered | Where-Object { -not (Test-Path -LiteralPath $_.source -PathType Leaf) })
if ($missing.Count -gt 0) {
    Write-Output 'STOP: these source files are missing, nothing was copied:'
    foreach ($m in $missing) {
        Write-Output "  $($m.from)"
        $m.status = 'skipped'
    }
    foreach ($i in $ordered) { if (-not $i.status) { $i.status = 'skipped' } }
    Write-Results
    exit 1
}

if ($DryRun) {
    Write-Output "Dry run: root $rootFull, nothing is written. Order:"
    $n = 0
    foreach ($i in $ordered) {
        $n++
        $exists = Test-Path -LiteralPath $i.target -PathType Leaf
        $note = if ($exists) { 'replaces an existing file' } else { 'new file' }
        Write-Output ("  {0}. {1} -> {2} ({3})" -f $n, $i.from, $i.to, $note)
    }
    Write-Output 'Dry run: every source file exists.'
    exit 0
}

# Back up every existing target before the first copy.
# A backup folder from an earlier run in the same second is never reused: a number is added to the name.
$backupDir = Get-FreeName (Join-Path $manifestDir (Join-Path 'backup' $stamp)) '' '-'
$backupFull = [System.IO.Path]::GetFullPath($backupDir).TrimEnd('\')
foreach ($i in $ordered) {
    if (Test-Path -LiteralPath $i.target -PathType Leaf) {
        # The backup path is built from the cleaned target path relative to the root, and must stay inside the backup folder.
        $relative = $i.target.Substring($rootFull.Length + 1)
        $dest = [System.IO.Path]::GetFullPath((Join-Path $backupFull $relative))
        if (-not $dest.StartsWith($backupFull + '\', [System.StringComparison]::OrdinalIgnoreCase)) {
            Write-Output "STOP: the backup path for $($i.to) is outside the backup folder, nothing was copied."
            foreach ($x in $ordered) { $x.status = 'skipped' }
            Write-Results
            exit 1
        }
        New-Item -ItemType Directory -Force (Split-Path -Parent $dest) | Out-Null
        try {
            # No -Force: an existing backup file is never overwritten.
            Copy-Item -LiteralPath $i.target -Destination $dest -ErrorAction Stop
            $i.backup = $dest
        }
        catch {
            # A file held with no sharing cannot be read. The copy step then fails or renames it, so the old content is never lost.
            Write-Output ("warning: no backup possible for {0} (in use)" -f $i.to)
        }
    }
}

function Test-IsIoError($ErrorRecord) {
    # True when the error is an IOException (a sharing violation is one), not a missing file or folder.
    $ex = $ErrorRecord.Exception
    while ($ex) {
        if ($ex -is [System.IO.FileNotFoundException] -or $ex -is [System.IO.DirectoryNotFoundException] -or $ex -is [System.IO.PathTooLongException]) { return $false }
        if ($ex -is [System.IO.IOException]) { return $true }
        $ex = $ex.InnerException
    }
    return $false
}

function Test-TargetInUse([string]$Path) {
    # True when the target exists and cannot be opened for writing because another process holds it (IOException).
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { return $false }
    try {
        $fs = [System.IO.File]::Open($Path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Write, [System.IO.FileShare]::ReadWrite)
        $fs.Dispose()
        return $false
    }
    catch [System.IO.IOException] { return $true }
    catch { return $false }
}

function Test-SourceReadable([string]$Path) {
    try {
        $fs = [System.IO.File]::Open($Path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::ReadWrite)
        $fs.Dispose()
        return $true
    }
    catch { return $false }
}

function Restore-OldCopy($Item, [string]$Aside) {
    # After a failed second copy or a hash mismatch: the bad new copy is renamed to <name>.failed-new and the
    # <name>.locked-old file is moved back to the target name. Nothing is deleted.
    try {
        if (Test-Path -LiteralPath $Item.target) {
            Move-Item -LiteralPath $Item.target -Destination (Get-FreeName ($Item.target + '.failed-new')) -ErrorAction Stop
        }
        if ($Aside) { Move-Item -LiteralPath $Aside -Destination $Item.target -ErrorAction Stop }
        # With no rename the old file was overwritten; its backup copy is put back so the target is never left missing.
        elseif ($Item.backup -and (Test-Path -LiteralPath $Item.backup)) { Copy-Item -LiteralPath $Item.backup -Destination $Item.target -ErrorAction Stop }
    }
    catch {
        Write-Output ("warning: could not restore the old file for {0}: {1}" -f $Item.to, $_.Exception.Message)
    }
}

function Copy-One($Item) {
    # Returns 'placed', 'placed after rename' or 'failed'; sets the hash when the copy matches.
    New-Item -ItemType Directory -Force (Split-Path -Parent $Item.target) | Out-Null
    $aside = $null
    try {
        Copy-Item -LiteralPath $Item.source -Destination $Item.target -Force -ErrorAction Stop
    }
    catch {
        $firstError = $_
        # Rename only when the target is in use: the copy failed with an IOException and the target cannot be opened for
        # writing. An unreadable source or any other error leaves the target as it is.
        if (-not (Test-IsIoError $firstError)) { return 'failed' }
        if (-not (Test-SourceReadable $Item.source)) { return 'failed' }
        if (-not (Test-TargetInUse $Item.target)) { return 'failed' }
        try {
            $aside = Get-FreeName ($Item.target + '.locked-old')
            Move-Item -LiteralPath $Item.target -Destination $aside -ErrorAction Stop
        }
        catch {
            return 'failed'
        }
        try {
            Copy-Item -LiteralPath $Item.source -Destination $Item.target -Force -ErrorAction Stop
        }
        catch {
            Restore-OldCopy $Item $aside
            return 'failed'
        }
    }
    try {
        $sourceHash = (Get-FileHash -LiteralPath $Item.source -Algorithm SHA256).Hash
        $targetHash = (Get-FileHash -LiteralPath $Item.target -Algorithm SHA256).Hash
    }
    catch {
        Restore-OldCopy $Item $aside
        return 'failed'
    }
    if ($sourceHash -ne $targetHash) {
        Restore-OldCopy $Item $aside
        return 'failed'
    }
    $Item.hash = $targetHash
    if ($aside) { return 'placed after rename' }
    return 'placed'
}

$libraryFailed = $false
$otherFailed = $false

foreach ($i in $libraries) {
    if ($libraryFailed) { $i.status = 'skipped'; Write-Output ("skipped: {0} (a library failed)" -f $i.to); continue }
    $i.status = Copy-One $i
    if ($i.status -eq 'failed') { $libraryFailed = $true }
    Write-Output ("{0}: {1}" -f $i.status, $i.to)
}

foreach ($i in $others) {
    if ($libraryFailed) { $i.status = 'skipped'; Write-Output ("skipped: {0} (a library failed)" -f $i.to); continue }
    $i.status = Copy-One $i
    if ($i.status -eq 'failed') { $otherFailed = $true }
    Write-Output ("{0}: {1}" -f $i.status, $i.to)
}

foreach ($i in $guards) {
    if ($libraryFailed) { $i.status = 'skipped'; Write-Output ("skipped: {0} (a library failed, the guard was not placed)" -f $i.to); continue }
    if ($otherFailed) { $i.status = 'skipped'; Write-Output ("skipped: {0} (another file failed, the guard was not placed)" -f $i.to); continue }
    $i.status = Copy-One $i
    Write-Output ("{0}: {1}" -f $i.status, $i.to)
}

Write-Results

if ($libraryFailed) { Write-Output 'STOPPED: a library failed. The guard and the other files were not placed.' }
elseif ($otherFailed) { Write-Output 'STOPPED: a file failed. The guard was not placed.' }

$bad = @($ordered | Where-Object { $_.status -eq 'failed' -or $_.status -eq 'skipped' })
if ($bad.Count -gt 0) { exit 1 }
exit 0
