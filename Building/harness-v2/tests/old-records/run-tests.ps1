# run-tests.ps1: sandbox tests for the records lock, the guard and release hooks, the chat sweep,
# the recent list and the transcript newline fix. Never touches the live workspace: it copies the
# live hooks and scripts, with the built hooks and the built guardrails.json over them, into a fresh
# sandbox folder with fake chats and records. The sandbox is deleted at the end.
#
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File Building/harness-v2/tests/old-records/run-tests.ps1 [-Sandbox <folder under the temporary folder>]
# Run placed: powershell -NoProfile -ExecutionPolicy Bypass -File tests/old-records/run-tests.ps1 [-Sandbox <folder under the temporary folder>]
# Placed (no build next to the tests) the live hooks and the live guardrails.json are copied with no overlay.

param([string]$Sandbox = (Join-Path $env:TEMP ('records-sandbox-' + [guid]::NewGuid().ToString('N').Substring(0, 8))))

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot '..\test-paths.ps1')
$workspaceRoot = $WorkspaceRoot
if (-not $Sandbox.StartsWith($env:TEMP, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'The sandbox must be under the temporary folder.' }
if (Test-Path $Sandbox) { Remove-Item -Recurse -Force $Sandbox }
New-Item -ItemType Directory -Force "$Sandbox\.claude\hooks", "$Sandbox\.claude\harness", "$Sandbox\scripts", "$Sandbox\chats", "$Sandbox\logs" | Out-Null
# Live hooks first, then the built hooks over them, then the built rule data.
Copy-Item "$workspaceRoot\.claude\hooks\*.ps1" "$Sandbox\.claude\hooks\"
if ($TestingBuild) { Copy-Item "$HarnessUnderTest\hooks\*.ps1" "$Sandbox\.claude\hooks\" -Force }
Copy-Item "$HarnessUnderTest\harness\guardrails.json" "$Sandbox\.claude\harness\" -Force
Copy-Item "$workspaceRoot\scripts\*.ps1" "$Sandbox\scripts\"
# Fake chats are dated before the live cutover, so the sandbox moves it back.
$lib = "$Sandbox\.claude\hooks\chat-lib.ps1"
[System.IO.File]::WriteAllText($lib, ([System.IO.File]::ReadAllText($lib) -replace "\`$SweepSince = \[datetime\]'[^']+'", "`$SweepSince = [datetime]'2026-01-01T00:00:00'"))
$utf8 = New-Object System.Text.UTF8Encoding $false
function W($p, $t) { [System.IO.File]::WriteAllText($p, $t, $utf8) }

W "$Sandbox\decisions.jsonl" "{`"id`": `"DEC-108`", `"date`": `"2026-10-16`", `"decision`": `"old`"}`n"
W "$Sandbox\parked.jsonl" "{`"id`": `"PARK-038`", `"idea`": `"old`"}"
W "$Sandbox\HANDOFF.md" "---`ncreated: 2026-08-02T17:11`nupdated: 2026-10-16T06:40`n---`n# HANDOFF`n"

$records = "$Sandbox\scripts\records.ps1"
$guard = "$Sandbox\.claude\hooks\guard-pre.ps1"
$release = "$Sandbox\.claude\hooks\records-release.ps1"
$lockFile = "$Sandbox\chats\.records.lock"
$A = '11111111-aaaa-4aaa-8aaa-111111111111'
$B = '22222222-bbbb-4bbb-8bbb-222222222222'
$env:IDLE_WRAPUP_SESSION = $null; $env:IDLE_WRAPUP_RUNNING = $null

$script:pass = 0; $script:fail = 0
function Check([string]$Name, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass++; Write-Output "PASS  $Name" } else { $script:fail++; Write-Output "FAIL  $Name $Detail" }
}
function Start-Hidden([string]$Arguments, [string]$StdinText = $null) {
    # Starts a child powershell with no window; returns the process (output redirected). Standard input is sent as UTF-8 bytes when given:
    # the bytes go through a file and the command shell pipe, because the redirected input writer of the process adds a byte order mark.
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = 'powershell'
    $psi.Arguments = "-NoProfile -ExecutionPolicy Bypass $Arguments"
    $stdinFile = $null
    if ($StdinText) {
        $stdinFile = Join-Path $env:TEMP ('records-stdin-' + [guid]::NewGuid().ToString('N') + '.txt')
        [System.IO.File]::WriteAllBytes($stdinFile, $utf8.GetBytes($StdinText))
        $psi.FileName = 'cmd.exe'
        $psi.Arguments = "/c type `"$stdinFile`" | powershell -NoProfile -ExecutionPolicy Bypass $Arguments"
    }
    $psi.RedirectStandardInput = $true
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $psi.UseShellExecute = $false
    $psi.CreateNoWindow = $true
    $p = [System.Diagnostics.Process]::Start($psi)
    $p | Add-Member -NotePropertyName OutTask -NotePropertyValue $p.StandardOutput.ReadToEndAsync()
    $p | Add-Member -NotePropertyName ErrTask -NotePropertyValue $p.StandardError.ReadToEndAsync()
    $p.StandardInput.Close()
    if ($stdinFile) { $p | Add-Member -NotePropertyName StdinFile -NotePropertyValue $stdinFile }
    return $p
}
function Wait-Hidden($p) {
    $p.WaitForExit()
    if ($p.StdinFile) { Remove-Item -LiteralPath $p.StdinFile -Force -ErrorAction SilentlyContinue }
    return [pscustomobject]@{ code = $p.ExitCode; out = (([string]$p.OutTask.Result + [string]$p.ErrTask.Result).Trim()) }
}
function Rec([string[]]$ArgList, [string]$StdinText = $null) {
    $quoted = ($ArgList | ForEach-Object { if ($_ -match '\s') { '"' + $_ + '"' } else { $_ } }) -join ' '
    return (Wait-Hidden (Start-Hidden "-File `"$records`" $quoted" $StdinText))
}
function Hook([string]$Path, $Object) {
    $json = $Object | ConvertTo-Json -Compress -Depth 5
    return (Wait-Hidden (Start-Hidden "-File `"$Path`"" $json))
}
function Test-Denied($Result) {
    # A deny is exit code 2, or exit code 0 with a JSON deny on stdout (copied from old-guard/test-lib.ps1).
    if ($Result.code -eq 2) { return $true }
    return ($Result.code -eq 0 -and $Result.out -match '"hookSpecificOutput"' -and $Result.out -match '"permissionDecision"\s*:\s*"deny"')
}

# ---- Lock ----
$r = Rec @('lock', '-SessionId', $A, '-Wait', '0'); Check 'lock: first chat takes it' ($r.code -eq 0) $r.out
$r = Rec @('lock', '-SessionId', $B, '-Wait', '0'); Check 'lock: second chat is refused' ($r.code -ne 0) $r.out
$r = Rec @('lock', '-SessionId', $A, '-Wait', '0'); Check 'lock: same chat can take it again' ($r.code -eq 0) $r.out
$r = Rec @('add-decision', '-SessionId', $B); Check 'add-decision without the lock is refused' ($r.code -ne 0) $r.out
$l = Get-Content $lockFile -Raw | ConvertFrom-Json
W $lockFile (([ordered]@{ session_id = $l.session_id; chat = ''; time = (Get-Date).AddMinutes(-21).ToString('o') }) | ConvertTo-Json -Compress)
$r = Rec @('lock', '-SessionId', $B, '-Wait', '0'); Check 'lock: a 21 minute old lock is taken over' ($r.code -eq 0) $r.out
$r = Rec @('unlock', '-SessionId', $A); Check 'unlock: another chat cannot free it' (Test-Path $lockFile) $r.out
$r = Rec @('unlock', '-SessionId', $B); Check 'unlock: holder frees it' (-not (Test-Path $lockFile)) $r.out

# ---- Parallel ids ----
W "$Sandbox\d.json" '{"topic": "test", "decision": "parallel", "why": "test"}'
$procs = @()
for ($i = 0; $i -lt 10; $i++) {
    $sid = ('{0:D8}-cccc-4ccc-8ccc-{0:D12}' -f ($i + 100))
    $cmd = "& '$records' lock -SessionId $sid -Wait 120; & '$records' add-decision -SessionId $sid -File '$Sandbox\d.json'; & '$records' unlock -SessionId $sid"
    $procs += Start-Hidden "-Command `"$($cmd -replace '"', '\"')`""
}
$procs | ForEach-Object { $_.WaitForExit(180000) | Out-Null }
$lines = @([System.IO.File]::ReadAllLines("$Sandbox\decisions.jsonl") | Where-Object { $_.Trim() })
$ids = @($lines | ForEach-Object { ($_ | ConvertFrom-Json).id })
$expect = 109..118 | ForEach-Object { "DEC-$_" }
Check 'parallel: 10 calls add 10 lines' ($lines.Count -eq 11) "lines=$($lines.Count)"
Check 'parallel: ids unique and in order' ((($ids | Select-Object -Skip 1) -join ',') -eq ($expect -join ',')) ($ids -join ',')
Check 'parallel: id is the first key, date added' ($lines[1] -match '^\{"id": "DEC-109", "date": "\d{4}-\d{2}-\d{2}", "topic"') $lines[1]
$null = Rec @('lock', '-SessionId', $A)
$r = Rec @('add-parked', '-SessionId', $A) '{"idea": "x", "status": "parked"}'
Check 'add-parked from stdin, joins a file without a final newline' ($r.out -eq 'PARK-039' -and @(Get-Content "$Sandbox\parked.jsonl").Count -eq 2) $r.out
$r = Rec @('stamp-handoff', '-SessionId', $A)
Check 'stamp-handoff sets updated to the clock' ((Get-Content "$Sandbox\HANDOFF.md" -Raw) -match ('updated: ' + (Get-Date).ToString('yyyy-MM-ddTHH'))) $r.out
$null = Rec @('unlock', '-SessionId', $A)

# ---- Guard ----
# Expected change: a write to HANDOFF.md needs a chat scope (guardrail-matrix.yaml, GUARD-20) and a write into Building/ needs an approved plan (GUARD-15),
# so the two chats of the guard cases hold a scope and a plan-approved file; the cases then test the same lock behavior as before.
foreach ($pair in @(@($A, 'guard-a'), @($B, 'guard-b'))) {
    $gd = "$Sandbox\chats\2026-10-16-$($pair[1])"; New-Item -ItemType Directory -Force $gd | Out-Null
    W "$gd\session.yaml" "id: $($pair[0])`nstarted: $((Get-Date).AddMinutes(-1).ToString('yyyy-MM-ddTHH:mm:ss'))`ntitle: $($pair[1])`nscope: workspace`nstatus: open`n"
    W "$gd\plan-approved" "{`"plan`":`"sandbox`",`"approved_by`":`"Rahul typed plan approved`"}`n"
}
$edit = @{ session_id = $A; tool_name = 'Edit'; tool_input = @{ file_path = "$Sandbox\HANDOFF.md" } }
$r = Hook $guard $edit; Check 'guard: Edit of HANDOFF without the lock is blocked' (Test-Denied $r) $r.out
$null = Rec @('lock', '-SessionId', $A)
$r = Hook $guard $edit; Check 'guard: Edit of HANDOFF with the lock passes' (-not (Test-Denied $r)) $r.out
$editB = @{ session_id = $B; tool_name = 'Write'; tool_input = @{ file_path = "$Sandbox\decisions.jsonl" } }
$r = Hook $guard $editB; Check 'guard: another chat is blocked while the lock is held' (Test-Denied $r) $r.out
$null = Rec @('unlock', '-SessionId', $A)
foreach ($c in @(
    @('cat HANDOFF.md', 0), @('cat HANDOFF.md 2>/dev/null | head', 0), @('grep DEC decisions.jsonl 2>&1', 0),
    @('echo x >> decisions.jsonl', 2), @("sed -i 's/a/b/' HANDOFF.md", 2), @('Add-Content parked.jsonl "x"', 2),
    @('cp Building/parallel-wrap-up/HANDOFF.md Building/x/HANDOFF.md', 0), @('python -c "open(''workspace.yaml'',''w'')"', 2),
    @('cat archive/records/decisions-archive.jsonl > /tmp/x', 0)
)) {
    $r = Hook $guard @{ session_id = $A; tool_name = 'Bash'; tool_input = @{ command = $c[0] } }
    Check "guard: shell '$($c[0])' gives $($c[1])" ((Test-Denied $r) -eq ($c[1] -eq 2)) $r.out
}
$r = Hook $guard @{ session_id = $A; tool_name = 'Edit'; tool_input = @{ file_path = "$Sandbox\Building\x\HANDOFF.md" } }
Check 'guard: Edit of a staged copy passes' (-not (Test-Denied $r)) $r.out
$env:IDLE_WRAPUP_SESSION = $B
$null = Rec @('lock', '-SessionId', $B)
$r = Hook $guard @{ session_id = 'fork-id'; tool_name = 'Edit'; tool_input = @{ file_path = "$Sandbox\HANDOFF.md" } }
Check 'guard: the idle run acts for the chat it wraps' (-not (Test-Denied $r)) $r.out
$env:IDLE_WRAPUP_SESSION = $null

# ---- Release ----
$r = Hook $release @{ session_id = $A }; Check 'release: another chat does not free the lock' (Test-Path $lockFile) $r.out
$r = Hook $release @{ session_id = $B }; Check 'release: the holder is freed at the end of its reply' (-not (Test-Path $lockFile)) $r.out

# ---- Fake chats for sweep and recent ----
function Chat([string]$Name, [string]$Id, [string]$Started, [string]$SessionExtra, [string]$State, [string]$LastChange) {
    $d = "$Sandbox\chats\$Name"; New-Item -ItemType Directory -Force $d | Out-Null
    W "$d\session.yaml" "id: $Id`nstarted: $Started`ntitle: $SessionExtra`nscope: workspace`nstatus: open`n"
    W "$d\state.yaml" $State
    if ($LastChange) { W "$d\changes.jsonl" ("{`"time`":`"$LastChange`",`"tool`":`"Edit`"}`n") }
    return $d
}
$t = { param($m) (Get-Date).AddMinutes($m).ToString('yyyy-MM-ddTHH:mm:ss') }
$blank = "step:`nnext: []`n"
$dA = Chat '2026-10-16-unwrapped' '33333333-0000-4000-8000-000000000001' (& $t -200) 'unwrapped' "step: 9`nnext:`n  - try the mod`n" (& $t -120)
$dB = Chat '2026-10-16-wrapped-old' '33333333-0000-4000-8000-000000000002' (& $t -300) 'wrapped-old' "step: done`nsummary:`n  - Built the old thing.`nupdated: 2026-10-16T23:59`nended: $(& $t -100)`n" (& $t -102)
Add-Content "$dB\session.yaml" "wrapped: $(& $t -100)"
$dC = Chat '2026-10-16-wrapped-new' '33333333-0000-4000-8000-000000000003' (& $t -300) 'wrapped-new' "step: done`nsummary:`n  - Built the new thing.`nupdated: 2026-10-16T00:01`nended: $(& $t -50)`n" (& $t -52)
Add-Content "$dC\session.yaml" "wrapped: $(& $t -50)"
$dD = Chat '2026-10-14-blankold' '33333333-0000-4000-8000-000000000004' (& $t -3000) '' $blank ''
$dE = Chat '2026-10-16-blanknew' '33333333-0000-4000-8000-000000000005' (& $t -10) '' $blank ''
$dF = Chat '2026-10-16-busy' '33333333-0000-4000-8000-000000000006' (& $t -30) 'busy' "step: 2`n" (& $t -5)
$dG = Chat '2026-10-16-workafterwrap' '33333333-0000-4000-8000-000000000007' (& $t -300) 'workafterwrap' "step: 3`nended: $(& $t -200)`n" (& $t -90)
Add-Content "$dG\session.yaml" "wrapped: $(& $t -200)"

$dH = Chat '2026-10-16-legacyidle' '33333333-0000-4000-8000-000000000008' (& $t -300) 'legacyidle' "step: 4`n" (& $t -250)
Add-Content "$dH\session.yaml" "wrapped: idle wrap-up $((Get-Date).AddMinutes(-240).ToUniversalTime().ToString('o'))"
$dI = Chat '2025-12-01-beforecutover' '33333333-0000-4000-8000-000000000011' '2025-12-01T10:00:00' 'beforecutover' "step: 4`n" '2025-12-01T11:00:00'
$r = Rec @('sweep', '-SessionId', $A, '-MoveEmpty', '-LogDir', "$Sandbox\logs")
Check 'sweep: unwrapped chat is listed' ($r.out -match '2026-10-16-unwrapped') $r.out
Check 'sweep: work after a wrap-up is listed' ($r.out -match 'workafterwrap') $r.out
Check 'sweep: old idle wrap-up format counts as wrapped' ($r.out -notmatch 'legacyidle') $r.out
Check 'sweep: chats before the cutover are not listed' ($r.out -notmatch 'beforecutover') $r.out
Check 'sweep: wrapped chats are not listed' ($r.out -notmatch 'wrapped-old|wrapped-new') $r.out
Check 'sweep: a chat active 5 minutes ago is not listed' ($r.out -notmatch '2026-10-16-busy') $r.out
Check 'sweep: blank folder older than a day moved to the archive' ((Test-Path "$Sandbox\archive\chats-empty\2026-10-14-blankold") -and -not (Test-Path $dD)) $r.out
Check 'sweep: blank folder from today kept' (Test-Path $dE) $r.out

$r = Rec @('recent', '-SessionId', $A, '-LogDir', "$Sandbox\logs")
$iNew = $r.out.IndexOf('wrapped-new'); $iOld = $r.out.IndexOf('wrapped-old')
Check 'recent: ordered by the clock end time, not the model updated time' ($iNew -ge 0 -and $iOld -gt $iNew) $r.out
Check 'recent: shows the summary' ($r.out -match 'Built the new thing') $r.out

# ---- wrapped and the idle skip check ----
$r = Rec @('wrapped', '-SessionId', '33333333-0000-4000-8000-000000000001')
$s = Get-Content "$dA\session.yaml" -Raw; $st = Get-Content "$dA\state.yaml" -Raw
Check 'wrapped: writes wrapped after status, ended and updated' ($s -match "(?m)^status: open\r?\nwrapped: \d{4}" -and $st -match '(?m)^ended: \d{4}' -and $st -match '(?m)^updated: \d{4}') "$s | $st"
. "$Sandbox\.claude\hooks\chat-lib.ps1"
Check 'idle skip: a chat wrapped after its last change is skipped' (Test-ChatWrapped (Get-ChatInfo $dA $null))
Check 'idle skip: a chat with later work is not skipped' (-not (Test-ChatWrapped (Get-ChatInfo $dG $null)))

# ---- Start hook ----
$r = Hook "$Sandbox\.claude\hooks\chat-start.ps1" @{ session_id = '44444444-0000-4000-8000-000000000009'; source = 'startup' }
Check 'start hook: prints recent chats' ($r.out -match 'Recent chats' -and $r.out -match 'wrapped-new') $r.out
Check 'start hook: prints unwrapped chats' ($r.out -match '\[unwrapped\]' -and $r.out -match 'workafterwrap') $r.out
$newDir = Get-ChildItem "$Sandbox\chats" -Directory | Where-Object { $_.Name -like '*-44444444' }
$sy = [System.IO.File]::ReadAllText("$($newDir.FullName)\session.yaml")
Check 'start hook: session.yaml has a scope line and ends with a newline' ($sy -match '(?m)^scope:' -and $sy.EndsWith("`n"))

# ---- save-conversation newline ----
$sid = '55555555-0000-4000-8000-000000000010'
$d = Chat '2026-10-16-save' $sid (& $t -10) 'save' "step: 1`n" ''
W "$d\session.yaml" "id: $sid`nstarted: $(& $t -10)`ntitle: save`ntokens:"
W "$Sandbox\logs\$sid.jsonl" ('{"type":"user","timestamp":"2026-10-16T00:00:00Z","message":{"role":"user","content":"hello"}}' + "`n")
$null = Wait-Hidden (Start-Hidden "-File `"$Sandbox\scripts\save-conversation.ps1`" -SessionId $sid -TranscriptPath `"$Sandbox\logs\$sid.jsonl`" -Quiet")
$sy = [System.IO.File]::ReadAllText("$d\session.yaml")
Check 'save-conversation: session.yaml ends with a newline after tokens' ($sy -match '(?m)^tokens: \{' -and $sy.EndsWith("`n")) $sy

Remove-Item -LiteralPath $Sandbox -Recurse -Force -ErrorAction SilentlyContinue
Write-Output ''
Write-Output "$script:pass passed, $script:fail failed"
if ($script:fail) { exit 1 }
exit 0
