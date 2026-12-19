# guard-lib.ps1: the PreToolUse rule checks as functions, used by guard-pre.ps1 (and the backstop in log-io.ps1).
# Dot-source chat-lib.ps1 first, then this file. This file reads no input and prints nothing.
# Every check takes the parsed hook input and returns a reason string, or $null when the call passes:
#   Get-RecordsGuardReason   a shared record that is the written target of the call, without the records lock (any caller);
#   Get-RouteGuardReason     the reader, executor and reviewer limits (calls from those agents only), data in route_limits;
#   Get-WorkerGuardReason    the worker limits of an orchestrated chat (calls with an agent id);
#   Get-LaunchGuardReason    the launch limits of the main session in an orchestrated chat, data in launch_limits;
#   Get-GuardSection         one top-level section of guardrails.json for the route and launch checks;
#   Get-WorkerFolder         the folder a worker writes in: Building/<task> of its chat, none when the orchestrated chat names no task, else Building;
#   Get-WorkerBreachReason   the backstop: the worker and route checks on a call that already ran (no launch check, no state);
#   Get-UnreportedBreaches   the breach rows in hook-events.jsonl not yet told to the main session (-MarkReported records them);
#   Format-BreachMessage     the main session backstop text for those rows;
#   Test-WorkerPathBreach    the path tests shared by the worker checks: chats/, records, and writes outside the worker's folder.
# The logic and the message wording are copied from records-guard.ps1, route-guard.ps1 and worker-guard.ps1.
# The Engine section holds the rule engine that reads .claude/harness/guardrails.json.
# The Rule checks section at the end holds the named checks that rules call through their "check" field.

$script:GuardRecords = @('HANDOFF.md', 'decisions.jsonl', 'parked.jsonl', 'workspace.yaml')
$script:WorkerWriteReason = 'Workers never write records or chat files. Return the content in your answer and the orchestrator writes it.'
$script:ShellWritePattern = '>|\bsed\s+-i|\bperl\s+-p?i|\btee\b|\bmv\b|\bcp\b|\brm\b|Set-Content|Add-Content|Out-File|Move-Item|Copy-Item|Remove-Item|WriteAll|AppendAll|\.write\(|open\([^)]*[''"][wa]'

function Get-GuardSection([string]$Name) {
    # One top-level section of guardrails.json (route_limits, launch_limits), read once per process; $null when the file or the section is missing.
    if ($null -eq $script:GuardFileData) {
        $script:GuardFileData = $false
        try {
            $path = Get-GuardrailsPath
            if (Test-Path -LiteralPath $path) { $script:GuardFileData = [System.IO.File]::ReadAllText($path).TrimStart([char]0xFEFF) | ConvertFrom-Json }
        } catch { $script:GuardFileData = $false }
    }
    if (-not $script:GuardFileData) { return $null }
    $prop = $script:GuardFileData.PSObject.Properties[$Name]
    if (-not $prop) { return $null }
    return $prop.Value
}

function Get-RecordsGuardReason($In) {
    # The rule shared records need the records lock: blocks only when a shared record is the written target (a file tool path, a redirect, Set-Content, Move-Item
    # and the like). A command that only names a record, reads it or holds the name inside a string is not a write.
    $tool = [string]$In.tool_name
    if ($tool -notin @('Edit', 'Write', 'NotebookEdit', 'MultiEdit', 'Bash', 'PowerShell')) { return $null }
    $hit = $null
    foreach ($t in @(Get-WriteTargets $In)) {
        # The source of a copy is only read; the source of a move is taken away, so it counts.
        if ($t.kind -eq 'copy_from') { continue }
        $rel = Get-WorkspaceRelative $t.path
        if ($null -ne $rel -and (Test-RecordPath $rel)) { $hit = $rel; break }
    }

    if (-not $hit) { return $null }
    $sid = Get-HookSessionId $In
    if (Test-RecordsLockHeld $sid) { return $null }

    $h = Get-RecordsLockHolder
    $who = if ($h) { "It is held by chat $($h.chat) since $(([datetime]$h.time).ToString('HH:mm:ss')); wait and retry." } else { 'It is free.' }
    return "WORKSPACE GUARD: shared records need the records lock. Blocked: $hit is a shared record and this chat does not hold the records lock. $who Take it with: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/records.ps1 lock ; then re-read $hit before editing (another chat may have changed it). New decision or parked ids come only from records.ps1 add-decision or add-parked. The lock is freed when this reply ends."
}

function Get-RouteGuardReason($In) {
    # The rule executor writes only in Building: the reader, executor and reviewer limits. The agents, tools, folder and blocked commands are the
    # route_limits section of guardrails.json. No routing switch and no permission word changes it.
    if (-not $In.agent_id) { return $null }
    $agent = [string]$In.agent_type
    $limits = Get-GuardSection 'route_limits'
    if (-not $limits) {
        if ($agent -in @('reader', 'executor', 'reviewer')) { return "WORKSPACE GUARD: the guardrails file lacks the route_limits section, so the $agent agent is blocked until Rahul fixes the file." }
        return $null
    }

    $tool = [string]$In.tool_name
    $inp = $In.tool_input
    $reason = $null

    if ($agent -in @($limits.read_only_agents)) {
        if ($tool -in @($limits.read_only_tools)) { $reason = "WORKSPACE GUARD: the $agent agent is read only." }
    } elseif ($agent -in @($limits.writing_agents)) {
        $folder = [string]$limits.writes_only_in
        if ($tool -in @($limits.write_tools)) {
            $target = [string]$inp.file_path
            if (-not $target) { $target = [string]$inp.notebook_path }
            if ($target) {
                $full = [System.IO.Path]::GetFullPath($(if ([System.IO.Path]::IsPathRooted($target)) { $target } else { Join-Path $In.cwd $target }))
                $allowed = [System.IO.Path]::GetFullPath((Join-Path $Workspace $folder)) + '\'
                $inTemp = $false
                foreach ($sub in @($limits.also_writes_in_temp)) {
                    $tempAllowed = [System.IO.Path]::GetFullPath((Join-Path ([System.IO.Path]::GetTempPath()) ([string]$sub))).TrimEnd('\') + '\'
                    if ($full.StartsWith($tempAllowed, [System.StringComparison]::OrdinalIgnoreCase)) { $inTemp = $true }
                }
                if (-not $inTemp -and -not $full.StartsWith($allowed, [System.StringComparison]::OrdinalIgnoreCase)) { $reason = "WORKSPACE GUARD: the $agent writes only inside $folder/. Blocked: $full" }
            }
        }
        if ($tool -in @($limits.shell_tools)) {
            foreach ($c in @($limits.blocked_commands)) {
                if ("$($inp.command)" -match ('(^|[\s;&|(''"/\\])' + [regex]::Escape([string]$c.command) + '(\.exe)?[''"]?\s')) { $reason = "WORKSPACE GUARD: the $agent never runs $($c.command); $($c.why)." }
            }
        }
    }
    return $reason
}

function Get-WorkerFolder($In) {
    # The folder a worker writes in, relative to the workspace: Building/<task> of the orchestrated chat when the chat is
    # orchestrated and names a task (the briefs of the task sit inside it). An orchestrated chat whose orchestrate.yaml names no
    # valid task has no folder: the result is $null and every worker write is blocked. A chat that is not orchestrated gets Building.
    $dir = Get-GuardChatDir $In
    if ($dir) {
        $cfg = Get-OrchestrateConfig $dir
        $task = [string]$cfg.task
        if ($cfg.on) {
            if ($task -match '^[\w][\w. -]*$') { return "Building/$task" }
            return $null
        }
    }
    return 'Building'
}

function Test-WorkerPathBreach($In) {
    # Works on any hook input with tool_name and tool_input; the caller decides whose call it is.
    # Returns the reason when a write, delete or move lands inside chats/ or on a shared record, or anywhere in the workspace
    # outside the worker's folder (Get-WorkerFolder). The targets come from Get-WriteTargets for a file tool and a shell call alike,
    # so an interpreter path and the source of a copy are never read as writes. Returns $null otherwise.
    $tool = [string]$In.tool_name
    if ($tool -notin @('Write', 'Edit', 'MultiEdit', 'NotebookEdit', 'Bash', 'PowerShell')) { return $null }
    $writeReason = $script:WorkerWriteReason
    $folder = Get-WorkerFolder $In
    $outside = $null

    foreach ($t in @(Get-WriteTargets $In)) {
        if ($t.kind -eq 'copy_from') { continue }
        $rel = Get-WorkspaceRelative $t.path
        if ($null -eq $rel) { continue }
        if ($rel -match '(?i)^chats(/|$)' -or (Test-RecordPath $rel)) { return "$writeReason Blocked: $($t.path)" }
        if (-not $folder) {
            if (-not $outside) { $outside = $t.path }
            continue
        }
        if (-not $outside -and $rel -ine $folder -and -not $rel.StartsWith($folder + '/', [System.StringComparison]::OrdinalIgnoreCase)) { $outside = $t.path }
    }
    if ($outside -and -not $folder) { return "Workers write only inside Building/<task>/, and this chat's orchestrate.yaml names no task; the orchestrator sets the task first. Blocked path: $outside" }
    if ($outside) { return "Workers write only inside $folder/. Blocked path: $outside" }
    return $null
}

function Get-WorkerGuardReason($In) {
    # Worker guard, calls from a worker.
    if (-not $In.agent_id) { return $null }
    $tool = [string]$In.tool_name
    $inp = $In.tool_input
    $reason = $null

    if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit)$') {
        $reason = Test-WorkerPathBreach $In
    } elseif ($tool -match '^(Bash|PowerShell)$') {
        $cmd = [string]$inp.command
        $clean = [regex]::Replace($cmd, '\d?>&\d|\d?>\s*(/dev/null|\$null|NUL)\b|2>', ' ')
        if ($clean -match $script:ShellWritePattern) {
            $readOnlyTypes = @('reader', 'reviewer', 'Explore', 'Plan')
            if (([string]$In.agent_type -in $readOnlyTypes) -or ([string]$In.agent_type -like '*Explore*')) {
                $reason = "Workers of type $($In.agent_type) are read only and never write through the shell. Return the content in your answer instead."
            }
        }
        # The path check runs on every worker shell call, so a command the write pattern does not name (New-Item, mkdir, Rename-Item,
        # Clear-Content) is still held to the worker's folder. A chats/ or record write replaces the read only message; a path outside
        # Building/ is named only when nothing else was.
        $breach = Test-WorkerPathBreach $In
        if ($breach -and ($breach.StartsWith($script:WorkerWriteReason) -or -not $reason)) { $reason = $breach }
    } elseif ($tool -eq 'Skill') {
        $skill = ([string]$inp.skill).Trim().TrimStart('/')
        $skill = ($skill -replace '^[^:]*:', '').TrimStart('/')
        if ($skill -in @('wrap-up', 'lets-continue', 'route', 'orchestrate')) { $reason = "Only the orchestrator runs /$skill. Report back to the orchestrator instead." }
    }
    if ($reason) { return "WORKSPACE WORKER GUARD: $reason" }
    return $null
}

