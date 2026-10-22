# permission-words.ps1: UserPromptSubmit hook.
# Reads Rahul's prompt and, when it holds a permission word (for example "place them", "delete it", "commit",
# "push", "open the archive", "use the browser", or the slash fallback on its own line), writes
# chats/<chat>/permissions.json for this one reply and logs one row in changes.jsonl. The words and their
# sound-alike spellings come from .claude/harness/guardrails.json. A word with a negation earlier in the same
# sentence ("do not commit") counts for nothing. Text in code blocks, quoted lines and double quotes is ignored. A permission file left from an earlier reply is removed first.
# If the word list is missing or does not parse, nothing is written and permissions stay closed.
# Three safeguards: (1) worker reports and system notices grant nothing: a prompt that starts with "Another Claude session
# sent a message", "Background (from the session that started this one):", "<task-notification" or "<agent-message" is ignored, and agent-message, task-notification and system-reminder
# blocks are cut out before scanning, from the first opening tag to the last closing tag.
# (2) A permission word used as a noun grants nothing: when the word before it is a marker such as "the", "last" or "dry run",
# it is not a request. (3) The word "plan approved" is Rahul's typed approval: it turns this chat's plan-pending into
# plan-approved and removes plan-pending; with no plan waiting it only logs a row. It is not written to permissions.json.
# It also hands over, once, any warnings the close check left in pending-warnings.json, as additional context.
# It never blocks and always exits 0. Claude cannot create the permission, because it comes only from the text
# of Rahul's own prompt.

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

function ConvertTo-WordText([string]$Text) {
    # Lower case, curly quotes straight, apostrophes dropped, punctuation to spaces except a slash at a word start.
    $t = $Text.ToLowerInvariant()
    $t = $t -replace "[\u2018\u2019\u02BC]", "'"
    $t = $t -replace "'", ''
    $t = $t -replace '[^\p{L}\p{N}\s/]', ' '
    $t = $t -replace '(?<=\S)/', ' '
    $t = $t -replace '\s+', ' '
    # A contraction whose apostrophe was lost or replaced ("don t") is joined back ("dont").
    $t = $t -replace '\b(don|doesn|didn|won|can|isn|aren|wasn|shouldn|mustn)\s+t\b', '$1t'
    return $t.Trim()
}

function Find-PhraseHits([string[]]$Tokens, [string]$Phrase) {
    # Token positions where the phrase starts, as whole words.
    $p = @((ConvertTo-WordText $Phrase) -split ' ' | Where-Object { $_ })
    $hits = @()
    if ($p.Count -eq 0) { return $hits }
    for ($i = 0; $i -le $Tokens.Count - $p.Count; $i++) {
        $same = $true
        for ($j = 0; $j -lt $p.Count; $j++) { if ($Tokens[$i + $j] -ne $p[$j]) { $same = $false; break } }
        if ($same) { $hits += $i }
    }
    return $hits
}

function Remove-QuotedText([string]$Text) {
    # Drops fenced code blocks (an unclosed fence runs to the end), lines that start with ">", and text in double quotes.
    $kept = New-Object System.Collections.Generic.List[string]
    $inFence = $false
    foreach ($line in ($Text -split "\r?\n")) {
        if ($line.TrimStart().StartsWith('```')) { $inFence = -not $inFence; continue }
        if ($inFence) { continue }
        if ($line.TrimStart().StartsWith('>')) { continue }
        # Double quotes are handled per line, so a stray quote (an inch mark) cannot pair with a quote on a later line.
        # Two or more quotes: everything from the first to the last is dropped. An odd count also drops the rest after the last.
        $marks = [regex]::Matches($line, '["\u201C\u201D]')
        if ($marks.Count -ge 2) {
            $first = $marks[0].Index
            $last = $marks[$marks.Count - 1].Index
            $end = if ($marks.Count % 2 -eq 1) { $line.Length } else { $last + 1 }
            $line = $line.Substring(0, $first) + ' ' + $line.Substring($end)
        } elseif ($marks.Count -eq 1) {
            $line = $line.Substring(0, $marks[0].Index)
        }
        $kept.Add($line)
    }
    return ($kept -join "`n")
}

