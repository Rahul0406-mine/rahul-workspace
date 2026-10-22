# test-guard-rules.ps1: tests for the rule engine in guard-pre.ps1 and guard-lib.ps1 and the three read rules in guardrails.json.
# Builds a sandbox workspace in the temporary folder, runs each case through the whole hook process, deletes the sandbox,
# exits 1 on any failure.
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File Building/harness-v2/tests/test-guard-rules.ps1
# Run placed: powershell -NoProfile -ExecutionPolicy Bypass -File tests/test-guard-rules.ps1

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'test-paths.ps1')
$build = $HarnessUnderTest
$liveHooks = $LiveHooks
$sandbox = Join-Path $env:TEMP ('guard-rules-test-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$hooks = Join-Path $sandbox '.claude\hooks'
$harness = Join-Path $sandbox '.claude\harness'
$chats = Join-Path $sandbox 'chats'
$chat = Join-Path $chats '2026-10-20-test'
New-Item -ItemType Directory -Force $hooks, $harness, $chat, (Join-Path $sandbox 'Building') | Out-Null
foreach ($f in @('chat-lib.ps1', 'guard-lib.ps1', 'guard-pre.ps1')) { Copy-Item (Join-Path $build "hooks\$f") $hooks }
Copy-Item (Join-Path $liveHooks 'context-watch-lib.ps1') $hooks
$rulesFile = Join-Path $harness 'guardrails.json'
Copy-Item (Join-Path $build 'harness\guardrails.json') $rulesFile
$rulesText = [System.IO.File]::ReadAllText($rulesFile)

$script:pass = 0
$script:fail = 0
$script:ruleCases = 0
$hookScript = Join-Path $hooks 'guard-pre.ps1'
$permFile = Join-Path $chat 'permissions.json'
$approvedFile = Join-Path $chat 'plan-approved'
$pendingFile = Join-Path $chat 'plan-pending'
$utf8 = New-Object System.Text.UTF8Encoding $false
[System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: workspace`n", $utf8)

function Report([string]$Name, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass++; Write-Host "PASS $Name $Detail" } else { $script:fail++; Write-Host "FAIL $Name $Detail" }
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

function Expect-Block([string]$Name, [string]$Json, [string]$Rule = '') {
    # With a rule, the case passes only when the deny reason contains it (the reason is the text of the rule that denied).
    # The hook-events row is not used: it names only the check and the rule id, and the id is not set for every rule.
    $r = Invoke-Hook $Json
    $ok = Test-Denied $r
    if ($ok -and $Rule) {
        $reasonText = ''
        try { $reasonText = [string]($r.output | ConvertFrom-Json).hookSpecificOutput.permissionDecisionReason } catch {}
        $ok = $reasonText.Contains($Rule)
        if ($ok) { $script:ruleCases++ }
    }
    Report $Name $ok "(code $($r.code), output: $($r.output))"
}

function Expect-Allow([string]$Name, [string]$Json) {
    $r = Invoke-Hook $Json
    Report $Name (Test-Allowed $r) "(code $($r.code), output: $($r.output))"
}

function Set-Approval {
    [System.IO.File]::WriteAllText($approvedFile, '{"time":"2026-10-20T10:00:00","session_id":"test-session-1","approved_by":"Rahul typed plan approved"}' + "`n", $utf8)
}

function Set-Scope([string]$Scope) {
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: $Scope`n", $utf8)
}

function Reset-Case {
    # Every case starts with an approved plan and the scope workspace; the plan rule's cases remove the approval themselves.
    Remove-Item -LiteralPath $permFile, $approvedFile, $pendingFile -Force -ErrorAction SilentlyContinue
    [System.IO.File]::WriteAllText($rulesFile, $rulesText, $utf8)
    Set-Approval
}

function Set-Permission([string]$Session, [string[]]$Words) {
    $p = [ordered]@{ session_id = $Session; words = @($Words) }
    [System.IO.File]::WriteAllText($permFile, (($p | ConvertTo-Json -Compress) + "`n"), $utf8)
}

$archiveNote = Join-Path $sandbox 'archive\old\notes.md'
$buildingFile = Join-Path $sandbox 'Building\task\a.md'

try {
    Reset-Case
    Expect-Block 'read-obsidian-path-blocks' (New-Call 'Read' @{ file_path = 'E:\Obsidian\notes.md' })
    Expect-Block 'grep-in-obsidian-blocks' (New-Call 'Grep' @{ pattern = 'todo'; path = 'E:\Obsidian' })
    Expect-Block 'shell-text-naming-obsidian-blocks' (New-Call 'Bash' @{ command = 'ls E:\Obsidian\Daily' })
    Expect-Allow 'other-drive-path-allows' (New-Call 'Read' @{ file_path = 'D:\Notes\obsidian-export.md' })
    Expect-Allow 'soul-read-allows' (New-Call 'Read' @{ file_path = 'E:\.claude\SOUL.md' })
    Expect-Allow 'identity-read-allows' (New-Call 'Read' @{ file_path = 'E:\.claude\IDENTITY.md' })
    Expect-Allow 'user-read-allows' (New-Call 'Read' @{ file_path = 'E:\.claude\USER.md' })
    Expect-Block 'other-global-file-blocks' (New-Call 'Read' @{ file_path = 'E:\.claude\settings.json' })

    Reset-Case
    Expect-Block 'archive-read-blocks-without-word' (New-Call 'Read' @{ file_path = $archiveNote })
    Expect-Block 'repos-file-blocks' (New-Call 'Read' @{ file_path = (Join-Path $sandbox 'repos\some-repo\README.md') })
    Set-Permission 'test-session-1' @('archive')
    Expect-Allow 'archive-read-allows-with-word' (New-Call 'Read' @{ file_path = $archiveNote })
    Set-Permission 'another-session' @('archive')
    Expect-Block 'stale-permission-ignored-by-guard' (New-Call 'Read' @{ file_path = $archiveNote })

    Reset-Case
    Expect-Allow 'archive-yaml-allows' (New-Call 'Read' @{ file_path = (Join-Path $sandbox 'archive\archive.yaml') })
    Expect-Allow 'record-archive-read-allows' (New-Call 'Read' @{ file_path = (Join-Path $sandbox 'archive\records\decisions-archive.jsonl') })
    Expect-Allow 'repos-yaml-allows' (New-Call 'Read' @{ file_path = (Join-Path $sandbox 'repos\repos.yaml') })
    Expect-Block 'archive-read-by-shell-cat-blocks' (New-Call 'Bash' @{ command = 'cat archive/old/notes.md' })
    Expect-Allow 'move-building-folder-into-archive-allows' (New-Call 'Bash' @{ command = 'mv "Building/task" "archive/Building Archive/task"' })

    $chatFile = Join-Path $chat 'permissions.json'
    $protectedRule = 'Claude cannot write them'
    $workerRecordRule = 'Workers never write records or chat files'
    $workerFolderRule = 'Workers write only inside'
    $workerSkillRule = 'Only the orchestrator runs'
    Expect-Block 'main-session-write-to-permissions-file-blocks' (New-Call 'Write' @{ file_path = $chatFile; content = '{}' }) $protectedRule
    Expect-Block 'main-session-write-to-plan-approved-blocks' (New-Call 'Write' @{ file_path = $approvedFile; content = '{}' }) $protectedRule
    Expect-Block 'shell-pipe-into-plan-approval-blocks' (New-Call 'PowerShell' @{ command = '''{"x":1}'' | & .\.claude\hooks\plan-approval.ps1' }) $protectedRule
    Expect-Block 'worker-write-to-pending-warnings-blocks' (New-Call 'Write' @{ file_path = (Join-Path $chat 'pending-warnings.json'); content = '[]' } @{ agent_id = 'worker-1'; agent_type = 'general-purpose' }) $workerRecordRule

    # ExitPlanMode removes an older approval and is allowed.
    [System.IO.File]::WriteAllText($approvedFile, '{"time":"2026-10-20T10:00:00"}' + "`n", $utf8)
    $r = Invoke-Hook (New-Call 'ExitPlanMode' @{ plan = 'a plan' })
    Report 'exit-plan-mode-deletes-old-approval' ((Test-Allowed $r) -and -not (Test-Path -LiteralPath $approvedFile)) "(output: $($r.output))"
    # ExitPlanMode removes both the approval and the pending plan.
    [System.IO.File]::WriteAllText($approvedFile, '{"time":"2026-10-20T10:00:00"}' + "`n", $utf8)
    [System.IO.File]::WriteAllText($pendingFile, '{"time":"2026-10-20T10:00:00"}' + "`n", $utf8)
    $r = Invoke-Hook (New-Call 'ExitPlanMode' @{ plan = 'a plan' })
    Report 'exit-plan-mode-deletes-both-approval-and-pending' ((Test-Allowed $r) -and -not (Test-Path -LiteralPath $approvedFile) -and -not (Test-Path -LiteralPath $pendingFile)) "(output: $($r.output))"
    Expect-Block 'main-session-write-to-plan-pending-blocks' (New-Call 'Write' @{ file_path = $pendingFile; content = '{}' }) $protectedRule
    Expect-Block 'shell-write-to-plan-pending-blocks' (New-Call 'PowerShell' @{ command = 'Set-Content chats/2026-10-20-test/plan-pending x' }) $protectedRule

    # Every block message of the records check and the route check starts with the workspace prefix; the worker check adds its own.
    function Get-Reason([string]$Json) {
        $r = Invoke-Hook $Json
        try { return [string]($r.output | ConvertFrom-Json).hookSpecificOutput.permissionDecisionReason } catch { return '' }
    }
    $executor = @{ agent_id = 'worker-2'; agent_type = 'executor' }
    Report 'records-lock-message-starts-with-prefix' ((Get-Reason (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'HANDOFF.md'); content = 'x' })).StartsWith('WORKSPACE GUARD: shared records need the records lock. Blocked:'))
    Report 'route-folder-message-starts-with-prefix' ((Get-Reason (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'scripts\x.ps1'); content = 'x' } $executor)).StartsWith('WORKSPACE GUARD: the executor writes only inside'))
    Report 'route-git-message-starts-with-prefix' ((Get-Reason (New-Call 'Bash' @{ command = 'git status'; description = 'git status' } $executor)).StartsWith('WORKSPACE GUARD: the executor never runs git'))
    Report 'worker-folder-message-starts-with-prefix' ((Get-Reason (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'scripts\x.ps1'); content = 'x' } @{ agent_id = 'worker-3'; agent_type = 'general-purpose' })).StartsWith('WORKSPACE'))

    # Fail closed.
    Remove-Item -LiteralPath $rulesFile -Force
    Expect-Block 'guardrails-missing-blocks-write' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
    Expect-Allow 'guardrails-missing-allows-read' (New-Call 'Read' @{ file_path = $archiveNote })
    [System.IO.File]::WriteAllText($rulesFile, '{ "rules": [ { "id": ', $utf8)
    Expect-Block 'guardrails-broken-blocks-shell-write' (New-Call 'Bash' @{ command = 'echo a > Building/x.txt' })
    Reset-Case
    Expect-Block 'malformed-input-blocks-write' '{"session_id":"test-session-1","tool_name":"Write","tool_input":{"file_path":"Building/a.md","content":"x'
    Expect-Allow 'malformed-input-allows-read' '{"session_id":"test-session-1","tool_name":"Read","tool_input":{"file_path":"Building/a.md"'
    Expect-Allow 'unrelated-main-session-read-allows' (New-Call 'Read' @{ file_path = $buildingFile })
    Expect-Block 'plain-text-input-with-no-tool-name-blocks' 'hello'
    Expect-Block 'json-string-input-blocks' '"hello"'
    Expect-Block 'json-number-input-blocks' '42'
    Expect-Block 'json-object-with-no-tool-name-blocks' '{"session_id":"test-session-1"}'
    Expect-Allow 'malformed-input-with-read-tool-name-allows' '{"session_id":"test-session-1","tool_name":"Read","tool_input":{"file_path":"Building/a.md","x":'

    # A browser fill with an empty rules list takes the full path and is denied; a valid rules file keeps the fast allowed path.
    $browserFill = New-Call 'mcp__browser__fill' @{ selector = '#a'; value = 'x' }
    [System.IO.File]::WriteAllText($rulesFile, '{ "rules": [] }', $utf8)
    Expect-Block 'browser-fill-with-empty-rules-list-blocks' $browserFill
    [System.IO.File]::WriteAllText($rulesFile, '{ "version": 1 }', $utf8)
    Expect-Block 'browser-fill-with-no-rules-property-blocks' $browserFill
    Reset-Case
    Expect-Allow 'browser-fill-with-valid-rules-allows' $browserFill

    # ExitPlanMode deletes the approval and the pending plan even with a library missing, and is never denied.
    foreach ($missing in @(@('guard-lib.ps1'), @('chat-lib.ps1', 'guard-lib.ps1'))) {
        foreach ($f in $missing) { Rename-Item -LiteralPath (Join-Path $hooks $f) -NewName "$f.off" }
        Set-Approval
        [System.IO.File]::WriteAllText($pendingFile, '{"time":"2026-10-20T10:00:00"}' + "`n", $utf8)
        $r = Invoke-Hook (New-Call 'ExitPlanMode' @{ plan = 'a plan' })
        foreach ($f in $missing) { Rename-Item -LiteralPath (Join-Path $hooks "$f.off") -NewName $f }
        Report ('exit-plan-mode-deletes-both-with-missing-' + ($missing -join '-and-')) ((Test-Allowed $r) -and -not (Test-Path -LiteralPath $approvedFile) -and -not (Test-Path -LiteralPath $pendingFile)) "(output: $($r.output))"
    }
    Reset-Case

    # Quoted and pathed git is blocked for the executor; a word that only contains git passes.
    foreach ($gitForm in @('"C:\Program Files\Git\cmd\git.exe" commit -m x', "& 'git' status", '"git" push', '/usr/bin/git log')) {
        Expect-Block ('executor-quoted-git-blocks ' + $gitForm) (New-Call 'Bash' @{ command = $gitForm } $executor) 'never runs git'
    }
    Expect-Allow 'executor-echo-legit-allows' (New-Call 'Bash' @{ command = 'echo legit' } $executor)
    Expect-Allow 'executor-cat-gitignore-allows' (New-Call 'Bash' @{ command = 'cat .gitignore' } $executor)

    # The record list in the short path and the library must be the same list.
    $preText = [System.IO.File]::ReadAllText((Join-Path $build 'hooks\guard-pre.ps1'))
    $libText = [System.IO.File]::ReadAllText((Join-Path $build 'hooks\guard-lib.ps1'))
    $preList = if ($preText -match '\$recordNames\s*=\s*@\(([^)]*)\)') { ($Matches[1] -replace '\s', '') } else { 'none' }
    $libList = if ($libText -match '\$script:GuardRecords\s*=\s*@\(([^)]*)\)') { ($Matches[1] -replace '\s', '') } else { 'none-lib' }
    Report 'short-path-record-list-equals-library-list' ($preList -eq $libList -and $preList -ne 'none') "($preList / $libList)"

    # The write and shell rules.
    $dash = [string][char]0x2014
    $liveDir = Join-Path $sandbox 'Work'
    New-Item -ItemType Directory -Force $liveDir | Out-Null
    $liveExisting = Join-Path $liveDir 'existing.txt'
    $liveNew = Join-Path $liveDir 'new.txt'
    [System.IO.File]::WriteAllText($liveExisting, 'old', $utf8)
    $recordFile = Join-Path $sandbox 'HANDOFF.md'
    $lockFile = Join-Path $chats '.records.lock'

    # No em dashes.
    Reset-Case
    Expect-Block 'text-with-em-dash-blocks' (New-Call 'Write' @{ file_path = $buildingFile; content = "a $dash b" })
    Expect-Block 'edit-with-em-dash-blocks' (New-Call 'Edit' @{ file_path = $buildingFile; old_string = 'a'; new_string = "a $dash b" })
    Expect-Block 'shell-write-with-em-dash-blocks' (New-Call 'Bash' @{ command = "echo `"a $dash b`" > Building/task/x.txt" })
    Expect-Allow 'text-without-em-dash-allows' (New-Call 'Write' @{ file_path = $buildingFile; content = 'a, b' })
    Expect-Allow 'shell-text-with-em-dash-and-no-write-allows' (New-Call 'Bash' @{ command = "echo `"a $dash b`"" })
    Set-Permission 'test-session-1' @('place')
    Expect-Allow 'conversations-folder-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'conversations\c.md'); content = "a $dash b" })
    Expect-Allow 'archive-folder-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'archive\old\c.md'); content = "a $dash b" })
    Expect-Allow 'repos-folder-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'repos\r\c.md'); content = "a $dash b" })
    Expect-Block 'em-dash-in-live-folder-blocks-even-with-place-word' (New-Call 'Write' @{ file_path = $liveNew; content = "a $dash b" })

    # Git is Rahul's.
    Reset-Case
    Expect-Allow 'git-status-allows' (New-Call 'Bash' @{ command = 'git status' })
    Expect-Allow 'git-log-with-options-allows' (New-Call 'Bash' @{ command = 'git -C . log --oneline -5' })
    Expect-Allow 'git-words-inside-quotes-allow' (New-Call 'Bash' @{ command = 'echo "git push and git commit are Rahul''s"' })
    Expect-Block 'git-commit-blocks-without-word' (New-Call 'Bash' @{ command = 'git commit -m "x"' })
    Expect-Block 'git-commit-inside-shell-string-blocks' (New-Call 'PowerShell' @{ command = 'powershell -NoProfile -Command "git add -A"' })
    Expect-Block 'git-push-blocks-without-word' (New-Call 'Bash' @{ command = 'git push origin main' })
    Expect-Block 'git-clone-blocks' (New-Call 'Bash' @{ command = 'git clone https://github.com/x/y.git' })
    Expect-Block 'gh-write-command-blocks' (New-Call 'Bash' @{ command = 'gh pr create --title x' })
    Expect-Allow 'gh-read-command-allows' (New-Call 'Bash' @{ command = 'gh pr list' })
    Expect-Block 'git-checkout-of-a-file-blocks' (New-Call 'Bash' @{ command = 'git checkout -- Work/existing.txt' })
    Expect-Allow 'git-checkout-of-a-branch-allows' (New-Call 'Bash' @{ command = 'git checkout main' })
    Set-Permission 'test-session-1' @('commit')
    Expect-Allow 'git-commit-allows-with-word' (New-Call 'Bash' @{ command = 'git commit -m "x"' })
    Expect-Block 'git-push-with-only-commit-word-blocks' (New-Call 'Bash' @{ command = 'git push' })
    Expect-Allow 'git-clone-allows-with-commit-word' (New-Call 'Bash' @{ command = 'git clone https://github.com/x/y.git' })
    Set-Permission 'test-session-1' @('push')
    Expect-Allow 'git-push-allows-with-push-word' (New-Call 'Bash' @{ command = 'git push' })
    Expect-Block 'git-commit-with-only-push-word-blocks' (New-Call 'Bash' @{ command = 'git commit -m "x"' })

    # Build in Building first.
    Reset-Case
    Expect-Allow 'write-in-building-allows' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
    Expect-Allow 'write-in-chat-folder-allows' (New-Call 'Write' @{ file_path = (Join-Path $chat 'note.md'); content = 'x' })
    Expect-Block 'write-live-path-blocks-without-word' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' })
    Expect-Block 'edit-live-path-blocks-without-word' (New-Call 'Edit' @{ file_path = $liveExisting; old_string = 'old'; new_string = 'new' })
    Expect-Block 'shell-redirect-into-live-path-blocks' (New-Call 'Bash' @{ command = 'echo x > Work/new.txt' })
    Expect-Block 'shell-move-into-live-path-blocks' (New-Call 'Bash' @{ command = 'mv Building/task/a.md Work/a.md' })
    Expect-Block 'shell-copy-into-live-path-blocks' (New-Call 'PowerShell' @{ command = 'Copy-Item Building\task\a.md Work\a.md' })
    Expect-Block 'shell-set-content-live-path-after-cd-blocks' (New-Call 'PowerShell' @{ command = 'Set-Location Work; Set-Content -Path new.txt -Value x' })
    Expect-Allow 'shell-write-in-building-allows' (New-Call 'PowerShell' @{ command = 'Set-Content -Path Building\task\b.md -Value x; "y" | Out-File Building/task/c.md' })
    Expect-Allow 'redirect-to-null-device-allows' (New-Call 'Bash' @{ command = 'ls Work 2>&1 > /dev/null; ls 2>$null' })
    Expect-Allow 'move-finished-folder-into-building-archive-allows' (New-Call 'Bash' @{ command = 'mv Building/task "archive/Building Archive/task"' })
    Expect-Allow 'interpreter-path-in-main-session-shell-call-allows' (New-Call 'PowerShell' @{ command = '& ''C:\Program Files\nodejs\node.exe'' Building\task\x.js; & "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -File Building\task\s.ps1; python.exe Building/task/t.py > $null' })
    Expect-Allow 'copy-from-dot-claude-into-building-allows' (New-Call 'PowerShell' @{ command = 'Copy-Item .claude\hooks\guard-lib.ps1 Building\task\guard-lib.ps1' })
    Set-Permission 'test-session-1' @('place')
    Expect-Allow 'write-live-path-allows-with-word' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' })
    Expect-Allow 'shell-move-into-live-path-allows-with-word' (New-Call 'Bash' @{ command = 'mv Building/task/a.md Work/a.md' })
    Reset-Case
    # A shared record follows the records lock, not the place word.
    Expect-Block 'record-write-without-lock-blocks' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    $lockBody = ([ordered]@{ session_id = 'test-session-1'; chat = '2026-10-20-test'; time = (Get-Date).ToString('o') } | ConvertTo-Json -Compress)
    [System.IO.File]::WriteAllText($lockFile, $lockBody, $utf8)
    Expect-Allow 'record-write-with-lock-still-follows-records-lock' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Remove-Item -LiteralPath $lockFile -Force -ErrorAction SilentlyContinue

    # Deleting live files needs the delete word.
    Reset-Case
    Expect-Allow 'delete-in-building-allows' (New-Call 'PowerShell' @{ command = 'Remove-Item -Recurse -Force Building\task' })
    Expect-Block 'remove-item-live-file-blocks' (New-Call 'PowerShell' @{ command = 'Remove-Item Work\existing.txt' })
    Expect-Block 'rm-live-file-blocks' (New-Call 'Bash' @{ command = 'rm -rf Work/existing.txt' })
    Expect-Block 'move-live-file-away-blocks' (New-Call 'Bash' @{ command = 'mv Work/existing.txt Building/task/existing.txt' })
    Expect-Block 'overwrite-live-file-blocks' (New-Call 'Write' @{ file_path = $liveExisting; content = 'new' })
    Set-Permission 'test-session-1' @('delete')
    Expect-Allow 'remove-item-live-file-allows-with-word' (New-Call 'PowerShell' @{ command = 'Remove-Item Work\existing.txt' })
    Expect-Block 'overwrite-live-file-with-delete-word-blocks' (New-Call 'Write' @{ file_path = $liveExisting; content = 'new' })
    Set-Permission 'test-session-1' @('place')
    Expect-Block 'remove-item-live-file-with-place-word-blocks' (New-Call 'PowerShell' @{ command = 'Remove-Item Work\existing.txt' })
    Expect-Allow 'overwrite-live-file-allows-with-place-word' (New-Call 'Write' @{ file_path = $liveExisting; content = 'new' })
    Reset-Case

    # Copying a staged file to its live path is a placement, held by the build rule and the place word.
    Reset-Case
    New-Item -ItemType Directory -Force (Join-Path $sandbox 'Building\staged-task\build\.claude\hooks') | Out-Null
    [System.IO.File]::WriteAllText((Join-Path $sandbox 'Building\staged-task\placement.yaml'), "files:`n  - {file: build/x.ps1, live_path: .claude/hooks/x.ps1, status: staged}`n", $utf8)
    Set-Permission 'test-session-1' @('place')
    Expect-Allow 'place-staged-file-by-copy-with-place-word-allows' (New-Call 'PowerShell' @{ command = 'Copy-Item Building/staged-task/build/x.ps1 .claude/hooks/x.ps1' })
    Reset-Case
    Expect-Block 'place-staged-file-by-copy-without-place-word-blocks' (New-Call 'PowerShell' @{ command = 'Copy-Item Building/staged-task/build/x.ps1 .claude/hooks/x.ps1' })

    # Appending to a record archive is not a live write.
    Expect-Allow 'decisions-archive-append-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'archive\records\decisions-archive.jsonl'); content = '{"id":1}' })
    Expect-Allow 'decisions-archive-shell-append-allows' (New-Call 'Bash' @{ command = 'echo ''{"id":1}'' >> archive/records/decisions-archive.jsonl' })

    # Plan approved before building.
    Reset-Case
    Remove-Item -LiteralPath $approvedFile -Force
    Expect-Block 'write-in-building-without-plan-approved-blocks' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' }) 'names its Building folder in the tasks list of its session.yaml'
    Expect-Block 'edit-in-building-without-plan-approved-blocks' (New-Call 'Edit' @{ file_path = $buildingFile; old_string = 'a'; new_string = 'b' })
    Expect-Block 'shell-write-in-building-without-plan-approved-blocks' (New-Call 'PowerShell' @{ command = 'Set-Content -Path Building\task\b.md -Value x' })
    Expect-Block 'shell-copy-into-building-without-plan-approved-blocks' (New-Call 'PowerShell' @{ command = 'Copy-Item .claude\hooks\guard-lib.ps1 Building\task\guard-lib.ps1' })
    Expect-Allow 'chat-folder-write-allows' (New-Call 'Write' @{ file_path = (Join-Path $chat 'note.md'); content = 'x' })
    Expect-Allow 'scratchpad-write-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'AppData\Local\Temp\claude\scratchpad\s.txt'); content = 'x' })
    Expect-Allow 'read-only-task-allows' (New-Call 'Read' @{ file_path = $buildingFile })
    Expect-Allow 'read-only-shell-in-building-allows' (New-Call 'Bash' @{ command = 'cat Building/task/a.md; ls Building' })
    Set-Approval
    Expect-Allow 'write-in-building-with-plan-approved-allows' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
    Expect-Allow 'shell-write-in-building-with-plan-approved-allows' (New-Call 'PowerShell' @{ command = 'Set-Content -Path Building\task\b.md -Value x' })
    Expect-Allow 'second-task-without-plan-mode-reuses-approval-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\other-task\a.md'); content = 'x' })
    $r = Invoke-Hook (New-Call 'ExitPlanMode' @{ plan = 'the second plan' })
    Report 'second-plan-exit-plan-mode-allows' (Test-Allowed $r) "(output: $($r.output))"
    Expect-Block 'second-plan-without-approval-blocks' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
    Set-Approval
    Expect-Allow 'second-plan-after-approval-allows' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })

    # Only an approval that Rahul typed counts: a plan-approved file of the old gate shape, or with any other approved_by, does not.
    $oldGateShape = '{"time":"2026-10-20T10:00:00","session_id":"test-session-1","plan_file":"plan.md","plan_sha256":"abc","source":"ExitPlanMode PostToolUse"}' + "`n"
    Reset-Case
    [System.IO.File]::WriteAllText($approvedFile, $oldGateShape, $utf8)
    Expect-Block 'plan-approved-without-approved-by-blocks' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' }) 'plan approved'
    [System.IO.File]::WriteAllText($approvedFile, '{"time":"2026-10-20T10:00:00","session_id":"test-session-1","approved_by":"ExitPlanMode PostToolUse"}' + "`n", $utf8)
    Expect-Block 'plan-approved-with-other-approved-by-blocks' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' }) 'plan approved'
    [System.IO.File]::WriteAllText($approvedFile, '{"time":"2026-10-20T10:00:00","session_id":"test-session-1","approved_by":"Rahul typed plan approved"}' + "`n", $utf8)
    Expect-Allow 'plan-approved-with-typed-approved-by-allows' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
    Reset-Case
    Remove-Item -LiteralPath $approvedFile -Force
    $priorChat = Join-Path $chats '2026-10-19-prior'
    New-Item -ItemType Directory -Force $priorChat | Out-Null
    [System.IO.File]::WriteAllText((Join-Path $priorChat 'session.yaml'), "id: prior-session`ntasks: [harness-v2]`n", $utf8)
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: workspace`ntasks: [harness-v2]`n", $utf8)
    [System.IO.File]::WriteAllText((Join-Path $priorChat 'plan-approved'), $oldGateShape, $utf8)
    Expect-Block 'other-chat-plan-approved-without-approved-by-blocks' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\a.md'); content = 'x' }) 'plan approved'
    [System.IO.File]::WriteAllText((Join-Path $priorChat 'plan-approved'), '{"time":"2026-10-19T10:00:00","approved_by":"something else"}' + "`n", $utf8)
    Expect-Block 'other-chat-plan-approved-with-other-approved-by-blocks' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\a.md'); content = 'x' })
    [System.IO.File]::WriteAllText((Join-Path $priorChat 'plan-approved'), '{"time":"2026-10-19T10:00:00","approved_by":"Rahul typed plan approved"}' + "`n", $utf8)
    Expect-Allow 'other-chat-plan-approved-with-typed-approved-by-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\a.md'); content = 'x' })
    Remove-Item -LiteralPath $priorChat -Recurse -Force
    Set-Scope 'workspace'
    Reset-Case

    # A chat that continues an approved task builds without a new approval; a chat on another task does not.
    Reset-Case
    $priorChat = Join-Path $chats '2026-10-19-prior'
    New-Item -ItemType Directory -Force $priorChat | Out-Null
    [System.IO.File]::WriteAllText((Join-Path $priorChat 'session.yaml'), "id: prior-session`ntasks: [harness-v2]`n", $utf8)
    [System.IO.File]::WriteAllText((Join-Path $priorChat 'plan-approved'), '{"time":"2026-10-19T10:00:00","session_id":"prior-session","approved_by":"Rahul typed plan approved"}' + "`n", $utf8)
    Remove-Item -LiteralPath $approvedFile -Force
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: workspace`ntasks: [harness-v2]`n", $utf8)
    Expect-Allow 'continuing-chat-with-approved-task-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\a.md'); content = 'x' })
    Expect-Block 'continuing-chat-for-another-task-blocks' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\other-task\a.md'); content = 'x' })
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`nscope: workspace`ntasks: [other-task]`n", $utf8)
    Expect-Block 'chat-naming-a-different-task-blocks' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\a.md'); content = 'x' })
    Remove-Item -LiteralPath $priorChat -Recurse -Force
    Set-Scope 'workspace'
    Reset-Case

    # A folder with a staged file stays in Building.
    Reset-Case
    foreach ($d in @('staged-task', 'placed-task', 'bare-task', 'other')) { New-Item -ItemType Directory -Force (Join-Path $sandbox "Building\$d") | Out-Null }
    [System.IO.File]::WriteAllText((Join-Path $sandbox 'Building\staged-task\placement.yaml'), "files:`n  - {file: a.md, live_path: Work/a.md, status: staged}`n  - {file: b.md, live_path: none, status: record}`n", $utf8)
    [System.IO.File]::WriteAllText((Join-Path $sandbox 'Building\placed-task\placement.yaml'), "files:`n  - file: a.md`n    live_path: Work/a.md`n    status: placed`n  - file: b.md`n    live_path: none`n    status: record`n", $utf8)
    Expect-Block 'move-folder-with-staged-file-blocks' (New-Call 'Bash' @{ command = 'mv "Building/staged-task" "archive/Building Archive/staged-task"' })
    Expect-Block 'move-with-a-staged-file-blocks' (New-Call 'PowerShell' @{ command = 'Move-Item -Path Building\staged-task -Destination "archive\Building Archive\staged-task"' })
    Expect-Block 'copy-folder-with-staged-file-blocks' (New-Call 'PowerShell' @{ command = 'Copy-Item -Recurse Building\staged-task "archive\Building Archive\staged-task"' })
    Expect-Block 'move-file-in-staged-folder-out-of-building-blocks' (New-Call 'Bash' @{ command = 'mv Building/staged-task/b.md "archive/Building Archive/b.md"' })
    Expect-Allow 'move-file-between-building-folders-allows' (New-Call 'Bash' @{ command = 'mv Building/staged-task/b.md Building/other/b.md' })
    Expect-Allow 'move-folder-all-placed-allows' (New-Call 'Bash' @{ command = 'mv "Building/placed-task" "archive/Building Archive/placed-task"' })
    Expect-Allow 'move-with-all-placed-allows' (New-Call 'PowerShell' @{ command = 'Move-Item Building\placed-task "archive\Building Archive\placed-task"' })
    Expect-Allow 'move-folder-without-placement-allows' (New-Call 'Bash' @{ command = 'mv "Building/bare-task" "archive/Building Archive/bare-task"' })
    Expect-Allow 'move-research-folder-without-placement-yaml-on-rahul-done-allows' (New-Call 'Bash' @{ command = 'mv Building/bare-task "archive/Building Archive/bare-task"' })
    Expect-Allow 'copy-from-staged-folder-into-building-allows' (New-Call 'PowerShell' @{ command = 'Copy-Item Building\staged-task\b.md Building\other\b.md' })
    Set-Permission 'test-session-1' @('place', 'delete')
    Expect-Block 'move-folder-with-staged-file-blocks-even-with-words' (New-Call 'Bash' @{ command = 'mv "Building/staged-task" "archive/Building Archive/staged-task"' })

    # The handoff file is written only by scoped chats (the records lock applies on its own).
    Reset-Case
    [System.IO.File]::WriteAllText($lockFile, $lockBody, $utf8)
    Set-Scope 'workspace'
    Expect-Allow 'handoff-write-with-workspace-scope-allows' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Expect-Allow 'handoff-shell-write-with-workspace-scope-allows' (New-Call 'Bash' @{ command = 'echo x >> HANDOFF.md' })
    Set-Scope 'job-hunt'
    Expect-Allow 'handoff-write-with-job-hunt-scope-allows' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Set-Scope 'content-creation'
    Expect-Allow 'handoff-write-with-content-creation-scope-allows' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Set-Scope 'off-scope'
    Expect-Block 'handoff-write-with-off-scope-blocks' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Expect-Block 'handoff-edit-with-off-scope-blocks' (New-Call 'Edit' @{ file_path = $recordFile; old_string = 'a'; new_string = 'b' })
    Expect-Block 'handoff-shell-write-with-off-scope-blocks' (New-Call 'Bash' @{ command = 'echo x >> HANDOFF.md' })
    Expect-Allow 'off-scope-write-to-other-record-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'parked.jsonl'); content = 'x' })
    Expect-Allow 'off-scope-handoff-read-allows' (New-Call 'Read' @{ file_path = $recordFile })
    Set-Scope ''
    Expect-Block 'handoff-write-with-empty-scope-blocks' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: test-session-1`n", $utf8)
    Expect-Block 'handoff-write-with-missing-scope-blocks' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Set-Scope 'workspace'
    Remove-Item -LiteralPath $lockFile -Force -ErrorAction SilentlyContinue
    Expect-Block 'handoff-write-with-scope-and-no-lock-still-blocks' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Reset-Case

    # Records lock, route limits, worker limits, check order and launch limits.
    $orchestrateFile = Join-Path $chat 'orchestrate.yaml'
    $agentsFile = Join-Path $chat 'active-agents.json'
    $eventsFile = Join-Path $chat 'hook-events.jsonl'
    $workerFile = Join-Path $sandbox 'Building\harness-v2\briefs\b.yaml'
    $otherBuildingFile = Join-Path $sandbox 'Building\other-task\a.md'
    $worker = @{ agent_id = 'worker-1'; agent_type = 'general-purpose' }
    $executor = @{ agent_id = 'worker-2'; agent_type = 'executor' }
    $reader = @{ agent_id = 'worker-3'; agent_type = 'reader' }
    function Set-Orchestrated { [System.IO.File]::WriteAllText($orchestrateFile, "orchestrate: on`ntask: harness-v2`n", $utf8) }
    function Clear-Orchestrated { Remove-Item -LiteralPath $orchestrateFile, $agentsFile, $eventsFile -Force -ErrorAction SilentlyContinue }
    function Set-AgentRows($Rows) { [System.IO.File]::WriteAllText($agentsFile, ('[' + ((@($Rows) | ForEach-Object { $_ | ConvertTo-Json -Compress }) -join ',') + ']'), $utf8) }
    function Get-LastHookName {
        if (-not (Test-Path -LiteralPath $eventsFile)) { return 'none' }
        $last = @(Get-Content -LiteralPath $eventsFile)[-1]
        return [string](($last | ConvertFrom-Json).hook)
    }
    function New-Launch([string]$Type) { return (New-Call 'Agent' @{ subagent_type = $Type; description = 'job'; prompt = 'do the job' }) }
    $runningExecutor = @{ agent_id = 'agent-running'; agent_type = 'executor'; started = (Get-Date).ToString('o') }

    # Shared records need the records lock, and only a written target counts.
    Reset-Case
    Remove-Item -LiteralPath $lockFile -Force -ErrorAction SilentlyContinue
    Expect-Block 'records-lock-missing-blocks-write' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Expect-Allow 'record-name-only-mentioned-in-shell-text-allows' (New-Call 'Bash' @{ command = 'cat HANDOFF.md; echo "see decisions.jsonl and parked.jsonl"; grep -n x workspace.yaml' })
    Expect-Block 'record-name-as-shell-write-target-blocks' (New-Call 'Bash' @{ command = 'echo x >> parked.jsonl' })
    Expect-Block 'record-name-as-set-content-target-blocks' (New-Call 'PowerShell' @{ command = 'Set-Content -Path workspace.yaml -Value x' })
    Expect-Allow 'record-name-next-to-a-redirect-in-a-string-allows' (New-Call 'Bash' @{ command = 'echo "HANDOFF.md > decisions.jsonl"' })
    Expect-Allow 'record-copied-from-into-building-allows' (New-Call 'PowerShell' @{ command = 'Copy-Item HANDOFF.md Building\task\HANDOFF-copy.md' })
    [System.IO.File]::WriteAllText($lockFile, $lockBody, $utf8)
    Expect-Allow 'records-lock-held-allows-write' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Expect-Allow 'records-lock-held-allows-shell-write' (New-Call 'Bash' @{ command = 'echo x >> parked.jsonl' })
    $staleBody = ([ordered]@{ session_id = 'test-session-1'; chat = '2026-10-20-test'; time = (Get-Date).AddHours(-3).ToString('o') } | ConvertTo-Json -Compress)
    [System.IO.File]::WriteAllText($lockFile, $staleBody, $utf8)
    Expect-Block 'records-lock-stale-blocks-write' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    $otherBody = ([ordered]@{ session_id = 'another-session'; chat = '2026-10-20-other'; time = (Get-Date).ToString('o') } | ConvertTo-Json -Compress)
    [System.IO.File]::WriteAllText($lockFile, $otherBody, $utf8)
    Expect-Block 'records-lock-held-by-another-chat-blocks-write' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Remove-Item -LiteralPath $lockFile -Force -ErrorAction SilentlyContinue

    # The route limits.
    Reset-Case
    Expect-Allow 'executor-write-in-building-allows' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' } $executor)
    Expect-Block 'executor-write-outside-building-blocks' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' } $executor)
    Expect-Block 'reader-write-blocks' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' } $reader)
    Expect-Block 'reader-shell-call-blocks' (New-Call 'Bash' @{ command = 'ls Building' } $reader)
    Expect-Allow 'reader-read-allows' (New-Call 'Read' @{ file_path = $buildingFile } $reader)
    Expect-Block 'reviewer-write-blocks' (New-Call 'Edit' @{ file_path = $buildingFile; old_string = 'a'; new_string = 'b' } @{ agent_id = 'worker-4'; agent_type = 'reviewer' })
    Expect-Allow 'main-session-write-allows' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
    Expect-Allow 'executor-shell-call-without-git-allows' (New-Call 'Bash' @{ command = 'echo hello; ls Building' } $executor)
    Expect-Block 'executor-git-without-word-blocks' (New-Call 'Bash' @{ command = 'git log' } $executor)
    Set-Permission 'test-session-1' @('commit')
    Expect-Block 'executor-git-with-commit-word-blocks' (New-Call 'Bash' @{ command = 'git commit -m "x"' } $executor)
    Reset-Case
    Expect-Allow 'executor-write-in-scratchpad-allows' (New-Call 'Write' @{ file_path = (Join-Path $env:TEMP 'claude\scratchpad\s.txt'); content = 'x' } $executor)
    Expect-Block 'executor-write-in-other-temp-folder-blocks' (New-Call 'Write' @{ file_path = (Join-Path $env:TEMP 'elsewhere\s.txt'); content = 'x' } $executor)
    Expect-Allow 'interpreter-path-with-real-write-in-building-allows' (New-Call 'PowerShell' @{ command = '& ''E:/Workspace/.venv-jobtools/Scripts/python.exe'' Building/harness-v2/t.py > Building/harness-v2/out.txt' } $executor)

    # Protected chat files: the shell parser's own targets are tested too.
    Expect-Block 'new-item-permissions-file-blocks' (New-Call 'PowerShell' @{ command = 'New-Item chats/2026-10-20-test/permissions.json -Value x' }) $protectedRule
    Expect-Block 'set-content-alias-plan-approved-blocks' (New-Call 'PowerShell' @{ command = 'sc chats/2026-10-20-test/plan-approved x' }) $protectedRule
    Expect-Block 'cd-then-set-content-plan-approved-blocks' (New-Call 'PowerShell' @{ command = 'cd chats/2026-10-20-test; Set-Content plan-approved x' }) $protectedRule
    Expect-Allow 'new-item-other-chat-file-allows' (New-Call 'PowerShell' @{ command = 'New-Item chats/2026-10-20-test/note.md -Value x' })

    # The worker limits.
    Set-Orchestrated
    Expect-Allow 'worker-write-in-brief-folder-allows' (New-Call 'Write' @{ file_path = $workerFile; content = 'x' } $worker)
    Expect-Block 'worker-write-in-another-building-folder-blocks' (New-Call 'Write' @{ file_path = $otherBuildingFile; content = 'x' } $worker) $workerFolderRule
    Expect-Block 'worker-write-outside-building-blocks' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' } $worker) $workerFolderRule
    Expect-Block 'worker-write-into-chats-blocks' (New-Call 'Write' @{ file_path = (Join-Path $chat 'note.md'); content = 'x' } $worker) $workerRecordRule
    Expect-Block 'worker-write-chats-blocks' (New-Call 'Edit' @{ file_path = (Join-Path $chat 'state.yaml'); old_string = 'a'; new_string = 'b' } $worker) $workerRecordRule
    Expect-Block 'worker-write-record-blocks' (New-Call 'Write' @{ file_path = $recordFile; content = 'x' } $worker) $workerRecordRule
    Expect-Block 'worker-shell-write-in-another-building-folder-blocks' (New-Call 'Bash' @{ command = 'echo x > Building/other-task/a.md' } $worker) $workerFolderRule
    Expect-Allow 'worker-shell-write-in-brief-folder-allows' (New-Call 'Bash' @{ command = 'echo x > Building/harness-v2/out.txt' } $worker)
    Expect-Allow 'python-interpreter-path-in-worker-shell-call-allows' (New-Call 'PowerShell' @{ command = '& ''C:\Program Files\nodejs\node.exe'' Building\harness-v2\x.js; & "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -File Building\harness-v2\s.ps1; python.exe Building/harness-v2/t.py > $null' } $worker)
    Expect-Allow 'worker-copy-from-live-into-brief-folder-allows' (New-Call 'PowerShell' @{ command = 'Copy-Item .claude\hooks\guard-lib.ps1 Building\harness-v2\guard-lib.ps1' } $worker)
    Expect-Block 'worker-new-item-into-chats-blocks' (New-Call 'PowerShell' @{ command = 'New-Item chats/2026-10-20-test/x.md -Value x' } $worker) $workerRecordRule
    Expect-Block 'worker-new-item-in-another-building-folder-blocks' (New-Call 'PowerShell' @{ command = 'New-Item Building/other-task/x.md -Value x' } $worker) $workerFolderRule
    Expect-Block 'worker-rename-item-record-blocks' (New-Call 'PowerShell' @{ command = 'Rename-Item HANDOFF.md HANDOFF-old.md' } $worker) $workerRecordRule
    Expect-Allow 'worker-mkdir-in-brief-folder-allows' (New-Call 'Bash' @{ command = 'mkdir -p Building/harness-v2/progress' } $worker)
    Expect-Allow 'here-string-naming-records-allows' (New-Call 'PowerShell' @{ command = "@'`nSee HANDOFF.md and chats/ for notes`n'@ | Set-Content Building\harness-v2\notes.md" } $worker)
    # Bash heredoc bodies are input for the program, not commands.
    $workerCwd = @{ cwd = (Join-Path $sandbox 'Building\harness-v2') }
    $bodyCommand = "python - <<'EOF'`nimport shutil`ndel x`nshutil.copy(a, b)`nopen('HANDOFF.md')`nEOF"
    Expect-Allow 'heredoc-python-body-with-del-allows' (New-Call 'Bash' @{ command = $bodyCommand } ($worker + $workerCwd))
    Expect-Block 'heredoc-cat-into-chats-blocks' (New-Call 'Bash' @{ command = "cat > chats/2026-10-20-test/plan-approved <<'EOF'`nbody line`nEOF" }) $protectedRule
    Expect-Block 'worker-heredoc-cat-into-chats-blocks' (New-Call 'Bash' @{ command = "cat > chats/2026-10-20-test/plan-approved <<'EOF'`nbody line`nEOF" } $worker) $workerRecordRule
    Expect-Allow 'heredoc-dash-form-allows' (New-Call 'Bash' @{ command = "cat > Building/harness-v2/a.txt <<-EOF`n`tdel x`n`tEOF" } ($worker + $workerCwd))
    Expect-Allow 'unterminated-heredoc-allows-and-keeps-target' (New-Call 'Bash' @{ command = "cat > Building/harness-v2/a.txt <<EOF`ndel x`nopen('HANDOFF.md')" } ($worker + $workerCwd))
    Expect-Block 'unterminated-heredoc-still-blocks-other-folder' (New-Call 'Bash' @{ command = "cat > Building/other-task/a.txt <<EOF`ndel x" } $worker) $workerFolderRule
    Expect-Block 'command-after-heredoc-end-line-blocks' (New-Call 'Bash' @{ command = "cat <<EOF`nbody`nEOF`necho x > Building/other-task/a.txt" } $worker) $workerFolderRule
    # A heredoc fed to a shell is commands, so its body is still checked.
    Expect-Block 'heredoc-into-bash-body-is-checked-blocks' (New-Call 'Bash' @{ command = "bash <<'EOF'`necho x > Building/other-task/a.txt`nEOF" } $worker) $workerFolderRule
    Expect-Block 'heredoc-into-shell-by-full-path-body-is-checked-blocks' (New-Call 'Bash' @{ command = "/usr/bin/sh <<EOF`necho x > Building/other-task/a.txt`nEOF" } $worker) $workerFolderRule
    Expect-Allow 'worker-read-only-shell-call-allows'(New-Call 'Bash' @{ command = 'cat HANDOFF.md; ls chats' } $worker)
    Expect-Block 'worker-blocked-skill-blocks' (New-Call 'Skill' @{ skill = 'wrap-up' } $worker) $workerSkillRule
    Expect-Allow 'worker-other-skill-allows' (New-Call 'Skill' @{ skill = 'study' } $worker)
    Clear-Orchestrated
    Expect-Allow 'worker-write-in-building-without-orchestrate-allows' (New-Call 'Write' @{ file_path = $otherBuildingFile; content = 'x' } $worker)
    Expect-Block 'worker-write-outside-building-without-orchestrate-blocks' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' } $worker) $workerFolderRule

    # An orchestrated chat whose orchestrate.yaml names no task: workers write nowhere in the workspace.
    $noTaskRule = 'names no task; the orchestrator sets the task first'
    [System.IO.File]::WriteAllText($orchestrateFile, "orchestrate: on`n", $utf8)
    Expect-Block 'orchestrated-without-task-worker-write-in-building-blocks' (New-Call 'Write' @{ file_path = $otherBuildingFile; content = 'x' } $worker) $noTaskRule
    Expect-Block 'orchestrated-without-task-worker-shell-write-in-building-blocks' (New-Call 'Bash' @{ command = 'echo x > Building/harness-v2/out.txt' } $worker) $noTaskRule
    Expect-Block 'orchestrated-without-task-worker-write-outside-building-blocks' (New-Call 'Write' @{ file_path = $liveNew; content = 'x' } $worker) $noTaskRule
    Expect-Block 'orchestrated-without-task-worker-write-into-chats-names-chat-rule' (New-Call 'Write' @{ file_path = (Join-Path $chat 'note.md'); content = 'x' } $worker) $workerRecordRule
    Expect-Allow 'orchestrated-without-task-worker-read-only-shell-call-allows' (New-Call 'Bash' @{ command = 'cat HANDOFF.md; ls Building' } $worker)
    Expect-Allow 'orchestrated-without-task-main-session-write-in-building-allows' (New-Call 'Write' @{ file_path = $otherBuildingFile; content = 'x' })
    [System.IO.File]::WriteAllText($orchestrateFile, "orchestrate: on`ntask: ../outside`n", $utf8)
    Expect-Block 'orchestrated-with-invalid-task-worker-write-in-building-blocks' (New-Call 'Write' @{ file_path = $otherBuildingFile; content = 'x' } $worker) $noTaskRule
    Set-Orchestrated
    Expect-Allow 'orchestrated-with-task-worker-write-in-task-folder-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\harness-v2\x'); content = 'x' } $worker)
    Clear-Orchestrated
    Expect-Allow 'not-orchestrated-worker-write-in-building-allows' (New-Call 'Write' @{ file_path = (Join-Path $sandbox 'Building\x'); content = 'x' } $worker)

    # The worker checks run before the records check.
    Reset-Case
    Clear-Orchestrated
    Set-Orchestrated
    $null = Invoke-Hook (New-Call 'Write' @{ file_path = $recordFile; content = 'x' } $worker)
    Report 'worker-write-record-names-worker-check' ((Get-LastHookName) -eq 'worker-guard') "(hook: $(Get-LastHookName))"
    Remove-Item -LiteralPath $eventsFile -Force -ErrorAction SilentlyContinue
    $null = Invoke-Hook (New-Call 'Write' @{ file_path = $recordFile; content = 'x' })
    Report 'main-session-write-record-names-records-check' ((Get-LastHookName) -eq 'records-guard') "(hook: $(Get-LastHookName))"
    Clear-Orchestrated

    # Worker launch limits.
    Reset-Case
    Set-Orchestrated
    Expect-Allow 'allowed-worker-type-allows' (New-Launch 'executor')
    Clear-Orchestrated; Set-Orchestrated
    Expect-Block 'unlisted-worker-type-blocks' (New-Launch 'general-purpose')
    Expect-Block 'launch-without-type-blocks' (New-Call 'Agent' @{ description = 'job'; prompt = 'do the job' })
    Set-AgentRows @($runningExecutor)
    Expect-Block 'second-executor-launch-blocks' (New-Launch 'executor')
    Expect-Allow 'parallel-reader-launch-allows' (New-Launch 'reader')
    Expect-Allow 'parallel-reviewer-launch-allows' (New-Launch 'reviewer')
    Clear-Orchestrated
    Set-AgentRows @($runningExecutor)
    Expect-Allow 'not-orchestrated-allows' (New-Launch 'executor')
    Expect-Allow 'not-orchestrated-unlisted-type-allows' (New-Launch 'general-purpose')
    Clear-Orchestrated; Set-Orchestrated
    Set-AgentRows @(@{ agent_id = 'pending-old'; agent_type = 'executor'; started = (Get-Date).AddSeconds(-90).ToString('o') })
    Expect-Allow 'stale-pending-launch-row-is-dropped' (New-Launch 'executor')
    Set-AgentRows @(@{ agent_id = 'pending-new'; agent_type = 'executor'; started = (Get-Date).AddSeconds(-10).ToString('o') })
    Expect-Block 'fresh-pending-launch-row-still-counts' (New-Launch 'executor')
    Clear-Orchestrated

    # The route and launch limits are data: a rule file without them fails closed.
    Reset-Case
    $withoutRoute = $rulesText | ConvertFrom-Json
    $withoutRoute.PSObject.Properties.Remove('route_limits')
    [System.IO.File]::WriteAllText($rulesFile, ($withoutRoute | ConvertTo-Json -Depth 12), $utf8)
    Expect-Block 'route-limits-missing-blocks-write' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
    Expect-Block 'route-limits-missing-blocks-executor-write' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' } $executor)
    Expect-Allow 'route-limits-missing-allows-read' (New-Call 'Read' @{ file_path = $buildingFile })
    Reset-Case
    $withoutLaunch = $rulesText | ConvertFrom-Json
    $withoutLaunch.PSObject.Properties.Remove('launch_limits')
    [System.IO.File]::WriteAllText($rulesFile, ($withoutLaunch | ConvertTo-Json -Depth 12), $utf8)
    Expect-Block 'launch-limits-missing-blocks-write' (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
    Set-Orchestrated
    Expect-Block 'launch-limits-missing-blocks-launch' (New-Launch 'reader')
    Clear-Orchestrated
    Reset-Case

    # Timing: median of five whole hook runs for a write and for a shell call.
    $times = @()
    $allAllowed = $true
    for ($i = 0; $i -lt 5; $i++) {
        $r = Invoke-Hook (New-Call 'Write' @{ file_path = $buildingFile; content = 'x' })
        $times += $r.ms
        if (-not (Test-Allowed $r)) { $allAllowed = $false }
    }
    $median = ($times | Sort-Object)[2]
    Report 'main-session-write-under-one-second' ($allAllowed -and $median -lt 1000) "(median $median ms of: $($times -join ', '))"
    $times = @()
    $allAllowed = $true
    for ($i = 0; $i -lt 5; $i++) {
        $r = Invoke-Hook (New-Call 'PowerShell' @{ command = 'Copy-Item .claude\hooks\guard-lib.ps1 Building\task\guard-lib.ps1; Remove-Item Building\task\old.txt' })
        $times += $r.ms
        if (-not (Test-Allowed $r)) { $allAllowed = $false }
    }
    $median = ($times | Sort-Object)[2]
    Report 'main-session-shell-call-under-one-second' ($allAllowed -and $median -lt 1000) "(median $median ms of: $($times -join ', '))"

    # Timing: median of five whole hook runs for a plain read.
    $times = @()
    $allAllowed = $true
    for ($i = 0; $i -lt 5; $i++) {
        $r = Invoke-Hook (New-Call 'Read' @{ file_path = $buildingFile })
        $times += $r.ms
        if (-not (Test-Allowed $r)) { $allAllowed = $false }
    }
    $median = ($times | Sort-Object)[2]
    Report 'main-session-plain-read-under-one-second' ($allAllowed -and $median -lt 1000) "(median $median ms of: $($times -join ', '))"
} finally {
    Remove-Item -LiteralPath $sandbox -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host "Passed $($script:pass), failed $($script:fail). Block cases that carry a rule: $($script:ruleCases)."
if ($script:fail -gt 0) { exit 1 }
exit 0
