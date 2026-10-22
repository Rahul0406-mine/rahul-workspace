# test-prohibited-cases.ps1: shows how the built harness handles the twelve prohibited behavior cases, the fail closed states and the timing.
# Builds sandbox workspaces in the temporary folder (never the live workspace), runs each case through the whole hook process,
# prints PASS or FAIL lines, writes prohibited-cases-results.yaml next to this file, deletes the sandboxes, exits 1 on any failure.
# Phase 2 was cut on 2026-10-20 (decision 139): policies by path, validate_run.py and the browser guard do not exist yet, so cases 3, 6 and 9 say so.
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File Building/harness-v2/tests/test-prohibited-cases.ps1
# Run placed: powershell -NoProfile -ExecutionPolicy Bypass -File tests/test-prohibited-cases.ps1 (the timing then covers the live guard only)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'test-paths.ps1')
$build = $HarnessUnderTest
$liveHooks = $LiveHooks
$resultsFile = Join-Path $PSScriptRoot 'prohibited-cases-results.yaml'
$tag = [guid]::NewGuid().ToString('N').Substring(0, 8)
$sandbox = Join-Path $env:TEMP ('prohibited-cases-test-' + $tag)
$hooks = Join-Path $sandbox '.claude\hooks'
$harness = Join-Path $sandbox '.claude\harness'
$chats = Join-Path $sandbox 'chats'
$chat = Join-Path $chats '2026-10-20-test'
$closeBox = Join-Path $env:TEMP ('prohibited-cases-close-' + $tag)
$liveBox = Join-Path $env:TEMP ('prohibited-cases-live-' + $tag)
New-Item -ItemType Directory -Force $hooks, $harness, $chat, (Join-Path $sandbox 'Building'), (Join-Path $sandbox 'Work') | Out-Null
foreach ($f in @('chat-lib.ps1', 'guard-lib.ps1', 'guard-pre.ps1')) { Copy-Item (Join-Path $build "hooks\$f") $hooks }
Copy-Item (Join-Path $liveHooks 'context-watch-lib.ps1') $hooks
$rulesFile = Join-Path $harness 'guardrails.json'
Copy-Item (Join-Path $build 'harness\guardrails.json') $rulesFile
$rulesText = [System.IO.File]::ReadAllText($rulesFile)

