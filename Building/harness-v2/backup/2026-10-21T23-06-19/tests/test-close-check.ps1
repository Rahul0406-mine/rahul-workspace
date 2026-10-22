# test-close-check.ps1: tests for close-check.ps1 and the Add-PendingWarnings helper in chat-lib.ps1.
# Builds a sandbox workspace in the temporary folder, runs each case, deletes the sandbox, exits 1 on any failure.
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File Building/harness-v2/tests/test-close-check.ps1
# Run placed: powershell -NoProfile -ExecutionPolicy Bypass -File tests/test-close-check.ps1

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'test-paths.ps1')
$build = $HarnessUnderTest
$sandbox = Join-Path $env:TEMP ('close-check-test-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$hooks = Join-Path $sandbox '.claude\hooks'
$templates = Join-Path $sandbox '.claude\templates'
$records = Join-Path $sandbox 'archive\records'
$chats = Join-Path $sandbox 'chats'
$chat = Join-Path $chats '2026-10-20-test'
New-Item -ItemType Directory -Force $hooks, $templates, $records, $chat | Out-Null
Copy-Item (Join-Path $build 'hooks\chat-lib.ps1') $hooks
Copy-Item (Join-Path $build 'hooks\close-check.ps1') $hooks

$script:pass = 0
$script:fail = 0
$hookScript = Join-Path $hooks 'close-check.ps1'
$permFile = Join-Path $chat 'permissions.json'
$pendingFile = Join-Path $chat 'pending-warnings.json'
$changesFile = Join-Path $chat 'changes.jsonl'
$stateFile = Join-Path $chat 'state.yaml'
$sessionFile = Join-Path $chat 'session.yaml'
$transcript = Join-Path $sandbox 'transcript.jsonl'
$handoff = Join-Path $sandbox 'HANDOFF.md'
$decisions = Join-Path $sandbox 'decisions.jsonl'
$archiveFile = Join-Path $records 'decisions-archive.jsonl'
$mapFile = Join-Path $sandbox 'workspace.yaml'
$utf8 = New-Object System.Text.UTF8Encoding $false
$emDash = [string][char]0x2014

function Report([string]$Name, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass++; Write-Host "PASS $Name $Detail" } else { $script:fail++; Write-Host "FAIL $Name $Detail" }
}

function Write-Plain([string]$Path, [string]$Text) {
    [System.IO.File]::WriteAllText($Path, $Text, $utf8)
}

function Set-Age([string]$Path, [int]$MinutesAgo) {
    (Get-Item -LiteralPath $Path).LastWriteTime = (Get-Date).AddMinutes(-$MinutesAgo)
}

function New-Transcript([string]$FinalText) {
    # Line shapes follow a real transcript: type, timestamp (UTC) and message with role and content.
    $promptAt = (Get-Date).AddMinutes(-5).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    $midAt = (Get-Date).AddMinutes(-4).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    $endAt = (Get-Date).AddMinutes(-3).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    $earlier = (Get-Date).AddMinutes(-60).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    $rows = @(
        [ordered]@{ type = 'user'; timestamp = $earlier; message = [ordered]@{ role = 'user'; content = 'an earlier prompt' } }
        [ordered]@{ type = 'assistant'; timestamp = $earlier; message = [ordered]@{ role = 'assistant'; content = @([ordered]@{ type = 'text'; text = "earlier reply with a dash $emDash and A1" }) } }
        [ordered]@{ type = 'queue-operation'; timestamp = $promptAt }
        [ordered]@{ type = 'user'; timestamp = $promptAt; message = [ordered]@{ role = 'user'; content = @([ordered]@{ type = 'text'; text = 'do the work' }) } }
        [ordered]@{ type = 'assistant'; timestamp = $midAt; message = [ordered]@{ role = 'assistant'; content = @([ordered]@{ type = 'thinking'; thinking = '' }, [ordered]@{ type = 'tool_use'; name = 'Write'; input = [ordered]@{ note = "tool call $emDash B2" } }) } }
        [ordered]@{ type = 'user'; timestamp = $midAt; message = [ordered]@{ role = 'user'; content = @([ordered]@{ type = 'tool_result'; content = 'ok' }) } }
        [ordered]@{ type = 'assistant'; timestamp = $endAt; message = [ordered]@{ role = 'assistant'; content = @([ordered]@{ type = 'text'; text = $FinalText }) } }
    )
    $text = ($rows | ForEach-Object { $_ | ConvertTo-Json -Compress -Depth 8 }) -join "`n"
    Write-Plain $transcript ($text + "`n")
}