function Remove-Notices([string]$Text) {
    # Worker reports and system notices are not Rahul's words. A prompt that holds any agent-message, task-notification or
    # system-reminder tag, opens with a message from another session, or opens with a brief from the session that started this
    # one ("Background (from the session that started this one):"), scans as empty: no cutting, so no forged or mixed tag
    # can bring a word back. Rahul retypes in the rare case his own prompt holds one of these tags.
    if ($Text -match '(?i)<(agent-message|task-notification|system-reminder)\b|^\s*Another Claude session sent a message|^\s*Background \(from the session that started this one\):') { return '' }
    return $Text
}

function Split-Sentences([string]$Text) {
    # Sentences end at . ? ! ; followed by a space or the end, a line break or the whole word "but".
    # A dot inside a file name or number (state.yaml, 2.0) does not end a sentence. Done before punctuation is stripped.
    $marked = [regex]::Replace($Text, '[.?!;]+(?=\s|$)|[\r\n]+|\bbut\b', "`n", 'IgnoreCase')
    return @($marked -split "`n" | Where-Object { $_.Trim() })
}

function Test-Negated([string[]]$Tokens, [int]$Start, [string[]]$Negations) {
    # True when a negation word appears anywhere earlier in the same sentence.
    if ($Start -le 0) { return $false }
    $before = ' ' + (($Tokens[0..($Start - 1)]) -join ' ') + ' '
    foreach ($n in $Negations) { if ($before.Contains(" $n ")) { return $true } }
    return $false
}

