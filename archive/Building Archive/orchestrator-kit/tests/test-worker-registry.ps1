# test-worker-registry.ps1: checks hooks/worker-registry.ps1 and the route-log.ps1 copy in a sandbox workspace.
# Run: powershell -NoProfile -File test-worker-registry.ps1

. (Join-Path $PSScriptRoot 'test-lib.ps1')
. (Join-Path $PSScriptRoot '..\hooks\chat-lib.ps1')

$sb = New-Sandbox
try {
    $hook = Join-Path $sb.Hooks 'worker-registry.ps1'
    $routeLog = Join-Path $sb.Hooks 'route-log.ps1'
    $sid = $sb.SessionId
    $root = $sb.Root
    $active = Join-Path $sb.ChatDir 'active-agents.json'
    $models = Join-Path $sb.ChatDir 'models.jsonl'
    $enc = New-Object System.Text.UTF8Encoding $false

    function New-Start([string]$Id, [string]$Type) {
        return @{ hook_event_name = 'SubagentStart'; session_id = $sid; agent_id = $Id; agent_type = $Type; cwd = $root }
    }
    function New-Stop([string]$Id, [string]$Type, [string]$Transcript) {
        return @{ hook_event_name = 'SubagentStop'; session_id = $sid; agent_id = $Id; agent_type = $Type; agent_transcript_path = $Transcript; last_assistant_message = 'done'; cwd = $root }
    }
    function Get-Entries { return @(Read-JsonFile $active) }
    function Get-ModelLines {
        if (-not (Test-Path -LiteralPath $models)) { return @() }
        return @([System.IO.File]::ReadAllLines($models, $enc) | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json })
    }

    # 1. Start of a reader adds one entry
    $r = Invoke-Hook $hook (New-Start 'reader-1' 'reader')
    $e = @(Get-Entries)
    Assert-True 'start of a reader adds one entry' ($r.ExitCode -eq 0 -and $e.Count -eq 1 -and $e[0].agent_id -eq 'reader-1' -and $e[0].agent_type -eq 'reader' -and $e[0].started)

    # 1b. Start stores the worker transcript path
    $withPath = New-Start 'reader-2' 'reader'
    $withPath.transcript_path = Join-Path $root "proj\$sid.jsonl"
    Set-ActiveAgents $sb.ChatDir @()
    [void](Invoke-Hook $hook $withPath)
    $e = @(Get-Entries)
    Assert-True 'start stores the worker transcript path' ($e.Count -eq 1 -and $e[0].transcript -eq (Join-Path $root "proj\$sid\subagents\agent-reader-2.jsonl"))

    # 2. Start of an executor replaces a pending executor entry
    $old = (Get-Date).AddSeconds(-100).ToString('o')
    $new = (Get-Date).AddSeconds(-30).ToString('o')
    Set-ActiveAgents $sb.ChatDir @(
        [ordered]@{ agent_id = 'pending-toolu_b'; agent_type = 'executor'; started = $new },
        [ordered]@{ agent_id = 'pending-toolu_a'; agent_type = 'executor'; started = $old }
    )
    $r = Invoke-Hook $hook (New-Start 'exec-1' 'executor')
    $e = @(Get-Entries)
    $ids = @($e | ForEach-Object { $_.agent_id })
    Assert-True 'start of an executor replaces the oldest pending executor entry' ($r.ExitCode -eq 0 -and $e.Count -eq 2 -and ($ids -contains 'exec-1') -and ($ids -contains 'pending-toolu_b') -and -not ($ids -contains 'pending-toolu_a'))

    # 3. Two starts then one stop leaves one entry
    Set-ActiveAgents $sb.ChatDir @()
    [void](Invoke-Hook $hook (New-Start 'w-1' 'reader'))
    [void](Invoke-Hook $hook (New-Start 'w-2' 'reviewer'))
    $r = Invoke-Hook $hook (New-Stop 'w-1' 'reader' (Join-Path $root 'none.jsonl'))
    $e = @(Get-Entries)
    Assert-True 'two starts then one stop leaves one entry' ($r.ExitCode -eq 0 -and $e.Count -eq 1 -and $e[0].agent_id -eq 'w-2')

    # 4. Stop writes a finished line with the larger usage as peak
    $fake = Join-Path $root 'agent-fake.jsonl'
    $l1 = '{"type":"assistant","message":{"usage":{"input_tokens":10,"cache_read_input_tokens":5000,"cache_creation_input_tokens":100}}}'
    $l2 = '{"type":"assistant","message":{"usage":{"input_tokens":20,"cache_read_input_tokens":2000,"cache_creation_input_tokens":30}}}'
    [System.IO.File]::WriteAllText($fake, "$l1`n$l2`n", $enc)
    Set-ActiveAgents $sb.ChatDir @()
    [void](Invoke-Hook $hook (New-Start 'w-3' 'executor'))
    Remove-Item -LiteralPath $models -Force -ErrorAction SilentlyContinue
    $r = Invoke-Hook $hook (New-Stop 'w-3' 'executor' $fake)
    $m = @(Get-ModelLines)
    Assert-True 'stop writes one finished line with agent_id and transcript' ($r.ExitCode -eq 0 -and $m.Count -eq 1 -and $m[0].event -eq 'finished' -and $m[0].agent_id -eq 'w-3' -and $m[0].agent -eq 'executor' -and $m[0].transcript -eq $fake)
    Assert-True 'finished line peak_context is the larger usage line' ($m.Count -eq 1 -and $m[0].peak_context -eq 5110)
    Assert-True 'finished line last_context is the last usage line' ($m.Count -eq 1 -and $m[0].last_context -eq 2050)
    Assert-True 'finished line has seconds when the entry was found' ($m.Count -eq 1 -and $null -ne $m[0].seconds)

    # 5. Stop for an unknown agent id changes nothing in the list and still logs
    Set-ActiveAgents $sb.ChatDir @([ordered]@{ agent_id = 'keep-1'; agent_type = 'reader'; started = (Get-Date).ToString('o') })
    Remove-Item -LiteralPath $models -Force -ErrorAction SilentlyContinue
    $r = Invoke-Hook $hook (New-Stop 'ghost-1' 'reader' $fake)
    $e = @(Get-Entries)
    $m = @(Get-ModelLines)
    Assert-True 'stop for an unknown agent id leaves the list unchanged' ($r.ExitCode -eq 0 -and $e.Count -eq 1 -and $e[0].agent_id -eq 'keep-1')
    Assert-True 'stop for an unknown agent id still logs, without seconds' ($m.Count -eq 1 -and $m[0].agent_id -eq 'ghost-1' -and $null -eq $m[0].seconds)

    # 5b. A stop cleans a stale entry from the file
    $quiet = Join-Path $root 'agent-quiet.jsonl'
    [System.IO.File]::WriteAllText($quiet, '{}', $enc)
    (Get-Item -LiteralPath $quiet).LastWriteTime = (Get-Date).AddMinutes(-25)
    Set-ActiveAgents $sb.ChatDir @(
        [ordered]@{ agent_id = 'stale-1'; agent_type = 'reader'; started = (Get-Date).AddMinutes(-40).ToString('o'); transcript = $quiet },
        [ordered]@{ agent_id = 'live-1'; agent_type = 'reader'; started = (Get-Date).ToString('o') },
        [ordered]@{ agent_id = 'live-2'; agent_type = 'reader'; started = (Get-Date).ToString('o') }
    )
    $r = Invoke-Hook $hook (New-Stop 'live-2' 'reader' $fake)
    $ids = @(Get-Entries | ForEach-Object { $_.agent_id })
    Assert-True 'a stop cleans a stale entry from the file' ($r.ExitCode -eq 0 -and $ids.Count -eq 1 -and $ids[0] -eq 'live-1')

    # 6. Ten parallel starts all land in the list
    Set-ActiveAgents $sb.ChatDir @()
    $procs = @()
    foreach ($n in 1..10) {
        $psi = New-Object System.Diagnostics.ProcessStartInfo
        $psi.FileName = 'powershell'
        $psi.Arguments = "-NoProfile -ExecutionPolicy Bypass -File `"$hook`""
        $psi.UseShellExecute = $false
        $psi.CreateNoWindow = $true
        $psi.RedirectStandardInput = $true
        $psi.RedirectStandardOutput = $true
        $psi.RedirectStandardError = $true
        $procs += [pscustomobject]@{ Process = [System.Diagnostics.Process]::Start($psi); Json = ((New-Start "par-$n" 'reader') | ConvertTo-Json -Compress) }
    }
    foreach ($p in $procs) {
        $bytes = $enc.GetBytes($p.Json)
        $p.Process.StandardInput.BaseStream.Write($bytes, 0, $bytes.Length)
        $p.Process.StandardInput.Close()
    }
    foreach ($p in $procs) { $p.Process.WaitForExit() }
    $e = @(Get-Entries)
    $unique = @($e | ForEach-Object { $_.agent_id } | Select-Object -Unique)
    Assert-True 'ten parallel starts all end up in the list' ($e.Count -eq 10 -and $unique.Count -eq 10)

    # 7. Unknown session id exits 0 and writes nothing
    Set-ActiveAgents $sb.ChatDir @()
    Remove-Item -LiteralPath $models -Force -ErrorAction SilentlyContinue
    $before = (Get-ChildItem -LiteralPath $root -Recurse -File | Measure-Object).Count
    $bad = @{ hook_event_name = 'SubagentStart'; session_id = 'no-such-session'; agent_id = 'x-1'; agent_type = 'reader' }
    $r = Invoke-Hook $hook $bad
    $bad.hook_event_name = 'SubagentStop'
    $r2 = Invoke-Hook $hook $bad
    $after = (Get-ChildItem -LiteralPath $root -Recurse -File | Measure-Object).Count
    Assert-True 'unknown session id exits 0 and writes nothing' ($r.ExitCode -eq 0 -and $r2.ExitCode -eq 0 -and $before -eq $after -and @(Get-Entries).Count -eq 0 -and -not (Test-Path -LiteralPath $models))

    # 8. route-log copy adds event launched and agent_id
    Remove-Item -LiteralPath $models -Force -ErrorAction SilentlyContinue
    $call = @{
        session_id = $sid; cwd = $root; tool_name = 'Agent'
        tool_input = @{ subagent_type = 'reader'; description = 'read things'; prompt = 'x'; run_in_background = $true }
        tool_response = @{ isAsync = $true; status = 'async_launched'; agentId = 'agent-abc'; resolvedModel = 'haiku' }
    }
    $r = Invoke-Hook $routeLog $call
    $m = @(Get-ModelLines)
    Assert-True 'route-log copy adds event launched and agent_id' ($r.ExitCode -eq 0 -and $m.Count -eq 1 -and $m[0].event -eq 'launched' -and $m[0].agent_id -eq 'agent-abc' -and $m[0].background -eq $true -and $m[0].agent -eq 'reader')
} finally {
    Remove-Sandbox $sb
}
Show-Summary
