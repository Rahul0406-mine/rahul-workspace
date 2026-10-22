# permission-words.ps1: UserPromptSubmit hook.
# Reads Rahul's prompt and, when it holds a permission word (for example "place them", "delete it", "commit",
# "push", "open the archive", "use the browser", or the slash fallback on its own line), writes
# chats/<chat>/permissions.json for this one reply and logs one row in changes.jsonl. The words and their
# sound-alike spellings come from .claude/harness/guardrails.json. A word with a negation earlier in the same
# sentence ("do not commit") counts for nothing. Text in code blocks, quoted lines and double quotes is ignored. A permission file left from an earlier reply is removed first.
# If the word list is missing or does not parse, nothing is written and permissions stay closed.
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
        $cleaned = Remove-QuotedText $prompt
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
        foreach ($w in @($section.words)) {
            $matched = $false
            foreach ($phrase in (@($w.phrases) + @($w.voice_spellings))) {
                if (-not $phrase) { continue }
                foreach ($tokens in $sentences) {
                    foreach ($start in (Find-PhraseHits $tokens ([string]$phrase))) {
                        if (-not (Test-Negated $tokens $start $negations)) { $matched = $true; break }
                    }
                    if ($matched) { break }
                }
                if ($matched) { break }
            }
            if (-not $matched -and $w.slash -and ($firstTokens -contains ([string]$w.slash).ToLowerInvariant())) { $matched = $true }
            if ($matched) { $ids += [string]$w.id }
        }
        if ($ids.Count -gt 0) {
            $sha = [System.Security.Cryptography.SHA256]::Create()
            $hash = ([System.BitConverter]::ToString($sha.ComputeHash($Utf8.GetBytes($prompt))) -replace '-', '').ToLowerInvariant()
            $now = Get-NowText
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
