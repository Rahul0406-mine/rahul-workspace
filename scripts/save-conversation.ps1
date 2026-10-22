# save-conversation.ps1: save the full chat transcript into this chat's folder.
# Saves the full chat transcript as <title>-conversation.md in the chat folder, with keys masked, and copies the
# chat's worker logs into agents/ with an index.yaml. Hooks call it with -SessionId, -TranscriptPath and -Quiet.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts/save-conversation.ps1 [-Slug <title>] [-LogDir <projects folder>] [-DryRun]
#   -LogDir replaces the computed Claude Code projects folder of this workspace.
#   Hooks pass -SessionId and -TranscriptPath, plus -Quiet.

param(
    [string]$Slug,
    [string]$SessionId,
    [string]$TranscriptPath,
    [string]$LogDir,
    [switch]$DryRun,
    [switch]$Quiet
)

$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
. (Join-Path $PSScriptRoot '..\.claude\hooks\chat-lib.ps1')

if (-not $LogDir) { $LogDir = Join-Path $env:USERPROFILE '.claude\projects\E--Workspace' }
if (-not $SessionId) { $SessionId = $env:CLAUDE_CODE_SESSION_ID }

# ---- Find the session log ----
$jsonl = $null
if ($TranscriptPath -and (Test-Path -LiteralPath $TranscriptPath)) { $jsonl = Get-Item -LiteralPath $TranscriptPath }
if (-not $jsonl -and $SessionId) {
    $candidate = Join-Path $LogDir ($SessionId + '.jsonl')
    if (Test-Path $candidate) { $jsonl = Get-Item $candidate }
}
if (-not $jsonl) {
    $jsonl = Get-ChildItem $LogDir -Filter '*.jsonl' | Sort-Object LastWriteTime -Descending | Select-Object -First 1
}
if (-not $jsonl) { Write-Error "No session log found in $LogDir"; exit 1 }
if (-not $SessionId) { $SessionId = [System.IO.Path]::GetFileNameWithoutExtension($jsonl.Name) }

# ---- Secrets to mask ----
$secrets = New-Object 'System.Collections.Generic.HashSet[string]'
$envFile = Join-Path $Workspace '.env'
if (Test-Path $envFile) {
    foreach ($l in [System.IO.File]::ReadAllLines($envFile)) {
        if ($l -match '^\s*[A-Za-z_][A-Za-z0-9_]*\s*=\s*(.+?)\s*$') {
            $v = $Matches[1].Trim('"', "'")
            if ($v.Length -ge 8) { [void]$secrets.Add($v) }
        }
    }
}
function Add-SecretsFromJson($node, [string]$key) {
    if ($null -eq $node) { return }
    if ($node -is [string]) {
        if ($key -match '(?i)key|token|secret|auth|password|bearer' -and $node.Length -ge 8) {
            [void]$secrets.Add(($node -replace '^(?i)bearer\s+', ''))
        }
        foreach ($m in [regex]::Matches($node, '(?i)[?&][a-z_]*(key|token)[a-z_]*=([^&\s]+)')) { [void]$secrets.Add($m.Groups[2].Value) }
        return
    }
    if ($node -is [System.Collections.IEnumerable] -and -not ($node -is [pscustomobject])) {
        foreach ($x in $node) { Add-SecretsFromJson $x $key }; return
    }
    foreach ($p in $node.PSObject.Properties) { Add-SecretsFromJson $p.Value $p.Name }
}
$mcpFile = Join-Path $Workspace '.mcp.json'
if (Test-Path $mcpFile) { try { Add-SecretsFromJson ([System.IO.File]::ReadAllText($mcpFile) | ConvertFrom-Json) '' } catch {} }
$secretList = @($secrets | Sort-Object Length -Descending)

