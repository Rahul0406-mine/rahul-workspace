# worker-registry.ps1: SubagentStart and SubagentStop hook for the orchestrator kit.
# Keeps active-agents.json in this chat's folder true: a worker is added when it starts and removed when
# it stops. On stop it appends one finished line to models.jsonl with the worker's tokens and transcript.
# guard-pre.ps1 (launch check in guard-lib.ps1) writes a pending entry before an executor launches; the real start replaces it.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

try {
    if (Test-Headless) { exit 0 }

    $in = Read-HookInput
    if (-not $in) { exit 0 }
    $dir = Get-ChatDir $in.session_id
    if (-not $dir) { exit 0 }

    $event = [string]$in.hook_event_name
    $agentId = [string]$in.agent_id
    $agentType = [string]$in.agent_type
    if (-not $agentId) { exit 0 }

    if ($event -eq 'SubagentStart') {
        Use-AgentsMutex ([string]$in.session_id) {
            $agents = Get-ActiveAgents $dir
            $kept = @($agents)
            if ($agentType -eq 'executor') {
                $oldest = $null
                foreach ($a in $kept) {
                    if ([string]$a.agent_id -like 'pending-*' -and [string]$a.agent_type -eq 'executor') {
                        if (-not $oldest -or [string]$a.started -lt [string]$oldest.started) { $oldest = $a }
                    }
                }
                if ($oldest) { $kept = @($kept | Where-Object { $_ -ne $oldest }) }
            }
            $kept += [ordered]@{ agent_id = $agentId; agent_type = $agentType; started = (Get-Date).ToString('o'); transcript = (Get-WorkerTranscriptPath $in) }
            Set-ActiveAgents $dir $kept
        }
    }
    elseif ($event -eq 'SubagentStop') {
        $script:startedAt = $null
        Use-AgentsMutex ([string]$in.session_id) {
            $agents = Get-ActiveAgents $dir
            $kept = @()
            foreach ($a in $agents) {
                if ([string]$a.agent_id -eq $agentId) { $script:startedAt = ConvertTo-Time $a.started } else { $kept += $a }
            }
            Set-ActiveAgents $dir $kept
        }

        $transcript = Get-WorkerTranscriptPath $in
        $row = [ordered]@{
            time         = Get-NowText
            event        = 'finished'
            agent_id     = $agentId
            agent        = $agentType
            transcript   = $transcript
            peak_context = Get-PeakContextTokens $transcript
            last_context = Get-ContextTokens $transcript
        }
        if ($script:startedAt) { $row.seconds = [int][Math]::Floor(((Get-Date) - $script:startedAt).TotalSeconds) }

        # Workers finish together; retry so no line is lost to a busy file.
        $path = Join-Path $dir 'models.jsonl'
        $line = ($row | ConvertTo-Json -Compress -Depth 5) + "`n"
        for ($i = 0; $i -lt 20; $i++) {
            try {
                $fs = [System.IO.File]::Open($path, 'Append', 'Write', 'None')
                $bytes = $Utf8.GetBytes($line)
                $fs.Write($bytes, 0, $bytes.Length); $fs.Close(); break
            } catch { Start-Sleep -Milliseconds 100 }
        }
    }
} catch {}
exit 0
