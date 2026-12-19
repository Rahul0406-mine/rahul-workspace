# close-check.ps1: Stop hook.
# Ends this reply's permission (deletes chats/<chat>/permissions.json) and checks that the record rules were kept:
# HANDOFF layout and size, state.yaml kept current, no em dash or one-letter code label in the reply, scope recorded,
# plan files present, new files named in workspace.yaml, replaced decisions archived.
# Each failed check adds one plain sentence to chats/<chat>/pending-warnings.json (permission-words.ps1 hands them over
# at the next prompt, once) and one row in changes.jsonl. A hook at Stop can never block, so this only warns.
# It prints nothing, skips worker calls and idle wrap-up runs, never creates a chat folder and always exits 0.
# "This reply" means everything at or after the time of the latest prompt from Rahul in the transcript
# (the last ten minutes when that time cannot be found).

$ErrorActionPreference = 'SilentlyContinue'
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

$EmDash = [string][char]0x2014

function ConvertTo-LocalTime($Value) {
    # A transcript or changes time as local time, or $null.
    if ($null -eq $Value) { return $null }
    if ($Value -is [datetime]) { return $Value.ToLocalTime() }
    try { return [DateTimeOffset]::Parse([string]$Value).LocalDateTime } catch { return $null }
}

function Get-UserText($Entry) {
    # The text of a real prompt from Rahul, or $null for a tool result, a meta line or an empty line.
    if ($Entry.isMeta) { return $null }
    $c = $Entry.message.content
    if ($c -is [string]) { if ($c.Trim()) { return $c } else { return $null } }
    $parts = @($c)
    if (@($parts | Where-Object { $_.type -eq 'tool_result' }).Count -gt 0) { return $null }
    $texts = @($parts | Where-Object { $_.type -eq 'text' } | ForEach-Object { [string]$_.text })
    if ($texts.Count -eq 0) { return $null }
    return ($texts -join "`n")
}

function Read-TranscriptTail([string]$Path, [int]$MaxLines = 3000, [long]$MaxBytes = 8388608) {
    # The last lines of a file as an array; empty when the file is missing or cannot be read.
    # Get-Content -Tail is not used: asked for more lines than the file has, it crawls the whole file backwards (23 seconds on 2.4 megabytes).
    try {
        $stream = New-Object System.IO.FileStream($Path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, ([System.IO.FileShare]::ReadWrite -bor [System.IO.FileShare]::Delete))
        try {
            $length = $stream.Length
            $start = 0L
            if ($length -gt $MaxBytes) { $start = $length - $MaxBytes }
            $null = $stream.Seek($start, [System.IO.SeekOrigin]::Begin)
            $buffer = New-Object byte[] ($length - $start)
            $got = 0
            while ($got -lt $buffer.Length) {
                $n = $stream.Read($buffer, $got, $buffer.Length - $got)
                if ($n -le 0) { break }
                $got += $n
            }
        } finally { $stream.Dispose() }
        $from = 0
        if ($start -gt 0) {
            # Drop the first partial line: begin after the first line feed.
            $nl = [Array]::IndexOf($buffer, [byte]10, 0, $got)
            if ($nl -lt 0) { return @() }
            $from = $nl + 1
        }
        $text = [System.Text.Encoding]::UTF8.GetString($buffer, $from, $got - $from)
        $all = @($text -split "\r?\n" | Where-Object { $_ -ne '' })
        if ($all.Count -gt $MaxLines) { $all = $all[($all.Count - $MaxLines)..($all.Count - 1)] }
        return $all
    } catch { return @() }
}

