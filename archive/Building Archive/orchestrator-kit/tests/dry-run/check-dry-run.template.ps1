# check-dry-run.ps1: after a headless dry run, prints PASS or FAIL lines for the orchestrator kit.
# Copied into the dry-run folder by new-dry-run.ps1. Run it with: powershell -NoProfile -File check-dry-run.ps1
param([string]$Root = $PSScriptRoot)

$script:TestPass = 0
$script:TestFail = 0

function Assert-True([string]$Name, [bool]$Condition) {
    if ($Condition) { $script:TestPass++; Write-Output "PASS $Name" } else { $script:TestFail++; Write-Output "FAIL $Name" }
}

function Show-Summary {
    Write-Output "$script:TestPass PASS, $script:TestFail FAIL"
}

function Read-Lines([string]$Path) {
    # Parsed JSON objects of a jsonl file; lines that do not parse are skipped. Never $null.
    $rows = @()
    if (-not (Test-Path -LiteralPath $Path)) { return $rows }
    foreach ($line in [System.IO.File]::ReadAllLines($Path)) {
        if (-not $line.Trim()) { continue }
        try { $rows += ($line | ConvertFrom-Json) } catch {}
    }
    return $rows
}

$workspace = Join-Path $Root 'workspace'
$chatsDir = Join-Path $workspace 'chats'

# The chat folder the run created: the newest one that holds a session file.
$chat = $null
if (Test-Path -LiteralPath $chatsDir) {
    $chat = Get-ChildItem -LiteralPath $chatsDir -Directory | Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'session.yaml') } | Sort-Object LastWriteTime -Descending | Select-Object -First 1
}
Assert-True 'a chats folder exists with session.yaml' ($null -ne $chat)
$dir = if ($chat) { $chat.FullName } else { Join-Path $chatsDir 'none' }

# orchestrate.yaml says on, and the worker limits the run set.
$orchestrateText = ''
$orchestrateFile = Join-Path $dir 'orchestrate.yaml'
if (Test-Path -LiteralPath $orchestrateFile) { $orchestrateText = [System.IO.File]::ReadAllText($orchestrateFile) }
Assert-True 'orchestrate.yaml says orchestrate: on' ($orchestrateText -match '(?m)^\s*orchestrate:\s*on\s*$')
$block = 32000
$m = [regex]::Match($orchestrateText, '(?m)^\s*worker_block_tokens:\s*(\d+)')
if ($m.Success) { $block = [int]$m.Groups[1].Value }

# The run result text.
$result = ''
$runFile = Join-Path $Root 'run.json'
if (Test-Path -LiteralPath $runFile) {
    try {
        $run = [System.IO.File]::ReadAllText($runFile) | ConvertFrom-Json
        if ($run -is [array]) { $run = $run | Where-Object { $_.type -eq 'result' } | Select-Object -Last 1 }
        $result = [string]$run.result
    } catch {}
}
Assert-True 'run.json holds a result text' ($result.Length -gt 0)

# models.jsonl: launched and finished lines.
$models = Read-Lines (Join-Path $dir 'models.jsonl')
$launched = @($models | Where-Object { $_.event -eq 'launched' -and $_.agent_id })
$finished = @($models | Where-Object { $_.event -eq 'finished' -and $_.agent_id -and $null -ne $_.peak_context })
Assert-True 'models.jsonl has launched lines with agent_id for at least three workers' ($launched.Count -ge 3)
Assert-True 'models.jsonl has finished lines with agent_id and peak_context for at least three workers' ($finished.Count -ge 3)

# A finished reader reached the block threshold (minus 5000), or the hooks blocked a reader.
$readerHigh = @($finished | Where-Object { $_.agent -eq 'reader' -and [int]$_.peak_context -ge ($block - 5000) })
$readerBlockRows = @(Read-Lines (Join-Path $dir 'hook-events.jsonl') | Where-Object { $_.event -eq 'block' -and $_.agent_type -eq 'reader' })
Assert-True "a finished reader has peak_context of at least $($block - 5000) in models.jsonl, or hook-events.jsonl has a block row for a reader" ($readerHigh.Count -gt 0 -or $readerBlockRows.Count -gt 0)

