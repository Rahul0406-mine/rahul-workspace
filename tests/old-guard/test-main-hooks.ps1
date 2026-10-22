# test-main-hooks.ps1: tests for the three main-session hooks changed for the orchestrator kit
# (log-io, context-watch, idle-arm). Each case runs in a temp sandbox.
# Run: powershell -NoProfile -File Building/harness-v2/tests/old-guard/test-main-hooks.ps1
# Run placed: powershell -NoProfile -File tests/old-guard/test-main-hooks.ps1

. (Join-Path $PSScriptRoot 'test-lib.ps1')

$sb = New-Sandbox
$sid = $sb.SessionId
$transcriptDir = Join-Path $sb.Root 'transcripts'
New-Item -ItemType Directory -Force $transcriptDir | Out-Null

function New-FakeTranscript([int]$Tokens) {
    $path = Join-Path $transcriptDir ("main-$Tokens.jsonl")
    $line = '{"type":"assistant","message":{"usage":{"input_tokens":' + $Tokens + ',"cache_read_input_tokens":0,"cache_creation_input_tokens":0}}}'
    [System.IO.File]::WriteAllText($path, $line + "`n", (New-Object System.Text.UTF8Encoding $false))
    return $path
}

function Read-LastJsonLine([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return $null }
    $last = [System.IO.File]::ReadAllLines($Path) | Where-Object { $_.Trim() } | Select-Object -Last 1
    if (-not $last) { return $null }
    return ($last | ConvertFrom-Json)
}