function Get-ReplyFromTranscript([string]$Path) {
    # Time of the latest prompt and the assistant text after it, from the last 3000 lines of the transcript.
    $result = [ordered]@{ prompt_time = $null; text = '' }
    if (-not $Path -or -not (Test-Path -LiteralPath $Path)) { return $result }
    $lines = @(Read-TranscriptTail $Path)
    $idx = -1
    for ($i = $lines.Count - 1; $i -ge 0; $i--) {
        $l = $lines[$i]
        if ($l -notmatch '"type":\s*"user"' -or $l -match '"type":\s*"tool_result"') { continue }
        try { $e = $l | ConvertFrom-Json } catch { continue }
        if ($null -eq (Get-UserText $e)) { continue }
        $t = ConvertTo-LocalTime $e.timestamp
        if ($t) { $result.prompt_time = $t; $idx = $i; break }
    }
    if ($idx -lt 0) { return $result }
    $chunks = New-Object System.Collections.Generic.List[string]
    for ($i = $idx + 1; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -notmatch '"type":\s*"assistant"') { continue }
        try { $e = $lines[$i] | ConvertFrom-Json } catch { continue }
        foreach ($part in @($e.message.content)) {
            if ($part.type -eq 'text' -and $part.text) { $chunks.Add([string]$part.text) }
        }
    }
    $result.text = $chunks -join "`n"
    return $result
}

function Get-Rows([string]$Path) {
    # Parsed rows of a JSONL file; lines that do not parse are skipped.
    $rows = @()
    if (-not (Test-Path -LiteralPath $Path)) { return $rows }
    foreach ($l in [System.IO.File]::ReadAllLines($Path, [System.Text.Encoding]::UTF8)) {
        if (-not $l.Trim()) { continue }
        try { $rows += ($l | ConvertFrom-Json) } catch {}
    }
    return $rows
}

function ConvertTo-Slash([string]$Path) {
    return (([string]$Path) -replace '\\', '/').TrimEnd('/')
}

function Get-RelativePath([string]$Path) {
    # Path relative to the workspace root with forward slashes, or $null when outside the workspace.
    $root = ConvertTo-Slash $Workspace
    $p = ConvertTo-Slash $Path
    if ($p.StartsWith($root + '/', [System.StringComparison]::OrdinalIgnoreCase)) { return $p.Substring($root.Length + 1) }
    return $null
}

function Test-ModifiedSince([string]$Path, $Since) {
    # True when the file exists and was last written at or after the given time.
    if (-not (Test-Path -LiteralPath $Path)) { return $false }
    return ((Get-Item -LiteralPath $Path).LastWriteTime -ge $Since)
}