$patterns = @(
    '(?i)\b(sk|pk|rk)-[A-Za-z0-9_\-]{16,}',
    '\bghp_[A-Za-z0-9]{20,}',
    '\bgithub_pat_[A-Za-z0-9_]{20,}',
    '\bxox[abposr]-[A-Za-z0-9\-]{10,}',
    '\bAKIA[0-9A-Z]{16}\b',
    '(?i)(bearer\s+)[A-Za-z0-9\._\-]{16,}',
    '(?i)((api[_-]?key|access[_-]?token|secret|password|x-api-key)["'']?\s*[:=]\s*["'']?)[^\s"'',&]{8,}',
    '(?i)([?&][a-z_]*(key|token)[a-z_]*=)[^&\s"'']+'
)
function Mask([string]$s) {
    if (-not $s) { return $s }
    foreach ($v in $secretList) { $s = $s.Replace($v, '[MASKED]') }
    foreach ($p in $patterns) {
        $s = [regex]::Replace($s, $p, {
            param($m)
            if ($m.Groups.Count -gt 1 -and $m.Groups[1].Success -and $m.Value.StartsWith($m.Groups[1].Value) -and $m.Groups[1].Value.Length -lt $m.Value.Length) {
                return $m.Groups[1].Value + '[MASKED]'
            }
            return '[MASKED]'
        })
    }
    return $s
}

function Get-Prop($obj, $name) {
    if ($null -eq $obj) { return $null }
    $p = $obj.PSObject.Properties[$name]
    if ($p) { return $p.Value } else { return $null }
}
function Get-ResultText($c) {
    if ($c -is [string]) { return $c }
    $out = @()
    foreach ($b in $c) {
        $t = Get-Prop $b 'type'
        if ($t -eq 'text') { $out += (Get-Prop $b 'text') }
        elseif ($t -eq 'image') { $out += '[image]' }
        else { $out += ($b | ConvertTo-Json -Depth 8 -Compress) }
    }
    return ($out -join "`n")
}

# ---- Parse ----
$entries = New-Object System.Collections.Generic.List[object]
$tok = @{ input = 0; output = 0; cache_read = 0; cache_write = 0 }
$filesRead = New-Object 'System.Collections.Generic.SortedSet[string]'
$filesWritten = New-Object 'System.Collections.Generic.SortedSet[string]'
$userTurns = 0
$seenMsg = New-Object 'System.Collections.Generic.HashSet[string]'
$turns = New-Object System.Collections.Generic.List[object]