try {
    # --- log-io ---
    $logIo = Join-Path $sb.Hooks 'log-io.ps1'
    $reads = Join-Path $sb.ChatDir 'reads.jsonl'

    Invoke-Hook $logIo @{ session_id = $sid; tool_name = 'Read'; tool_input = @{ file_path = 'E:\main-file.txt' } } | Out-Null
    $line = Read-LastJsonLine $reads
    Assert-True 'log-io main session Read line has the path' ($line -and $line.path -eq 'E:\main-file.txt')
    Assert-True 'log-io main session Read line has no agent_id' ($line -and -not ($line.PSObject.Properties.Name -contains 'agent_id') -and -not ($line.PSObject.Properties.Name -contains 'agent_type'))

    Invoke-Hook $logIo @{ session_id = $sid; agent_id = 'worker-abc'; agent_type = 'reader'; tool_name = 'Read'; tool_input = @{ file_path = 'E:\worker-file.txt' } } | Out-Null
    $line = Read-LastJsonLine $reads
    Assert-True 'log-io worker Read line has agent_id' ($line -and $line.agent_id -eq 'worker-abc')
    Assert-True 'log-io worker Read line has agent_type' ($line -and $line.agent_type -eq 'reader')

    # --- context-watch ---
    $watch = Join-Path $sb.Hooks 'context-watch.ps1'
    $orchFile = Join-Path $sb.ChatDir 'orchestrate.yaml'
    $enc = New-Object System.Text.UTF8Encoding $false

    $t160 = New-FakeTranscript 160000
    $t410 = New-FakeTranscript 410000

    $r = Invoke-Hook $watch @{ session_id = $sid; hook_event_name = 'UserPromptSubmit'; transcript_path = $t160 }
    Assert-True 'context-watch orchestrate off at 160K warns with today text' ($r.Stdout -like '*Context 160K (over 150K). Finish the current step, then run /wrap-up, then /clear or /compact.*')

    [System.IO.File]::WriteAllText($orchFile, "orchestrate: on`ntask: sandbox`n", $enc)
    $r = Invoke-Hook $watch @{ session_id = $sid; hook_event_name = 'UserPromptSubmit'; transcript_path = $t160 }
    Assert-True 'context-watch orchestrate on at 160K stays silent' ($r.ExitCode -eq 0 -and -not $r.Stdout.Trim())

    $r = Invoke-Hook $watch @{ session_id = $sid; hook_event_name = 'UserPromptSubmit'; transcript_path = $t410 }
    Assert-True 'context-watch orchestrate on at 410K warns with the orchestrator text' ($r.Stdout -like '*Context 410K (orchestrator cap 400K). Finish the current step, run /wrap-up, then start the successor orchestrator session (successor in .claude/orchestration.yaml).*')

    # A level saved before orchestration must not hide the orchestrator warning
    $oldMark = Join-Path $sb.ChatDir 'context-warned.txt'
    $newMark = Join-Path $sb.ChatDir 'context-warned-orchestrator.txt'
    [System.IO.File]::WriteAllText($oldMark, '50', $enc)
    $r = Invoke-Hook $watch @{ session_id = $sid; hook_event_name = 'Stop'; transcript_path = $t410 }
    Assert-True 'context-watch orchestrate on, old context-warned.txt holds a high level, 410K: warns' ($r.Stdout -like '*Context 410K (orchestrator cap 400K)*')
    Assert-True 'context-watch orchestrate on keeps its level in context-warned-orchestrator.txt and leaves the old file alone' ((Test-Path -LiteralPath $newMark) -and ([System.IO.File]::ReadAllText($newMark).Trim() -eq '0') -and ([System.IO.File]::ReadAllText($oldMark).Trim() -eq '50'))
    $r = Invoke-Hook $watch @{ session_id = $sid; hook_event_name = 'Stop'; transcript_path = $t410 }
    Assert-True 'context-watch orchestrate on does not repeat the warning in the same band' ($r.ExitCode -eq 0 -and -not $r.Stdout.Trim())
    Remove-Item -LiteralPath $oldMark, $newMark -Force -ErrorAction SilentlyContinue

    Remove-Item -LiteralPath $orchFile -Force

    # --- idle-arm ---
    $arm = Join-Path $sb.Hooks 'idle-arm.ps1'
    $timer = Join-Path $sb.ChatDir 'idle-timer.json'
    $env:IDLE_WRAPUP_MINUTES = '100000'
    try {
        $now = (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss')
        [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'active-agents.json'), '[{"agent_id":"worker-abc","agent_type":"reader","started":"' + $now + '"}]', $enc)
        $r = Invoke-Hook $arm @{ session_id = $sid; hook_event_name = 'Stop' }
        Assert-True 'idle-arm with a running worker exits 0' ($r.ExitCode -eq 0)
        Assert-True 'idle-arm with a running worker writes no idle-timer.json' (-not (Test-Path -LiteralPath $timer))

        [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'active-agents.json'), '[]', $enc)
        $r = Invoke-Hook $arm @{ session_id = $sid; hook_event_name = 'Stop' }
        $t = if (Test-Path -LiteralPath $timer) { [System.IO.File]::ReadAllText($timer) | ConvertFrom-Json } else { $null }
        Assert-True 'idle-arm with an empty list writes idle-timer.json' ($r.ExitCode -eq 0 -and $t -and $t.session_id -eq $sid -and $t.waiter_pid)
        if ($t -and $t.waiter_pid) {
            Stop-Process -Id ([int]$t.waiter_pid) -Force -ErrorAction SilentlyContinue
        }

        Remove-Item -LiteralPath $timer -Force -ErrorAction SilentlyContinue
        $staleStart = (Get-Date).AddMinutes(-30).ToString('yyyy-MM-ddTHH:mm:ss')
        $missing = Join-Path $sb.Root 'no-such-worker.jsonl'
        [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'active-agents.json'), '[{"agent_id":"worker-stale","agent_type":"reader","started":"' + $staleStart + '","transcript":"' + $missing.Replace('\', '\\') + '"}]', $enc)
        $r = Invoke-Hook $arm @{ session_id = $sid; hook_event_name = 'Stop' }
        $t = if (Test-Path -LiteralPath $timer) { [System.IO.File]::ReadAllText($timer) | ConvertFrom-Json } else { $null }
        Assert-True 'idle-arm arms when the only running worker entry is stale' ($r.ExitCode -eq 0 -and $t -and $t.session_id -eq $sid -and $t.waiter_pid)
        if ($t -and $t.waiter_pid) {
            Stop-Process -Id ([int]$t.waiter_pid) -Force -ErrorAction SilentlyContinue
        }
    } finally {
        Remove-Item Env:\IDLE_WRAPUP_MINUTES -ErrorAction SilentlyContinue
    }
} finally {
    Remove-Sandbox $sb
}

Show-Summary