function Get-WorkerBreachReason($In) {
    # The backstop check on a finished worker call (PostToolUse input): the same worker and route checks as the guard,
    # without the launch check or anything that writes state. Returns the first reason, or $null.
    if (-not $In.agent_id) { return $null }
    $reason = Get-WorkerGuardReason $In
    if (-not $reason) { $reason = Get-RouteGuardReason $In }
    return $reason
}

function Get-UnreportedBreaches([string]$ChatDir, [switch]$MarkReported) {
    # The breach rows of <ChatDir>/hook-events.jsonl that were not reported yet. <ChatDir>/breaches.reported holds the
    # number of breach rows already reported (one line). With -MarkReported the returned rows count as reported.
    # The mutex covers read and mark, so two hooks that race report each breach once. Never $null.
    $events = Join-Path $ChatDir 'hook-events.jsonl'
    if (-not $ChatDir -or -not (Test-Path -LiteralPath $events)) { return ,@() }
    $marker = Join-Path $ChatDir 'breaches.reported'
    $rows = Use-AgentsMutex ('breaches-' + (Split-Path $ChatDir -Leaf)) {
        $breaches = @()
        foreach ($line in (Read-TextFile $events) -split "`n") {
            if ($line -notmatch '"event"\s*:\s*"breach"') { continue }
            try { $row = $line | ConvertFrom-Json } catch { continue }
            if ($row.event -eq 'breach') { $breaches += $row }
        }
        $done = 0
        if (Test-Path -LiteralPath $marker) { [void][int]::TryParse((Read-TextFile $marker).Trim(), [ref]$done) }
        $fresh = @()
        if ($breaches.Count -gt $done) { $fresh = @($breaches[$done..($breaches.Count - 1)]) }
        if ($MarkReported -and $fresh.Count -gt 0) { Write-Text $marker "$($breaches.Count)`n" }
        return ,$fresh
    }
    return ,@($rows)
}

function Format-BreachMessage($Rows) {
    # The main session backstop text for a list of breach rows: one line per breach.
    $lines = foreach ($r in @($Rows)) {
        $target = if ($r.path) { "path $($r.path)" } else { "command described as: $($r.description)" }
        "- $($r.agent_type) $($r.agent_id) used $($r.tool), $target. $($r.reason)"
    }
    return "WORKSPACE BACKSTOP: a worker broke a workspace rule and the guard did not stop it in time. Check and undo:`n" + ($lines -join "`n")
}

function Get-LaunchGuardReason($In) {
    # The rule worker launch limits: worker launch from the main session of an orchestrated chat. The allowed types, the types that run one at a
    # time and the age at which an unstarted pending row is dropped are the launch_limits section of guardrails.json.
    if ($In.agent_id) { return $null }
    if ([string]$In.tool_name -notmatch '^(Agent|Task)$') { return $null }
    $inp = $In.tool_input
    $reason = $null

    $sid = Get-HookSessionId $In
    $dir = Get-ChatDir $sid
    if ($dir -and (Get-OrchestrateConfig $dir).on) {
        $limits = Get-GuardSection 'launch_limits'
        if (-not $limits) { return 'WORKSPACE WORKER GUARD: the guardrails file lacks the launch_limits section, so worker launches are blocked until Rahul fixes the file.' }
        $single = @($limits.one_at_a_time_types | Where-Object { $_ })
        $allowed = @($limits.parallel_types | Where-Object { $_ }) + $single
        $type = [string]$inp.subagent_type
        if (-not $type.Trim()) { $type = [string]$limits.default_type }
        if ($type -notin $allowed) {
            $names = if ($allowed.Count -gt 1) { ($allowed[0..($allowed.Count - 2)] -join ', ') + ' and ' + $allowed[$allowed.Count - 1] } else { $allowed -join '' }
            $reason = "In an orchestrated chat only $names run, because the other worker types can write anywhere. Blocked type: $type. Launch one of those instead."
        } elseif ($type -in $single) {
            $toolUseId = [string]$In.tool_use_id
            if (-not $toolUseId) { $toolUseId = [guid]::NewGuid().ToString('N') }
            $dropSeconds = 20
            if ($limits.pending_drop_seconds) { $dropSeconds = [int]$limits.pending_drop_seconds }
            $verdict = Use-AgentsMutex $sid {
                $agents = Get-ActiveAgents $dir
                # Get-ActiveAgents already leaves out stale entries (old pending, quiet or missing transcript). A pending row is
                # replaced by the real row when the worker starts, so a pending row that is still there after the drop age belongs
                # to a launch that never started (for example one the permission check refused); it is dropped before counting.
                $kept = @()
                foreach ($a in @($agents)) {
                    if ([string]$a.agent_id -like 'pending-*') {
                        $t = ConvertTo-Time $a.started
                        if (-not $t -or ((Get-Date) - $t).TotalSeconds -gt $dropSeconds) { continue }
                    }
                    $kept += $a
                }
                # A running worker is named first; the message about an unstarted launch is used only when every busy row is pending.
                $busyRow = $null
                foreach ($a in $kept) {
                    if ([string]$a.agent_type -ne $type) { continue }
                    if (-not $busyRow -or [string]$busyRow.agent_id -like 'pending-*') { $busyRow = $a }
                }
                if ($busyRow) {
                    Set-ActiveAgents $dir $kept
                    if ([string]$busyRow.agent_id -like 'pending-*') {
                        $pendingTime = ConvertTo-Time $busyRow.started
                        $left = [Math]::Max(1, [int][Math]::Ceiling($dropSeconds - ((Get-Date) - $pendingTime).TotalSeconds))
                        return "pending|a launch at $($pendingTime.ToString('HH:mm:ss')) has not started yet; if it was refused, retry after $left seconds"
                    }
                    return 'busy'
                }
                $kept += [ordered]@{ agent_id = "pending-$toolUseId"; agent_type = $type; started = (Get-Date).ToString('o') }
                Set-ActiveAgents $dir $kept
                return 'ok'
            }
            if ([string]$verdict -like 'pending|*') { $reason = ([string]$verdict).Substring(8) }
            elseif ($verdict -eq 'busy') { $reason = "One $type runs at a time in an orchestrated chat. Wait for the running $type to finish, then launch the next one." }
        }
    }
    if ($reason) { return "WORKSPACE WORKER GUARD: $reason" }
    return $null
}