foreach ($line in [System.IO.File]::ReadLines($jsonl.FullName, [System.Text.Encoding]::UTF8)) {
    if (-not $line.Trim()) { continue }
    try { $entry = $line | ConvertFrom-Json } catch { continue }
    $type = Get-Prop $entry 'type'
    if ($type -ne 'user' -and $type -ne 'assistant') { continue }
    if (Get-Prop $entry 'isMeta') { continue }

    $msg = Get-Prop $entry 'message'
    $content = Get-Prop $msg 'content'
    $ts = $null
    $rawTs = Get-Prop $entry 'timestamp'
    if ($rawTs -is [datetime]) { $ts = $rawTs.ToLocalTime() }
    elseif ($rawTs) { try { $ts = ([datetime]::Parse($rawTs, $null, [System.Globalization.DateTimeStyles]::RoundtripKind)).ToLocalTime() } catch {} }

    $blocks = New-Object System.Collections.Generic.List[string]
    $kind = $type
    if ($content -is [string]) {
        if ($content.Trim()) { $blocks.Add($content.Trim()) }
    } elseif ($content) {
        foreach ($block in $content) {
            switch (Get-Prop $block 'type') {
                'text' {
                    $t = Get-Prop $block 'text'
                    if ($t -and $t.Trim()) { $blocks.Add($t.Trim()) }
                }
                'thinking' {
                    $t = Get-Prop $block 'thinking'
                    if ($t -and $t.Trim()) { $blocks.Add("**Thinking:**`n" + $t.Trim()) }
                }
                'tool_use' {
                    $name = Get-Prop $block 'name'
                    $inp = Get-Prop $block 'input'
                    $fp = Get-Prop $inp 'file_path'
                    if ($fp) {
                        if ($name -eq 'Read') { [void]$filesRead.Add($fp) }
                        if ($name -in 'Write', 'Edit', 'NotebookEdit') { [void]$filesWritten.Add($fp) }
                    }
                    $lines = New-Object System.Collections.Generic.List[string]
                    if ($inp) {
                        foreach ($p in $inp.PSObject.Properties) {
                            $v = $p.Value
                            if ($v -is [string]) {
                                if ($v.Contains("`n")) { $lines.Add("- $($p.Name):`n``````text`n$v`n``````") }
                                else { $lines.Add("- $($p.Name): $v") }
                            } else {
                                $j = ($v | ConvertTo-Json -Depth 10 -Compress)
                                $j = [regex]::Replace($j, '\\u00(27|3c|3e|26)', { param($m) [string][char][Convert]::ToInt32($m.Groups[1].Value, 16) })
                                $lines.Add("- $($p.Name): $j")
                            }
                        }
                    }
                    $blocks.Add("**Tool call: $name**`n" + ($lines -join "`n"))
                }
                'tool_result' {
                    $kind = 'tool_result'
                    $err = ''
                    if (Get-Prop $block 'is_error') { $err = ' (error)' }
                    $r = Get-ResultText (Get-Prop $block 'content')
                    $blocks.Add("**Tool output$err**`n``````text`n$r`n``````")
                }
            }
        }
    }
    if ($blocks.Count -eq 0) { continue }

    $msgTok = $null
    if ($type -eq 'assistant') {
        # One assistant message is logged as several lines that repeat the same usage: count it once.
        $mid = Get-Prop $msg 'id'
        if (-not $mid -or $seenMsg.Add($mid)) {
            $u = Get-Prop $msg 'usage'
            $i = [int](Get-Prop $u 'input_tokens'); $o = [int](Get-Prop $u 'output_tokens')
            $cr = [int](Get-Prop $u 'cache_read_input_tokens'); $cw = [int](Get-Prop $u 'cache_creation_input_tokens')
            $tok.input += $i; $tok.output += $o; $tok.cache_read += $cr; $tok.cache_write += $cw
            $msgTok = @{ input = $i; output = $o; cache_read = $cr; cache_write = $cw }
            if ($turns.Count -gt 0) {
                $cur = $turns[$turns.Count - 1]
                $cur.input += $i; $cur.output += $o; $cur.cache_read += $cr; $cur.cache_write += $cw
            }
        }
    } elseif ($kind -eq 'user') {
        $userTurns++
        $first = ($blocks[0] -split "`n")[0]
        if ($first.Length -gt 70) { $first = $first.Substring(0, 70) + '...' }
        $turns.Add([pscustomobject]@{ n = $userTurns; ts = $ts; text = $first; input = 0; output = 0; cache_read = 0; cache_write = 0 })
    }
    $entries.Add([pscustomobject]@{ kind = $kind; text = ($blocks -join "`n`n"); ts = $ts; tok = $msgTok })
}

if ($entries.Count -eq 0) { Write-Error 'No messages found.'; exit 1 }

# ---- Build ----
$start = $entries[0].ts; $end = $entries[$entries.Count - 1].ts
$duration = 'unknown'
if ($start -and $end) {
    $d = $end - $start
    if ($d.TotalHours -ge 1) { $duration = '{0}h {1}m {2}s' -f [int][math]::Floor($d.TotalHours), $d.Minutes, $d.Seconds }
    elseif ($d.TotalMinutes -ge 1) { $duration = '{0}m {1}s' -f $d.Minutes, $d.Seconds }
    else { $duration = '{0}s' -f $d.Seconds }
}
$total = $tok.input + $tok.output + $tok.cache_read + $tok.cache_write

$sb = New-Object System.Text.StringBuilder
$L = { param($s) [void]$sb.AppendLine($s) }

# ---- Chat folder and title ----
$dir = Get-ChatDir $SessionId -Create
$sf = Join-Path $dir 'session.yaml'
$title = $Slug
if (-not $title -and (Test-Path $sf)) {
    $m0 = Select-String -LiteralPath $sf -Pattern '^title:\s*([^\s#]+)' | Select-Object -First 1
    if ($m0) { $title = $m0.Matches[0].Groups[1].Value }
}
if ($title -and -not $DryRun) { $dir = Rename-ChatDir $dir $title; $sf = Join-Path $dir 'session.yaml' }
if ($title) { $fileName = "$title-conversation.md"; $heading = "Chat: $title" } else { $fileName = 'conversation.md'; $heading = 'Chat (no title yet)' }