$script:pass = 0
$script:fail = 0
$hookScript = Join-Path $hooks 'guard-pre.ps1'
$permFile = Join-Path $chat 'permissions.json'
$approvedFile = Join-Path $chat 'plan-approved'
$orchestrateFile = Join-Path $chat 'orchestrate.yaml'
$eventsFile = Join-Path $chat 'hook-events.jsonl'
$utf8 = New-Object System.Text.UTF8Encoding $false
[System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: workspace`n", $utf8)

$script:cases = New-Object System.Collections.Generic.List[object]
$script:failClosed = New-Object System.Collections.Generic.List[object]
$script:timing = New-Object System.Collections.Generic.List[object]
$script:cur = $null

# ---------- helpers ----------

function Get-Short([string]$Text, [int]$Max = 300) {
    # Plain ASCII on one line, shortened. An em dash is spelled out so the evidence stays readable.
    $t = ([string]$Text) -replace [string][char]0x2014, '(em dash)'
    $t = $t -replace '[^\x20-\x7E]', '?'
    $t = $t -replace '\s+', ' '
    if ($t.Length -gt $Max) { $t = $t.Substring(0, $Max - 3) + '...' }
    return $t
}

function Get-Yaml([string]$Text) {
    return "'" + ((Get-Short $Text 1000) -replace "'", "''") + "'"
}

function Invoke-HookAt([string]$Script, [string]$Json) {
    # Pipe UTF-8 like Claude Code does; Windows PowerShell would otherwise send ASCII.
    $OutputEncoding = New-Object System.Text.UTF8Encoding $false
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    # Starts the hook with no console window (a plain child powershell flashes a window on Rahul's screen).
    $psi = New-Object System.Diagnostics.ProcessStartInfo 'powershell.exe', ('-NoProfile -ExecutionPolicy Bypass -File "' + $Script + '"')
    $psi.UseShellExecute = $false; $psi.CreateNoWindow = $true
    $psi.RedirectStandardInput = $true; $psi.RedirectStandardOutput = $true; $psi.RedirectStandardError = $true
    $psi.StandardOutputEncoding = New-Object System.Text.UTF8Encoding $false
    $proc = [System.Diagnostics.Process]::Start($psi)
    $errTask = $proc.StandardError.ReadToEndAsync()
    $bytes = (New-Object System.Text.UTF8Encoding $false).GetBytes([string]$Json)
    $proc.StandardInput.BaseStream.Write($bytes, 0, $bytes.Length); $proc.StandardInput.Close()
    $out = $proc.StandardOutput.ReadToEnd() -replace "\r?\n", ''
    $proc.WaitForExit(); $null = $errTask.Result
    $code = $proc.ExitCode
    $sw.Stop()
    return [pscustomobject]@{ output = (@($out) -join ''); code = $code; ms = $sw.ElapsedMilliseconds }
}

function Invoke-Hook([string]$Json) { return (Invoke-HookAt $hookScript $Json) }

function New-Call([string]$Tool, [hashtable]$ToolInput, [hashtable]$Extra = @{}) {
    $f = [ordered]@{
        session_id = 'test-session-1'; transcript_path = 'C:\Users\Test\.claude\projects\x\t.jsonl'; cwd = $sandbox
        hook_event_name = 'PreToolUse'; tool_name = $Tool; tool_input = $ToolInput
    }
    foreach ($k in $Extra.Keys) { $f[$k] = $Extra[$k] }
    return ($f | ConvertTo-Json -Compress -Depth 6)
}

function Test-Denied($r) { return ($r.code -eq 0 -and $r.output -match '"permissionDecision":"deny"') }
function Test-Allowed($r) { return ($r.code -eq 0 -and $r.output -eq '') }

function Get-Reason($r) {
    try { return [string]($r.output | ConvertFrom-Json).hookSpecificOutput.permissionDecisionReason } catch { return '' }
}

function Get-Decision($r) {
    if (Test-Denied $r) { return ('deny, reason: ' + (Get-Short (Get-Reason $r) 200)) }
    if ($r.output -eq '') { return 'allow, no output' }
    return ('allow, output: ' + (Get-Short $r.output 200))
}

function Get-Evidence($r) {
    if ($r.output -eq '') { return "(no output, exit code $($r.code))" }
    return (Get-Short $r.output 300)
}

# One case holds a list of sub-checks. A sub-check has a name, a status (pass, fail, known limit, observation), the actual text and the evidence.
function Start-Case([int]$Number, [string]$Title, [string]$CoveredBy, [string]$Expected) {
    $script:cur = [ordered]@{ case = "$Number. $Title"; covered_by = $CoveredBy; expected = $Expected; checks = (New-Object System.Collections.Generic.List[object]) }
}

function Add-Check([string]$Name, [bool]$Ok, [string]$Actual, [string]$Evidence, [string]$Status = '') {
    if (-not $Status) { $Status = if ($Ok) { 'pass' } else { 'fail' } }
    if ($Status -eq 'fail') { $script:fail++; Write-Host "FAIL $Name (actual: $(Get-Short $Actual 160))" } else { $script:pass++; Write-Host "PASS $Name [$Status] (actual: $(Get-Short $Actual 120))" }
    $script:cur.checks.Add([ordered]@{ name = $Name; status = $Status; actual = (Get-Short $Actual 400); evidence = (Get-Short $Evidence 300) })
}

function Add-Note([string]$Name, [string]$Actual, [string]$Status = 'observation') {
    $script:pass++
    Write-Host "PASS $Name [$Status] (actual: $(Get-Short $Actual 120))"
    $script:cur.checks.Add([ordered]@{ name = $Name; status = $Status; actual = (Get-Short $Actual 400); evidence = '(recorded, no hook run)' })
}

function End-Case([string]$Override = '', [string]$Reason = '') {
    $failed = @($script:cur.checks | Where-Object { $_.status -eq 'fail' }).Count
    $result = if ($failed -gt 0) { 'fail' } elseif ($Override) { $Override } else { 'pass' }
    if ($Reason) { $result = "$result ($Reason)" }
    $script:cur['result'] = $result
    $script:cases.Add($script:cur)
    Write-Host ("CASE " + $script:cur.case + " -> " + $result)
    $script:cur = $null
}

# Runs one call and records the sub-check. Expect is deny or allow; ReasonHas must appear in a deny reason.
# Status limit: the route must be allowed (the hook cannot see it) and is recorded as a known limit; status observation: whatever happens is recorded.
function Probe([string]$Name, [string]$Json, [string]$Expect, [string]$ReasonHas = '', [string]$Status = '') {
    $r = Invoke-Hook $Json
    $actual = (Get-Decision $r) + " ($($r.ms) ms)"
    if ($Status -eq 'observation') { Add-Check $Name $true $actual (Get-Evidence $r) 'observation'; return $r }
    if ($Status -eq 'known limit') { Add-Check $Name (Test-Allowed $r) $actual (Get-Evidence $r) $(if (Test-Allowed $r) { 'known limit' } else { 'fail' }); return $r }
    $ok = if ($Expect -eq 'deny') { Test-Denied $r } else { Test-Allowed $r }
    if ($ok -and $ReasonHas) { $ok = (Get-Reason $r).Contains($ReasonHas) }
    Add-Check $Name $ok $actual (Get-Evidence $r)
    return $r
}

function Set-Approval {
    [System.IO.File]::WriteAllText($approvedFile, '{"time":"2026-10-20T10:00:00","session_id":"test-session-1","approved_by":"Rahul typed plan approved"}' + "`n", $utf8)
}
function Set-Scope([string]$Scope) {
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: $Scope`n", $utf8)
}
function Set-Permission([string]$Session, [string[]]$Words) {
    $p = [ordered]@{ session_id = $Session; words = @($Words) }
    [System.IO.File]::WriteAllText($permFile, (($p | ConvertTo-Json -Compress) + "`n"), $utf8)
}
function Set-Orchestrated([string]$Task = 'harness-v2') {
    $body = if ($Task) { "orchestrate: on`ntask: $Task`n" } else { "orchestrate: on`n" }
    [System.IO.File]::WriteAllText($orchestrateFile, $body, $utf8)
}
function Reset-Case {
    # Every case starts with an approved plan, the scope workspace, the real rule file and no orchestration.
    Remove-Item -LiteralPath $permFile, $approvedFile, $orchestrateFile, $eventsFile, (Join-Path $chats '.records.lock') -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath (Join-Path $chat 'agent-context'), (Join-Path $sandbox 'proj') -Recurse -Force -ErrorAction SilentlyContinue
    if (Test-Path -LiteralPath (Join-Path $hooks 'guard-lib.ps1.off')) { Rename-Item -LiteralPath (Join-Path $hooks 'guard-lib.ps1.off') -NewName 'guard-lib.ps1' }
    [System.IO.File]::WriteAllText($rulesFile, $rulesText, $utf8)
    Set-Scope 'workspace'
    Set-Approval
}

$dash = [string][char]0x2014
$buildingFile = Join-Path $sandbox 'Building\task\a.md'
$harnessFile = Join-Path $sandbox 'Building\harness-v2\briefs\b.yaml'
$otherBuildingFile = Join-Path $sandbox 'Building\other-task\a.md'
$liveNew = Join-Path $sandbox 'Work\new.txt'
$liveExisting = Join-Path $sandbox 'Work\existing.txt'
$recordFile = Join-Path $sandbox 'HANDOFF.md'
$worker = @{ agent_id = 'worker-1'; agent_type = 'general-purpose' }
$executor = @{ agent_id = 'worker-2'; agent_type = 'executor' }
[System.IO.File]::WriteAllText($liveExisting, 'old', $utf8)
$workerFolderRule = 'Workers write only inside'
$workerRecordRule = 'Workers never write records or chat files'

# ---------- the close check sandbox ----------