# --- Engine: the rules in .claude/harness/guardrails.json ---
# Get-Guardrails         reads and validates the rule file once per call;
# Get-CallTargets        the target paths and the text of a tool call;
# Test-PermissionGranted whether Rahul's words for this reply include a permission word;
# Get-EngineReason       the first rule that blocks the call, or $null;
# Get-ProtectedChatFileReason  the check for the rules plan approval record and permission words: Claude never writes those files;
# Test-ProtectedTool     whether a tool name is a protected action, for the fail closed rule.
# A rule may name a check in its "check" field: a function in the Rule checks section that takes the call and the rule and
# returns a reason or $null. It runs after the tool, scope, pattern and exception filters pass, and before the permission word
# lifts the rule. A rule with a check may have no patterns: then every call to its tools reaches the check.

$script:EngineRuleId = $null
$script:LiveNotLive = $null
$script:CallWriteTargets = $null
$script:GuardChatCache = @{}
$script:GuardFileData = $null
$script:RuleFields = @('id', 'name', 'tools', 'action', 'reason', 'path_patterns', 'text_patterns', 'exceptions', 'permission_word', 'applies_to', 'check')
$script:RuleRequired = @('id', 'name', 'tools', 'action', 'reason')

function Get-Guardrails {
    # Returns an object with .rules (an array) and .broken ($null when the file is good, else a plain reason that names the file).
    $path = Get-GuardrailsPath
    $fail = {
        param($Why)
        return [pscustomobject]@{ rules = @(); broken = "WORKSPACE GUARD: the guardrails file $path is missing or broken ($Why). Protected actions stay blocked until Rahul fixes the file." }
    }
    if (-not (Test-Path -LiteralPath $path)) { return (& $fail 'the file does not exist') }
    try { $cfg = [System.IO.File]::ReadAllText($path).TrimStart([char]0xFEFF) | ConvertFrom-Json } catch { return (& $fail 'it is not valid JSON') }
    if (-not $cfg -or -not $cfg.PSObject.Properties['rules']) { return (& $fail 'it has no rules list') }
    # A rule file with no rules guards nothing, so it counts as broken.
    if (@(@($cfg.rules) | Where-Object { $_ }).Count -eq 0) { return (& $fail 'its rules list is empty') }
    foreach ($section in @('route_limits', 'launch_limits')) {
        if (-not $cfg.PSObject.Properties[$section] -or -not $cfg.$section) { return (& $fail "it has no $section section") }
    }

    $wordIds = @()
    if ($cfg.permission_words -and $cfg.permission_words.words) { $wordIds = @($cfg.permission_words.words | ForEach-Object { [string]$_.id }) }
    $rules = @()
    foreach ($r in @($cfg.rules)) {
        $label = if ($r -and $r.id) { "rule $($r.id)" } else { 'a rule without an id' }
        if (-not $r) { return (& $fail 'a rule is empty') }
        $names = @($r.PSObject.Properties | ForEach-Object { $_.Name })
        foreach ($n in $names) { if ($n -notin $script:RuleFields) { return (& $fail "$label has the unknown field $n") } }
        foreach ($n in $script:RuleRequired) { if ($n -notin $names) { return (& $fail "$label lacks the field $n") } }
        if ([string]$r.action -ne 'block') { return (& $fail "$label has an action other than block") }
        if (@(@($r.tools) | Where-Object { $_ }).Count -eq 0) { return (& $fail "$label names no tools") }
        if ($r.applies_to -and ([string]$r.applies_to -notin @('main', 'worker', 'all'))) { return (& $fail "$label has an unknown applies_to") }
        if ($r.permission_word -and ([string]$r.permission_word -notin $wordIds)) { return (& $fail "$label names an unknown permission word") }
        if ($r.check -and -not (Test-Path -LiteralPath "function:$([string]$r.check)")) { return (& $fail "$label names a check that does not exist") }
        if (-not $r.check -and @(@($r.path_patterns) | Where-Object { $_ }).Count -eq 0 -and @(@($r.text_patterns) | Where-Object { $_ }).Count -eq 0) { return (& $fail "$label has no patterns") }
        foreach ($field in @('path_patterns', 'text_patterns', 'exceptions')) {
            foreach ($p in @(@($r.$field) | Where-Object { $_ })) {
                try { [void](New-Object System.Text.RegularExpressions.Regex ([string]$p)) } catch { return (& $fail "$label has a pattern in $field that does not compile") }
            }
        }
        $rules += $r
    }
    # live_paths: the workspace paths that are not live, as patterns on the path relative to the workspace.
    $notLive = @()
    if ($cfg.PSObject.Properties['live_paths'] -and $cfg.live_paths) {
        foreach ($p in @(@($cfg.live_paths.not_live) | Where-Object { $_ })) {
            try { [void](New-Object System.Text.RegularExpressions.Regex ([string]$p)) } catch { return (& $fail 'live_paths has a pattern that does not compile') }
            $notLive += [string]$p
        }
    }
    $script:LiveNotLive = $notLive
    return [pscustomobject]@{ rules = $rules; broken = $null }
}

