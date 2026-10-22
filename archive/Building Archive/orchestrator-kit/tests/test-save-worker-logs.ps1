# test-save-worker-logs.ps1: tests for the worker log block of save-conversation.ps1 (kit copy).
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File tests\test-save-worker-logs.ps1

. (Join-Path $PSScriptRoot 'test-lib.ps1')

$enc = New-Object System.Text.UTF8Encoding $false
$kitScript = Join-Path $PSScriptRoot '..\scripts\save-conversation.ps1'

function New-LogSandbox([bool]$WithWorkers) {
    # Workspace sandbox plus a fake user profile holding the session log and, optionally, two workers.
    $sb = New-Sandbox
    $scripts = Join-Path $sb.Root 'scripts'
    New-Item -ItemType Directory -Force $scripts | Out-Null
    Copy-Item -LiteralPath $kitScript -Destination $scripts
    $profileDir = Join-Path $sb.Root 'profile'
    $logDir = Join-Path $profileDir '.claude\projects\E--Workspace'
    New-Item -ItemType Directory -Force $logDir | Out-Null
    $id = $sb.SessionId
    $lines = @(
        '{"type":"user","timestamp":"2026-10-18T08:00:00.000Z","message":{"role":"user","content":"hello"}}',
        '{"type":"assistant","timestamp":"2026-10-18T08:00:05.000Z","message":{"id":"m1","role":"assistant","content":[{"type":"text","text":"hi"}],"usage":{"input_tokens":10,"output_tokens":5,"cache_read_input_tokens":0,"cache_creation_input_tokens":0}}}'
    )
    [System.IO.File]::WriteAllText((Join-Path $logDir "$id.jsonl"), (($lines -join "`n") + "`n"), $enc)
    if ($WithWorkers) {
        $sub = Join-Path $logDir "$id\subagents"
        New-Item -ItemType Directory -Force $sub | Out-Null
        $u1 = '{"type":"assistant","message":{"id":"a","content":[{"type":"text","text":"x"}],"usage":{"input_tokens":100,"output_tokens":5,"cache_read_input_tokens":2000,"cache_creation_input_tokens":50}}}'
        $u2 = '{"type":"assistant","message":{"id":"b","content":[{"type":"text","text":"y"}],"usage":{"input_tokens":10,"output_tokens":5,"cache_read_input_tokens":4000,"cache_creation_input_tokens":0}}}'
        $k = '{"type":"user","message":{"content":"use ghp_abcdefghijklmnopqrstuvwx1234 to push"}}'
        [System.IO.File]::WriteAllText((Join-Path $sub 'agent-aaa111.jsonl'), "$u1`n$k`n", $enc)
        [System.IO.File]::WriteAllText((Join-Path $sub 'agent-bbb222.jsonl'), "$u1`n$u2`n", $enc)
        [System.IO.File]::WriteAllText((Join-Path $sub 'agent-aaa111.meta.json'), '{"agentType":"reader","description":"read the files","finished":true}', $enc)
        [System.IO.File]::WriteAllText((Join-Path $sub 'agent-bbb222.meta.json'), '{"agentType":"executor","description":"build the \"thing\"","finished":false}', $enc)
        [System.IO.File]::WriteAllText((Join-Path $sub 'agent-aaa111.prefix.json'), '{"prefix":true}', $enc)
        (Get-Item (Join-Path $sub 'agent-aaa111.jsonl')).LastWriteTime = (Get-Date).AddMinutes(-10)
        (Get-Item (Join-Path $sub 'agent-bbb222.jsonl')).LastWriteTime = (Get-Date).AddMinutes(-5)
    }
    return [pscustomobject]@{ Sandbox = $sb; Script = (Join-Path $scripts 'save-conversation.ps1'); Profile = $profileDir }
}

function Invoke-Save($Env, [string[]]$Extra) {
    # Runs the sandbox script copy in a child powershell with USERPROFILE pointing at the sandbox profile.
    $old = $env:USERPROFILE
    $env:USERPROFILE = $Env.Profile
    try {
        $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $Env.Script -SessionId $Env.Sandbox.SessionId @Extra
        return [pscustomobject]@{ ExitCode = $LASTEXITCODE; Stdout = ($out -join "`n") }
    } finally { $env:USERPROFILE = $old }
}

