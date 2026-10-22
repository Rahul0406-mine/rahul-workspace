# worker-guard.ps1: PreToolUse hook for orchestrated chats.
# Registration matcher: Agent|Task|Skill|Edit|Write|MultiEdit|NotebookEdit|Bash|PowerShell
# Keeps every worker away from the orchestrator's chat folder and the shared records, and
# enforces the worker limits of an orchestrated chat:
#   a worker never writes into chats/ or to a shared record, and never runs the orchestrator's skills;
#   a worker shell write outside Building/ is denied, and reader, reviewer, Explore, Plan and any type named like Explore never write through the shell;
#   every deny is logged as a row in hook-events.jsonl in the chat folder;
#   in an orchestrated chat the main session launches only reader, executor, reviewer, Explore and Plan,
#   and only one executor runs at a time.
# Everything else passes. An error inside this hook never blocks.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

function Write-Deny([string]$Reason) {
    $out = @{ hookSpecificOutput = @{ hookEventName = 'PreToolUse'; permissionDecision = 'deny'; permissionDecisionReason = "WORKSPACE WORKER GUARD: $Reason" } }
    [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
}

try {
    $in = Read-HookInput
    if (-not $in) { exit 0 }
    $tool = [string]$in.tool_name
    $inp = $in.tool_input
    $reason = $null
    $records = @('HANDOFF.md', 'decisions.jsonl', 'parked.jsonl', 'workspace.yaml')

    if ($in.agent_id) {
        # A. Calls from a worker.
        $writeReason = 'Workers never write records or chat files. Return the content in your answer and the orchestrator writes it.'
        if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit)$') {
            $target = [string]$inp.file_path
            if (-not $target) { $target = [string]$inp.notebook_path }
            if ($target) {
                $full = [System.IO.Path]::GetFullPath($(if ([System.IO.Path]::IsPathRooted($target)) { $target } else { Join-Path $in.cwd $target }))
                $chats = [System.IO.Path]::GetFullPath($ChatsDir) + '\'
                if ($full.StartsWith($chats, [System.StringComparison]::OrdinalIgnoreCase)) { $reason = "$writeReason Blocked: $full" }
                foreach ($r in $records) {
                    if ($full -ieq [System.IO.Path]::GetFullPath((Join-Path $Workspace $r))) { $reason = "$writeReason Blocked: $full" }
                }
            }
        } elseif ($tool -match '^(Bash|PowerShell)$') {
            $cmd = [string]$inp.command
            $clean = [regex]::Replace($cmd, '\d?>&\d|\d?>\s*(/dev/null|\$null|NUL)\b|2>', ' ')
            $writes = '>|\bsed\s+-i|\bperl\s+-p?i|\btee\b|\bmv\b|\bcp\b|\brm\b|Set-Content|Add-Content|Out-File|Move-Item|Copy-Item|Remove-Item|WriteAll|AppendAll|\.write\(|open\([^)]*[''"][wa]'
            if ($clean -match $writes) {
                $readOnlyTypes = @('reader', 'reviewer', 'Explore', 'Plan')
                if (([string]$in.agent_type -in $readOnlyTypes) -or ([string]$in.agent_type -like '*Explore*')) {
                    $reason = "Workers of type $($in.agent_type) are read only and never write through the shell. Return the content in your answer instead."
                }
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
        } elseif ($tool -eq 'Skill') {
            $skill = ([string]$inp.skill).Trim().TrimStart('/')
            $skill = ($skill -replace '^[^:]*:', '').TrimStart('/')
            if ($skill -in @('wrap-up', 'lets-continue', 'route', 'orchestrate')) { $reason = "Only the orchestrator runs /$skill. Report back to the orchestrator instead." }
        }
    } elseif ($tool -match '^(Agent|Task)$') {
        # B. Launch of a worker from the main session.
        $sid = Get-HookSessionId $in
        $dir = Get-ChatDir $sid
        if ($dir -and (Get-OrchestrateConfig $dir).on) {
            $type = [string]$inp.subagent_type
            if (-not $type.Trim()) { $type = 'general-purpose' }
            if ($type -notin @('reader', 'executor', 'reviewer', 'Explore', 'Plan')) {
                $reason = "In an orchestrated chat only reader, executor, reviewer, Explore and Plan run, because the other worker types can write anywhere. Blocked type: $type. Launch one of those instead."
            } elseif ($type -eq 'executor') {
                $toolUseId = [string]$in.tool_use_id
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
    }

    if ($reason) {
        Write-Deny $reason
        $logDir = Get-ChatDir (Get-HookSessionId $in)
        if ($logDir) {
            Add-HookEvent $logDir ([ordered]@{ hook = 'worker-guard'; agent_id = [string]$in.agent_id; agent_type = [string]$in.agent_type; tool = $tool; reason = $reason })
        }
    }
} catch {}
exit 0
