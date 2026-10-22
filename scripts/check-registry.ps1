# check-registry.ps1: checks that workspace.yaml and the folder tree agree, so adding things later
# cannot silently break the map.
#
# Usage (from the workspace root):
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts/check-registry.ps1 [-Root <folder>] [-Quiet]
#
#   -Root    the workspace folder (default: the folder above scripts/)
#   -Quiet   print only the two summary lines
#
# Check one, missing paths. workspace.yaml is read line by line (no YAML library). How each section is treated:
#   meta                                   never checked (fields, not paths)
#   root_files, claude_dir, second_brain,
#   work, other_folders                    every key at two spaces is a path under -Root; the children of a
#                                          files: or contents: block (block or inline list) are names joined
#                                          to that folder. A key holding a comma is several paths.
#   commands                               each name is checked as .claude/commands/<name>.md
#   skills                                 not checked (names only; skills may live outside the workspace)
#   hooks                                  not checked (descriptions of wiring, not paths)
#   external                               keys are absolute paths outside the workspace, checked as written
#                                          (backslashes unescaped); in a key holding commas, the later names
#                                          sit in the folder of the first
#   Keys holding a glob (*) or a placeholder (<...> or a bracket note in parentheses) are skipped and counted.
#
# Check two, unlisted new files: git status lists files marked ?? or A; chats/, archive/, Building/ and
# tests/results are ignored. A file passes when its own path or any parent folder path is a key.
# When -Root is not the top of a git repository, check two is skipped.
#
# Exit code: 0 only when nothing is missing and nothing is unlisted; 1 otherwise; 2 when workspace.yaml cannot be read.

param(
    [string]$Root = (Split-Path -Parent $PSScriptRoot),
    [switch]$Quiet
)

$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$pathSections = @('root_files', 'claude_dir', 'second_brain', 'work', 'other_folders')

function Get-KeyText([string]$Line) {
    # The key of "key: value" or "\"quoted key\": value"; $null when the line holds no key.
    $m = [regex]::Match($Line, '^\s*(?:"([^"]*)"|([^:]+?))\s*:(?:\s|$)')
    if (-not $m.Success) { return $null }
    if ($m.Groups[1].Success) { return $m.Groups[1].Value }
    return $m.Groups[2].Value.Trim()
}

function Get-Indent([string]$Line) { return $Line.Length - $Line.TrimStart().Length }

function Split-Names([string]$Text) {
    return @($Text -split ',' | ForEach-Object { $_.Trim() } | Where-Object { $_ })
}

try {
    $Root = (Resolve-Path -LiteralPath $Root).Path
    $yamlPath = Join-Path $Root 'workspace.yaml'
    $lines = @(Get-Content -LiteralPath $yamlPath -Encoding UTF8)
    if ($lines.Count -eq 0) { throw 'empty' }
} catch {
    Write-Output "workspace.yaml cannot be read under ${Root}: $($_.Exception.Message)"
    exit 2
}

# Collected entries: Path (as written, relative or absolute), Kind (path, command, external).
$entries = New-Object System.Collections.ArrayList
$skipped = 0
$section = ''
$parent = $null          # the current two-space key, as a folder prefix
$blockIndent = -1        # indent of a files: or contents: block's children; -1 when not inside one
$inBlock = $false

function Add-Entry([string]$Name, [string]$Base, [string]$Kind) {
    if ($Name -match '[\*<>]' -or $Name -match '\(') { $script:skipped++; return }
    if ($Kind -eq 'external') {
        $full = $Name
    } elseif ($Base) {
        $full = ($Base.TrimEnd('/') + '/' + $Name)
    } else {
        $full = $Name
    }
    [void]$entries.Add([pscustomobject]@{ Path = $full; Kind = $Kind })
}