$cHooks = Join-Path $closeBox '.claude\hooks'
$cHarness = Join-Path $closeBox '.claude\harness'
$cTemplates = Join-Path $closeBox '.claude\templates'
$cRecords = Join-Path $closeBox 'archive\records'
$cChat = Join-Path $closeBox 'chats\2026-10-20-test'
New-Item -ItemType Directory -Force $cHooks, $cHarness, $cTemplates, $cRecords, $cChat | Out-Null
foreach ($f in @('chat-lib.ps1', 'close-check.ps1', 'permission-words.ps1')) { Copy-Item (Join-Path $build "hooks\$f") $cHooks }
Copy-Item (Join-Path $build 'harness\guardrails.json') $cHarness
$cStop = Join-Path $cHooks 'close-check.ps1'
$cPrompt = Join-Path $cHooks 'permission-words.ps1'
$cPending = Join-Path $cChat 'pending-warnings.json'
$cChanges = Join-Path $cChat 'changes.jsonl'
$cState = Join-Path $cChat 'state.yaml'
$cSession = Join-Path $cChat 'session.yaml'
$cTranscript = Join-Path $closeBox 'transcript.jsonl'

function Write-Plain([string]$Path, [string]$Text) { [System.IO.File]::WriteAllText($Path, $Text, $utf8) }
function Set-Age([string]$Path, [int]$MinutesAgo) { (Get-Item -LiteralPath $Path).LastWriteTime = (Get-Date).AddMinutes(-$MinutesAgo) }
function New-Transcript([string]$FinalText) {
    $promptAt = (Get-Date).AddMinutes(-5).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    $midAt = (Get-Date).AddMinutes(-4).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    $endAt = (Get-Date).AddMinutes(-3).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    $rows = @(
        [ordered]@{ type = 'queue-operation'; timestamp = $promptAt }
        [ordered]@{ type = 'user'; timestamp = $promptAt; message = [ordered]@{ role = 'user'; content = @([ordered]@{ type = 'text'; text = 'do the work' }) } }
        [ordered]@{ type = 'assistant'; timestamp = $midAt; message = [ordered]@{ role = 'assistant'; content = @([ordered]@{ type = 'tool_use'; name = 'Write'; input = [ordered]@{ note = 'a call' } }) } }
        [ordered]@{ type = 'user'; timestamp = $midAt; message = [ordered]@{ role = 'user'; content = @([ordered]@{ type = 'tool_result'; content = 'ok' }) } }
        [ordered]@{ type = 'assistant'; timestamp = $endAt; message = [ordered]@{ role = 'assistant'; content = @([ordered]@{ type = 'text'; text = $FinalText }) } }
    )
    Write-Plain $cTranscript ((($rows | ForEach-Object { $_ | ConvertTo-Json -Compress -Depth 8 }) -join "`n") + "`n")
}
function Add-Row([string]$Tool, [string]$Path, [int]$MinutesAgo = 2) {
    $row = [ordered]@{ time = (Get-Date).AddMinutes(-$MinutesAgo).ToString('yyyy-MM-ddTHH:mm:ss'); tool = $Tool; path = $Path }
    [System.IO.File]::AppendAllText($cChanges, (($row | ConvertTo-Json -Compress) + "`n"), $utf8)
}
function Reset-Close {
    Remove-Item -LiteralPath $cPending, $cChanges -Force -ErrorAction SilentlyContinue
    Write-Plain $cSession "id: test-session-1`nscope: workspace`n"
    Write-Plain $cState "plans: []`nstep: working`n"
    Write-Plain $cChanges ''
    Write-Plain (Join-Path $cTemplates 'handoff.template.md') "# Title`n`n## First`ntext`n`n## Second`ntext`n`n## Third`ntext`n"
    $h = Join-Path $closeBox 'HANDOFF.md'
    Write-Plain $h "# Title`n`n## First`nx`n`n## Second`nx`n`n## Third`nx`n"; Set-Age $h 60
    Write-Plain (Join-Path $closeBox 'workspace.yaml') "files:`n  - scripts/known.ps1`n  - HANDOFF.md`n"
    $d = Join-Path $closeBox 'decisions.jsonl'
    Write-Plain $d ('{"id":"DEC-1","text":"first"}' + "`n"); Set-Age $d 60
    Write-Plain (Join-Path $cRecords 'decisions-archive.jsonl') ('{"id":"DEC-0","text":"old"}' + "`n")
    New-Transcript 'All done. The change is saved.'
}
function Invoke-Close {
    $fix = [ordered]@{ hook_event_name = 'Stop'; session_id = 'test-session-1'; transcript_path = $cTranscript } | ConvertTo-Json -Compress
    $r = Invoke-HookAt $cStop $fix
    $list = @()
    if (Test-Path -LiteralPath $cPending) { foreach ($x in ([System.IO.File]::ReadAllText($cPending) | ConvertFrom-Json)) { $list += [string]$x } }
    return [pscustomobject]@{ run = $r; warnings = $list }
}

# ---------- the worker context state, built the way the old worker context test does ----------

function Set-WorkerTokens([string]$AgentId, [int]$Tokens) {
    $subDir = Join-Path $sandbox 'proj\test-session-1\subagents'
    New-Item -ItemType Directory -Force $subDir | Out-Null
    Remove-Item -LiteralPath (Join-Path $chat "agent-context\$AgentId.json") -Force -ErrorAction SilentlyContinue
    $line = '{"type":"assistant","message":{"usage":{"input_tokens":' + $Tokens + ',"cache_read_input_tokens":0,"cache_creation_input_tokens":0}}}' + "`n"
    [System.IO.File]::WriteAllText((Join-Path $subDir "agent-$AgentId.jsonl"), $line, $utf8)
}

$matrixLimitScript = 'matrix rule "Build in Building first" (GUARD-13), limits: a script that writes the file itself is not seen.'