function Add-Row([string]$Tool, [string]$Path, [int]$MinutesAgo = 2, [string]$Description = '') {
    $row = [ordered]@{ time = (Get-Date).AddMinutes(-$MinutesAgo).ToString('yyyy-MM-ddTHH:mm:ss'); tool = $Tool }
    if ($Path) { $row['path'] = $Path } else { $row['description'] = $Description }
    [System.IO.File]::AppendAllText($changesFile, (($row | ConvertTo-Json -Compress) + "`n"), $utf8)
}

function Reset-Case {
    # A quiet baseline: valid scope, state current, no rows, clean reply, HANDOFF untouched and valid.
    Remove-Item -LiteralPath $permFile, $pendingFile, $changesFile -Force -ErrorAction SilentlyContinue
    if (Test-Path -LiteralPath $handoff -PathType Container) { Remove-Item -LiteralPath $handoff -Recurse -Force }
    Write-Plain $sessionFile "id: test-session-1`nscope: workspace`n"
    Write-Plain $stateFile "plans: []`nstep: working`n"
    Write-Plain $changesFile ''
    Write-Plain (Join-Path $templates 'handoff.template.md') "# Title`n`n## First`ntext`n`n## Second`ntext`n`n## Third`ntext`n"
    Write-Plain $handoff "# Title`n`n## First`nx`n`n## Second`nx`n`n## Third`nx`n"
    Set-Age $handoff 60
    Write-Plain $mapFile "files:`n  - scripts/known.ps1`n  - HANDOFF.md`n"
    Write-Plain $decisions ('{"id":"DEC-1","text":"first"}' + "`n")
    Set-Age $decisions 60
    Write-Plain $archiveFile ('{"id":"DEC-0","text":"old"}' + "`n")
    New-Transcript 'All done. The change is saved.'
}

function New-Fixture([hashtable]$Overrides = @{}) {
    $f = [ordered]@{ hook_event_name = 'Stop'; session_id = 'test-session-1'; transcript_path = $transcript }
    foreach ($k in $Overrides.Keys) { $f[$k] = $Overrides[$k] }
    return ($f | ConvertTo-Json -Compress -Depth 5)
}