$envA = $null; $envB = $null; $envC = $null; $envD = $null
try {
    # 1 to 4: both workers copied, index lists both, prefix not copied, second run copies nothing new
    $envA = New-LogSandbox $true
    $chat = $envA.Sandbox.ChatDir
    $agents = Join-Path $chat 'agents'
    $r = Invoke-Save $envA @('-Quiet')
    Assert-True 'first run exits 0' ($r.ExitCode -eq 0)
    Assert-True 'both worker transcripts and meta files copied' ((Test-Path (Join-Path $agents 'agent-aaa111.jsonl')) -and (Test-Path (Join-Path $agents 'agent-bbb222.jsonl')) -and (Test-Path (Join-Path $agents 'agent-aaa111.meta.json')) -and (Test-Path (Join-Path $agents 'agent-bbb222.meta.json')))
    Assert-True 'prefix file not copied' (-not (Test-Path (Join-Path $agents 'agent-aaa111.prefix.json')))
    $idx = [System.IO.File]::ReadAllText((Join-Path $agents 'index.yaml'))
    Assert-True 'index lists both workers' ($idx -match 'agent_id: aaa111' -and $idx -match 'agent_id: bbb222')
    Assert-True 'index has type, description and finished' ($idx -match 'type: "reader"' -and $idx -match 'description: "read the files"' -and $idx -match 'finished: true' -and $idx -match 'finished: false')
    Assert-True 'index has peak_context for each worker' ($idx -match 'peak_context: 2150' -and $idx -match 'peak_context: 4010')
    Assert-True 'index sorted by last write time' ($idx.IndexOf('aaa111') -lt $idx.IndexOf('bbb222'))
    Assert-True 'index names the copied file' ($idx -match 'file: agent-aaa111.jsonl')
    Assert-True 'index header is one comment line' (($idx -split "`n")[0] -match '^# ')
    Assert-True 'quiet run prints nothing for the block' ($r.Stdout -notmatch 'Worker logs')

    $copy = [System.IO.File]::ReadAllText((Join-Path $agents 'agent-aaa111.jsonl'))
    $bytes = [System.IO.File]::ReadAllBytes((Join-Path $agents 'agent-aaa111.jsonl'))
    Assert-True 'key-like string in a worker line is masked in the copy' ($copy -notmatch 'ghp_abcdefghijklmnop' -and $copy -match '\[MASKED\]')
    Assert-True 'usage numbers survive masking' ($copy -match '"input_tokens":100' -and $copy -match '"cache_read_input_tokens":2000')
    Assert-True 'worker copy has no byte order mark' ($bytes.Length -gt 3 -and -not ($bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB))
    Assert-True 'masked copy keeps the line count' (@($copy -split "`n" | Where-Object { $_ }).Count -eq 2)
    $stamp = (Get-Item (Join-Path $agents 'agent-aaa111.jsonl')).LastWriteTime
    Start-Sleep -Milliseconds 1200
    $r2 = Invoke-Save $envA @()
    Assert-True 'second run prints zero copied' ($r2.ExitCode -eq 0 -and $r2.Stdout -match 'Worker logs: 0 copied to')
    Assert-True 'second run leaves the copy untouched' ((Get-Item (Join-Path $agents 'agent-aaa111.jsonl')).LastWriteTime -eq $stamp)

    # A changed source is copied again
    $sub = Join-Path $envA.Profile ".claude\projects\E--Workspace\$($envA.Sandbox.SessionId)\subagents"
    [System.IO.File]::AppendAllText((Join-Path $sub 'agent-aaa111.jsonl'), "{`"type`":`"user`"}`n", $enc)
    $r3 = Invoke-Save $envA @()
    Assert-True 'newer source is copied again' ($r3.Stdout -match 'Worker logs: 1 copied to')

    # 5: dry run copies nothing
    $envB = New-LogSandbox $true
    $r4 = Invoke-Save $envB @('-DryRun')
    Assert-True 'dry run exits 0' ($r4.ExitCode -eq 0)
    Assert-True 'dry run copies nothing' (-not (Test-Path (Join-Path $envB.Sandbox.ChatDir 'agents\agent-aaa111.jsonl')))
    Assert-True 'dry run prints what it would copy' ($r4.Stdout -match 'Would copy')

    # 6: no subagents folder still saves the transcript and exits 0
    $envC = New-LogSandbox $false
    $r5 = Invoke-Save $envC @('-Quiet')
    Assert-True 'no subagents folder exits 0' ($r5.ExitCode -eq 0)
    Assert-True 'no subagents folder still saves the transcript' ($null -ne (Get-ChildItem -LiteralPath $envC.Sandbox.ChatDir -Filter '*conversation.md' -ErrorAction SilentlyContinue))
    Assert-True 'no subagents folder makes no agents folder' (-not (Test-Path (Join-Path $envC.Sandbox.ChatDir 'agents')))

    # 7: -LogDir points at another projects folder
    $envD = New-LogSandbox $true
    $oldLog = Join-Path $envD.Profile '.claude\projects\E--Workspace'
    $newLog = Join-Path $envD.Sandbox.Root 'elsewhere\projects-folder'
    New-Item -ItemType Directory -Force (Split-Path $newLog -Parent) | Out-Null
    Move-Item -LiteralPath $oldLog -Destination $newLog
    $r6 = Invoke-Save $envD @('-Quiet', '-LogDir', $newLog)
    Assert-True '-LogDir run exits 0' ($r6.ExitCode -eq 0)
    Assert-True '-LogDir run copies the worker transcripts' ((Test-Path (Join-Path $envD.Sandbox.ChatDir 'agents\agent-aaa111.jsonl')) -and (Test-Path (Join-Path $envD.Sandbox.ChatDir 'agents\index.yaml')))
    $r7 = Invoke-Save $envD @('-Quiet')
    Assert-True 'without -LogDir the computed folder is used and a missing log fails' ($r7.ExitCode -ne 0)
} finally {
    foreach ($e in $envA, $envB, $envC, $envD) { if ($e) { Remove-Sandbox $e.Sandbox } }
}

Show-Summary
