# test-chat-lib.ps1: checks the orchestrator kit helpers in hooks/chat-lib.ps1.
# Run: powershell -NoProfile -File test-chat-lib.ps1

$lib = Join-Path $PSScriptRoot '..\hooks\chat-lib.ps1'
. $lib

$pass = 0; $fail = 0
function Check([string]$Name, [bool]$Ok) {
    if ($Ok) { $script:pass++; Write-Output "PASS $Name" } else { $script:fail++; Write-Output "FAIL $Name" }
}

$tmp = Join-Path $env:TEMP ('chat-lib-test-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force $tmp | Out-Null

try {
    # Read-HookInput keeps non-ASCII text intact, with and without a byte order mark.
    $text = 'H' + [char]0xE9 + 'llo ' + [char]0x2713 + ' ' + [char]0xFC + 'ber'
    $json = '{"session_id":"abc","message":"' + $text + '"}'
    $payload = Join-Path $tmp 'payload.json'
    [System.IO.File]::WriteAllText($payload, $json, (New-Object System.Text.UTF8Encoding $false))
    $payloadBom = Join-Path $tmp 'payload-bom.json'
    [System.IO.File]::WriteAllText($payloadBom, $json, (New-Object System.Text.UTF8Encoding $true))
    $child = Join-Path $tmp 'child.ps1'
    $childCode = ". '$lib'; `$h = Read-HookInput; if (`$h) { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8; [Console]::Out.Write(`$h.message) } else { [Console]::Out.Write('NULL') }"
    [System.IO.File]::WriteAllText($child, $childCode, (New-Object System.Text.UTF8Encoding $true))
    foreach ($case in @(@('plain', $payload), @('with byte order mark', $payloadBom))) {
        $out = Join-Path $tmp 'out.txt'
        $p = Start-Process powershell -ArgumentList '-NoProfile', '-File', $child -RedirectStandardInput $case[1] -RedirectStandardOutput $out -NoNewWindow -Wait -PassThru
        $got = [System.IO.File]::ReadAllText($out, [System.Text.Encoding]::UTF8).Trim([char]0xFEFF)
        Check "Read-HookInput keeps non-ASCII text ($($case[0]))" ($got -eq $text)
    }
    $empty = Join-Path $tmp 'empty.json'
    [System.IO.File]::WriteAllText($empty, '', (New-Object System.Text.UTF8Encoding $false))
    $out = Join-Path $tmp 'out.txt'
    Start-Process powershell -ArgumentList '-NoProfile', '-File', $child -RedirectStandardInput $empty -RedirectStandardOutput $out -NoNewWindow -Wait | Out-Null
    Check 'Read-HookInput returns null on empty input' ([System.IO.File]::ReadAllText($out).Trim() -eq 'NULL')

    # Get-OrchestrateConfig
    $cfgDir = Join-Path $tmp 'cfg'; New-Item -ItemType Directory -Force $cfgDir | Out-Null
    $c = Get-OrchestrateConfig $cfgDir
    Check 'config without file: off' ($c.on -eq $false)
    Check 'config without file: defaults' ($c.worker_warning_tokens -eq 120000 -and $c.worker_block_tokens -eq 135000 -and $c.orchestrator_tokens -eq 400000)
    Write-Text (Join-Path $cfgDir 'orchestrate.yaml') "orchestrate: on`ntask: demo-task`nplan: plan-demo.md # note`nworker_warning_tokens: 100000`norchestrator_tokens: 300000`n"
    $c = Get-OrchestrateConfig $cfgDir
    Check 'config with file: on' ($c.on -eq $true)
    Check 'config with file: task and plan' ($c.task -eq 'demo-task' -and $c.plan -eq 'plan-demo.md')
    Check 'config with file: numbers are int, missing key uses default' ($c.worker_warning_tokens -is [int] -and $c.worker_warning_tokens -eq 100000 -and $c.worker_block_tokens -eq 135000 -and $c.orchestrator_tokens -eq 300000)
    Write-Text (Join-Path $cfgDir 'orchestrate.yaml') "orchestrate: off`n"
    Check 'config with orchestrate off: off' ((Get-OrchestrateConfig $cfgDir).on -eq $false)

    # Get-ActiveAgents and Set-ActiveAgents
    $agDir = Join-Path $tmp 'agents'; New-Item -ItemType Directory -Force $agDir | Out-Null
    $a0 = Get-ActiveAgents $agDir
    Check 'active agents: missing file gives empty array, not null' ($null -ne $a0 -and $a0 -is [array] -and $a0.Count -eq 0)
    $old = [ordered]@{ agent_id = 'old1'; agent_type = 'executor'; started = (Get-Date).AddHours(-7).ToString('o') }
    $new = [ordered]@{ agent_id = 'new1'; agent_type = 'executor'; started = (Get-Date).AddMinutes(-5).ToString('o') }
    Set-ActiveAgents $agDir @($old, $new)
    $a = Get-ActiveAgents $agDir
    Check 'active agents: drops 7 hour old entry, keeps new one' ($a.Count -eq 1 -and $a[0].agent_id -eq 'new1')
    Set-ActiveAgents $agDir @($new)
    $raw = [System.IO.File]::ReadAllText((Join-Path $agDir 'active-agents.json'))
    Check 'active agents: one item is written as an array' ($raw.TrimStart().StartsWith('[') -and $raw.TrimEnd().EndsWith(']'))
    Set-ActiveAgents $agDir @()
    Check 'active agents: zero items written as empty array' (([System.IO.File]::ReadAllText((Join-Path $agDir 'active-agents.json'))).Trim() -eq '[]')
    # Stale rules
    $tq = Join-Path $tmp 'quiet.jsonl'; $tf = Join-Path $tmp 'fresh.jsonl'
    Write-Text $tq '{}'; Write-Text $tf '{}'
    (Get-Item -LiteralPath $tq).LastWriteTime = (Get-Date).AddMinutes(-25)
    $mk = { param($id, $minutes, $transcript, $type = 'reader')
        $e = [ordered]@{ agent_id = $id; agent_type = $type; started = (Get-Date).AddMinutes(-$minutes).ToString('o') }
        if ($transcript) { $e.transcript = $transcript }
        return $e }
    $ids = { param($list) (@($list | ForEach-Object { $_.agent_id }) -join ',') }
    Set-ActiveAgents $agDir @((& $mk 'r-quiet' 30 $tq))
    Check 'stale: reader with a transcript last written 25 minutes ago is dropped' ((& $ids (Get-ActiveAgents $agDir)) -eq '')
    Set-ActiveAgents $agDir @((& $mk 'r-fresh' 30 $tf))
    Check 'stale: reader with a fresh transcript is kept' ((& $ids (Get-ActiveAgents $agDir)) -eq 'r-fresh')
    Set-ActiveAgents $agDir @((& $mk 'r-gone6' 6 (Join-Path $tmp 'nope.jsonl')))
    Check 'stale: missing transcript, started 6 minutes ago, is dropped' ((& $ids (Get-ActiveAgents $agDir)) -eq '')
    Set-ActiveAgents $agDir @((& $mk 'r-gone1' 1 (Join-Path $tmp 'nope.jsonl')))
    Check 'stale: missing transcript, started 1 minute ago, is kept' ((& $ids (Get-ActiveAgents $agDir)) -eq 'r-gone1')
    Set-ActiveAgents $agDir @((& $mk 'r-nofield' 300 $null))
    Check 'stale: old entry without a transcript field is kept before 6 hours' ((& $ids (Get-ActiveAgents $agDir)) -eq 'r-nofield')
    Set-ActiveAgents $agDir @((& $mk 'r-nofield7h' 420 $null))
    Check 'stale: entry without a transcript field is dropped after 6 hours' ((& $ids (Get-ActiveAgents $agDir)) -eq '')
    Set-ActiveAgents $agDir @((& $mk 'pending-a' 3 $null 'executor'), (& $mk 'pending-b' 1 $null 'executor'))
    Check 'stale: pending entry older than 2 minutes is dropped, younger is kept' ((& $ids (Get-ActiveAgents $agDir)) -eq 'pending-b')
    $before = [System.IO.File]::ReadAllText((Join-Path $agDir 'active-agents.json'))
    [void](Get-ActiveAgents $agDir)
    Check 'stale: Get-ActiveAgents does not rewrite the file' ([System.IO.File]::ReadAllText((Join-Path $agDir 'active-agents.json')) -eq $before)

    Write-Text (Join-Path $agDir 'active-agents.json') '{broken'
    $ab = Get-ActiveAgents $agDir
    Check 'active agents: broken file gives empty array, not null' ($null -ne $ab -and $ab -is [array] -and $ab.Count -eq 0)
    $sw = [System.Diagnostics.Stopwatch]::StartNew(); [void](Get-ActiveAgents $agDir); $sw.Stop()
    Check 'active agents: broken file is read a second time after a short wait' ($sw.ElapsedMilliseconds -ge 45)
    Write-Text (Join-Path $agDir 'active-agents.json') '[]'
    $sw = [System.Diagnostics.Stopwatch]::StartNew(); [void](Get-ActiveAgents $agDir); $sw.Stop()
    Check 'active agents: an empty list is not retried' ($sw.ElapsedMilliseconds -lt 45)

    # Set-ActiveAgents replaces the file whole and leaves no temp file
    Set-ActiveAgents $agDir @($new)
    Set-ActiveAgents $agDir @($new, $new)
    Check 'active agents: no temp file is left behind' (@(Get-ChildItem -LiteralPath $agDir -Filter '*.tmp').Count -eq 0)
    Check 'active agents: the replaced file holds the new list' ((Get-Content -LiteralPath (Join-Path $agDir 'active-agents.json') -Raw | ConvertFrom-Json).Count -eq 2)
    Check 'active agents: writing over an existing file keeps valid JSON' ($null -ne (Get-Content -LiteralPath (Join-Path $agDir 'active-agents.json') -Raw | ConvertFrom-Json))
    $freshDir = Join-Path $tmp 'fresh-agents'; New-Item -ItemType Directory -Force $freshDir | Out-Null
    Set-ActiveAgents $freshDir @($new)
    Check 'active agents: the first write creates the file' ((Test-Path -LiteralPath (Join-Path $freshDir 'active-agents.json')) -and @(Get-ChildItem -LiteralPath $freshDir -Filter '*.tmp').Count -eq 0 -and (Get-Content -LiteralPath (Join-Path $freshDir 'active-agents.json') -Raw | ConvertFrom-Json).agent_id -eq $new.agent_id)

    # Add-HookEvent
    $evDir = Join-Path $tmp 'events'; New-Item -ItemType Directory -Force $evDir | Out-Null
    Add-HookEvent $evDir ([ordered]@{ hook = 'demo'; event = 'one' })
    Add-HookEvent $evDir ([ordered]@{ time = '2026-01-02T03:04:05'; hook = 'demo'; event = 'two' })
    Add-HookEvent $evDir @{ hook = 'demo'; event = 'three' }
    $evRows = @([System.IO.File]::ReadAllLines((Join-Path $evDir 'hook-events.jsonl')) | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json })
    Check 'hook events: one line per call' ($evRows.Count -eq 3)
    Check 'hook events: time is added when missing' ($evRows[0].time -match '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}$' -and $evRows[0].hook -eq 'demo' -and $evRows[0].event -eq 'one')
    Check 'hook events: a given time is kept' ($evRows[1].time -eq '2026-01-02T03:04:05')
    Check 'hook events: a plain hashtable row works' ($evRows[2].event -eq 'three' -and $evRows[2].time)

    # Use-AgentsMutex
    $ran = $false
    Use-AgentsMutex 'test-session' { $script:ran = $true }
    Check 'mutex: body runs' $ran

    # Get-WorkerTranscriptPath
    $given = [pscustomobject]@{ agent_transcript_path = 'C:\x\given.jsonl'; agent_id = 'a1' }
    Check 'worker path: uses agent_transcript_path when present' ((Get-WorkerTranscriptPath $given) -eq 'C:\x\given.jsonl')
    $built = [pscustomobject]@{ agent_id = 'a1'; session_id = 'sess1'; transcript_path = 'C:\proj\key\sess1.jsonl' }
    Check 'worker path: built from parent transcript' ((Get-WorkerTranscriptPath $built) -eq 'C:\proj\key\sess1\subagents\agent-a1.jsonl')
    $none = [pscustomobject]@{ session_id = 'sess1'; transcript_path = 'C:\proj\key\sess1.jsonl' }
    Check 'worker path: null without agent_id' ($null -eq (Get-WorkerTranscriptPath $none))

    # Get-PeakContextTokens
    $tr = Join-Path $tmp 'transcript.jsonl'
    $l1 = '{"type":"assistant","message":{"usage":{"input_tokens":10,"cache_read_input_tokens":1000,"cache_creation_input_tokens":90}}}'
    $l2 = '{"type":"assistant","message":{"usage":{"input_tokens":5,"cache_read_input_tokens":3000,"cache_creation_input_tokens":100}}}'
    $l3 = '{"type":"assistant","message":{"usage":{"input_tokens":1,"cache_read_input_tokens":200,"cache_creation_input_tokens":0}}}'
    [System.IO.File]::WriteAllText($tr, ($l1, $l2, $l3 -join "`n") + "`n", (New-Object System.Text.UTF8Encoding $false))
    Check 'peak tokens: returns the larger of the usage lines' ((Get-PeakContextTokens $tr) -eq 3105)
    Check 'peak tokens: 0 for missing file' ((Get-PeakContextTokens (Join-Path $tmp 'nope.jsonl')) -eq 0)
} finally {
    Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Output "$pass PASS, $fail FAIL"