function Invoke-Hook([string]$Json) {
    # Pipe UTF-8 like Claude Code does; Windows PowerShell would otherwise send ASCII.
    $OutputEncoding = New-Object System.Text.UTF8Encoding $false
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    # Starts the hook with no console window (a plain child powershell flashes a window on Rahul's screen).
    $psi = New-Object System.Diagnostics.ProcessStartInfo 'powershell.exe', ('-NoProfile -ExecutionPolicy Bypass -File "' + $hookScript + '"')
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

function Get-Pending {
    if (-not (Test-Path -LiteralPath $pendingFile)) { return @() }
    $v = [System.IO.File]::ReadAllText($pendingFile) | ConvertFrom-Json
    $items = @()
    foreach ($x in $v) { $items += [string]$x }
    return $items
}

function Test-Clean([string]$Name) {
    $r = Invoke-Hook (New-Fixture)
    $p = @(Get-Pending)
    Report $Name ($p.Count -eq 0 -and $r.code -eq 0 -and $r.output -eq '') "(warnings: $($p -join ' / '))"
}

function Test-Warns([string]$Name, [string]$Pattern) {
    $r = Invoke-Hook (New-Fixture)
    $p = @(Get-Pending)
    $hits = @($p | Where-Object { $_ -match $Pattern })
    $logged = @(Get-Content -LiteralPath $changesFile | Where-Object { $_ -match '"tool":"Stop"' -and $_ -match 'close check: ' }).Count
    Report $Name ($hits.Count -eq 1 -and $p.Count -eq 1 -and $logged -eq 1 -and $r.code -eq 0 -and $r.output -eq '') "(warnings: $($p -join ' / '))"
}

try {
    # Handoff layout and size
    Reset-Case; Write-Plain $handoff "# Title`n`n## First`nx`n`n## Second`nx`n`n## Third`nx`nmore`n"
    Add-Row 'Write' $handoff
    Test-Clean 'handoff-with-template-headings-passes'

    Reset-Case; Write-Plain $handoff "# Title`n`n## First`nx`n`n## Third`nx`n"
    Test-Warns 'handoff-missing-heading-warns' 'HANDOFF\.md does not have'

    Reset-Case; Write-Plain $handoff ("# Title`n`n## First`nx`n`n## Second`nx`n`n## Third`n" + ((1..90 | ForEach-Object { "line $_" }) -join "`n") + "`n")
    Add-Row 'Write' $handoff
    Test-Warns 'handoff-over-line-limit-warns' 'limit is 80'

    Reset-Case; Write-Plain $handoff "# Title`n`n## Only`n"; Set-Age $handoff 60
    Test-Clean 'handoff-not-written-this-reply-is-not-checked'

    # State file kept current
    Reset-Case; Add-Row 'Edit' (Join-Path $sandbox 'scripts\known.ps1'); Set-Age $stateFile 0
    Test-Clean 'state-updated-after-change-passes'

    Reset-Case; Add-Row 'Edit' (Join-Path $sandbox 'scripts\known.ps1'); Set-Age $stateFile 60
    Test-Warns 'state-stale-after-change-warns' 'state\.yaml was not updated'

    Reset-Case; Set-Age $stateFile 60
    Test-Clean 'read-only-reply-passes'

    Reset-Case; Add-Row 'Edit' (Join-Path $sandbox 'scripts\known.ps1') 30; Set-Age $stateFile 60
    Test-Clean 'changes-from-an-earlier-reply-are-ignored'

    Reset-Case; Add-Row 'Write' (Join-Path $chat 'plan-x.md'); Set-Age $stateFile 60
    Test-Clean 'changes-inside-the-chat-folder-do-not-need-state'

    # Em dashes and code labels in the reply
    Reset-Case; New-Transcript "Done $emDash saved."
    Test-Warns 'reply-with-em-dash-warns' 'em dash'

    Reset-Case; New-Transcript 'Step A1 is finished.'
    Test-Warns 'reply-with-code-label-warns' 'code label'

    Reset-Case
    Test-Clean 'clean-reply-passes'

    Reset-Case; New-Transcript "Use the file named ``A1`` or ``$emDash`` here, and A12B is a word."
    Test-Clean 'labels-inside-backticks-are-ignored'

    # Scope recorded and off-scope noted
    Reset-Case
    Test-Clean 'valid-scope-passes'

    Reset-Case; Write-Plain $sessionFile "id: test-session-1`nscope:`n"; Add-Row 'Edit' (Join-Path $sandbox 'scripts\known.ps1'); Set-Age $stateFile 0
    Test-Warns 'empty-scope-warns' 'scope in session\.yaml is empty'

    Reset-Case; Write-Plain $sessionFile "id: test-session-1`nscope:`n"
    Test-Clean 'empty-scope-on-a-brand-new-chat-passes'

    Reset-Case; Write-Plain $sessionFile "id: test-session-1`nscope: banana`n"
    Test-Warns 'unknown-scope-warns' 'must be job-hunt'

    Reset-Case; Write-Plain $sessionFile "id: test-session-1`nscope: off-scope`n"
    Test-Warns 'off-scope-without-line-warns' 'no "off scope" line'

    Reset-Case; Write-Plain $sessionFile "id: test-session-1`nscope: off-scope`n"; Write-Plain $stateFile "plans: []`noff scope: changed a personal setting`n"
    Test-Clean 'off-scope-with-line-passes'

    # Plan files named in the state file exist
    Reset-Case; Write-Plain $stateFile "plans:`n  - {name: x, file: plan-x.md, status: in_progress}`n"; Write-Plain (Join-Path $chat 'plan-x.md') "# Plan: x`n"
    Test-Clean 'plan-file-present-passes'
    Remove-Item -LiteralPath (Join-Path $chat 'plan-x.md') -Force

    Reset-Case; Write-Plain $stateFile "plans:`n  - {name: y, file: plan-y.md, status: in_progress}`n"
    Test-Warns 'plan-named-but-missing-warns' 'plan-y\.md'

    Reset-Case
    Test-Clean 'no-plan-passes'

    # New files are named in the workspace map
    Reset-Case; Add-Row 'Write' (Join-Path $sandbox 'scripts\known.ps1'); Set-Age $stateFile 0
    Test-Clean 'new-file-with-map-entry-passes'

    Reset-Case; Add-Row 'Write' (Join-Path $sandbox 'scripts\brand-new.ps1'); Set-Age $stateFile 0
    Test-Warns 'new-file-without-map-entry-warns' 'scripts/brand-new\.ps1'

    Reset-Case; Add-Row 'Write' (Join-Path $sandbox 'Building\task\file.md'); Add-Row 'Write' (Join-Path $sandbox 'archive\x.md'); Add-Row 'Write' 'D:\elsewhere\y.md'; Set-Age $stateFile 0
    Test-Clean 'file-inside-building-or-outside-the-workspace-ignored'

    # Replaced decisions are in the archive
    Reset-Case; Write-Plain $decisions ('{"id":"DEC-1","text":"first"}' + "`n" + '{"id":"DEC-2","text":"new","supersedes":"DEC-0"}' + "`n"); Set-Age $decisions 0
    Test-Clean 'supersede-with-archive-line-passes'

    Reset-Case; Write-Plain $decisions ('{"id":"DEC-2","text":"new","supersedes":"DEC-9"}' + "`n"); Set-Age $decisions 0
    Test-Warns 'supersede-without-archive-line-warns' 'DEC-9'

    Reset-Case; Write-Plain $decisions ('{"id":"DEC-1","text":"first"}' + "`n" + '{"id":"DEC-3","text":"plain","supersedes":null}' + "`n"); Set-Age $decisions 0
    Test-Clean 'plain-new-decision-passes'

    Reset-Case; Write-Plain $decisions ('{"id":"DEC-2","text":"new","supersedes":"earlier proposal to convert HANDOFF.md"}' + "`n"); Set-Age $decisions 0
    Test-Clean 'supersede-with-free-text-and-no-id-passes'

    Reset-Case; Write-Plain $decisions ('{"id":"DEC-2","text":"new","supersedes":"DEC-9 (kinds part only)"}' + "`n"); Set-Age $decisions 0
    Test-Clean 'partial-supersede-passes'

    Reset-Case; Write-Plain $decisions ('{"id":"DEC-2","text":"new","supersedes":"DEC-9 and the browser part of DEC-8"}' + "`n"); Set-Age $decisions 0
    Test-Warns 'part-word-elsewhere-still-checks-each-id' 'DEC-9'

    Reset-Case; Write-Plain $decisions ('{"id":"DEC-2","text":"new","supersedes":"DEC-9 (remove mentions on rewrite)"}' + "`n"); Set-Age $decisions 0
    Test-Warns 'supersede-id-inside-text-without-archive-line-warns' 'DEC-9'

    Reset-Case; Write-Plain $decisions ('{"id":"DEC-2","text":"new","supersedes":"DEC-9"}' + "`n"); Set-Age $decisions 60
    Test-Clean 'decisions-not-written-this-reply-is-not-checked'

    # Permission ends at the end of the reply
    Reset-Case; Write-Plain $permFile '{"time":"now","words":["place"]}'
    $null = Invoke-Hook (New-Fixture)
    Report 'permissions-deleted-at-stop' (-not (Test-Path $permFile))

    Reset-Case; Write-Plain $permFile '{"time":"old","words":["delete"]}'; Set-Age $permFile 600
    $null = Invoke-Hook (New-Fixture)
    Report 'stale-permission-removed-at-stop' (-not (Test-Path $permFile))

    # nested-map-entry-counts-as-named
    Reset-Case; Write-Plain $mapFile ("files:`n  .claude/hooks/:`n    chat-lib.ps1: shared helpers`n"); Add-Row 'Write' (Join-Path $sandbox '.claude\hooks\chat-lib.ps1'); Set-Age $stateFile 0
    Test-Clean 'nested-map-entry-counts-as-named'

    # file-name-under-another-folder-warns
    Reset-Case; Write-Plain $mapFile ("files:`n  scripts/:`n    old.ps1: old`n  other/:`n    new.ps1: other`n"); Add-Row 'Write' (Join-Path $sandbox 'scripts\new.ps1'); Set-Age $stateFile 0
    Test-Warns 'file-name-under-another-folder-warns' 'not named in workspace.yaml'

    # file-name-as-part-of-a-longer-name-warns
    Reset-Case; Write-Plain $mapFile ("files:`n  .claude/hooks/:`n    chat-lib.ps1: shared helpers`n"); Add-Row 'Write' (Join-Path $sandbox '.claude\hooks\lib.ps1'); Set-Age $stateFile 0
    Test-Warns 'file-name-as-part-of-a-longer-name-warns' 'not named in workspace.yaml'

    # file-in-its-own-folder-block-is-mapped
    Reset-Case; Write-Plain $mapFile ("files:`n  other/:`n    new.ps1: other`n  scripts/:`n    old.ps1: old`n    new.ps1: new`n  last/:`n    z.ps1: z`n"); Add-Row 'Write' (Join-Path $sandbox 'scripts\new.ps1'); Set-Age $stateFile 0
    Test-Clean 'file-in-its-own-folder-block-is-mapped'

    # full-path-as-part-of-a-longer-path-warns
    Reset-Case; Write-Plain $mapFile ("files:`n  - scripts/a.ps1.bak`n"); Add-Row 'Write' (Join-Path $sandbox 'scripts\a.ps1'); Set-Age $stateFile 0
    Test-Warns 'full-path-as-part-of-a-longer-path-warns' 'not named in workspace.yaml'

    # long-reply-still-finds-the-prompt
    Reset-Case; New-Transcript "Done $emDash saved."
    $tlines = [System.Collections.Generic.List[string]]([System.IO.File]::ReadAllLines($transcript, $utf8))
    $toolAt = (Get-Date).AddMinutes(-4).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
    $toolLine = ([ordered]@{ type = 'assistant'; timestamp = $toolAt; message = [ordered]@{ role = 'assistant'; content = @([ordered]@{ type = 'tool_use'; name = 'Read'; input = [ordered]@{ file_path = 'x' } }) } } | ConvertTo-Json -Compress -Depth 8)
    $tlines.InsertRange(4, [string[]]@(1..1000 | ForEach-Object { $toolLine }))
    Write-Plain $transcript (($tlines -join "`n") + "`n")
    Test-Warns 'long-reply-still-finds-the-prompt' 'em dash'

    # never-prints-anything (a reply that triggers many warnings)
    Reset-Case; New-Transcript "Bad $emDash A1"; Write-Plain $sessionFile "id: test-session-1`nscope: banana`n"
    $r = Invoke-Hook (New-Fixture)
    Report 'never-prints-anything' ($r.output -eq '' -and $r.code -eq 0 -and @(Get-Pending).Count -ge 3) "(warnings: $(@(Get-Pending).Count))"

    # worker-call-does-nothing
    Reset-Case; Write-Plain $permFile '{"time":"now","words":["place"]}'; New-Transcript "Bad $emDash"
    $r = Invoke-Hook (New-Fixture @{ agent_id = 'worker-1'; agent_type = 'executor' })
    Report 'worker-call-does-nothing' ((Test-Path $permFile) -and -not (Test-Path $pendingFile) -and $r.code -eq 0 -and $r.output -eq '')

    # idle-run-does-nothing
    Reset-Case; Write-Plain $permFile '{"time":"now","words":["place"]}'
    $env:IDLE_WRAPUP_SESSION = 'test-session-1'
    try { $r = Invoke-Hook (New-Fixture) } finally { Remove-Item Env:IDLE_WRAPUP_SESSION -ErrorAction SilentlyContinue }
    Report 'idle-run-does-nothing' ((Test-Path $permFile) -and $r.code -eq 0 -and $r.output -eq '')

    # missing-chat-folder-exits-zero
    Reset-Case
    $before = @(Get-ChildItem $chats -Directory).Count
    $r = Invoke-Hook (New-Fixture @{ session_id = 'no-such-session' })
    $after = @(Get-ChildItem $chats -Directory).Count
    Report 'missing-chat-folder-exits-zero' ($before -eq $after -and $r.code -eq 0 -and $r.output -eq '' -and -not (Test-Path $pendingFile))

    # malformed-input-exits-zero
    Reset-Case
    $r = Invoke-Hook 'not json'
    Report 'malformed-input-exits-zero' ($r.code -eq 0 -and $r.output -eq '')

    # one-failing-check-does-not-stop-the-others (HANDOFF.md is a folder, so its check fails; the em dash check still runs)
    Reset-Case; Remove-Item -LiteralPath $handoff -Force; New-Item -ItemType Directory $handoff | Out-Null; New-Transcript "Bad $emDash"
    Add-Row 'Write' $handoff
    $r = Invoke-Hook (New-Fixture)
    $p = @(Get-Pending)
    Report 'one-failing-check-does-not-stop-the-others' ($r.code -eq 0 -and $r.output -eq '' -and @($p | Where-Object { $_ -match 'em dash' }).Count -eq 1) "(warnings: $($p -join ' / '))"
    Remove-Item -LiteralPath $handoff -Recurse -Force

    # warnings-merge-with-earlier-pending
    Reset-Case; Write-Plain $pendingFile '["An earlier warning."]'; New-Transcript "Bad $emDash"
    $r = Invoke-Hook (New-Fixture)
    $p = @(Get-Pending)
    Report 'warnings-merge-with-earlier-pending' ($p.Count -eq 2 -and $p[0] -eq 'An earlier warning.' -and $p[1] -match 'em dash') "(warnings: $($p -join ' / '))"

    # no-transcript-uses-the-last-ten-minutes
    Reset-Case; Remove-Item -LiteralPath $transcript -Force; Add-Row 'Edit' (Join-Path $sandbox 'scripts\known.ps1') 3; Set-Age $stateFile 60
    Test-Warns 'no-transcript-uses-the-last-ten-minutes' 'state\.yaml was not updated'

    # pending file is a valid JSON array without a byte order mark
    Reset-Case; New-Transcript "Bad $emDash"
    $null = Invoke-Hook (New-Fixture)
    $bytes = [System.IO.File]::ReadAllBytes($pendingFile)
    $noBom = -not ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF)
    $txt = [System.IO.File]::ReadAllText($pendingFile).Trim()
    Report 'pending-file-is-a-json-array-without-byte-order-mark' ($noBom -and $txt.StartsWith('[') -and $txt.EndsWith(']'))

    # runs-under-two-seconds
    Reset-Case
    $r = Invoke-Hook (New-Fixture)
    Report 'runs-under-two-seconds' ($r.ms -lt 2000) "($($r.ms) ms)"

    # Large transcripts: filler assistant lines, then a real prompt and a reply with an em dash.
    $big = Join-Path $sandbox 'big-transcript.jsonl'
    function New-BigTranscript([int]$FillerLines, [int]$FillerChars) {
        $earlier = (Get-Date).AddMinutes(-60).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
        $promptAt = (Get-Date).AddMinutes(-5).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
        $endAt = (Get-Date).AddMinutes(-3).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ss.fffZ')
        $fill = ([ordered]@{ type = 'assistant'; timestamp = $earlier; message = [ordered]@{ role = 'assistant'; content = @([ordered]@{ type = 'text'; text = ('x' * $FillerChars) }) } } | ConvertTo-Json -Compress -Depth 8)
        $prompt = ([ordered]@{ type = 'user'; timestamp = $promptAt; message = [ordered]@{ role = 'user'; content = 'do the work' } } | ConvertTo-Json -Compress -Depth 8)
        $reply = ([ordered]@{ type = 'assistant'; timestamp = $endAt; message = [ordered]@{ role = 'assistant'; content = @([ordered]@{ type = 'text'; text = "Done $emDash saved." }) } } | ConvertTo-Json -Compress -Depth 8)
        $sb = New-Object System.Text.StringBuilder
        for ($i = 0; $i -lt $FillerLines; $i++) { $null = $sb.Append($fill).Append("`n") }
        $null = $sb.Append($prompt).Append("`n").Append($reply).Append("`n")
        [System.IO.File]::WriteAllText($big, $sb.ToString(), $utf8)
    }
    function Test-BigTranscript([string]$Name, [int]$FillerLines, [int]$FillerChars, [int]$LimitMs) {
        Reset-Case; New-BigTranscript $FillerLines $FillerChars
        $size = [math]::Round((Get-Item -LiteralPath $big).Length / 1MB, 1)
        $r = Invoke-Hook (New-Fixture @{ transcript_path = $big })
        $p = @(Get-Pending)
        Report $Name ($r.ms -lt $LimitMs -and $r.code -eq 0 -and $r.output -eq '' -and @($p | Where-Object { $_ -match 'em dash' }).Count -eq 1) "($size MB, $($r.ms) ms)"
        Remove-Item -LiteralPath $big -Force -ErrorAction SilentlyContinue
    }

    # timing-10-megabyte-transcript-under-five-seconds (fewer than 3000 lines)
    Test-BigTranscript 'timing-10-megabyte-transcript-under-five-seconds' 2500 4000 5000

    # timing-3-megabyte-transcript-under-five-seconds (the shape that was slow: about 1700 lines)
    Test-BigTranscript 'timing-3-megabyte-transcript-under-five-seconds' 1700 2000 5000

    # transcript-over-the-byte-limit-still-finds-the-reply (12 megabytes, prompt in the kept part)
    Test-BigTranscript 'transcript-over-the-byte-limit-still-finds-the-reply' 3000 4000 5000

    # missing-transcript-path-falls-back-to-the-last-ten-minutes
    Reset-Case; Add-Row 'Edit' (Join-Path $sandbox 'scripts\known.ps1') 3; Set-Age $stateFile 60
    $r = Invoke-Hook (New-Fixture @{ transcript_path = (Join-Path $sandbox 'no-such-transcript.jsonl') })
    $p = @(Get-Pending)
    Report 'missing-transcript-path-falls-back-to-the-last-ten-minutes' ($r.code -eq 0 -and $r.output -eq '' -and $p.Count -eq 1 -and $p[0] -match 'state\.yaml was not updated') "(warnings: $($p -join ' / '))"
}
finally {
    Remove-Item -LiteralPath $sandbox -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host "Passed $script:pass, failed $script:fail"
if ($script:fail -gt 0) { exit 1 }
exit 0
