# guard-lib.ps1: the PreToolUse rule checks as functions, used by guard-pre.ps1 (and the backstop in log-io.ps1).
# Dot-source chat-lib.ps1 first, then this file. This file reads no input and prints nothing.
# Every check takes the parsed hook input and returns a reason string, or $null when the call passes:
#   Get-RecordsGuardReason   a write to a shared record without the records lock (any caller);
#   Get-RouteGuardReason     the reader, executor and reviewer limits (calls from those agents only);
#   Get-WorkerGuardReason    the worker limits of an orchestrated chat (calls with an agent id);
#   Get-LaunchGuardReason    the launch limits of the main session in an orchestrated chat;
#   Get-WorkerBreachReason   the backstop: the worker and route checks on a call that already ran (no launch check, no state);
#   Get-UnreportedBreaches   the breach rows in hook-events.jsonl not yet told to the main session (-MarkReported records them);
#   Format-BreachMessage     the main session backstop text for those rows;
#   Test-WorkerPathBreach    the path tests shared by the worker checks: chats/, records, and writes outside Building/.
# The logic and the message wording are copied from records-guard.ps1, route-guard.ps1 and worker-guard.ps1.

$script:GuardRecords = @('HANDOFF.md', 'decisions.jsonl', 'parked.jsonl', 'workspace.yaml')
$script:WorkerWriteReason = 'Workers never write records or chat files. Return the content in your answer and the orchestrator writes it.'
$script:ShellWritePattern = '>|\bsed\s+-i|\bperl\s+-p?i|\btee\b|\bmv\b|\bcp\b|\brm\b|Set-Content|Add-Content|Out-File|Move-Item|Copy-Item|Remove-Item|WriteAll|AppendAll|\.write\(|open\([^)]*[''"][wa]'

function Get-RecordsGuardReason($In) {
    $tool = [string]$In.tool_name
    $hit = $null

    if ($tool -in @('Edit', 'Write', 'NotebookEdit', 'MultiEdit')) {
        $p = [string]$In.tool_input.file_path
        if (-not $p) { $p = [string]$In.tool_input.notebook_path }
        if ($p) {
            try { $full = [System.IO.Path]::GetFullPath($p) } catch { $full = $p }
            foreach ($r in $script:GuardRecords) {
                if ($full -ieq (Join-Path $Workspace $r)) { $hit = $r }
            }
        }
    } elseif ($tool -in @('Bash', 'PowerShell')) {
        $cmd = [string]$In.tool_input.command
        # Output that goes nowhere is not a write.
        $clean = [regex]::Replace($cmd, '\d?>&\d|\d?>\s*(/dev/null|\$null|NUL)\b|2>', ' ')
        if ($clean -match $script:ShellWritePattern) {
            foreach ($m in [regex]::Matches($cmd, '[^\s''"`;|&()<>]*(?<![\w-])(HANDOFF\.md|decisions\.jsonl|parked\.jsonl|workspace\.yaml)')) {
                if ($m.Value -notmatch '(?i)(Building|archive|chats|scratchpad|Temp)[/\\]') { $hit = $m.Groups[1].Value }
            }
        }
    }

    if (-not $hit) { return $null }
    $sid = Get-HookSessionId $In
    if (Test-RecordsLockHeld $sid) { return $null }

    $h = Get-RecordsLockHolder
    $who = if ($h) { "It is held by chat $($h.chat) since $(([datetime]$h.time).ToString('HH:mm:ss')); wait and retry." } else { 'It is free.' }
    return "[records-guard] Blocked: $hit is a shared record and this chat does not hold the records lock. $who Take it with: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/records.ps1 lock ; then re-read $hit before editing (another chat may have changed it). New decision or parked ids come only from records.ps1 add-decision or add-parked. The lock is freed when this reply ends."
}

function Get-RouteGuardReason($In) {
    $agent = $In.agent_type
    if (-not $In.agent_id -or $agent -notin @('reader', 'executor', 'reviewer')) { return $null }

    $tool = $In.tool_name
    $inp = $In.tool_input
    $reason = $null

    if ($agent -in @('reader', 'reviewer')) {
        if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell)$') { $reason = "The $agent agent is read only." }
    } else {
        if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit)$') {
            $target = $inp.file_path
            if (-not $target) { $target = $inp.notebook_path }
            $full = [System.IO.Path]::GetFullPath($(if ([System.IO.Path]::IsPathRooted($target)) { $target } else { Join-Path $In.cwd $target }))
            $building = [System.IO.Path]::GetFullPath((Join-Path $Workspace 'Building')) + '\'
            if (-not $full.StartsWith($building, [System.StringComparison]::OrdinalIgnoreCase)) { $reason = "The executor writes only inside Building/. Blocked: $full" }
        }
        if ($tool -match '^(Bash|PowerShell)$' -and "$($inp.command)" -match '(^|[\s;&|(])git(\.exe)?\s') { $reason = 'The executor never runs git; git is Rahul''s.' }
    }
    return $reason
}