try {
    if ($env:IDLE_WRAPUP_SESSION) { exit 0 }
    $in = Read-HookInput
    if (-not $in) { exit 0 }
    if ($in.agent_id) { exit 0 }
    $sessionId = Get-HookSessionId $in
    if (-not $sessionId) { exit 0 }
    $dir = Get-ChatDir $sessionId
    if (-not $dir) { exit 0 }

    # A permission lasts one reply: it ends here.
    Remove-Permissions $dir

    $warnings = New-Object System.Collections.Generic.List[string]
    $changesPath = Join-Path $dir 'changes.jsonl'
    $statePath = Join-Path $dir 'state.yaml'
    $reply = $null
    $since = $null
    $replyRows = @()
    $allRows = @()
    $dirSlash = ConvertTo-Slash $dir

    try {
        $reply = Get-ReplyFromTranscript ([string]$in.transcript_path)
        $since = $reply.prompt_time
    } catch {}
    if (-not $since) { $since = (Get-Date).AddMinutes(-10) }

    try {
        $allRows = @(Get-Rows $changesPath)
        $replyRows = @($allRows | Where-Object { $t = ConvertTo-LocalTime $_.time; $t -and $t -ge $since })
    } catch {}

    # Rows that name a file (Write, Edit and similar tools), as opposed to commands and hook notes.
    $fileRows = @($replyRows | Where-Object { $_.path })
    $stateText = Read-TextFile $statePath

    # HANDOFF layout and size.
    try {
        $handoff = Join-Path $Workspace 'HANDOFF.md'
        $named = @($replyRows | Where-Object { ([string]$_.path + ' ' + [string]$_.description) -match 'HANDOFF\.md' }).Count -gt 0
        if ((Test-Path -LiteralPath $handoff) -and ($named -or (Test-ModifiedSince $handoff $since))) {
            $template = Join-Path $Workspace '.claude\templates\handoff.template.md'
            $want = @((Read-TextFile $template) -split "\r?\n" | Where-Object { $_ -match '^## ' })
            $lines = [System.IO.File]::ReadAllLines($handoff, [System.Text.Encoding]::UTF8)
            $have = @($lines | Where-Object { $_ -match '^## ' })
            if (($want -join '|') -ne ($have -join '|')) {
                $warnings.Add('HANDOFF.md does not have the same section headings, in the same order, as the handoff template; restore the template layout.')
            }
            if ($lines.Count -gt 80) {
                $warnings.Add("HANDOFF.md has $($lines.Count) lines; the limit is 80, so shorten it.")
            }
        }
    } catch {}

    # state.yaml kept current.
    try {
        $other = @($fileRows | Where-Object { -not ((ConvertTo-Slash $_.path).StartsWith($dirSlash + '/', [System.StringComparison]::OrdinalIgnoreCase)) })
        if ($other.Count -gt 0 -and -not (Test-ModifiedSince $statePath $since)) {
            $warnings.Add('Files changed in this reply but state.yaml was not updated; overwrite the chat state.yaml now.')
        }
    } catch {}

    # Em dashes and codes in the reply.
    try {
        if ($reply -and $reply.text) {
            $plain = [regex]::Replace([string]$reply.text, '(?s)```.*?```', ' ')
            $plain = [regex]::Replace($plain, '`[^`\r\n]*`', ' ')
            if ($plain.Contains($EmDash)) {
                $warnings.Add('The last reply contained an em dash; rewrite with a comma, colon or full stop.')
            }
            if ($plain -cmatch '\b[A-Z][0-9]{1,2}\b') {
                $warnings.Add('The last reply contained a short code label such as A1; name the thing in plain words.')
            }
        }
    } catch {}

    # Scope recorded and off-scope noted.
    try {
        $scope = Get-YamlValue (Read-TextFile (Join-Path $dir 'session.yaml')) 'scope'
        $realRows = @($allRows | Where-Object { $_.tool -ne 'Stop' -and $_.tool -ne 'UserPromptSubmit' })
        if ($scope) {
            if (@('job-hunt', 'content-creation', 'workspace', 'off-scope') -notcontains $scope) {
                $warnings.Add("The chat scope in session.yaml is '$scope'; it must be job-hunt, content-creation, workspace or off-scope.")
            } elseif ($scope -eq 'off-scope' -and $stateText -notmatch '(?i)off scope') {
                $warnings.Add('The chat scope is off-scope but state.yaml has no "off scope" line saying what changed.')
            }
        } elseif ($realRows.Count -gt 0) {
            $warnings.Add('The chat has changed files but the scope in session.yaml is empty; set it to job-hunt, content-creation, workspace or off-scope.')
        }
    } catch {}

    # Plan files named in state.yaml exist.
    try {
        $missing = @()
        foreach ($item in (Get-YamlBlock $stateText 'plans')) {
            $m = [regex]::Match($item, 'file:\s*"?([^,}\s"]+)')
            if (-not $m.Success) { continue }
            $f = $m.Groups[1].Value
            if (-not (Test-Path -LiteralPath (Join-Path $Workspace $f)) -and -not (Test-Path -LiteralPath (Join-Path $dir $f))) { $missing += $f }
        }
        if ($missing.Count -gt 0) {
            $warnings.Add('state.yaml names a plan file that does not exist: ' + ($missing -join ', ') + '; save the plan file or remove the entry.')
        }
    } catch {}

    # Workspace map: new files written this reply are named in workspace.yaml.
    try {
        $mapText = Read-TextFile (Join-Path $Workspace 'workspace.yaml')
        $unnamed = @()
        foreach ($row in @($replyRows | Where-Object { $_.tool -eq 'Write' -and $_.path })) {
            $rel = Get-RelativePath ([string]$row.path)
            if (-not $rel) { continue }
            if ($rel -match '^(?i)(Building|chats|archive|conversations|repos)/') { continue }
            # The whole path counts only as a whole path, not as the start or end of a longer name or path.
            if ([regex]::IsMatch($mapText, '(?<![\w./-])' + [regex]::Escape($rel) + '(?![\w/-]|\.\w)', 'IgnoreCase')) { continue }
            # The map is nested: a folder key (relative folder path, a slash and a colon) with the file name and a colon
            # on a line inside that folder's block (the lines indented deeper than the folder key line).
            $slash = $rel.LastIndexOf('/')
            if ($slash -gt 0) {
                $folderKey = $rel.Substring(0, $slash + 1) + ':'
                $fileKey = $rel.Substring($slash + 1) + ':'
                $mapLines = $mapText -split "\r?\n"
                $found = $false
                for ($i = 0; $i -lt $mapLines.Count -and -not $found; $i++) {
                    if (-not $mapLines[$i].TrimStart().StartsWith($folderKey, [System.StringComparison]::OrdinalIgnoreCase)) { continue }
                    $indent = $mapLines[$i].Length - $mapLines[$i].TrimStart().Length
                    for ($j = $i + 1; $j -lt $mapLines.Count; $j++) {
                        if (-not $mapLines[$j].Trim()) { continue }
                        $inner = $mapLines[$j].Length - $mapLines[$j].TrimStart().Length
                        if ($inner -le $indent) { break }
                        if ($mapLines[$j].TrimStart().StartsWith($fileKey, [System.StringComparison]::OrdinalIgnoreCase)) { $found = $true; break }
                    }
                }
                if ($found) { continue }
            }
            if ($unnamed -notcontains $rel) { $unnamed += $rel }
        }
        if ($unnamed.Count -gt 0) {
            $warnings.Add('Files written this reply are not named in workspace.yaml: ' + ($unnamed -join ', ') + '; add them to the map if they are new.')
        }
    } catch {}

    # Replaced decisions have a line in the decisions archive.
    try {
        $decisions = Join-Path $Workspace 'decisions.jsonl'
        $named = @($replyRows | Where-Object { ([string]$_.path) -match 'decisions\.jsonl$' }).Count -gt 0
        if ((Test-Path -LiteralPath $decisions) -and ($named -or (Test-ModifiedSince $decisions $since))) {
            $archiveText = Read-TextFile (Join-Path $Workspace 'archive\records\decisions-archive.jsonl')
            $notArchived = @()
            foreach ($d in (Get-Rows $decisions)) {
                # Only decision ids count: older lines hold free text ("earlier proposal to ...") that names no archived line.
                # A partial replacement ("DEC-100 (Last conversation part only)") keeps the old line live, so that id alone is not checked.
                foreach ($old in @($d.supersedes)) {
                    if ($null -eq $old) { continue }
                    foreach ($m in [regex]::Matches([string]$old, '\bDEC-\d+\b')) {
                        $after = ([string]$old).Substring($m.Index + $m.Length)
                        if ($after -match '^\s*\([^)]*\bpart only\b[^)]*\)') { continue }
                        if ($archiveText -notmatch ('"id"\s*:\s*"' + [regex]::Escape($m.Value) + '"') -and $notArchived -notcontains $m.Value) { $notArchived += $m.Value }
                    }
                }
            }
            if ($notArchived.Count -gt 0) {
                $warnings.Add('Decisions replaced in decisions.jsonl are not yet in the decisions archive: ' + ($notArchived -join ', ') + '; move each replaced line there.')
            }
        }
    } catch {}

    if ($warnings.Count -gt 0) {
        Add-PendingWarnings $dir @($warnings)
        $now = Get-NowText
        foreach ($w in $warnings) {
            Add-JsonLine $changesPath ([ordered]@{ time = $now; tool = 'Stop'; description = 'close check: ' + $w })
        }
    }
} catch {}
exit 0