try {
    if ($env:IDLE_WRAPUP_SESSION) { exit 0 }
    $in = Read-HookInput
    if (-not $in) { exit 0 }
    $sessionId = Get-HookSessionId $in
    if (-not $sessionId) { exit 0 }
    $dir = Get-ChatDir $sessionId
    if (-not $dir) { exit 0 }

    # A permission lasts one reply: a new prompt starts closed.
    Remove-Permissions $dir

    $prompt = [string]$in.prompt
    $rules = Read-JsonFile (Get-GuardrailsPath)
    $section = if ($rules) { $rules.permission_words } else { $null }

    if ($prompt.Trim() -and $section -and $section.words) {
        $negations = @($section.negation_words | ForEach-Object { ConvertTo-WordText ([string]$_) } | Where-Object { $_ })
        $noun = @($section.noun_markers | ForEach-Object { ConvertTo-WordText ([string]$_) } | Where-Object { $_ })
        $scan = Remove-Notices $prompt
        $cleaned = Remove-QuotedText $scan
        $sentences = @()
        foreach ($s in (Split-Sentences $cleaned)) {
            $st = @((ConvertTo-WordText $s) -split ' ' | Where-Object { $_ })
            if ($st.Count -gt 0) { $sentences += ,$st }
        }
        $firstTokens = @()
        foreach ($line in ($cleaned -split "\r?\n")) {
            $lt = @((ConvertTo-WordText $line) -split ' ' | Where-Object { $_ })
            if ($lt.Count -gt 0) { $firstTokens += $lt[0] }
        }

        $ids = @()
        $planTyped = $false
        foreach ($w in @($section.words)) {
            $matched = $false
            foreach ($phrase in (@($w.phrases) + @($w.voice_spellings))) {
                if (-not $phrase) { continue }
                foreach ($tokens in $sentences) {
                    foreach ($start in (Find-PhraseHits $tokens ([string]$phrase))) {
                        # A permission word used as a noun ("the last commit", "the dry-run commit") grants nothing.
                        # The plan word is exempt: "the plan is approved" is a request.
                        if ([string]$w.id -ne 'plan' -and $start -gt 0 -and ($noun -contains $tokens[$start - 1])) { continue }
                        if (-not (Test-Negated $tokens $start $negations)) { $matched = $true; break }
                    }
                    if ($matched) { break }
                }
                if ($matched) { break }
            }
            if (-not $matched -and $w.slash -and ($firstTokens -contains ([string]$w.slash).ToLowerInvariant())) { $matched = $true }
            if ($matched -and [string]$w.id -eq 'plan') { $planTyped = $true }
            elseif ($matched) { $ids += [string]$w.id }
        }
        $sha = [System.Security.Cryptography.SHA256]::Create()
        $hash = ([System.BitConverter]::ToString($sha.ComputeHash($Utf8.GetBytes($prompt))) -replace '-', '').ToLowerInvariant()
        $now = Get-NowText
        if ($planTyped) {
            # Plan approval lasts until the next plan submit, so it is not a permission word and is not written to permissions.json.
            $waiting = Get-PlanPending $dir
            if ($waiting) {
                Write-PlanApproved $dir ([ordered]@{
                    time          = $now
                    session_id    = [string]$waiting.session_id
                    plan_file     = [string]$waiting.plan_file
                    plan_sha256   = [string]$waiting.plan_sha256
                    approved_by   = 'Rahul typed plan approved'
                    prompt_sha256 = $hash
                    source        = 'permission-words.ps1'
                })
                Remove-PlanPending $dir
                Add-JsonLine (Join-Path $dir 'changes.jsonl') ([ordered]@{ time = $now; tool = 'UserPromptSubmit'; description = 'plan approved by typed words, plan-approved written' })
            } else {
                # No plan waiting: the plan-approval hook may have been cancelled. Take the plan from the transcript when the last
                # ExitPlanMode came back approved after the current plan-approved, if any. The typed words are still what approves.
                $found = Get-LastApprovedPlanFromTranscript ([string]$in.transcript_path)
                $current = Get-PlanApproved $dir
                $currentTime = if ($current) { ConvertTo-Time $current.time } else { $null }
                $newer = $found -and $found.time -and ((-not $currentTime) -or ($found.time -gt $currentTime)) -and ((-not $current) -or ([string]$current.plan_sha256 -ne $found.plan_sha256))
                if ($newer) {
                    Write-PlanApproved $dir ([ordered]@{
                        time          = $now
                        session_id    = $sessionId
                        plan_file     = $found.plan_file
                        plan_sha256   = $found.plan_sha256
                        approved_by   = 'Rahul typed plan approved'
                        prompt_sha256 = $hash
                        source        = 'permission-words.ps1, plan read from the transcript because plan-pending was missing'
                    })
                    Add-JsonLine (Join-Path $dir 'changes.jsonl') ([ordered]@{ time = $now; tool = 'UserPromptSubmit'; description = 'plan approved by typed words, plan read from the transcript because plan-pending was missing, plan-approved written' })
                } else {
                    Add-JsonLine (Join-Path $dir 'changes.jsonl') ([ordered]@{ time = $now; tool = 'UserPromptSubmit'; description = 'plan approved typed, but no plan is waiting' })
                }
            }
        }
        if ($ids.Count -gt 0) {
            Write-Permissions $dir ([ordered]@{
                time          = $now
                session_id    = $sessionId
                prompt_sha256 = $hash
                words         = @($ids)
                source        = 'UserPromptSubmit'
            })
            Add-JsonLine (Join-Path $dir 'changes.jsonl') ([ordered]@{ time = $now; tool = 'UserPromptSubmit'; description = 'permission words: ' + ($ids -join ', ') })
        }
    }

    # Hand over the close check warnings once.
    $pending = Get-PendingWarningsPath $dir
    if (Test-Path -LiteralPath $pending) {
        $list = Read-JsonFile $pending
        $ok = $false
        if ($null -ne $list) { $ok = $true } elseif ((Read-TextFile $pending).Trim() -eq '[]') { $ok = $true }
        if ($ok) {
            $lines = @(@($list) | Where-Object { $_ -is [string] -and $_.Trim() })
            Remove-Item -LiteralPath $pending -Force -ErrorAction SilentlyContinue
            if ($lines.Count -gt 0) {
                $ctx = 'WORKSPACE CLOSE CHECK: ' + ($lines -join ' ')
                $out = @{ hookSpecificOutput = @{ hookEventName = 'UserPromptSubmit'; additionalContext = $ctx } }
                [Console]::Out.Write(($out | ConvertTo-Json -Compress -Depth 4))
            }
        }
    }
} catch {}
exit 0
