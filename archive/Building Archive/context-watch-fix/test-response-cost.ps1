# test-response-cost.ps1: tests for Get-ResponseCost in the built context-watch-lib.ps1.
# Run inside the current shell: & Building/context-watch-fix/test-response-cost.ps1

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'context-watch-lib.ps1')
$pass = 0; $fail = 0
function Check([string]$Name, [bool]$Ok, [string]$Detail) {
    if ($Ok) { $script:pass++; Write-Output "PASS $Name $Detail" } else { $script:fail++; Write-Output "FAIL $Name $Detail" }
}
function Call($Tool, $Response) { return [pscustomobject]@{ tool_name = $Tool; tool_response = $Response } }

$bigFile = ('x' * 120) * 400   # about 48K characters, the size of guard-lib.ps1
$edit = Call 'Edit' ([pscustomobject]@{ filePath = 'a.ps1'; oldString = 'a'; newString = 'b'; originalFile = $bigFile; structuredPatch = @(); userModified = $false; replaceAll = $false })
$c = Get-ResponseCost $edit; Check 'edit-of-large-file-costs-little' ($c -le 100) "($c)"

$write = Call 'Write' ([pscustomobject]@{ type = 'update'; filePath = 'a.ps1'; content = $bigFile; originalFile = $bigFile; structuredPatch = @() })
$c = Get-ResponseCost $write; Check 'write-of-large-file-costs-little' ($c -le 100) "($c)"

$read = Call 'Read' ([pscustomobject]@{ type = 'text'; file = [pscustomobject]@{ filePath = 'a.ps1'; content = ('y' * 4000); numLines = 50; startLine = 1; totalLines = 50 } })
$c = Get-ResponseCost $read; Check 'read-counts-its-content' ($c -ge 1000 -and $c -le 1100) "($c)"

$bash = Call 'Bash' ([pscustomobject]@{ stdout = ('z' * 800); stderr = ''; interrupted = $false })
$c = Get-ResponseCost $bash; Check 'shell-counts-its-output' ($c -ge 200 -and $c -le 260) "($c)"

$grep = Call 'Grep' ([pscustomobject]@{ mode = 'content'; numFiles = 1; filenames = @('a.ps1'); content = ('q' * 400) })
$c = Get-ResponseCost $grep; Check 'grep-counts-its-content' ($c -ge 100 -and $c -le 160) "($c)"

$other = Call 'WebFetch' ([pscustomobject]@{ result = ('w' * 2000) })
$c = Get-ResponseCost $other; Check 'unknown-tool-counts-the-whole-response' ($c -ge 500) "($c)"

$none = Call 'Read' $null
$c = Get-ResponseCost $none; Check 'no-response-costs-nothing' ($c -eq 0) "($c)"

Write-Output "Passed $pass, failed $fail"