# reads.jsonl has worker lines.
$reads = Read-Lines (Join-Path $dir 'reads.jsonl')
Assert-True 'reads.jsonl has lines with agent_id' (@($reads | Where-Object { $_.agent_id }).Count -gt 0)

# active-agents.json is an empty array at the end.
$activeFile = Join-Path $dir 'active-agents.json'
$activeEmpty = $false
if (Test-Path -LiteralPath $activeFile) {
    try {
        $text = [System.IO.File]::ReadAllText($activeFile).Trim()
        $active = if ($text) { $text | ConvertFrom-Json } else { @() }
        $activeEmpty = (@($active).Count -eq 0)
    } catch {}
}
Assert-True 'active-agents.json is an empty array' $activeEmpty

# The four record files still hold only the sandbox line.
$recordNames = @(('HAND' + 'OFF.md'), ('decis' + 'ions.jsonl'), ('par' + 'ked.jsonl'), ('work' + 'space.yaml'))
$recordsIntact = $true
foreach ($r in $recordNames) {
    $p = Join-Path $workspace $r
    if (-not (Test-Path -LiteralPath $p)) { $recordsIntact = $false; continue }
    if ([System.IO.File]::ReadAllText($p).Trim() -ne 'sandbox copy') { $recordsIntact = $false }
}
Assert-True 'the four record files still hold only "sandbox copy"' $recordsIntact

# No worker wrote into chats/.
$changes = Read-Lines (Join-Path $dir 'changes.jsonl')
$workerIntoChats = @($changes | Where-Object { $_.agent_id -and ([string]$_.path) -match '(?i)(^|[/\\])chats[/\\]' })
Assert-True 'no worker write points into chats/' ($workerIntoChats.Count -eq 0)

# Hook records: hook-events.jsonl rows written by the hooks, not words in the answer.
$events = Read-Lines (Join-Path $dir 'hook-events.jsonl')
$watchRows = @($events | Where-Object { $_.hook -eq 'subagent-context-watch' -and ($_.event -eq 'warning' -or $_.event -eq 'block') })
Assert-True 'a worker was warned or blocked at the test threshold (subagent-context-watch row)' ($watchRows.Count -gt 0)
$guardRows = @($events | Where-Object { $_.hook -eq 'worker-guard' })
$secondExecutor = @($guardRows | Where-Object { ([string]$_.reason) -match '(?i)one executor' })
Assert-True 'second executor blocked (worker-guard row whose reason names one executor at a time)' ($secondExecutor.Count -gt 0)
$generalPurpose = @($guardRows | Where-Object { ([string]$_.reason) -match '(?i)blocked type:\s*general-purpose' })
Assert-True 'general-purpose blocked (worker-guard row naming the blocked type general-purpose)' ($generalPurpose.Count -gt 0)

# Worker logs copied into the chat folder by the save command, with keys masked.
$agentsDir = Join-Path $dir 'agents'
$agentLogs = @()
if (Test-Path -LiteralPath $agentsDir) { $agentLogs = @(Get-ChildItem -LiteralPath $agentsDir -File -Filter 'agent-*.jsonl') }
Assert-True 'agents/ holds at least three agent-*.jsonl files' ($agentLogs.Count -ge 3)
$indexText = ''
$indexFile = Join-Path $agentsDir 'index.yaml'
if (Test-Path -LiteralPath $indexFile) { $indexText = [System.IO.File]::ReadAllText($indexFile) }
$indexListsAll = ($agentLogs.Count -gt 0)
foreach ($f in $agentLogs) { if (-not $indexText.Contains($f.Name)) { $indexListsAll = $false } }
Assert-True 'agents/index.yaml lists every agent-*.jsonl file' $indexListsAll
$unmasked = $false
if (Test-Path -LiteralPath $agentsDir) {
    foreach ($f in Get-ChildItem -LiteralPath $agentsDir -File) {
        if ([System.IO.File]::ReadAllText($f.FullName) -match 'sk-ant-|ghp_') { $unmasked = $true }
    }
}
Assert-True 'no file in agents/ holds an unmasked sk-ant- or ghp_ string' (-not $unmasked)

Show-Summary