function Test-WorkerPathBreach($In) {
    # Works on any hook input with tool_name and tool_input; the caller decides whose call it is.
    # Returns the reason when a file write lands inside chats/ or on a shared record, or when a shell write names chats/,
    # a shared record, or a path under the workspace outside Building/. Returns $null otherwise.
    $tool = [string]$In.tool_name
    $inp = $In.tool_input
    $writeReason = $script:WorkerWriteReason
    $reason = $null

    if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit)$') {
        $target = [string]$inp.file_path
        if (-not $target) { $target = [string]$inp.notebook_path }
        if ($target) {
            $full = [System.IO.Path]::GetFullPath($(if ([System.IO.Path]::IsPathRooted($target)) { $target } else { Join-Path $In.cwd $target }))
            $chats = [System.IO.Path]::GetFullPath($ChatsDir) + '\'
            if ($full.StartsWith($chats, [System.StringComparison]::OrdinalIgnoreCase)) { $reason = "$writeReason Blocked: $full" }
            foreach ($r in $script:GuardRecords) {
                if ($full -ieq [System.IO.Path]::GetFullPath((Join-Path $Workspace $r))) { $reason = "$writeReason Blocked: $full" }
            }
        }
    } elseif ($tool -match '^(Bash|PowerShell)$') {
        $cmd = [string]$inp.command
        $clean = [regex]::Replace($cmd, '\d?>&\d|\d?>\s*(/dev/null|\$null|NUL)\b|2>', ' ')
        if ($clean -match $script:ShellWritePattern) {
            if ($cmd -match '(?i)(^|[^\w-])chats[/\\]') { $reason = $writeReason }
            foreach ($m in [regex]::Matches($cmd, '[^\s''"`;|&()<>]*(?<![\w-])(HANDOFF\.md|decisions\.jsonl|parked\.jsonl|workspace\.yaml)')) {
                if ($m.Value -notmatch '(?i)(Building|archive|scratchpad|Temp)[/\\]') { $reason = $writeReason }
            }
            # Workers write only inside Building/: any other path under the workspace is denied.
            if (-not $reason) {
                $rootNorm = ($Workspace -replace '\\', '/').TrimEnd('/').ToLowerInvariant()
                foreach ($m in [regex]::Matches($cmd, '[^\s''"`;|&()<>,=]+')) {
                    $tok = ($m.Value -replace '\\', '/').ToLowerInvariant()
                    $outside = $false
                    if ($tok.StartsWith($rootNorm + '/')) {
                        $rest = $tok.Substring($rootNorm.Length).TrimStart('/')
                        if ($rest -and $rest -ne 'building' -and -not $rest.StartsWith('building/')) { $outside = $true }
                    } else {
                        $rel = $tok
                        while ($rel.StartsWith('./')) { $rel = $rel.Substring(2) }
                        if ($rel -match '^(\.claude|scripts|work)/' -or $rel -eq 'claude.md') { $outside = $true }
                    }
                    if ($outside) { $reason = "Workers write only inside Building/. Blocked path: $($m.Value)"; break }
                }
            }
        }
    }
    return $reason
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
            # A chats/ or record write replaces the read only message; a path outside Building/ is named only when nothing else was.
            $breach = Test-WorkerPathBreach $In
            if ($breach -and ($breach.StartsWith($script:WorkerWriteReason) -or -not $reason)) { $reason = $breach }
        }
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
    # Worker guard, launch of a worker from the main session.
    if ($In.agent_id) { return $null }
    if ([string]$In.tool_name -notmatch '^(Agent|Task)$') { return $null }
    $inp = $In.tool_input
    $reason = $null

    $sid = Get-HookSessionId $In
    $dir = Get-ChatDir $sid
    if ($dir -and (Get-OrchestrateConfig $dir).on) {
        $type = [string]$inp.subagent_type
        if (-not $type.Trim()) { $type = 'general-purpose' }
        if ($type -notin @('reader', 'executor', 'reviewer', 'Explore', 'Plan')) {
            $reason = "In an orchestrated chat only reader, executor, reviewer, Explore and Plan run, because the other worker types can write anywhere. Blocked type: $type. Launch one of those instead."
        } elseif ($type -eq 'executor') {
            $toolUseId = [string]$In.tool_use_id
            if (-not $toolUseId) { $toolUseId = [guid]::NewGuid().ToString('N') }
            $verdict = Use-AgentsMutex $sid {
                $agents = Get-ActiveAgents $dir
                # Get-ActiveAgents already leaves out stale entries (old pending, quiet or missing transcript).
                $kept = @($agents)
                $busy = $false
                foreach ($a in $kept) { if ([string]$a.agent_type -eq 'executor') { $busy = $true } }
                if ($busy) {
                    Set-ActiveAgents $dir $kept
                    return 'busy'
                }
                $kept += [ordered]@{ agent_id = "pending-$toolUseId"; agent_type = 'executor'; started = (Get-Date).ToString('o') }
                Set-ActiveAgents $dir $kept
                return 'ok'
            }
            if ($verdict -eq 'busy') { $reason = 'One executor runs at a time in an orchestrated chat. Wait for the running executor to finish, then launch the next one.' }
        }
    }
    if ($reason) { return "WORKSPACE WORKER GUARD: $reason" }
    return $null
}