foreach ($raw in $lines) {
    $line = $raw.TrimEnd("`r")
    if ($line -match '^\s*(#|$)') { continue }
    $indent = Get-Indent $line

    if ($indent -eq 0) {
        $m = [regex]::Match($line, '^([A-Za-z_]+):')
        if ($m.Success) { $section = $m.Groups[1].Value; $parent = $null; $inBlock = $false; $blockIndent = -1 }
        continue
    }

    if ($section -eq 'commands') {
        if ($indent -eq 2) {
            $key = Get-KeyText $line
            if ($key) { Add-Entry ".claude/commands/$key.md" '' 'command' }
        }
        continue
    }

    $isExternal = ($section -eq 'external')
    if (-not ($isExternal -or ($pathSections -contains $section))) { continue }

    if ($indent -eq 2) {
        $inBlock = $false; $blockIndent = -1; $parent = $null
        $key = Get-KeyText $line
        if (-not $key) { continue }
        if ($isExternal) {
            $unescaped = $key -replace '\\\\', '\'
            $names = Split-Names $unescaped
            $baseDir = $null
            foreach ($n in $names) {
                if ($null -eq $baseDir) {
                    $baseDir = Split-Path -Parent $n
                    Add-Entry $n '' 'external'
                } else {
                    Add-Entry (Join-Path $baseDir $n) '' 'external'
                }
            }
        } else {
            foreach ($n in (Split-Names $key)) { Add-Entry $n '' 'path' }
            $parent = $key
        }
        continue
    }

    if ($isExternal -or -not $parent) { continue }

    if ($indent -eq 4) {
        $inBlock = $false; $blockIndent = -1
        $m = [regex]::Match($line, '^\s{4}(files|contents):\s*(.*)$')
        if (-not $m.Success) { continue }
        $rest = $m.Groups[2].Value.Trim()
        if ($rest.StartsWith('[')) {
            $inner = $rest.TrimStart('[').Split(']')[0]
            foreach ($n in (Split-Names $inner)) { Add-Entry $n $parent 'path' }
        } elseif ($rest -eq '' -or $rest.StartsWith('#')) {
            $inBlock = $true
        }
        continue
    }

    if ($inBlock) {
        if ($blockIndent -lt 0) { $blockIndent = $indent }
        if ($indent -eq $blockIndent) {
            $key = Get-KeyText $line
            if ($key) { foreach ($n in (Split-Names $key)) { Add-Entry $n $parent 'path' } }
        }
    }
}

# Check one: every distinct path must exist.
$seen = New-Object 'System.Collections.Generic.HashSet[string]' ([System.StringComparer]::OrdinalIgnoreCase)
$keys = New-Object 'System.Collections.Generic.HashSet[string]' ([System.StringComparer]::OrdinalIgnoreCase)
$missing = New-Object System.Collections.ArrayList
$checked = 0
foreach ($e in $entries) {
    $display = $e.Path -replace '\\', '/'
    $display = $display.TrimEnd('/')
    if (-not $seen.Add($e.Path)) { continue }
    if ($e.Kind -ne 'external') { [void]$keys.Add($display) }
    $checked++
    if ($e.Kind -eq 'external' -or $e.Path -match '^[A-Za-z]:') { $target = $e.Path } else { $target = Join-Path $Root $e.Path }
    if (-not (Test-Path -LiteralPath $target)) { [void]$missing.Add($e.Path) }
}

$out = New-Object System.Collections.ArrayList
[void]$out.Add("registry: $checked paths checked, $skipped skipped, $($missing.Count) missing")
if (-not $Quiet) {
    [void]$out.Add('missing:')
    foreach ($p in $missing) { [void]$out.Add("  - $p") }
}

# Check two: new files in git that the registry does not list.
$unlisted = New-Object System.Collections.ArrayList
$gitOk = $false
$newChecked = 0
try {
    $ErrorActionPreference = 'Continue'
    $top = & git -C $Root rev-parse --show-toplevel 2>$null
    $ErrorActionPreference = 'Stop'
    if ($LASTEXITCODE -eq 0 -and $top) {
        $topFull = (Resolve-Path -LiteralPath ([string]$top).Trim()).Path
        if ($topFull.TrimEnd('\') -ieq $Root.TrimEnd('\')) { $gitOk = $true }
    }
} catch { $ErrorActionPreference = 'Stop' }

if ($gitOk) {
    $ErrorActionPreference = 'Continue'
    $status = @(& git -C $Root status --porcelain --untracked-files=all 2>$null)
    $ErrorActionPreference = 'Stop'
    foreach ($s in $status) {
        if ($s.Length -lt 4) { continue }
        $mark = $s.Substring(0, 2)
        if (-not ($mark -eq '??' -or $mark[0] -eq 'A')) { continue }
        $p = $s.Substring(3)
        if ($p -match ' -> ') { $p = ($p -split ' -> ')[-1] }
        $p = $p.Trim()
        if ($p.StartsWith('"') -and $p.EndsWith('"')) { $p = $p.Substring(1, $p.Length - 2) }
        if ($p -match '^(chats|archive|Building)/' -or $p -match '^tests/results') { continue }
        $newChecked++
        $parts = $p.Split('/')
        $listed = $false
        for ($i = $parts.Count; $i -ge 1; $i--) {
            if ($keys.Contains(($parts[0..($i - 1)] -join '/'))) { $listed = $true; break }
        }
        if (-not $listed) { [void]$unlisted.Add($p) }
    }
    [void]$out.Add("new files: $newChecked checked, $($unlisted.Count) unlisted")
    if (-not $Quiet) {
        [void]$out.Add('unlisted:')
        foreach ($p in $unlisted) { [void]$out.Add("  - $p") }
    }
} else {
    [void]$out.Add('new files: skipped, not a git repository')
}

foreach ($l in $out) { Write-Output $l }
if ($missing.Count -eq 0 -and $unlisted.Count -eq 0) { exit 0 }
exit 1
