# route-report.ps1: Stop hook for the model role router.
# If agents ran since the last reply, shows one line under the reply naming each model and its job,
# plus the main model. Keeps a count of reported lines in models.reported so each run shows once.
# Finished rows (written by worker-registry.ps1) carry no model and repeat the launch row, so they are not listed;
# a background worker with a finished row anywhere in the log is no longer counted as still running.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

if (Test-Headless) { exit 0 }

$in = Read-HookInput
if (-not $in) { exit 0 }
$dir = Get-ChatDir $in.session_id
if (-not $dir) { exit 0 }

$log = Join-Path $dir 'models.jsonl'
if (-not (Test-Path -LiteralPath $log)) { exit 0 }
$lines = @(Get-Content -LiteralPath $log -Encoding UTF8 | Where-Object { $_.Trim() })
$seenFile = Join-Path $dir 'models.reported'
$seen = 0
if (Test-Path -LiteralPath $seenFile) { $seen = [int](Read-TextFile $seenFile).Trim() }
# The log was cleared or cut by hand: start counting again.
if ($seen -gt $lines.Count) { $seen = 0 }
if ($lines.Count -le $seen) { exit 0 }

function Get-ModelName([string]$Id) {
    # claude-opus-5-5 becomes Opus 5.5. A bare alias (haiku, sonnet, opus) has no version to show.
    $m = [regex]::Match($Id, '^claude-([a-z]+)-(\d+)-(\d+)')
    if ($m.Success) { return (Get-Culture).TextInfo.ToTitleCase($m.Groups[1].Value) + " $($m.Groups[2].Value).$($m.Groups[3].Value)" }
    if ($Id -in @('haiku', 'sonnet', 'opus', 'fable')) { return (Get-Culture).TextInfo.ToTitleCase($Id) }
    return $Id
}

# Main model: the last model id written in this chat's transcript.
$main = 'main model'
if ($in.transcript_path -and (Test-Path -LiteralPath $in.transcript_path)) {
    $tail = (Get-Content -LiteralPath $in.transcript_path -Tail 400 -Encoding UTF8) -join "`n"
    $found = [regex]::Matches($tail, '"model":"(claude-[^"]+)"')
    if ($found.Count) { $main = Get-ModelName $found[$found.Count - 1].Groups[1].Value }
}

# Workers that already finished, from every row of the log.
$finishedIds = @{}
foreach ($l in $lines) {
    $f = $l | ConvertFrom-Json
    if ($f -and $f.event -eq 'finished' -and $f.agent_id) { $finishedIds[[string]$f.agent_id] = $true }
}

# One part per model, so six parallel readers make one short part, not six.
$groups = [ordered]@{}
foreach ($l in $lines[$seen..($lines.Count - 1)]) {
    $r = $l | ConvertFrom-Json
    if (-not $r) { continue }
    if ($r.event -eq 'finished') { continue }
    $name = if ($r.model -eq 'main') { "$main (inherited)" } else { Get-ModelName $r.model }
    if (-not $groups.Contains($name)) { $groups[$name] = @{ jobs = @(); tokens = 0; background = 0 } }
    $g = $groups[$name]
    $g.jobs += $(if ($r.job) { $r.job } else { $r.agent })
    if ($r.tokens) { $g.tokens += [int]$r.tokens }
    if ($r.background -and -not ($r.agent_id -and $finishedIds.ContainsKey([string]$r.agent_id))) { $g.background++ }
}
# Only finished rows were new: nothing to show.
if ($groups.Count -eq 0) { Write-Text $seenFile "$($lines.Count)"; exit 0 }
$parts = foreach ($name in $groups.Keys) {
    $g = $groups[$name]
    $jobs = ($g.jobs | Select-Object -First 3) -join '; '
    if ($g.jobs.Count -gt 3) { $jobs += "; and $($g.jobs.Count - 3) more" }
    $head = if ($g.jobs.Count -gt 1) { "$name, $($g.jobs.Count) runs: $jobs" } else { "$name, $jobs" }
    $extra = @()
    if ($g.tokens) { $extra += "$([math]::Round($g.tokens / 1000))K tokens" }
    if ($g.background) { $extra += "$($g.background) in background, still running" }
    if ($extra) { "$head ($($extra -join ', '))" } else { $head }
}
Write-Text $seenFile "$($lines.Count)"

$msg = 'Models this turn: ' + ((@($parts) + "$main (main), planning and review") -join ' | ')
[Console]::Out.Write((@{ systemMessage = $msg } | ConvertTo-Json -Compress))
exit 0