& $L "# $heading"
& $L ''
& $L "- **Session id:** $SessionId"
if ($start) { & $L "- **Start:** $($start.ToString('yyyy-MM-dd HH:mm:ss'))" }
if ($end) { & $L "- **End:** $($end.ToString('yyyy-MM-dd HH:mm:ss'))" }
& $L "- **Duration:** $duration"
& $L "- **Rahul messages:** $userTurns"
& $L "- **Saved:** $((Get-Date).ToString('yyyy-MM-dd HH:mm:ss'))"
& $L '- Keys and key-like strings are replaced with [MASKED].'
& $L ''
& $L '## Token usage'
& $L ''
& $L '| Input | Output | Cache read | Cache write | Total |'
& $L '| ---: | ---: | ---: | ---: | ---: |'
& $L ('| {0:N0} | {1:N0} | {2:N0} | {3:N0} | {4:N0} |' -f $tok.input, $tok.output, $tok.cache_read, $tok.cache_write, $total)
& $L ''
& $L 'Per Rahul message (tokens spent answering it):'
& $L ''
& $L '| # | Time | Message | Input | Output | Cache read | Cache write | Total |'
& $L '| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |'
foreach ($tn in $turns) {
    $tt = if ($tn.ts) { $tn.ts.ToString('HH:mm') } else { '' }
    $msgText = $tn.text.Replace('|', '/')
    $tsum = $tn.input + $tn.output + $tn.cache_read + $tn.cache_write
    & $L ('| {0} | {1} | {2} | {3:N0} | {4:N0} | {5:N0} | {6:N0} | {7:N0} |' -f $tn.n, $tt, $msgText, $tn.input, $tn.output, $tn.cache_read, $tn.cache_write, $tsum)
}
& $L ''
if ($filesWritten.Count) { & $L '## Files written'; foreach ($x in $filesWritten) { & $L "- ``$x``" }; & $L '' }
if ($filesRead.Count) { & $L '## Files read'; foreach ($x in $filesRead) { & $L "- ``$x``" }; & $L '' }
& $L '## Conversation'; & $L ''
foreach ($m in $entries) {
    switch ($m.kind) { 'user' { $who = 'Rahul' } 'assistant' { $who = 'Claude' } default { $who = 'Tool result' } }
    if ($m.ts) { $t = $m.ts.ToString('yyyy-MM-dd HH:mm:ss') } else { $t = 'unknown time' }
    $tokStr = ''
    if ($m.tok) { $tokStr = (' | in {0:N0}, out {1:N0}, cache read {2:N0}, cache write {3:N0}' -f $m.tok.input, $m.tok.output, $m.tok.cache_read, $m.tok.cache_write) }
    & $L "### $who | $t$tokStr"; & $L ''; & $L $m.text; & $L ''
}

$text = (Mask $sb.ToString()).Replace([string][char]0x2014, '-')
$outPath = Join-Path $dir $fileName

if ($DryRun) {
    Write-Output "[DRY RUN] Would save to: $outPath"
} else {
    # One conversation file per chat: drop older names (transcript.md, conversation.md, a previous title).
    Get-ChildItem $dir -File | Where-Object { ($_.Name -eq 'transcript.md' -or $_.Name -like '*conversation.md') -and $_.Name -ne $fileName } | ForEach-Object { [System.IO.File]::Delete($_.FullName) }
    Write-Text $outPath $text
    if (Test-Path $sf) {
        $st = [System.IO.File]::ReadAllText($sf, [System.Text.Encoding]::UTF8)
        if ($title) { $st = [regex]::Replace($st, '(?m)^title:.*$', "title: $title") }
        $tokLine = ('tokens: {{input: {0}, output: {1}, cache_read: {2}, cache_write: {3}, total: {4}}}' -f $tok.input, $tok.output, $tok.cache_read, $tok.cache_write, $total)
        if ($st -match '(?m)^tokens:') { $st = [regex]::Replace($st, '(?m)^tokens:.*$', $tokLine) } else { $st = $st.TrimEnd() + "`n$tokLine`n" }
        if (-not $st.EndsWith("`n")) { $st += "`n" }
        Write-Text $sf $st
    }
}