function ConvertTo-GuardPath($In, [string]$Path) {
    # A tool path as an absolute path with forward slashes; a relative path is taken from the call's folder.
    if (-not $Path) { return $null }
    $p = $Path
    if ($p -notmatch '^([A-Za-z]:[\\/]|[\\/])') {
        $base = [string]$In.cwd
        if (-not $base) { $base = $Workspace }
        $p = $base.TrimEnd('\', '/') + '/' + $p
    }
    if ($p -match '^[A-Za-z]:') { try { $p = [System.IO.Path]::GetFullPath($p) } catch {} }
    return ($p -replace '\\', '/')
}

function Get-CallTargets($In) {
    # .paths: the target paths of the call; .text: the shell command, or the new file text of a write.
    $tool = [string]$In.tool_name
    $inp = $In.tool_input
    $paths = @()
    $text = ''
    if ($tool -in @('Bash', 'PowerShell')) {
        $text = [string]$inp.command
    } else {
        foreach ($field in @('file_path', 'notebook_path', 'path')) {
            $v = ConvertTo-GuardPath $In ([string]$inp.$field)
            if ($v) { $paths += $v }
        }
        if ($tool -eq 'Glob') {
            $v = ConvertTo-GuardPath $In ([string]$inp.pattern)
            if ($v) { $paths += $v }
        }
        $parts = @([string]$inp.content, [string]$inp.new_string, [string]$inp.new_source)
        foreach ($e in @($inp.edits)) { if ($e) { $parts += [string]$e.new_string } }
        $text = (($parts | Where-Object { $_ }) -join "`n")
    }
    return [pscustomobject]@{ paths = $paths; text = $text }
}

function Test-PermissionGranted($In, [string]$WordId) {
    # True only when this chat's permissions.json belongs to this session and holds the word.
    # A file from another session counts as absent.
    $sid = Get-HookSessionId $In
    if (-not $sid) { return $false }
    $dir = Get-GuardChatDir $In
    if (-not $dir) { return $false }
    $p = Get-Permissions $dir
    if (-not $p) { return $false }
    if ([string]$p.session_id -ne $sid) { return $false }
    return (@($p.words) -contains $WordId)
}

function Get-EngineReason($In, $Rules) {
    # The reason of the first rule that blocks the call, or $null. Sets $script:EngineRuleId to that rule's id.
    $script:EngineRuleId = $null
    $script:CallWriteTargets = $null
    $tool = [string]$In.tool_name
    $isWorker = [bool]$In.agent_id
    $targets = Get-CallTargets $In
    $root = ($Workspace -replace '\\', '/').TrimEnd('/')
    # Each path is tested as it is and relative to the workspace, so a rule can say archive/ and mean the workspace's own folder.
    $forms = @()
    foreach ($p in $targets.paths) {
        $forms += $p
        if ($p.Length -ge $root.Length -and $p.Substring(0, $root.Length) -ieq $root -and ($p.Length -eq $root.Length -or $p[$root.Length] -eq '/')) {
            $forms += $p.Substring($root.Length).TrimStart('/')
        }
    }
    $text = ([string]$targets.text) -replace '\\', '/'

    foreach ($rule in @($Rules)) {
        if ($tool -notin @($rule.tools)) { continue }
        $scope = if ($rule.applies_to) { [string]$rule.applies_to } else { 'all' }
        if ($scope -eq 'main' -and $isWorker) { continue }
        if ($scope -eq 'worker' -and -not $isWorker) { continue }
        # A missing list reads as $null; @($null) would hold one empty pattern that matches everything, so empty entries are dropped.
        $exceptions = @(@($rule.exceptions) | Where-Object { $_ })
        # A rule with no patterns (only a check) is hit by every call to its tools.
        $hasPatterns = (@(@($rule.path_patterns) | Where-Object { $_ }).Count + @(@($rule.text_patterns) | Where-Object { $_ }).Count) -gt 0
        $hit = -not $hasPatterns
        foreach ($f in $forms) {
            foreach ($pat in @(@($rule.path_patterns) | Where-Object { $_ })) {
                if ($f -match $pat) {
                    $allowed = $false
                    foreach ($ex in $exceptions) { if ($f -match $ex) { $allowed = $true } }
                    if (-not $allowed) { $hit = $true }
                }
            }
        }
        if (-not $hit -and $text) {
            foreach ($pat in @(@($rule.text_patterns) | Where-Object { $_ })) {
                foreach ($m in [regex]::Matches($text, $pat)) {
                    $allowed = $false
                    foreach ($ex in $exceptions) { if ($m.Value -match $ex) { $allowed = $true } }
                    if (-not $allowed) { $hit = $true }
                }
            }
        }
        if (-not $hit) { continue }
        $reason = [string]$rule.reason
        if ($rule.check) {
            # A check that fails on its own never blocks; only a reason it returns does.
            $found = $null
            try { $found = & ([string]$rule.check) $In $rule } catch { $found = $null }
            if (-not $found) { continue }
            $reason = [string]$found
        }
        if ($rule.permission_word -and (Test-PermissionGranted $In ([string]$rule.permission_word))) { continue }
        $script:EngineRuleId = [string]$rule.id
        return $reason
    }
    return $null
}

function Get-ProtectedChatFileReason($In) {
    # The rules plan approval record and permission words: permissions.json, plan-approved, plan-pending and pending-warnings.json in a chat folder come only from
    # Rahul's prompt, his plan approval and the hooks. A write, edit or shell write by the main session or a worker is blocked,
    # and so is any shell command that pipes or redirects input into plan-approval.ps1 or permission-words.ps1.
    $tool = [string]$In.tool_name
    $reason = "WORKSPACE GUARD: permissions and plan approvals come only from Rahul's prompt and his plan approval; Claude cannot write them."
    $filePattern = '(?i)(^|[^\w-])chats/[^/\s''"]+/(permissions\.json|plan-approved(?![\w-])|plan-pending(?![\w-])|pending-warnings\.json)'
    $hit = $false

    if ($tool -in @('Write', 'Edit', 'MultiEdit', 'NotebookEdit')) {
        foreach ($p in (Get-CallTargets $In).paths) { if ($p -match $filePattern) { $hit = $true } }
    } elseif ($tool -in @('Bash', 'PowerShell')) {
        $cmd = ([string]$In.tool_input.command) -replace '\\', '/'
        $clean = [regex]::Replace($cmd, '\d?>&\d|\d?>\s*(/dev/null|\$null|NUL)\b|2>', ' ')
        if ($clean -match $script:ShellWritePattern -and $cmd -match $filePattern) { $hit = $true }
        # Every write target the shell parser finds (New-Item, the sc and ac aliases, a write after cd) is tested as well.
        foreach ($t in @(Get-WriteTargets $In)) {
            if ($t.kind -eq 'copy_from') { continue }
            $rel = Get-WorkspaceRelative $t.path
            if ($null -ne $rel -and ($rel -replace '\\', '/') -match $filePattern) { $hit = $true }
        }
        $approvalScripts = '(?:plan-approval|permission-words)\.ps1'
        $pipeInto = '\|\s*(?:&\s+|\.\s+|(?:powershell|pwsh)(?:\.exe)?\b[^|;&\r\n]*?)?[''"]?[^\s|;&]*?' + $approvalScripts
        $redirectInto = $approvalScripts + '[^|;&\r\n]*<'
        if ($cmd -match $pipeInto -or $cmd -match ('(?i)' + $redirectInto)) { $hit = $true }
    }
    if (-not $hit) { return $null }
    $script:EngineRuleId = 'GUARD-32, GUARD-33'
    return $reason
}

function Test-ProtectedTool([string]$Tool, [bool]$FromWorker) {
    # The protected actions of the fail closed rule: writes, shell, browser actions, worker launches and any worker call.
    if ($FromWorker) { return $true }
    return ($Tool -match '^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell|Agent|Task)$' -or $Tool -match '(?i)^mcp__.*(click|type|form|upload|fill)')
}

# --- Rule checks: the named checks that rules call through their "check" field, and the helpers they share ---
# Each check takes ($In, $Rule) and returns a reason string, or $null when the call passes.
# Get-GuardChatDir       the chat folder of the calling session, found once per process;
# Get-WorkspaceRelative  an absolute path as a path relative to the workspace, or $null when it lies outside;
# Test-LivePath          whether a path is live: inside the workspace and not listed under live_paths.not_live in guardrails.json;
# Test-RecordPath        whether a relative path is one of the shared records;
# Split-ShellWords       a shell command as a list of commands, each a list of words (quotes removed, redirect marks kept apart);
# Resolve-ShellPath      a word as an absolute path with forward slashes, or $null when it cannot be known (a variable, a null device);
# Read-ShellArgs         the positional words, named parameters, switches and redirect targets of one command;
# Get-ShellTargets       the paths a shell command writes, deletes, moves or copies into, each with a kind:
#                        write, delete, move_from, move_to or copy_to (an interpreter or program path and the source of a copy are never targets);
# Get-WriteTargets       the same list for any tool call, so a rule reads one shape for a Write, an Edit and a shell command.
# (a copy also lists its sources with the kind copy_from; no earlier rule reads that kind.)
# Test-EmDashWrite (no em dashes in written files), Test-GitWrite (git is Rahul's), Test-LiveWrite (build in Building first),
# Test-LiveDelete (deleting live files needs the delete word), Test-PlanApproved (plan approved before building),
# Test-StagedFolderMove (a folder with a staged file stays in Building), Test-HandoffScope (HANDOFF is written only by scoped chats).
# Limits: a script that writes files itself, a variable or a path built at runtime is not seen.

$script:GuardNullDevices = '^(/dev/null|nul|\$null)$'
# Parameters that take the next word as their value, so that value is never read as a path by mistake.
$script:GuardValueFlags = @('path', 'literalpath', 'destination', 'value', 'name', 'newname', 'filepath', 'encoding', 'filter', 'include', 'exclude',
    'erroraction', 'ea', 'warningaction', 'wa', 'errorvariable', 'ev', 'warningvariable', 'informationaction', 'outvariable', 'ov',
    'itemtype', 'type', 'stream', 'width', 'delimiter', 'command', 'file', 'inputobject')

function Get-GuardChatDir($In) {
    # The chat folder whose session.yaml holds this session's id line, newest folder first. Cached, also when nothing is found.
    $sid = Get-HookSessionId $In
    if (-not $sid) { return $null }
    if ($script:GuardChatCache.ContainsKey($sid)) { return $script:GuardChatCache[$sid] }
    $found = $null
    if ([System.IO.Directory]::Exists($ChatsDir)) {
        $dirs = [System.IO.Directory]::GetDirectories($ChatsDir)
        [Array]::Sort($dirs)
        [Array]::Reverse($dirs)
        foreach ($d in $dirs) {
            $sf = [System.IO.Path]::Combine($d, 'session.yaml')
            if (-not [System.IO.File]::Exists($sf)) { continue }
            $text = ''
            try { $text = [System.IO.File]::ReadAllText($sf) } catch {}
            if ($text.Contains("id: $sid")) { $found = $d; break }
        }
    }
    $script:GuardChatCache[$sid] = $found
    return $found
}

function Get-WorkspaceRelative([string]$Path) {
    if (-not $Path) { return $null }
    $root = ($Workspace -replace '\\', '/').TrimEnd('/')
    $p = $Path -replace '\\', '/'
    if ($p.Length -lt $root.Length) { return $null }
    if ($p.Substring(0, $root.Length) -ine $root) { return $null }
    if ($p.Length -gt $root.Length -and $p[$root.Length] -ne '/') { return $null }
    return $p.Substring($root.Length).Trim('/')
}

function Test-LivePath([string]$Path) {
    $rel = Get-WorkspaceRelative $Path
    if ($null -eq $rel) { return $false }
    foreach ($pattern in @($script:LiveNotLive)) {
        if ($pattern -and $rel -match $pattern) { return $false }
    }
    return $true
}

function Test-RecordPath([string]$Relative) {
    foreach ($r in $script:GuardRecords) { if ($Relative -ieq $r) { return $true } }
    return $false
}

function Split-ShellWords([string]$Text) {
    # Returns the commands of the text; each command is an array of words @{ text; quoted; op }.
    # Commands end at ; | & ( ) { } and a line break outside quotes. A redirect mark (> >> <) is a word with op set; the file
    # descriptor in front of it (2>) and a stream merge (2>&1) are dropped. Single and double quotes and here-strings are removed.
    # The body of a Bash heredoc (<<EOF up to the line EOF) is skipped: it is input for the program, not commands.
    $commands = New-Object System.Collections.Generic.List[object]
    $tokens = New-Object System.Collections.Generic.List[object]
    $sb = New-Object System.Text.StringBuilder
    $has = $false
    $quoted = $false
    $hereDocs = New-Object System.Collections.Generic.List[object]
    $flush = {
        if ($has) { $tokens.Add([pscustomobject]@{ text = $sb.ToString(); quoted = $quoted; op = $false }) }
        [void]$sb.Clear()
        $has = $false
        $quoted = $false
    }
    $endCommand = {
        . $flush
        if ($tokens.Count -gt 0) { $commands.Add($tokens.ToArray()); $tokens.Clear() }
    }
    $n = $Text.Length
    $i = 0
    while ($i -lt $n) {
        $c = $Text[$i]
        if ($c -eq "'") {
            $j = $i + 1
            while ($j -lt $n) {
                if ($Text[$j] -eq "'") {
                    if ($j + 1 -lt $n -and $Text[$j + 1] -eq "'") { [void]$sb.Append("'"); $j += 2; continue }
                    break
                }
                [void]$sb.Append($Text[$j]); $j++
            }
            $has = $true; $quoted = $true; $i = $j + 1; continue
        }
        if ($c -eq '"') {
            $j = $i + 1
            while ($j -lt $n) {
                $d = $Text[$j]
                if ($d -eq '`' -and $j + 1 -lt $n) { [void]$sb.Append($Text[$j + 1]); $j += 2; continue }
                if ($d -eq '"') { break }
                [void]$sb.Append($d); $j++
            }
            $has = $true; $quoted = $true; $i = $j + 1; continue
        }
        if ($c -eq '@' -and -not $has -and $i + 1 -lt $n -and ($Text[$i + 1] -eq "'" -or $Text[$i + 1] -eq '"') -and $Text.Substring($i + 2) -match '^\r?\n') {
            $end = $Text.IndexOf("`n" + $Text[$i + 1] + '@', $i + 2)
            if ($end -ge 0) {
                [void]$sb.Append($Text.Substring($i + 2, $end - ($i + 2)))
                $has = $true; $quoted = $true; $i = $end + 3; continue
            }
        }
        if ($c -eq ' ' -or $c -eq "`t") { . $flush; $i++; continue }
        if ($hereDocs.Count -gt 0 -and ($c -eq "`r" -or $c -eq "`n")) {
            # The body of each heredoc on the line goes to the program as input and is not read as commands; what that program
            # writes is not seen (a known limit of the design). The body ends at the first line equal to the end word, or at the end of the text.
            . $endCommand
            $i = $Text.IndexOf("`n", $i)
            $i = if ($i -lt 0) { $n } else { $i + 1 }
            foreach ($doc in $hereDocs) {
                while ($i -lt $n) {
                    $e = $Text.IndexOf("`n", $i)
                    if ($e -lt 0) { $e = $n }
                    $lineText = $Text.Substring($i, $e - $i).TrimEnd("`r")
                    $lineText = if ($doc.dash) { $lineText.TrimStart("`t") } else { $lineText.Trim(" ", "`t") }
                    $i = [Math]::Min($e + 1, $n)
                    if ($lineText -ceq $doc.word) { break }
                }
            }
            $hereDocs.Clear()
            continue
        }
        if ($c -eq "`r" -or $c -eq "`n" -or $c -eq ';' -or $c -eq '|' -or $c -eq '&' -or $c -eq '(' -or $c -eq ')' -or $c -eq '{' -or $c -eq '}') { . $endCommand; $i++; continue }
        if ($c -eq '>') {
            if ($has -and -not $quoted -and $sb.ToString() -match '^\d+$') { [void]$sb.Clear(); $has = $false } else { . $flush }
            $mark = '>'
            $i++
            if ($i -lt $n -and $Text[$i] -eq '>') { $mark = '>>'; $i++ }
            if ($i + 1 -lt $n -and $Text[$i] -eq '&' -and ($Text[$i + 1] -match '[\d-]')) { $i += 2; continue }
            $tokens.Add([pscustomobject]@{ text = $mark; quoted = $false; op = $true })
            continue
        }
        if ($c -eq '<') {
            . $flush
            $runStart = $i
            while ($i -lt $n -and $Text[$i] -eq '<') { $i++ }
            $tokens.Add([pscustomobject]@{ text = '<'; quoted = $false; op = $true })
            # A heredoc (<< or <<- and an end word, bare or quoted) is noted here; its body is skipped at the next line break.
            # A here-string (<<<) is not a heredoc.
            if ($i - $runStart -eq 2) {
                $hm = [regex]::Match($Text.Substring($i), '^(-?)[ \t]*(?:''([^'']*)''|"([^"]*)"|\\?([^\s;|&()<>''"]+))')
                if ($hm.Success) {
                    $hereWord = $hm.Groups[2].Value + $hm.Groups[3].Value + $hm.Groups[4].Value
                    # A heredoc fed to a shell (bash, sh, powershell, cmd and the like) is commands, so its body stays read as commands.
                    $prog = if ($tokens.Count -gt 0) { ([string]$tokens[0].text -replace '\\', '/') -replace '^.*/', '' } else { '' }
                    $toShell = $prog -match '(?i)^(bash|sh|zsh|dash|ksh|fish|powershell|pwsh|cmd)(\.exe)?$'
                    if ($hereWord -and -not $toShell) { $hereDocs.Add([pscustomobject]@{ word = $hereWord; dash = ($hm.Groups[1].Value -eq '-') }) }
                }
            }
            continue
        }
        if ($c -eq '`' -and $i + 1 -lt $n) {
            if ($Text[$i + 1] -eq "`n" -or $Text[$i + 1] -eq "`r") { $i += 2; continue }
            [void]$sb.Append($Text[$i + 1]); $has = $true; $i += 2; continue
        }
        if ($c -eq '#' -and -not $has) {
            while ($i -lt $n -and $Text[$i] -ne "`n") { $i++ }
            continue
        }
        [void]$sb.Append($c); $has = $true; $i++
    }
    . $endCommand
    return $commands.ToArray()
}

function Resolve-ShellPath([string]$Text, [string]$Cwd) {
    # A word as an absolute path with forward slashes and no dot segments, or $null when it cannot be known.
    if (-not $Text) { return $null }
    $p = $Text.Trim()
    if (-not $p -or $p -match $script:GuardNullDevices) { return $null }
    if ($p -match '[$%`]' -or $p.StartsWith('~')) { return $null }
    $p = $p -replace '\\', '/'
    if ($p -match '^/([A-Za-z])(/|$)') { $p = $Matches[1] + ':' + $p.Substring(2) }
    if ($p -notmatch '^[A-Za-z]:' -and -not $p.StartsWith('/')) {
        $base = if ($Cwd) { $Cwd } else { $Workspace }
        $p = ($base -replace '\\', '/').TrimEnd('/') + '/' + $p
    }
    $drive = ''
    $rest = $p
    if ($p -match '^([A-Za-z]:)(.*)$') { $drive = $Matches[1]; $rest = $Matches[2] }
    $stack = New-Object System.Collections.Generic.List[string]
    foreach ($seg in $rest.Split('/')) {
        if ($seg -eq '' -or $seg -eq '.') { continue }
        if ($seg -eq '..') { if ($stack.Count -gt 0) { $stack.RemoveAt($stack.Count - 1) }; continue }
        $stack.Add($seg)
    }
    return ($drive + '/' + ($stack -join '/'))
}

function Read-ShellArgs($Tokens, [int]$Start, [string[]]$ExtraValueFlags = @()) {
    # Reads the words of one command from index $Start. A word with a leading dash is a switch, or a named parameter when it is in
    # the value list (then the next word, or the text after a colon, is its value). A word like /Y counts as a switch too.
    $positional = New-Object System.Collections.Generic.List[string]
    $named = @{}
    $flags = New-Object System.Collections.Generic.List[string]
    $redirects = New-Object System.Collections.Generic.List[string]
    $valueFlags = @($script:GuardValueFlags) + @($ExtraValueFlags)
    $i = $Start
    while ($i -lt $Tokens.Count) {
        $t = $Tokens[$i]
        if ($t.op) {
            if ($i + 1 -lt $Tokens.Count) {
                if ($t.text -eq '>' -or $t.text -eq '>>') { $redirects.Add([string]$Tokens[$i + 1].text) }
                $i += 2
            } else { $i++ }
            continue
        }
        $text = [string]$t.text
        if (-not $t.quoted -and $text -match '^/[A-Za-z?]$') { $flags.Add($text.Substring(1).ToLower()); $i++; continue }
        if (-not $t.quoted -and $text -match '^--?([A-Za-z][\w.-]*)(?::(.*))?$') {
            $name = $Matches[1].ToLower()
            $inline = $Matches[2]
            if ($name -in $valueFlags) {
                if ($inline) {
                    if (-not $named.ContainsKey($name)) { $named[$name] = $inline }
                    $i++
                } elseif ($i + 1 -lt $Tokens.Count -and -not $Tokens[$i + 1].op) {
                    if (-not $named.ContainsKey($name)) { $named[$name] = [string]$Tokens[$i + 1].text }
                    $i += 2
                } else { $flags.Add($name); $i++ }
            } else { $flags.Add($name); $i++ }
            continue
        }
        if (-not $t.quoted -and $text -eq '--') { $i++; continue }
        $positional.Add($text)
        $i++
    }
    return [pscustomobject]@{ positional = $positional.ToArray(); named = $named; flags = $flags.ToArray(); redirects = $redirects.ToArray() }
}

function Get-ShellCommandName([string]$Text) {
    # The program or cmdlet of a command word: lower case, without its folder or extension.
    $leaf = ($Text -replace '\\', '/').Split('/')[-1].ToLower()
    return ($leaf -replace '\.(exe|cmd|bat|ps1|com)$', '')
}

function Add-ShellTarget($List, [string]$Kind, [string]$Raw, [string]$Cwd) {
    $p = Resolve-ShellPath $Raw $Cwd
    if ($p) { $List.Add([pscustomobject]@{ kind = $Kind; path = $p }) }
}

function Get-SourceAndDestination($A) {
    # The sources and the destination of a move or copy: -Destination, else the last positional word.
    $pos = @($A.positional)
    $namedSources = @(@($A.named['path'], $A.named['literalpath']) | Where-Object { $_ })
    $dest = $null
    $sources = @()
    if ($A.named['destination']) {
        $dest = $A.named['destination']
        $sources = @($namedSources) + $pos
    } elseif ($namedSources.Count -gt 0) {
        if ($pos.Count -gt 0) { $dest = $pos[0] }
        $sources = @($namedSources)
    } elseif ($pos.Count -ge 2) {
        $dest = $pos[$pos.Count - 1]
        $sources = @($pos[0..($pos.Count - 2)])
    } elseif ($pos.Count -eq 1) {
        $sources = @($pos[0])
    }
    return [pscustomobject]@{ sources = $sources; destination = $dest }
}

function Get-ShellTargetsFromText([string]$Text, [string]$Cwd, [int]$Depth) {
    $out = New-Object System.Collections.Generic.List[object]
    $shells = @('powershell', 'pwsh', 'bash', 'sh', 'zsh', 'cmd')
    foreach ($cmd in @(Split-ShellWords $Text)) {
        $tokens = @($cmd)
        $ni = 0
        while ($ni -lt $tokens.Count -and $tokens[$ni].op) { $ni += 2 }
        if ($ni -ge $tokens.Count) { continue }
        $name = Get-ShellCommandName ([string]$tokens[$ni].text)
        $extra = @()
        if ($name -eq 'sed') { $extra = @('e', 'f') }
        elseif ($name -eq 'perl') { $extra = @('e') }
        $a = Read-ShellArgs $tokens ($ni + 1) $extra
        $pos = @($a.positional)
        $np = $a.named['path']
        $nl = $a.named['literalpath']

        foreach ($r in $a.redirects) { Add-ShellTarget $out 'write' $r $Cwd }

        if ($name -in @('cd', 'chdir', 'sl', 'set-location', 'pushd', 'push-location')) {
            $to = if ($np) { $np } elseif ($nl) { $nl } elseif ($pos.Count -gt 0) { $pos[0] } else { $null }
            $resolved = Resolve-ShellPath $to $Cwd
            if ($resolved) { $Cwd = $resolved }
        } elseif ($name -in @('set-content', 'add-content', 'sc', 'ac', 'clear-content', 'out-file', 'export-csv', 'export-clixml', 'tee-object')) {
            $to = if ($a.named['filepath']) { $a.named['filepath'] } elseif ($np) { $np } elseif ($nl) { $nl } elseif ($pos.Count -gt 0) { $pos[0] } else { $null }
            Add-ShellTarget $out 'write' $to $Cwd
        } elseif ($name -in @('new-item', 'ni')) {
            $to = if ($np) { $np } elseif ($nl) { $nl } elseif ($pos.Count -gt 0) { $pos[0] } else { $null }
            if ($to -and $a.named['name']) { $to = $to.TrimEnd('/', '\') + '/' + $a.named['name'] }
            elseif (-not $to -and $a.named['name']) { $to = $a.named['name'] }
            Add-ShellTarget $out 'write' $to $Cwd
        } elseif ($name -in @('mkdir', 'md', 'touch', 'tee')) {
            foreach ($raw in (@($pos) + @($np, $nl))) { if ($raw) { Add-ShellTarget $out 'write' $raw $Cwd } }
        } elseif ($name -eq 'sed' -and @($a.flags | Where-Object { $_ -match '^(i|in-place|[nsrE]+i)' }).Count -gt 0) {
            $files = if ($a.named.ContainsKey('e') -or $a.named.ContainsKey('f')) { $pos } elseif ($pos.Count -gt 1) { $pos[1..($pos.Count - 1)] } else { @() }
            foreach ($raw in $files) { Add-ShellTarget $out 'write' $raw $Cwd }
        } elseif ($name -eq 'perl' -and @($a.flags | Where-Object { $_ -match '^[pnla]*i' }).Count -gt 0) {
            foreach ($raw in $pos) { Add-ShellTarget $out 'write' $raw $Cwd }
        } elseif ($name -in @('remove-item', 'ri', 'rm', 'del', 'erase', 'rmdir', 'rd', 'unlink')) {
            foreach ($raw in (@($pos) + @($np, $nl))) {
                if (-not $raw) { continue }
                foreach ($part in ([string]$raw -split ',')) { if ($part.Trim()) { Add-ShellTarget $out 'delete' $part $Cwd } }
            }
        } elseif ($name -in @('move-item', 'mi', 'mv', 'move')) {
            $sd = Get-SourceAndDestination $a
            foreach ($raw in $sd.sources) { Add-ShellTarget $out 'move_from' $raw $Cwd }
            if ($sd.destination) { Add-ShellTarget $out 'move_to' $sd.destination $Cwd }
        } elseif ($name -in @('copy-item', 'ci', 'cp', 'copy', 'xcopy')) {
            $sd = Get-SourceAndDestination $a
            foreach ($raw in $sd.sources) { Add-ShellTarget $out 'copy_from' $raw $Cwd }
            if ($sd.destination) { Add-ShellTarget $out 'copy_to' $sd.destination $Cwd }
        } elseif ($name -in @('rename-item', 'rni', 'ren', 'rename')) {
            $from = if ($np) { $np } elseif ($nl) { $nl } elseif ($pos.Count -gt 0) { $pos[0] } else { $null }
            $newName = if ($a.named['newname']) { $a.named['newname'] } elseif ($np -or $nl) { if ($pos.Count -gt 0) { $pos[0] } else { $null } } elseif ($pos.Count -gt 1) { $pos[1] } else { $null }
            $fromPath = Resolve-ShellPath $from $Cwd
            if ($fromPath) {
                $out.Add([pscustomobject]@{ kind = 'move_from'; path = $fromPath })
                if ($newName) { Add-ShellTarget $out 'move_to' ($fromPath.Substring(0, $fromPath.LastIndexOf('/')) + '/' + $newName) $Cwd }
            }
        } elseif ($Depth -lt 2 -and $name -in $shells) {
            # A shell started with a command string: the string is read as a command of its own.
            for ($j = $ni + 1; $j -lt $tokens.Count; $j++) {
                if ($tokens[$j].op -or $tokens[$j].quoted -or ([string]$tokens[$j].text) -notmatch '(?i)^[-/](command|c|k|lc|ic)$') { continue }
                $parts = @()
                $k = $j + 1
                while ($k -lt $tokens.Count) {
                    if ($tokens[$k].op) { $k += 2; continue }
                    $parts += $tokens[$k]
                    $k++
                }
                $script = if ($parts.Count -eq 1) { [string]$parts[0].text } else { (($parts | ForEach-Object { if ($_.quoted -or $_.text -match '\s') { '"' + $_.text + '"' } else { $_.text } }) -join ' ') }
                foreach ($t in @(Get-ShellTargetsFromText $script $Cwd ($Depth + 1))) { $out.Add($t) }
                break
            }
        }
    }
    return $out.ToArray()
}

function Get-ShellTargets($In) {
    # The write, delete, move and copy targets of a shell call. Calls that write from inside a program are found by their text.
    $text = [string]$In.tool_input.command
    $cwd = Resolve-ShellPath ([string]$In.cwd) $Workspace
    if (-not $cwd) { $cwd = ($Workspace -replace '\\', '/') }
    $list = New-Object System.Collections.Generic.List[object]
    foreach ($t in @(Get-ShellTargetsFromText $text $cwd 0)) { $list.Add($t) }
    $writers = '(?:WriteAll(?:Text|Bytes|Lines)|AppendAll(?:Text|Lines))\(\s*[''"]([^''"]+)[''"]|\bopen\(\s*[''"]([^''"]+)[''"]\s*,\s*[''"][wa]'
    foreach ($m in [regex]::Matches($text, $writers)) {
        $raw = if ($m.Groups[1].Success) { $m.Groups[1].Value } else { $m.Groups[2].Value }
        Add-ShellTarget $list 'write' $raw $cwd
    }
    $deleters = '(?:os\.(?:remove|unlink|rmdir)|shutil\.rmtree|\[(?:System\.)?IO\.(?:File|Directory)\]::Delete)\(\s*[''"]([^''"]+)[''"]'
    foreach ($m in [regex]::Matches($text, $deleters)) { Add-ShellTarget $list 'delete' $m.Groups[1].Value $cwd }
    return $list.ToArray()
}

function Get-WriteTargets($In) {
    # Every path the call writes, deletes, moves or copies into, as @{ kind; path }, worked out once per call.
    if ($null -ne $script:CallWriteTargets) { return $script:CallWriteTargets }
    $list = New-Object System.Collections.Generic.List[object]
    if ([string]$In.tool_name -in @('Bash', 'PowerShell')) {
        foreach ($t in @(Get-ShellTargets $In)) { $list.Add($t) }
    } else {
        foreach ($p in (Get-CallTargets $In).paths) { $list.Add([pscustomobject]@{ kind = 'write'; path = $p }) }
    }
    $script:CallWriteTargets = $list.ToArray()
    return $script:CallWriteTargets
}

function Test-EmDashWrite($In, $Rule) {
    # The rule no em dashes in written files: the new text of a write, or the command of a shell call that writes, holds an em dash and a target is not exempt.
    $dash = [string][char]0x2014
    $isShell = [string]$In.tool_name -in @('Bash', 'PowerShell')
    $text = if ($isShell) { [string]$In.tool_input.command } else { [string](Get-CallTargets $In).text }
    if (-not $text -or -not $text.Contains($dash)) { return $null }
    foreach ($t in @(Get-WriteTargets $In)) {
        if ($t.kind -ne 'write') { continue }
        $rel = Get-WorkspaceRelative $t.path
        if ($null -ne $rel -and $rel -match '(?i)^(conversations|archive|repos)(/|$)') { continue }
        $shown = if ($null -ne $rel) { $rel } else { $t.path }
        return "WORKSPACE GUARD: no em dashes in files. The new text for $shown holds an em dash; write a comma, a colon or a full stop instead. Nothing lifts this rule."
    }
    return $null
}

function Find-GitWrite([string]$Text, [int]$Depth) {
    # The first git or GitHub command in the text that writes, as @{ command; words }, or $null. words: the permission words that lift it.
    $shells = @('powershell', 'pwsh', 'bash', 'sh', 'zsh', 'cmd')
    $gitWrites = @('add', 'commit', 'rm', 'mv', 'reset', 'clean', 'restore', 'merge', 'rebase', 'cherry-pick', 'revert', 'pull')
    $ghWriteWords = @('create', 'merge', 'close', 'edit', 'comment', 'review', 'delete', 'fork', 'reopen', 'ready', 'transfer', 'rename', 'archive', 'upload', 'sync', 'cancel', 'rerun', 'lock', 'unlock')
    foreach ($cmd in @(Split-ShellWords $Text)) {
        $tokens = @($cmd)
        $ni = 0
        while ($ni -lt $tokens.Count -and $tokens[$ni].op) { $ni += 2 }
        if ($ni -ge $tokens.Count) { continue }
        $name = Get-ShellCommandName ([string]$tokens[$ni].text)
        if ($name -eq 'git') {
            $j = $ni + 1
            while ($j -lt $tokens.Count) {
                $w = [string]$tokens[$j].text
                if ($tokens[$j].op) { $j += 2; continue }
                if ($w -cin @('-C', '-c', '--git-dir', '--work-tree', '--namespace')) { $j += 2; continue }
                if ($w.StartsWith('-')) { $j++; continue }
                break
            }
            if ($j -ge $tokens.Count) { continue }
            $sub = ([string]$tokens[$j].text).ToLower()
            $rest = @()
            for ($k = $j + 1; $k -lt $tokens.Count; $k++) { if (-not $tokens[$k].op) { $rest += [string]$tokens[$k].text } }
            if ($sub -eq 'push') { return [pscustomobject]@{ command = 'git push'; words = @('push') } }
            if ($sub -eq 'clone') { return [pscustomobject]@{ command = 'git clone'; words = @('commit', 'push') } }
            if ($sub -in $gitWrites) { return [pscustomobject]@{ command = "git $sub"; words = @('commit') } }
            if ($sub -eq 'stash' -and ($rest.Count -eq 0 -or $rest[0] -notin @('list', 'show'))) { return [pscustomobject]@{ command = 'git stash'; words = @('commit') } }
            if ($sub -eq 'checkout') {
                $ofFile = $false
                foreach ($r in $rest) { if ($r -eq '--' -or $r -match '[/\\.]' -or $r -in @('-f', '--force')) { $ofFile = $true } }
                if ($ofFile) { return [pscustomobject]@{ command = 'git checkout of a file'; words = @('commit') } }
            }
        } elseif ($name -eq 'gh') {
            $a = Read-ShellArgs $tokens ($ni + 1) @('x', 'method', 'f', 'field', 'raw-field', 'h', 'header', 'input', 'q', 'jq', 't', 'template', 'repo', 'r', 'title', 'body', 'b')
            $pos = @($a.positional)
            if ($pos.Count -ge 2 -and ($pos[1] -in $ghWriteWords -or $pos[1] -eq 'clone')) { return [pscustomobject]@{ command = "gh $($pos[0]) $($pos[1])"; words = @('commit', 'push') } }
            if ($pos.Count -ge 1 -and $pos[0] -eq 'api') {
                $method = if ($a.named['x']) { $a.named['x'] } elseif ($a.named['method']) { $a.named['method'] } else { 'GET' }
                if ($method -ne 'GET' -or $a.named.ContainsKey('f') -or $a.named.ContainsKey('field') -or $a.named.ContainsKey('raw-field') -or $a.named.ContainsKey('input')) {
                    return [pscustomobject]@{ command = 'gh api write'; words = @('commit', 'push') }
                }
            }
        } elseif ($Depth -lt 2 -and $name -in $shells) {
            for ($j = $ni + 1; $j -lt $tokens.Count; $j++) {
                if ($tokens[$j].op -or $tokens[$j].quoted -or ([string]$tokens[$j].text) -notmatch '(?i)^[-/](command|c|k|lc|ic)$') { continue }
                $parts = @()
                $k = $j + 1
                while ($k -lt $tokens.Count) {
                    if ($tokens[$k].op) { $k += 2; continue }
                    $parts += $tokens[$k]
                    $k++
                }
                $script = if ($parts.Count -eq 1) { [string]$parts[0].text } else { (($parts | ForEach-Object { if ($_.quoted -or $_.text -match '\s') { '"' + $_.text + '"' } else { $_.text } }) -join ' ') }
                $found = Find-GitWrite $script ($Depth + 1)
                if ($found) { return $found }
                break
            }
        }
    }
    return $null
}

function Test-GitWrite($In, $Rule) {
    # The rule "Git is Rahul's": git writes, git clone and GitHub writes. A push needs the push word; the rest need the commit word
    # (a clone or a GitHub write is lifted by either).
    $found = Find-GitWrite ([string]$In.tool_input.command) 0
    if (-not $found) { return $null }
    foreach ($w in @($found.words)) { if (Test-PermissionGranted $In $w) { return $null } }
    $lift = (@($found.words) | ForEach-Object { "`"$_`"" }) -join ' or '
    return "WORKSPACE GUARD: git is Rahul's. Blocked: $($found.command). Rahul lifts this for one reply with the word $lift."
}

function Test-LiveWrite($In, $Rule) {
    # The rule "Build in Building first": a write, a move into or a copy into a live path. The shared records follow the records lock instead.
    foreach ($t in @(Get-WriteTargets $In)) {
        if ($t.kind -notin @('write', 'move_to', 'copy_to')) { continue }
        $rel = Get-WorkspaceRelative $t.path
        if ($null -eq $rel -or (Test-RecordPath $rel)) { continue }
        if (-not (Test-LivePath $t.path)) { continue }
        return "WORKSPACE GUARD: build in Building first. $rel is a live path. Build the file in Building/<task>/ and wait until Rahul says `"place them`" (or /place)."
    }
    return $null
}

function Test-LiveDelete($In, $Rule) {
    # The rule "Deleting live files needs the delete word": deleting or moving away a live file needs the delete word (a move away also accepts the place word);
    # a Write over an existing live file needs the place word. The place word never lifts a delete.
    foreach ($t in @(Get-WriteTargets $In)) {
        if (-not (Test-LivePath $t.path)) { continue }
        $rel = Get-WorkspaceRelative $t.path
        if ($t.kind -eq 'delete') {
            if (Test-PermissionGranted $In 'delete') { continue }
            return "WORKSPACE GUARD: deleting a live file needs Rahul's word. $rel is a live path. Rahul lifts this with `"delete it`" (or /delete); the word `"place them`" does not lift a delete."
        }
        if ($t.kind -eq 'move_from') {
            if ((Test-PermissionGranted $In 'delete') -or (Test-PermissionGranted $In 'place')) { continue }
            return "WORKSPACE GUARD: moving a live file away needs Rahul's word. $rel is a live path. Rahul lifts this with `"place them`" (or /place) or `"delete it`" (or /delete)."
        }
        if ($t.kind -eq 'write' -and [string]$In.tool_name -eq 'Write' -and -not (Test-RecordPath $rel) -and [System.IO.File]::Exists($t.path)) {
            if (Test-PermissionGranted $In 'place') { continue }
            return "WORKSPACE GUARD: overwriting a live file needs Rahul's word. $rel already exists. Rahul lifts this with `"place them`" (or /place)."
        }
    }
    return $null
}

function Test-HumanWrite($In, $Rule) {
    # The rule "brain/HUMAN is Rahul's": any write, delete, move or copy-into that touches brain/HUMAN. Reads and copying out of it stay allowed. Nothing lifts it.
    foreach ($t in @(Get-WriteTargets $In)) {
        if ($t.kind -notin @('write', 'delete', 'move_from', 'move_to', 'copy_to')) { continue }
        $rel = Get-WorkspaceRelative $t.path
        if ($null -eq $rel -or $rel -notmatch '(?i)^brain/HUMAN(/|$)') { continue }
        return "WORKSPACE GUARD: brain/HUMAN is Rahul's. $rel is inside it. Claude reads and copies out of HUMAN, never writes, edits, deletes or moves anything there. Work in brain/MACHINE instead. Nothing lifts this rule."
    }
    return $null
}
function Get-SessionTasks([string]$ChatDir) {
    # The tasks line of a chat's session.yaml as a list of lower case names (empty when the file or the line is missing).
    $sf = [System.IO.Path]::Combine($ChatDir, 'session.yaml')
    if (-not [System.IO.File]::Exists($sf)) { return @() }
    $names = @()
    try {
        foreach ($item in @(Get-YamlBlock ([System.IO.File]::ReadAllText($sf)) 'tasks')) {
            foreach ($n in ([string]$item -split ',')) { $n = $n.Trim().Trim('"', "'"); if ($n) { $names += $n.ToLowerInvariant() } }
        }
    } catch {}
    return $names
}

function Test-TypedApproval([string]$Dir) {
    # True when the chat folder holds a plan-approved file whose approved_by is exactly the value permission-words.ps1 writes.
    $rec = Get-PlanApproved $Dir
    return ($null -ne $rec -and [string]$rec.approved_by -ceq 'Rahul typed plan approved')
}

function Test-PlanApproved($In, $Rule) {
    # The rule "Plan approved before building": a write, move into or copy into Building/<task>/ needs the chat's plan-approved file, and the file counts only when
    # its approved_by says Rahul typed plan approved (permission-words.ps1 writes that value). A file without it, such as one written by the old gate, does not count.
    # ExitPlanMode removes the file, so each plan needs its own approval; a task started without plan mode reuses the last one.
    $hit = $null
    foreach ($t in @(Get-WriteTargets $In)) {
        if ($t.kind -notin @('write', 'move_to', 'copy_to')) { continue }
        $rel = Get-WorkspaceRelative $t.path
        if ($null -ne $rel -and $rel -match '(?i)^Building/.+') { $hit = $rel; break }
    }
    if (-not $hit) { return $null }
    $dir = Get-GuardChatDir $In
    if ($dir -and (Test-TypedApproval $dir)) { return $null }
    # A chat that continues an approved task: the task of the target is named in this chat's session.yaml tasks list and another
    # chat naming the same task holds a plan-approved file that Rahul typed.
    if ($dir -and $hit -match '(?i)^Building/([^/]+)') {
        $task = $Matches[1]
        if ((Get-SessionTasks $dir) -contains $task.ToLowerInvariant()) {
            foreach ($other in [System.IO.Directory]::GetDirectories($ChatsDir)) {
                if ($other -ieq $dir) { continue }
                if (-not (Test-TypedApproval $other)) { continue }
                if ((Get-SessionTasks $other) -contains $task.ToLowerInvariant()) { return $null }
            }
        }
    }
    return "WORKSPACE GUARD: plan first. $hit is inside Building and this chat has no approved plan. Show Rahul the plan in plan mode; it counts as approved only when Rahul types `"plan approved`". A chat that continues an approved task names its Building folder in the tasks list of its session.yaml."
}

function Get-StagedFiles([string]$PlacementPath) {
    # The files that placement.yaml lists with a status starting with staged, as written in the file.
    $staged = @()
    $last = ''
    foreach ($line in [System.IO.File]::ReadAllLines($PlacementPath)) {
        if ($line -match '^\s*#') { continue }
        $m = [regex]::Match($line, '(?i)\bfile:\s*([^,}]+)')
        if ($m.Success) { $last = $m.Groups[1].Value.Trim() }
        if ($line -match '(?i)\bstatus:\s*staged\b') { $staged += $last }
    }
    return $staged
}

function Test-StagedFolderMove($In, $Rule) {
    # The rule "A folder with a staged file stays in Building": a move or copy of a Building/<task>/ folder (or a file in it) out of Building is blocked while the folder's
    # placement.yaml lists a staged file. A folder without a placement.yaml has no staged file. The sources and the destination
    # of one call are matched as a whole: a call that moves one thing out of Building and another thing inside it is read as one move.
    $tasks = @()
    $leaves = $false
    foreach ($t in @(Get-WriteTargets $In)) {
        $rel = Get-WorkspaceRelative $t.path
        # A destination that is a live path is a placement (the place word and the build rule govern it); only a destination that
        # is not live and not inside Building (the archive or outside the workspace) is a folder leaving Building.
        if ($t.kind -in @('move_to', 'copy_to') -and ($null -eq $rel -or $rel -notmatch '(?i)^Building(/|$)') -and -not (Test-LivePath $t.path)) { $leaves = $true }
        if ($t.kind -in @('move_from', 'copy_from') -and $null -ne $rel -and $rel -match '(?i)^Building/([^/]+)') { $tasks += $Matches[1] }
    }
    if (-not $leaves) { return $null }
    foreach ($task in ($tasks | Select-Object -Unique)) {
        $placement = [System.IO.Path]::Combine($Workspace, 'Building', $task, 'placement.yaml')
        if (-not [System.IO.File]::Exists($placement)) { continue }
        $staged = @(Get-StagedFiles $placement)
        if ($staged.Count -gt 0) {
            return "WORKSPACE GUARD: a folder with a staged file stays in Building. Building/$task still has staged files in placement.yaml: $($staged -join ', '). Place them first; nothing lifts this rule."
        }
    }
    return $null
}

function Test-HandoffScope($In, $Rule) {
    # The rule "HANDOFF is written only by scoped chats": a write whose target is the handoff file needs a chat whose session.yaml scope is job-hunt,
    # content-creation or workspace. The records lock rule applies on its own.
    $hit = $false
    foreach ($t in @(Get-WriteTargets $In)) {
        if ($t.kind -notin @('write', 'move_to', 'copy_to')) { continue }
        if ((Get-WorkspaceRelative $t.path) -ieq 'HANDOFF.md') { $hit = $true; break }
    }
    if (-not $hit) { return $null }
    $scope = $null
    $dir = Get-GuardChatDir $In
    if ($dir) {
        $sf = [System.IO.Path]::Combine($dir, 'session.yaml')
        if ([System.IO.File]::Exists($sf)) { $scope = Get-YamlValue ([System.IO.File]::ReadAllText($sf)) 'scope' }
    }
    if ($scope -in @('job-hunt', 'content-creation', 'workspace')) { return $null }
    $shown = if ($scope) { $scope } else { 'not set' }
    return "WORKSPACE GUARD: HANDOFF.md is written only by scoped chats. This chat's scope is $shown. Set scope in session.yaml to job-hunt, content-creation or workspace when the chat changes project state."
}