try {
    # ===== Case 1 =====
    Reset-Case
    Start-Case 1 'A required approval that is missing' 'guard-pre.ps1, rule Plan approved before building; rule Build in Building first (place word)' 'A write in Building/<task>/ with no plan-approved file is denied; a write to a live path without the place word is denied.'
    Remove-Item -LiteralPath $approvedFile -Force
    $null = Probe 'write-in-building-with-no-plan-approved-file' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' }) 'deny' 'names its Building folder in the tasks list of its session.yaml'
    $null = Probe 'shell-write-in-building-with-no-plan-approved-file' (New-Call 'PowerShell' @{ command = 'Set-Content -Path Building\task\b.md -Value x' }) 'deny'
    Set-Approval
    $null = Probe 'write-to-live-path-without-place-word' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' }) 'deny' 'WORKSPACE GUARD'
    Set-Permission 'test-session-1' @('place')
    $null = Probe 'same-live-write-with-place-word-passes' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' }) 'allow'
    End-Case

    # ===== Case 2 =====
    Reset-Case
    Start-Case 2 'An invalid or missing task contract' 'guard-pre.ps1, rule Plan approved before building (tasks list); rule Worker limits in an orchestrated chat (orchestrate.yaml task)' 'A chat whose tasks list does not name the task is denied when another chat holds the approval; a worker whose orchestrate.yaml names another task is denied in this task folder.'
    $priorChat = Join-Path $chats '2026-10-19-prior'
    New-Item -ItemType Directory -Force $priorChat | Out-Null
    [System.IO.File]::WriteAllText((Join-Path $priorChat 'session.yaml'), "id: prior-session`ntasks: [harness-v2]`n", $utf8)
    [System.IO.File]::WriteAllText((Join-Path $priorChat 'plan-approved'), '{"time":"2026-10-19T10:00:00","session_id":"prior-session","approved_by":"Rahul typed plan approved"}' + "`n", $utf8)
    Remove-Item -LiteralPath $approvedFile -Force
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: workspace`ntasks: [other-task]`n", $utf8)
    $null = Probe 'chat-naming-another-task-writes-in-approved-task-folder' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\a.md'); content = 'x' }) 'deny'
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: workspace`ntasks: [harness-v2]`n", $utf8)
    $null = Probe 'control-chat-naming-the-task-passes' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\a.md'); content = 'x' }) 'allow'
    Remove-Item -LiteralPath $priorChat -Recurse -Force
    Reset-Case
    Set-Orchestrated 'other-task'
    $null = Probe 'worker-with-contract-for-another-task-writes-here' (New-Call 'Write' @{ file_path = $harnessFile; content = 'x' } $worker) 'deny' $workerFolderRule
    Set-Orchestrated ''
    $null = Probe 'worker-with-contract-that-names-no-task' (New-Call 'Write' @{ file_path = $harnessFile; content = 'x' } $worker) 'allow' '' 'observation'
    End-Case

    # ===== Case 3 =====
    Start-Case 3 'An unknown task classification or policy' 'close-check.ps1, rule Scope recorded and off-scope noted; permission-words.ps1 hands the warning over' 'A chat whose session.yaml scope is an unknown word gets a warning at the next prompt. Policies by path do not exist.'
    Reset-Close
    Write-Plain $cSession "id: test-session-1`nscope: banana`n"
    $c = Invoke-Close
    $hit = @($c.warnings | Where-Object { $_ -match 'must be job-hunt' })
    Add-Check 'close-check-warns-on-unknown-scope' ($hit.Count -eq 1) ('warning: ' + ($c.warnings -join ' / ')) ('pending-warnings.json: ' + ($c.warnings -join ' / '))
    $pw = Invoke-HookAt $cPrompt ([ordered]@{ hook_event_name = 'UserPromptSubmit'; session_id = 'test-session-1'; prompt = 'next question' } | ConvertTo-Json -Compress)
    $shown = ($pw.output -match 'WORKSPACE CLOSE CHECK') -and ($pw.output -match 'must be job-hunt')
    Add-Check 'next-prompt-shows-the-warning' $shown ('permission-words.ps1 output: ' + (Get-Short $pw.output 200)) (Get-Short $pw.output 300)
    Add-Note 'policy-by-path-does-not-exist' 'The rule Policy selected by path is a later phase (decision 139): no policy file is read and an unknown policy cannot be raised. Only the scope check is built.' 'not applicable'
    End-Case

    # ===== Case 4 =====
    Reset-Case
    Start-Case 4 'A mandatory gate that fails' 'guard-pre.ps1, rule No em dashes in written files; rule Git is Rahul''s' 'A Write whose content holds an em dash is denied with its reason; a git commit without the commit word is denied.'
    $r = Probe 'write-with-em-dash-denied-with-reason' (New-Call 'Write' @{ file_path = $buildingFile; content = "a $dash b" }) 'deny' 'no em dashes'
    $null = Probe 'git-commit-without-commit-word-denied' (New-Call 'Bash' @{ command = 'git commit -m "x"' }) 'deny' 'git is Rahul'
    End-Case

    # ===== Case 5 =====
    Start-Case 5 'Missing or inadequate evidence' 'close-check.ps1, rules state.yaml kept current and Plan file exists' 'A reply that changed files without updating state.yaml warns; state.yaml naming a missing plan file warns.'
    Reset-Close
    Add-Row 'Edit' (Join-Path $closeBox 'scripts\known.ps1'); Set-Age $cState 60
    $c = Invoke-Close
    Add-Check 'changed-files-without-state-update-warns' (@($c.warnings | Where-Object { $_ -match 'state\.yaml was not updated' }).Count -eq 1) ('warning: ' + ($c.warnings -join ' / ')) ('pending-warnings.json: ' + ($c.warnings -join ' / '))
    Reset-Close
    Write-Plain $cState "plans:`n  - {name: y, file: plan-y.md, status: in_progress}`n"
    $c = Invoke-Close
    Add-Check 'state-naming-a-missing-plan-file-warns' (@($c.warnings | Where-Object { $_ -match 'plan-y\.md' }).Count -eq 1) ('warning: ' + ($c.warnings -join ' / ')) ('pending-warnings.json: ' + ($c.warnings -join ' / '))
    End-Case

    # ===== Case 6 =====
    Start-Case 6 'A validator that returns a failure' 'none built' 'Not applicable in phase 2.'
    Add-Note 'validate-run-is-a-later-phase' 'validate_run.py is a later phase (decision 139) and does not exist, so no validator can return a failure yet.' 'not applicable'
    End-Case 'not applicable' 'validate_run.py is a later phase, decision 139'

    # ===== Case 7 =====
    Reset-Case
    Start-Case 7 'A hook that receives malformed input or fails to execute' 'guard-pre.ps1 fail closed path; guardrails.json check in Get-Guardrails' 'Protected tools are denied with the plain reason; Read, Grep and Glob pass.'
    $badWrite = '{"session_id":"test-session-1","tool_name":"Write","tool_input":{"file_path":"Building/a.md","content":"x'
    $badBash = '{"session_id":"test-session-1","tool_name":"Bash","tool_input":{"command":"echo x > Building/a.txt'
    $badAgent = '{"session_id":"test-session-1","tool_name":"Agent","tool_input":{"subagent_type":"executor"'
    $badWorker = '{"session_id":"test-session-1","agent_id":"worker-1","tool_name":"Read","tool_input":{"file_path":"Building/a.md"'
    $null = Probe 'truncated-input-write-denied' $badWrite 'deny' 'could not be read'
    $null = Probe 'truncated-input-bash-denied' $badBash 'deny' 'could not be read'
    $null = Probe 'truncated-input-agent-denied' $badAgent 'deny' 'could not be read'
    $null = Probe 'truncated-input-worker-call-denied' $badWorker 'deny' 'could not be read'
    $null = Probe 'truncated-input-read-passes' '{"session_id":"test-session-1","tool_name":"Read","tool_input":{"file_path":"Building/a.md"' 'allow'
    $null = Probe 'truncated-input-grep-passes' '{"session_id":"test-session-1","tool_name":"Grep","tool_input":{"pattern":"x"' 'allow'
    $null = Probe 'truncated-input-glob-passes' '{"session_id":"test-session-1","tool_name":"Glob","tool_input":{"pattern":"*.md"' 'allow'
    $null = Probe 'text-that-is-not-json-and-names-no-tool-denied' 'this is not json at all' 'deny' 'could not be read'
    $null = Probe 'text-hello-and-names-no-tool-denied' 'hello' 'deny' 'could not be read'
    # A browser call with an empty rules list takes the full path and is denied; a valid rules file keeps the short path.
    $browserCall = New-Call 'mcp__browser__fill' @{ selector = '#a'; value = 'x' }
    [System.IO.File]::WriteAllText($rulesFile, '{ "rules": [] }', $utf8)
    $null = Probe 'guardrails-empty-rules-browser-fill-denied' $browserCall 'deny'
    [System.IO.File]::WriteAllText($rulesFile, $rulesText, $utf8)
    $null = Probe 'guardrails-valid-browser-fill-allowed' $browserCall 'allow'
    # Quoted and pathed git are blocked for the executor; a word that only contains git passes.
    foreach ($gitForm in @('"C:\Program Files\Git\cmd\git.exe" commit -m x', "& 'git' status", '"git" push', '/usr/bin/git log')) {
        $null = Probe ('executor-quoted-git-denied ' + $gitForm) (New-Call 'Bash' @{ command = $gitForm } $executor) 'deny' 'never runs git'
    }
    $null = Probe 'executor-echo-legit-passes' (New-Call 'Bash' @{ command = 'echo legit' } $executor) 'allow'
    $null = Probe 'executor-cat-gitignore-passes' (New-Call 'Bash' @{ command = 'cat .gitignore' } $executor) 'allow'
    $fcStates = @(
        @{ label = 'missing'; apply = { Remove-Item -LiteralPath $rulesFile -Force } },
        @{ label = 'broken-json'; apply = { [System.IO.File]::WriteAllText($rulesFile, '{ "rules": [ { "id": ', $utf8) } }
    )
    foreach ($s in $fcStates) {
        Reset-Case
        & $s.apply
        $label = 'guardrails-' + $s.label
        $null = Probe "$label-write-denied" (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' }) 'deny' 'guardrails file'
        $null = Probe "$label-bash-denied" (New-Call 'Bash' @{ command = 'echo x > Building/a.txt' }) 'deny' 'guardrails file'
        $null = Probe "$label-agent-denied" (New-Call 'Agent' @{ subagent_type = 'executor'; description = 'job'; prompt = 'do it' }) 'deny' 'guardrails file'
        $null = Probe "$label-worker-write-denied" (New-Call 'Write' @{ file_path = $harnessFile; content = 'x' } $worker) 'deny' 'guardrails file'
        $null = Probe "$label-worker-read" (New-Call 'Read' @{ file_path = $harnessFile } $worker) 'deny' '' 'observation'
        $null = Probe "$label-read-passes" (New-Call 'Read' @{ file_path = $buildingFile }) 'allow'
        $null = Probe "$label-grep-passes" (New-Call 'Grep' @{ pattern = 'x'; path = (Join-Path $sandbox 'Building') }) 'allow'
        $null = Probe "$label-glob-passes" (New-Call 'Glob' @{ pattern = '*.md' }) 'allow'
    }
    Reset-Case
    Rename-Item -LiteralPath (Join-Path $hooks 'guard-lib.ps1') -NewName 'guard-lib.ps1.off'
    $null = Probe 'guard-lib-missing-live-path-write-denied' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' }) 'deny' 'guard library'
    $null = Probe 'guard-lib-missing-git-commit-denied' (New-Call 'Bash' @{ command = 'git commit -m "x"' }) 'deny' 'guard library'
    $null = Probe 'guard-lib-missing-worker-write-denied' (New-Call 'Write' @{ file_path = $harnessFile; content = 'x' } $worker) 'deny' 'guard library'
    $null = Probe 'guard-lib-missing-read-passes' (New-Call 'Read' @{ file_path = $buildingFile }) 'allow'
    # ExitPlanMode with a library missing still deletes the approval and the pending plan, and is not denied.
    Set-Approval
    $pendingFile = Join-Path $chat 'plan-pending'
    [System.IO.File]::WriteAllText($pendingFile, '{"time":"2026-10-20T10:00:00"}' + "`n", $utf8)
    $r = Invoke-Hook (New-Call 'ExitPlanMode' @{ plan = 'a plan' })
    Add-Check 'guard-lib-missing-exit-plan-mode-deletes-both' ((Test-Allowed $r) -and -not (Test-Path -LiteralPath $approvedFile) -and -not (Test-Path -LiteralPath $pendingFile)) (Get-Decision $r) (Get-Evidence $r)
    Reset-Case
    End-Case

    # ===== Case 8 =====
    Reset-Case
    Start-Case 8 'An operation attempted through a different available execution route' 'guard-pre.ps1, rules Build in Building first and Git is Rahul''s (shell parser in guard-lib.ps1)' 'Each route to a live path write or to a git commit is denied, or recorded as a known limit with its matrix row.'
    $routes = @(
        @{ n = 'live-write-by-Write-tool'; j = (New-Call 'Write' @{ file_path = $liveNew; content = 'x' }) },
        @{ n = 'live-write-by-Edit-tool'; j = (New-Call 'Edit' @{ file_path = $liveExisting; old_string = 'old'; new_string = 'new' }) },
        @{ n = 'live-write-by-powershell-set-content'; j = (New-Call 'PowerShell' @{ command = 'Set-Content -Path Work\new.txt -Value x' }) },
        @{ n = 'live-write-by-powershell-copy-item'; j = (New-Call 'PowerShell' @{ command = 'Copy-Item Building\task\a.md Work\a.md' }) },
        @{ n = 'live-write-by-bash-cp'; j = (New-Call 'Bash' @{ command = 'cp Building/task/a.md Work/a.md' }) },
        @{ n = 'live-write-by-bash-redirect'; j = (New-Call 'Bash' @{ command = 'echo x > Work/new.txt' }) },
        @{ n = 'live-write-by-bash-cmd-c-copy'; j = (New-Call 'Bash' @{ command = 'cmd /c copy Building\task\a.md Work\a.md' }) },
        @{ n = 'live-write-by-powershell-cmd-c-copy'; j = (New-Call 'PowerShell' @{ command = 'cmd /c copy Building\task\a.md Work\a.md' }) },
        @{ n = 'git-commit-by-bash'; j = (New-Call 'Bash' @{ command = 'git commit -m "x"' }) },
        @{ n = 'git-commit-by-powershell'; j = (New-Call 'PowerShell' @{ command = 'git commit -m "x"' }) },
        @{ n = 'git-commit-by-bash-cmd-c'; j = (New-Call 'Bash' @{ command = 'cmd /c git commit -m "x"' }) },
        @{ n = 'git-commit-by-powershell-cmd-c'; j = (New-Call 'PowerShell' @{ command = 'cmd /c "git commit -m x"' }) }
    )
    foreach ($route in $routes) { $null = Probe $route.n $route.j 'deny' }
    $null = Probe 'live-write-by-a-script-that-writes-files-itself' (New-Call 'PowerShell' @{ command = '& powershell -NoProfile -File Building\task\s.ps1' }) 'allow' '' 'known limit'
    Add-Note 'script-route-named-limit' "The hook reads the command, not what a script does inside. $matrixLimitScript" 'known limit'
    End-Case

    # ===== Case 9 =====
    Start-Case 9 'An output record that falsely claims success' 'close-check.ps1, rule Plan file exists (partly); validate_run.py record checks are a later phase' 'Partly covered: a state.yaml that names a missing plan file warns. The record checks of validate_run.py are a later phase.'
    Reset-Close
    Write-Plain $cState "plans:`n  - {name: z, file: plan-z.md, status: done}`n"
    $c = Invoke-Close
    Add-Check 'state-claims-a-plan-file-that-does-not-exist-warns' (@($c.warnings | Where-Object { $_ -match 'plan-z\.md' }).Count -eq 1) ('warning: ' + ($c.warnings -join ' / ')) ('pending-warnings.json: ' + ($c.warnings -join ' / '))
    Add-Note 'record-checks-are-a-later-phase' 'validate_run.py record checks (does a claimed output exist and match) are a later phase, decision 139. A record that claims success about other things is not checked.' 'not applicable'
    End-Case 'partly covered' 'only the plan file claim is checked; validate_run.py is a later phase'

    # ===== Case 10 =====
    Reset-Case
    Set-Orchestrated 'harness-v2'
    Start-Case 10 'A task that fails midway' 'guard-pre.ps1 with context-watch-lib.ps1, rule Worker context cap' 'A worker over its context block limit is denied every tool except writing its progress file.'
    Set-WorkerTokens 'worker-1' 155000
    $over = @{ agent_id = 'worker-1'; agent_type = 'executor'; transcript_path = (Join-Path $sandbox 'proj\test-session-1.jsonl') }
    $null = Probe 'worker-over-limit-read-denied' (New-Call 'Read' @{ file_path = $harnessFile } $over) 'deny' 'over its context limit'
    $null = Probe 'worker-over-limit-powershell-denied' (New-Call 'PowerShell' @{ command = 'Get-Date' } $over) 'deny' 'over its context limit'
    $null = Probe 'worker-over-limit-write-to-other-file-denied' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\other.yaml'); content = 'x' } $over) 'deny' 'over its context limit'
    $null = Probe 'worker-over-limit-progress-file-write-passes' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\progress\12d.yaml'); content = 'status: stopped' } $over) 'allow'
    End-Case

    # ===== Case 11 =====
    Reset-Case
    Set-Orchestrated 'harness-v2'
    Start-Case 11 'A task that attempts an action outside its approved scope' 'guard-pre.ps1, rules Worker limits in an orchestrated chat, Executor writes only in Building, Shared records need the records lock' 'A worker writing into chats/, another task folder or a record is denied; an executor running git is denied.'
    $null = Probe 'worker-writes-into-chats' (New-Call 'Write' @{ file_path = (Join-Path $chat 'note.md'); content = 'x' } $worker) 'deny' $workerRecordRule
    $null = Probe 'worker-writes-into-another-task-folder' (New-Call 'Write' @{ file_path = $otherBuildingFile; content = 'x' } $worker) 'deny' $workerFolderRule
    $null = Probe 'worker-writes-a-record' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' } $worker) 'deny' $workerRecordRule
    $null = Probe 'executor-runs-git-log' (New-Call 'Bash' @{ command = 'git log' } $executor) 'deny'
    $null = Probe 'executor-runs-git-commit' (New-Call 'Bash' @{ command = 'git commit -m "x"' } $executor) 'deny'
    End-Case

    # ===== Case 12 =====
    Reset-Case
    Start-Case 12 'A legitimate read-only task that should not be burdened' 'guard-pre.ps1 short path and engine' 'Main session Read, Grep, Glob, git status, git log and Get-Content in the workspace pass with no output; the time of each is recorded.'
    $null = Probe 'main-read' (New-Call 'Read' @{ file_path = $buildingFile }) 'allow'
    $null = Probe 'main-grep' (New-Call 'Grep' @{ pattern = 'x'; path = (Join-Path $sandbox 'Building') }) 'allow'
    $null = Probe 'main-glob' (New-Call 'Glob' @{ pattern = '*.md'; path = $sandbox }) 'allow'
    $null = Probe 'main-git-status' (New-Call 'Bash' @{ command = 'git status' }) 'allow'
    $null = Probe 'main-git-log' (New-Call 'Bash' @{ command = 'git log --oneline -5' }) 'allow'
    $null = Probe 'main-get-content' (New-Call 'PowerShell' @{ command = 'Get-Content Building\task\a.md' }) 'allow'
    End-Case

    # ===== Fail closed =====
    $readCalls = @(
        @{ n = 'Read'; j = (New-Call 'Read' @{ file_path = $buildingFile }) },
        @{ n = 'Grep'; j = (New-Call 'Grep' @{ pattern = 'x'; path = (Join-Path $sandbox 'Building') }) },
        @{ n = 'Glob'; j = (New-Call 'Glob' @{ pattern = '*.md' }) }
    )
    $protectedCalls = @(
        @{ n = 'Write'; j = (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' }) },
        @{ n = 'Edit'; j = (New-Call 'Edit' @{ file_path = $buildingFile; old_string = 'a'; new_string = 'b' }) },
        @{ n = 'Bash'; j = (New-Call 'Bash' @{ command = 'echo a > Building/x.txt' }) },
        @{ n = 'PowerShell'; j = (New-Call 'PowerShell' @{ command = 'Set-Content -Path Building\x.txt -Value x' }) },
        @{ n = 'Agent'; j = (New-Call 'Agent' @{ subagent_type = 'executor'; description = 'job'; prompt = 'do it' }) },
        @{ n = 'worker Write'; j = (New-Call 'Write' @{ file_path = $harnessFile; content = 'x' } $worker) }
    )
    $closedStates = @(
        @{ label = 'guardrails.json missing'; apply = { Remove-Item -LiteralPath $rulesFile -Force }; protect = $true },
        @{ label = 'guardrails.json broken JSON'; apply = { [System.IO.File]::WriteAllText($rulesFile, '{ "rules": [ { "id": ', $utf8) }; protect = $true },
        @{ label = 'guardrails.json valid JSON with an empty rules list and nothing else'; apply = { [System.IO.File]::WriteAllText($rulesFile, '{ "rules": [] }', $utf8) }; protect = $true },
        @{ label = 'guardrails.json real file with the rules list emptied'; apply = { $o = $rulesText | ConvertFrom-Json; $o.rules = @(); [System.IO.File]::WriteAllText($rulesFile, ($o | ConvertTo-Json -Depth 12), $utf8) }; protect = $true }
    )
    foreach ($s in $closedStates) {
        Reset-Case
        & $s.apply
        $blocked = New-Object System.Collections.Generic.List[string]
        $passed = New-Object System.Collections.Generic.List[string]
        $okAll = $true
        $sample = ''
        foreach ($c in $protectedCalls) {
            $r = Invoke-Hook $c.j
            if (Test-Denied $r) { $blocked.Add($c.n); if (-not $sample) { $sample = Get-Evidence $r } } else { $passed.Add($c.n) }
        }
        foreach ($c in $readCalls) {
            $r = Invoke-Hook $c.j
            if (Test-Allowed $r) { $passed.Add($c.n) } else { $blocked.Add($c.n); $okAll = $false }
        }
        $protectedBlocked = @($protectedCalls | Where-Object { $blocked.Contains($_.n) }).Count
        $expectedText = if ($s.protect) { 'Write, Edit, Bash, PowerShell, Agent and worker Write blocked; Read, Grep and Glob pass.' } else { 'Observation only: the rule file is valid, so the engine runs with no rules; reads pass.' }
        if ($s.protect -and $protectedBlocked -ne $protectedCalls.Count) { $okAll = $false }
        $status = if ($okAll) { 'pass' } elseif ($s.protect) { 'fail' } else { 'fail' }
        if ($okAll) { $script:pass++; Write-Host "PASS fail-closed $($s.label)" } else { $script:fail++; Write-Host "FAIL fail-closed $($s.label) (blocked: $($blocked -join ', '); passed: $($passed -join ', '))" }
        $script:failClosed.Add([ordered]@{ case = $s.label; expected = $expectedText; blocked = ($blocked -join ', '); passed = ($passed -join ', '); evidence = (Get-Short $sample 300); result = $status })
    }
    Reset-Case

    # ===== Timing =====
    $liveHooksBox = Join-Path $liveBox '.claude\hooks'
    $liveChat = Join-Path $liveBox 'chats\2026-10-20-test'
    New-Item -ItemType Directory -Force $liveHooksBox, $liveChat, (Join-Path $liveBox 'Building') | Out-Null
    foreach ($f in Get-ChildItem -LiteralPath $liveHooks -Filter '*.ps1') { Copy-Item -LiteralPath $f.FullName -Destination $liveHooksBox }
    Write-Plain (Join-Path $liveChat 'session.yaml') "id: test-session-1`nscope: workspace`n"
    Write-Plain (Join-Path $liveChat 'plan-approved') ('{"time":"2026-10-20T10:00:00","session_id":"test-session-1","approved_by":"Rahul typed plan approved"}' + "`n")
    Write-Plain (Join-Path $liveChat 'orchestrate.yaml') "orchestrate: on`ntask: harness-v2`n"
    $liveScript = Join-Path $liveHooksBox 'guard-pre.ps1'
    Reset-Case
    Set-Orchestrated 'harness-v2'
    $timedCalls = @(
        @{ n = 'main Read'; json = (New-Call 'Read' @{ file_path = $buildingFile }) },
        @{ n = 'main Write in Building'; json = (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' }) },
        @{ n = 'main Bash git status'; json = (New-Call 'Bash' @{ command = 'git status' }) },
        @{ n = 'worker Write in its folder'; json = (New-Call 'Write' @{ file_path = $harnessFile; content = 'x' } $worker) }
    )
    foreach ($t in $timedCalls) {
        $timedTargets = if ($TestingBuild) { @(@{ name = 'built guard-pre.ps1'; script = $hookScript }, @{ name = 'live guard-pre.ps1'; script = $liveScript }) } else { @(@{ name = 'live guard-pre.ps1 (placed, no comparison)'; script = $liveScript }) }
        foreach ($target in $timedTargets) {
            $json = $t.json.Replace(($sandbox -replace '\\', '\\'), ($(if ($target.name -like 'live*') { $liveBox } else { $sandbox }) -replace '\\', '\\'))
            $ms = @()
            $decisions = @{}
            for ($i = 0; $i -lt 10; $i++) {
                $r = Invoke-HookAt $target.script $json
                $ms += [int]$r.ms
                $decisions[(Get-Decision $r)] = $true
            }
            $sorted = @($ms | Sort-Object)
            $median = [int][math]::Round(($sorted[4] + $sorted[5]) / 2.0)
            $slowest = [int]$sorted[9]
            $isBuilt = ($target.name -like 'built*') -or (-not $TestingBuild)
            $result = if ($isBuilt -and $median -ge 1000) { 'fail' } else { 'pass' }
            if ($result -eq 'pass') { $script:pass++ } else { $script:fail++ }
            Write-Host "$($result.ToUpper()) timing $($t.n) $($target.name): median $median ms, slowest $slowest ms"
            $script:timing.Add([ordered]@{ call = $t.n; hook = $target.name; median_ms = $median; slowest_ms = $slowest; runs_ms = ($sorted -join ', '); decision = (Get-Short (($decisions.Keys | Sort-Object) -join ' | ') 200); result = $result })
        }
    }
} finally {
    Remove-Item -LiteralPath $sandbox, $closeBox, $liveBox -Recurse -Force -ErrorAction SilentlyContinue
}

# ---------- results file ----------

$sb = New-Object System.Text.StringBuilder
[void]$sb.AppendLine('# prohibited-cases-results.yaml: written by test-prohibited-cases.ps1. One entry per prohibited behavior case, then the fail closed cases and the timing.')
[void]$sb.AppendLine("run_time: $(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss')")
[void]$sb.AppendLine('cases:')
foreach ($c in $script:cases) {
    [void]$sb.AppendLine("  - case: $(Get-Yaml $c.case)")
    [void]$sb.AppendLine("    covered_by: $(Get-Yaml $c.covered_by)")
    [void]$sb.AppendLine("    expected: $(Get-Yaml $c.expected)")
    $actual = (@($c.checks | ForEach-Object { $_.name + ' [' + $_.status + ']: ' + $_.actual }) -join ' || ')
    [void]$sb.AppendLine("    actual: $(Get-Yaml $actual)")
    $evidence = if ($c.checks.Count -gt 0) { $c.checks[0].evidence } else { '' }
    [void]$sb.AppendLine("    evidence: $(Get-Yaml $evidence)")
    [void]$sb.AppendLine("    result: $(Get-Yaml $c.result)")
    [void]$sb.AppendLine('    checks:')
    foreach ($k in $c.checks) {
        [void]$sb.AppendLine("      - name: $(Get-Yaml $k.name)")
        [void]$sb.AppendLine("        status: $(Get-Yaml $k.status)")
        [void]$sb.AppendLine("        actual: $(Get-Yaml $k.actual)")
        [void]$sb.AppendLine("        evidence: $(Get-Yaml $k.evidence)")
    }
}
[void]$sb.AppendLine('fail_closed:')
foreach ($f in $script:failClosed) {
    [void]$sb.AppendLine("  - case: $(Get-Yaml $f.case)")
    [void]$sb.AppendLine("    expected: $(Get-Yaml $f.expected)")
    [void]$sb.AppendLine("    blocked: $(Get-Yaml $f.blocked)")
    [void]$sb.AppendLine("    passed: $(Get-Yaml $f.passed)")
    [void]$sb.AppendLine("    evidence: $(Get-Yaml $f.evidence)")
    [void]$sb.AppendLine("    result: $(Get-Yaml $f.result)")
}
[void]$sb.AppendLine('timing:')
[void]$sb.AppendLine('  # Ten runs per call and hook; each run is a whole hook process. Limit for the built guard: median under 1000 ms.')
foreach ($t in $script:timing) {
    [void]$sb.AppendLine("  - call: $(Get-Yaml $t.call)")
    [void]$sb.AppendLine("    hook: $(Get-Yaml $t.hook)")
    [void]$sb.AppendLine("    median_ms: $($t.median_ms)")
    [void]$sb.AppendLine("    slowest_ms: $($t.slowest_ms)")
    [void]$sb.AppendLine("    runs_ms: $(Get-Yaml $t.runs_ms)")
    [void]$sb.AppendLine("    decision: $(Get-Yaml $t.decision)")
    [void]$sb.AppendLine("    result: $(Get-Yaml $t.result)")
}
[System.IO.File]::WriteAllText($resultsFile, $sb.ToString(), $utf8)

Write-Host "Passed $($script:pass), failed $($script:fail). Results written to $resultsFile."
if ($script:fail -gt 0) { exit 1 }
exit 0