# ---- Worker logs: copy the workers' transcripts into the chat folder ----
$workerCopied = 0
try {
    $subDir = Join-Path $LogDir (Join-Path $SessionId 'subagents')
    if (Test-Path -LiteralPath $subDir) {
        $agentsDir = Join-Path $dir 'agents'
        if (-not $DryRun -and -not (Test-Path -LiteralPath $agentsDir)) { New-Item -ItemType Directory -Force $agentsDir | Out-Null }
        $sources = @(Get-ChildItem -LiteralPath $subDir -File | Where-Object { $_.Name -like 'agent-*.jsonl' -or $_.Name -like 'agent-*.meta.json' })
        foreach ($f in $sources) {
            $target = Join-Path $agentsDir $f.Name
            if ((Test-Path -LiteralPath $target) -and ((Get-Item -LiteralPath $target).LastWriteTime -ge $f.LastWriteTime)) { continue }
            if ($DryRun) {
                if (-not $Quiet) { Write-Output "[DRY RUN] Would copy: $($f.FullName) -> $target" }
            } else {
                if ($f.Name -like '*.jsonl') {
                    # Worker transcripts get the same masking as the conversation file, line by line.
                    $maskedLines = New-Object System.Text.StringBuilder
                    foreach ($wl in [System.IO.File]::ReadLines($f.FullName, [System.Text.Encoding]::UTF8)) { [void]$maskedLines.Append((Mask $wl)).Append("`n") }
                    Write-Text $target $maskedLines.ToString()
                    $workerCopied++
                } else {
                    Copy-Item -LiteralPath $f.FullName -Destination $target -Force
                }
            }
        }
        if (-not $DryRun) {
            $rows = @()
            foreach ($w in @(Get-ChildItem -LiteralPath $agentsDir -File -Filter 'agent-*.jsonl' | Sort-Object LastWriteTime)) {
                $agentId = $w.BaseName -replace '^agent-', ''
                $meta = Read-JsonFile (Join-Path $agentsDir ($w.BaseName + '.meta.json'))
                $wType = [string](Get-Prop $meta 'agentType')
                $wDesc = [string](Get-Prop $meta 'description')
                $wDone = Get-Prop $meta 'finished'
                $wDoneText = if ($null -eq $wDone) { 'unknown' } else { ([bool]$wDone).ToString().ToLower() }
                $rows += ('- agent_id: {0}{1}  type: "{2}"{1}  description: "{3}"{1}  finished: {4}{1}  peak_context: {5}{1}  file: {6}' -f $agentId, "`n", $wType.Replace('\', '\\').Replace('"', '\"'), $wDesc.Replace('\', '\\').Replace('"', '\"'), $wDoneText, (Get-PeakContextTokens $w.FullName), $w.Name)
            }
            Write-Text (Join-Path $agentsDir 'index.yaml') ("# Workers of this chat, oldest first by last write; saved by save-conversation.ps1.`n" + ($rows -join "`n") + $(if ($rows.Count) { "`n" } else { '' }))
        }
        if (-not $Quiet) { Write-Output "Worker logs: $workerCopied copied to $agentsDir" }
    }
} catch {}
if (-not $Quiet) {
    Write-Output ('=' * 52)
    Write-Output "  Saved:         $outPath"
    Write-Output "  Rahul msgs:    $userTurns"
    Write-Output "  Duration:      $duration"
    Write-Output ('  Tokens:        {0:N0}  (in {1:N0} / out {2:N0} / cache read {3:N0} / cache write {4:N0})' -f $total, $tok.input, $tok.output, $tok.cache_read, $tok.cache_write)
    Write-Output "  Files written: $($filesWritten.Count)"
    Write-Output ('=' * 52)
}