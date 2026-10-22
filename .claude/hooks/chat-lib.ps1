# chat-lib.ps1: shared helpers for the per-chat folder hooks.
# Dot-source it: . (Join-Path $PSScriptRoot 'chat-lib.ps1')

$Workspace = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$ChatsDir = Join-Path $Workspace 'chats'
$Utf8 = New-Object System.Text.UTF8Encoding $false

function Read-HookInput {
    # Claude Code passes the hook event as JSON on stdin.
    try {
        # Raw bytes decoded as UTF-8: the console code page would break every non-ASCII character.
        $ms = New-Object System.IO.MemoryStream
        [Console]::OpenStandardInput().CopyTo($ms)
        $raw = $Utf8.GetString($ms.ToArray())
        if ($raw.Length -gt 0 -and $raw[0] -eq [char]0xFEFF) { $raw = $raw.Substring(1) }
        if ($raw -and $raw.Trim()) { return ($raw | ConvertFrom-Json) }
    } catch {}
    return $null
}

function Get-ChatDir([string]$SessionId, [switch]$Create) {
    # Finds the chat folder by the id line in its session.yaml, so the folder can be renamed freely.
    if (-not $SessionId) { return $null }
    if (Test-Path $ChatsDir) {
        foreach ($d in Get-ChildItem $ChatsDir -Directory) {
            $sf = Join-Path $d.FullName 'session.yaml'
            if ((Test-Path $sf) -and (Select-String -LiteralPath $sf -SimpleMatch "id: $SessionId" -Quiet)) { return $d.FullName }
        }
    }
    if (-not $Create) { return $null }
    $short = $SessionId.Substring(0, [Math]::Min(8, $SessionId.Length))
    $dir = Join-Path $ChatsDir ((Get-Date).ToString('yyyy-MM-dd') + "-$short")
    New-Item -ItemType Directory -Force $dir | Out-Null
    return $dir
}

function Rename-ChatDir([string]$Dir, [string]$Title) {
    # Renames chats/<date>-<anything> to chats/<date>-<title>. Returns the new path.
    $leaf = Split-Path $Dir -Leaf
    $date = $leaf.Substring(0, 10)
    $target = Join-Path $ChatsDir "$date-$Title"
    if ($Dir -eq $target) { return $Dir }
    if (Test-Path $target) { $target = "$target-" + (Get-Random -Maximum 999) }
    Rename-Item -LiteralPath $Dir -NewName (Split-Path $target -Leaf)
    return $target
}

function Get-ContextTokens([string]$TranscriptPath) {
    # Current context size = input + cache read + cache write of the last assistant reply.
    if (-not $TranscriptPath -or -not (Test-Path -LiteralPath $TranscriptPath)) { return 0 }
    $fs = [System.IO.File]::Open($TranscriptPath, 'Open', 'Read', 'ReadWrite')
    try {
        $len = $fs.Length; $take = [Math]::Min($len, 400000)
        $fs.Seek($len - $take, 'Begin') | Out-Null
        $buf = New-Object byte[] $take
        [void]$fs.Read($buf, 0, $take)
    } finally { $fs.Close() }
    $lines = [System.Text.Encoding]::UTF8.GetString($buf) -split "`n"
    for ($i = $lines.Count - 1; $i -ge 0; $i--) {
        $l = $lines[$i]
        if ($l -notmatch '"type":"assistant"' -or $l -notmatch '"usage"') { continue }
        try { $e = $l | ConvertFrom-Json } catch { continue }
        $u = $e.message.usage
        if ($u) { return [int]$u.input_tokens + [int]$u.cache_read_input_tokens + [int]$u.cache_creation_input_tokens }
    }
    return 0
}

function Write-Text([string]$Path, [string]$Text) {
    [System.IO.File]::WriteAllText($Path, $Text, $Utf8)
}

function Add-JsonLine([string]$Path, $Object) {
    $line = ($Object | ConvertTo-Json -Compress -Depth 5) + "`n"
    [System.IO.File]::AppendAllText($Path, $line, $Utf8)
}

# --- Idle wrap-up helpers (idle-arm, idle-wait, idle-cancel) ---

function Test-Headless {
    # True inside the automatic idle wrap-up run. Chat hooks do nothing there, because the
    # forked run has its own session id and would otherwise make a new chat folder.
    return [bool]$env:IDLE_WRAPUP_RUNNING
}

function Read-JsonFile([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return $null }
    try { return ([System.IO.File]::ReadAllText($Path, [System.Text.Encoding]::UTF8) | ConvertFrom-Json) } catch { return $null }
}

function Get-IdleWaiter($ProcessId) {
    # Returns the process only if it is a live idle-wait.ps1, so a reused process id is never matched.
    if (-not $ProcessId) { return $null }
    $p = Get-CimInstance Win32_Process -Filter "ProcessId = $([int]$ProcessId)"
    if ($p -and $p.CommandLine -like '*idle-wait.ps1*') { return $p }
    return $null
}

function Stop-IdleWaiter([string]$Dir) {
    # Ends this chat's waiting process and deletes its timer. A wrap-up already running is not
    # touched: the waiter deletes the timer before it starts the run.
    $timer = Join-Path $Dir 'idle-timer.json'
    $t = Read-JsonFile $timer
    if ($t -and (Get-IdleWaiter $t.waiter_pid)) { Stop-Process -Id ([int]$t.waiter_pid) -Force }
    if (Test-Path -LiteralPath $timer) { Remove-Item -LiteralPath $timer -Force }
}

function Test-IdleLockStale([string]$Lock, [int]$StaleMinutes = 30) {
    # A lock is stale when it is unreadable or in the old format, older than StaleMinutes,
    # or its process is gone.
    if (-not (Test-Path -LiteralPath $Lock)) { return $false }
    $l = Read-JsonFile $Lock
    if (-not $l -or -not $l.pid -or -not $l.time) { return $true }
    if (((Get-Date) - [datetime]$l.time).TotalMinutes -gt $StaleMinutes) { return $true }
    return -not (Get-Process -Id ([int]$l.pid) -ErrorAction SilentlyContinue)
}

function Enter-IdleLock([string]$Dir, [int]$StaleMinutes = 30) {
    # Takes the wrap-up lock atomically (creating the file fails if it exists). A stale lock is
    # taken over once. Returns $true when this process holds the lock.
    $lock = Join-Path $Dir 'idle-wrap-up.lock'
    for ($i = 0; $i -lt 2; $i++) {
        try {
            $fs = [System.IO.File]::Open($lock, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
            try {
                $b = $Utf8.GetBytes(([ordered]@{ pid = $PID; time = (Get-Date).ToString('o') } | ConvertTo-Json -Compress))
                $fs.Write($b, 0, $b.Length)
            } finally { $fs.Close() }
            return $true
        } catch {
            if (-not (Test-IdleLockStale $lock $StaleMinutes)) { return $false }
            Remove-Item -LiteralPath $lock -Force
        }
    }
    return $false
}

# --- Records lock and chat sweep (records.ps1, records-guard, records-release, chat-start, idle-wait) ---
# One lock for the shared records (HANDOFF.md, decisions.jsonl, parked.jsonl, workspace.yaml), so two
# chats never write them at once. Same create-new method as Enter-IdleLock, held by a session id.

$RecordsLockStaleMinutes = 20
# Wrap-up's own last commands are logged just after it marks the chat wrapped; changes later than
# this count as new work.
$WrapGraceMinutes = 3
# Chats whose last change is before this time predate the wrapped field and are never listed as
# unwrapped. Set when the records lock went live.
$SweepSince = [datetime]'2026-10-16T06:24:56'

function Get-RecordsLockPath { return (Join-Path $ChatsDir '.records.lock') }

function Get-NowText { return (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss') }

function Get-HookSessionId($HookInput) {
    # The headless idle run has its own fork id; it acts for the chat that idle-wait.ps1 names.
    if ($env:IDLE_WRAPUP_SESSION) { return $env:IDLE_WRAPUP_SESSION }
    if ($HookInput -and $HookInput.session_id) { return [string]$HookInput.session_id }
    return $env:CLAUDE_CODE_SESSION_ID
}

function Get-RecordsLockHolder {
    # Returns the live holder {session_id, chat, time}, or $null when free or stale.
    $lock = Get-RecordsLockPath
    if (-not (Test-Path -LiteralPath $lock)) { return $null }
    $l = Read-JsonFile $lock
    if (-not $l -or -not $l.session_id -or -not $l.time) { return $null }
    if (((Get-Date) - [datetime]$l.time).TotalMinutes -gt $RecordsLockStaleMinutes) { return $null }
    return $l
}

function Test-RecordsLockStale {
    # Stale: its time is older than the stale limit. An unreadable lock may be one another chat is
    # writing this instant, so it counts as stale only when the file itself is that old.
    $lock = Get-RecordsLockPath
    if (-not (Test-Path -LiteralPath $lock)) { return $false }
    $l = Read-JsonFile $lock
    $time = if ($l -and $l.time) { [datetime]$l.time } else { (Get-Item -LiteralPath $lock).LastWriteTime }
    return (((Get-Date) - $time).TotalMinutes -gt $RecordsLockStaleMinutes)
}

function Enter-RecordsLock([string]$SessionId) {
    # Takes the lock, or refreshes it when this session already holds it. A stale or unreadable
    # lock is taken over. Returns $true when this session holds the lock.
    if (-not $SessionId) { return $false }
    $lock = Get-RecordsLockPath
    $dir = Get-ChatDir $SessionId
    $chat = if ($dir) { Split-Path $dir -Leaf } else { '' }
    $body = $Utf8.GetBytes(([ordered]@{ session_id = $SessionId; chat = $chat; time = (Get-Date).ToString('o') } | ConvertTo-Json -Compress))
    for ($i = 0; $i -lt 2; $i++) {
        $h = Get-RecordsLockHolder
        if ($h -and $h.session_id -eq $SessionId) {
            [System.IO.File]::WriteAllBytes($lock, $body)
            return $true
        }
        try {
            $fs = [System.IO.File]::Open($lock, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
            try { $fs.Write($body, 0, $body.Length) } finally { $fs.Close() }
            return $true
        } catch {
            if (-not (Test-RecordsLockStale)) { return $false }
            Remove-Item -LiteralPath $lock -Force -ErrorAction SilentlyContinue
        }
    }
    return $false
}

function Exit-RecordsLock([string]$SessionId) {
    # Frees the lock only when this session holds it. Returns $true when it was freed.
    $lock = Get-RecordsLockPath
    if (-not (Test-Path -LiteralPath $lock)) { return $false }
    $l = Read-JsonFile $lock
    if ($l -and $l.session_id -eq $SessionId) { Remove-Item -LiteralPath $lock -Force; return $true }
    return $false
}

function Test-RecordsLockHeld([string]$SessionId) {
    $h = Get-RecordsLockHolder
    return [bool]($h -and $SessionId -and $h.session_id -eq $SessionId)
}

function ConvertTo-Time($Value) {
    # First date and time inside a value (old idle wrap-ups wrote "idle wrap-up <time>"), or $null.
    if (-not $Value) { return $null }
    $m = [regex]::Match([string]$Value, '\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2}(\.\d+)?)?)?(Z|[+-]\d{2}:\d{2})?')
    if (-not $m.Success) { return $null }
    try { return [datetime]$m.Value } catch { return $null }
}

function Get-YamlValue([string]$Text, [string]$Key) {
    # Value of a top-level "key: value" line, without a trailing comment; $null when absent or empty.
    $m = [regex]::Match($Text, "(?m)^$([regex]::Escape($Key)):[ \t]*(.*?)[ \t]*(#.*)?\r?$")
    if (-not $m.Success) { return $null }
    $v = $m.Groups[1].Value.Trim().Trim('"', "'")
    if ($v -eq '' -or $v -eq '[]') { return $null }
    return $v
}

function Get-YamlBlock([string]$Text, [string]$Key) {
    # Items of a top-level key: its inline value, or the indented lines under it, without "- ".
    $lines = $Text -split "\r?\n"
    $out = New-Object System.Collections.Generic.List[string]
    for ($i = 0; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -notmatch "^$([regex]::Escape($Key)):(.*)$") { continue }
        $inline = ($Matches[1] -replace '\s+#.*$', '').Trim()
        if ($inline -and $inline -ne '[]' -and $inline -ne '|' -and $inline -ne '>') {
            $out.Add($inline.TrimStart('[').TrimEnd(']').Trim()); return $out
        }
        for ($j = $i + 1; $j -lt $lines.Count; $j++) {
            if ($lines[$j] -match '^\S') { break }
            $t = $lines[$j].Trim()
            if ($t) { $out.Add(($t -replace '^-\s+', '').Trim('"')) }
        }
        return $out
    }
    return $out
}

function Read-TextFile([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return '' }
    return [System.IO.File]::ReadAllText($Path, [System.Text.Encoding]::UTF8)
}

function Get-LastChangeTime([string]$Dir) {
    # Time of the last write this chat logged in changes.jsonl, or $null.
    $f = Join-Path $Dir 'changes.jsonl'
    if (-not (Test-Path -LiteralPath $f)) { return $null }
    $last = [System.IO.File]::ReadAllLines($f, [System.Text.Encoding]::UTF8) | Where-Object { $_.Trim() } | Select-Object -Last 1
    if (-not $last) { return $null }
    try { return (ConvertTo-Time ($last | ConvertFrom-Json).time) } catch { return (Get-Item -LiteralPath $f).LastWriteTime }
}

function Get-ChatInfo([string]$Dir, [string]$LogDir) {
    # Everything the sweep and the recent list need about one chat folder.
    $session = Read-TextFile (Join-Path $Dir 'session.yaml')
    $state = Read-TextFile (Join-Path $Dir 'state.yaml')
    $id = Get-YamlValue $session 'id'
    $lastChange = Get-LastChangeTime $Dir
    $wrapped = Get-YamlValue $session 'wrapped'
    $ended = Get-YamlValue $state 'ended'
    $activity = $lastChange
    if ($id -and $LogDir) {
        $log = Join-Path $LogDir ($id + '.jsonl')
        if (Test-Path -LiteralPath $log) {
            $t = (Get-Item -LiteralPath $log).LastWriteTime
            if (-not $activity -or $t -gt $activity) { $activity = $t }
        }
    }
    $started = Get-YamlValue $session 'started'
    $others = @(Get-ChildItem -LiteralPath $Dir -File -Force | Where-Object { $_.Name -notin @('session.yaml', 'state.yaml', 'reads.jsonl') })
    return [pscustomobject]@{
        dir = $Dir; name = (Split-Path $Dir -Leaf); id = $id
        scope = Get-YamlValue $session 'scope'
        started = $(if (ConvertTo-Time $started) { ConvertTo-Time $started } else { (Get-Item -LiteralPath $Dir).CreationTime })
        last_change = $lastChange; activity = $activity
        wrapped = ConvertTo-Time $wrapped
        ended = ConvertTo-Time $ended
        summary = @(Get-YamlBlock $state 'summary')
        next = @(Get-YamlBlock $state 'next')
        open_questions = @(Get-YamlBlock $state 'open_questions')
        empty = ($others.Count -eq 0 -and -not (Get-YamlValue $state 'step') -and -not (Get-YamlValue $session 'title'))
    }
}

function Get-AllChats([string]$LogDir) {
    if (-not (Test-Path $ChatsDir)) { return @() }
    return @(Get-ChildItem -LiteralPath $ChatsDir -Directory | Where-Object { $_.Name -match '^\d{4}-\d{2}-\d{2}-' } |
        ForEach-Object { Get-ChatInfo $_.FullName $LogDir })
}

function Test-ChatWrapped($c) {
    # True when the chat was wrapped up after its last logged change.
    return [bool]($c.wrapped -and (-not $c.last_change -or $c.wrapped.AddMinutes($WrapGraceMinutes) -ge $c.last_change))
}

function Get-UnwrappedChats($Chats, [string]$ExcludeSession, [int]$IdleMinutes = 60) {
    # Did work (logged a change), no wrap-up after the last change, quiet for IdleMinutes.
    $cut = (Get-Date).AddMinutes(-$IdleMinutes)
    return @($Chats | Where-Object {
        $_.id -ne $ExcludeSession -and $_.last_change -and $_.last_change -ge $SweepSince -and
        -not (Test-ChatWrapped $_) -and
        $_.activity -and $_.activity -lt $cut
    } | Sort-Object activity)
}

function Get-RecentChats($Chats, [string]$ExcludeSession, [int]$Days = 2, [int]$Max = 6) {
    # Wrapped chats ended in the last Days, newest first, by the clock time wrap-up wrote.
    $cut = (Get-Date).AddDays(-$Days)
    return @($Chats | Where-Object { $_.id -ne $ExcludeSession -and $_.ended -and $_.ended -ge $cut } |
        Sort-Object ended -Descending | Select-Object -First $Max)
}

function Move-EmptyChats($Chats, [string]$ExcludeSession, [int]$Days = 1) {
    # Blank folders older than Days move to archive/chats-empty/. Nothing is deleted. Returns the names.
    $cut = (Get-Date).AddDays(-$Days)
    $target = Join-Path $Workspace 'archive\chats-empty'
    $moved = @()
    foreach ($c in @($Chats | Where-Object { $_.empty -and $_.id -ne $ExcludeSession -and $_.started -lt $cut })) {
        if (-not (Test-Path $target)) { New-Item -ItemType Directory -Force $target | Out-Null }
        $dest = Join-Path $target $c.name
        if (Test-Path $dest) { $dest = "$dest-" + (Get-Random -Maximum 9999) }
        try { Move-Item -LiteralPath $c.dir -Destination $dest -ErrorAction Stop; $moved += $c.name } catch {}
    }
    return $moved
}

function Format-ChatLines($c) {
    # A few plain lines about one chat, for the start hook and /lets-continue.
    $when = if ($c.ended) { $c.ended.ToString('yyyy-MM-dd HH:mm') } elseif ($c.activity) { 'last active ' + $c.activity.ToString('yyyy-MM-dd HH:mm') } else { '' }
    $scope = if ($c.scope) { $c.scope } else { 'scope not set' }
    $out = @("- chats/$($c.name)/ ($scope, $when)")
    foreach ($s in $c.summary) { $out += "    $s" }
    if ($c.next.Count) { $out += '    next: ' + ($c.next -join '; ') }
    if ($c.open_questions.Count) { $out += '    open questions: ' + ($c.open_questions -join '; ') }
    return $out
}

# --- Orchestrator kit helpers (orchestrate.yaml, active agents, worker transcripts) ---

function Get-OrchestrateConfig([string]$Dir) {
    # Settings from <Dir>/orchestrate.yaml; "on" is true only for the line "orchestrate: on". Defaults fill gaps.
    $cfg = [ordered]@{ on = $false; task = $null; plan = $null; worker_warning_tokens = 120000; worker_block_tokens = 135000; orchestrator_tokens = 400000 }
    $text = Read-TextFile (Join-Path $Dir 'orchestrate.yaml')
    if (-not $text) { return $cfg }
    $cfg.on = [bool]($text -match '(?m)^orchestrate:[ \t]*on[ \t]*(#.*)?\r?$')
    $cfg.task = Get-YamlValue $text 'task'
    $cfg.plan = Get-YamlValue $text 'plan'
    foreach ($k in 'worker_warning_tokens', 'worker_block_tokens', 'orchestrator_tokens') {
        $v = Get-YamlValue $text $k
        $n = 0
        if ($v -and [int]::TryParse($v, [ref]$n)) { $cfg[$k] = $n }
    }
    return $cfg
}

function Use-AgentsMutex([string]$SessionId, [scriptblock]$Body) {
    # Runs the body while holding the named mutex for this session's agent list (waits 5 seconds, then runs anyway).
    $mutex = New-Object System.Threading.Mutex($false, "Local\workspace-agents-$SessionId")
    $held = $false
    try {
        try { $held = $mutex.WaitOne(5000) } catch [System.Threading.AbandonedMutexException] { $held = $true }
        & $Body
    } finally {
        if ($held) { try { $mutex.ReleaseMutex() } catch {} }
        $mutex.Dispose()
    }
}

function Test-TranscriptFinished([string]$Path, [int]$QuietSeconds = 30) {
    # True when a worker's transcript shows the worker has finished although no stop event was recorded: the file was last
    # written more than $QuietSeconds seconds ago and its last non-empty line is an assistant message that ended its turn:
    # stop_reason end_turn, or (no stop reason) content with a text block, no tool_use and not thinking only, with the file
    # quiet for 5 minutes. Any tool_use keeps the worker. Reads only the last 64 kilobytes. False on any doubt or error.
    try {
        $info = Get-Item -LiteralPath $Path -ErrorAction Stop
        if (((Get-Date) - $info.LastWriteTime).TotalSeconds -le $QuietSeconds) { return $false }
        $fs = [System.IO.File]::Open($Path, 'Open', 'Read', 'ReadWrite')
        try {
            $size = $fs.Length
            $take = [int][Math]::Min(65536, $size)
            if ($take -le 0) { return $false }
            [void]$fs.Seek($size - $take, [System.IO.SeekOrigin]::Begin)
            $buf = New-Object byte[] $take
            $read = 0
            while ($read -lt $take) {
                $n = $fs.Read($buf, $read, $take - $read)
                if ($n -le 0) { break }
                $read += $n
            }
        } finally { $fs.Close() }
        $text = (New-Object System.Text.UTF8Encoding $false).GetString($buf, 0, $read)
        $last = $null
        foreach ($line in ($text -split "`n")) { if ($line.Trim()) { $last = $line.Trim() } }
        if (-not $last) { return $false }
        $row = $last | ConvertFrom-Json
        $msg = $row.message
        if (-not $msg) { return $false }
        if ([string]$row.type -ne 'assistant' -and [string]$msg.role -ne 'assistant') { return $false }
        if ([string]$msg.stop_reason -eq 'end_turn') { return $true }
        if ([string]$msg.stop_reason -eq 'tool_use') { return $false }
        # No stop reason recorded (the line was written while the message was still streaming, or the field is null):
        # finished only when the content holds a text block, no tool_use, is not thinking only, and the file has been
        # quiet for 5 minutes. A thinking-only line or a text line seen 40 seconds after the write may still be followed
        # by a tool call, so it is kept.
        if (((Get-Date) - $info.LastWriteTime).TotalSeconds -le 300) { return $false }
        $content = @($msg.content)
        if ($content.Count -eq 0) { return $false }
        $hasText = $false
        foreach ($c in $content) {
            if ([string]$c.type -eq 'tool_use') { return $false }
            if ([string]$c.type -eq 'text') { $hasText = $true }
        }
        return $hasText
    } catch { return $false }
}

function Get-ActiveAgents([string]$Dir) {
    # Running workers from <Dir>/active-agents.json. Stale entries are left out (the file is not rewritten): older than
    # 6 hours; pending entries older than 2 minutes; entries with a transcript field whose file was last written more
    # than 20 minutes ago, or whose file is missing and which started more than 5 minutes ago; entries whose transcript
    # shows the worker finished (Test-TranscriptFinished) when the stop event never wrote its finished row. Never $null.
    $list = @()
    $file = Join-Path $Dir 'active-agents.json'
    $data = Read-JsonFile $file
    if ($null -eq $data -and (Test-Path -LiteralPath $file) -and (Read-TextFile $file).Trim() -notin @('', '[]')) {
        # A broken read: try once more after a short wait.
        Start-Sleep -Milliseconds 50
        $data = Read-JsonFile $file
    }
    if ($null -eq $data) { return ,@() }
    foreach ($a in @($data)) {
        if (-not $a -or -not $a.agent_id) { continue }
        $t = ConvertTo-Time $a.started
        if ($t -and ((Get-Date) - $t).TotalHours -gt 6) { continue }
        if ([string]$a.agent_id -like 'pending-*') {
            if (-not $t -or ((Get-Date) - $t).TotalMinutes -gt 2) { continue }
        }
        elseif ($a.transcript) {
            if (Test-Path -LiteralPath ([string]$a.transcript)) {
                if (((Get-Date) - (Get-Item -LiteralPath ([string]$a.transcript)).LastWriteTime).TotalMinutes -gt 20) { continue }
                if (Test-TranscriptFinished ([string]$a.transcript)) { continue }
            } elseif ($t -and ((Get-Date) - $t).TotalMinutes -gt 5) { continue }
        }
        $list += $a
    }
    return ,@($list)
}

function Set-ActiveAgents([string]$Dir, $Agents) {
    # Writes the worker list back as a JSON array, also for zero or one item.
    # The text goes to a temp file in the same folder first, then replaces the target, so a reader never sees a half-written file.
    $items = @($Agents)
    $json = if ($items.Count -eq 0) { '[]' } else { '[' + (($items | ForEach-Object { $_ | ConvertTo-Json -Compress -Depth 5 }) -join ',') + ']' }
    $target = Join-Path $Dir 'active-agents.json'
    $temp = Join-Path $Dir ('active-agents.' + [guid]::NewGuid().ToString('N').Substring(0, 8) + '.tmp')
    Write-Text $temp $json
    try {
        # Replace is atomic on NTFS: the target never goes missing. A first write has no target to replace, so it moves.
        if (Test-Path -LiteralPath $target) { [System.IO.File]::Replace($temp, $target, $null) } else { [System.IO.File]::Move($temp, $target) }
    } catch {
        Remove-Item -LiteralPath $temp -Force -ErrorAction SilentlyContinue
        Write-Text $target $json
    }
}

function Add-HookEvent([string]$Dir, $Row) {
    # Appends one JSON line to <Dir>/hook-events.jsonl, the shared log of hook denials, warnings and blocks.
    # The time is added when the row has none. Parallel hooks retry so no line is lost to a busy file.
    if (-not $Dir) { return }
    $r = [ordered]@{}
    if (-not $Row.Contains('time')) { $r['time'] = Get-NowText }
    foreach ($k in $Row.Keys) { $r[$k] = $Row[$k] }
    $line = ($r | ConvertTo-Json -Compress -Depth 5) + "`n"
    $path = Join-Path $Dir 'hook-events.jsonl'
    for ($i = 0; $i -lt 20; $i++) {
        try {
            $fs = [System.IO.File]::Open($path, 'Append', 'Write', 'None')
            try { $bytes = $Utf8.GetBytes($line); $fs.Write($bytes, 0, $bytes.Length) } finally { $fs.Close() }
            break
        } catch { Start-Sleep -Milliseconds 100 }
    }
}

function Get-WorkerTranscriptPath($HookInput) {
    # The worker's own transcript: the stop event gives it, otherwise it is built from the parent transcript folder.
    if (-not $HookInput) { return $null }
    if ($HookInput.agent_transcript_path) { return [string]$HookInput.agent_transcript_path }
    if (-not $HookInput.agent_id -or -not $HookInput.transcript_path -or -not $HookInput.session_id) { return $null }
    $folder = Split-Path ([string]$HookInput.transcript_path) -Parent
    return (Join-Path $folder "$($HookInput.session_id)\subagents\agent-$($HookInput.agent_id).jsonl")
}

function Get-PeakContextTokens([string]$TranscriptPath) {
    # Largest context size (input + cache read + cache write) over all assistant replies in a transcript; 0 if none.
    if (-not $TranscriptPath -or -not (Test-Path -LiteralPath $TranscriptPath)) { return 0 }
    $fs = [System.IO.File]::Open($TranscriptPath, 'Open', 'Read', 'ReadWrite')
    try {
        $buf = New-Object byte[] $fs.Length
        $got = 0
        while ($got -lt $buf.Length) { $r = $fs.Read($buf, $got, $buf.Length - $got); if ($r -le 0) { break }; $got += $r }
    } finally { $fs.Close() }
    $peak = 0
    foreach ($l in ($Utf8.GetString($buf) -split "`n")) {
        if ($l -notmatch '"type":"assistant"' -or $l -notmatch '"usage"') { continue }
        try { $e = $l | ConvertFrom-Json } catch { continue }
        $u = $e.message.usage
        if (-not $u) { continue }
        $n = [int]$u.input_tokens + [int]$u.cache_read_input_tokens + [int]$u.cache_creation_input_tokens
        if ($n -gt $peak) { $peak = $n }
    }
    return $peak
}

# --- Plan approval helpers (plan-approval.ps1, and the guard that reads the file) ---
# plan-approved is a small JSON file in the chat folder, written when Rahul approves a plan.

function Get-PlanApprovedPath([string]$Dir) {
    # One place that names the file, so writer and readers never disagree.
    return (Join-Path $Dir 'plan-approved')
}

function Get-PlanApproved([string]$Dir) {
    # The approval record, or $null when the file is missing or does not parse.
    return (Read-JsonFile (Get-PlanApprovedPath $Dir))
}

function Write-PlanApproved([string]$Dir, $Info) {
    # One line of JSON, UTF-8 without a byte order mark.
    Write-Text (Get-PlanApprovedPath $Dir) (($Info | ConvertTo-Json -Compress -Depth 5) + "`n")
}

function Remove-PlanApproved([string]$Dir) {
    # Deletes the approval when present; never throws, so a cleanup cannot break a hook.
    try { Remove-Item -LiteralPath (Get-PlanApprovedPath $Dir) -Force -ErrorAction SilentlyContinue } catch {}
}

# plan-pending is a small JSON file in the chat folder, written when a plan is submitted and waiting for Rahul to type plan approved.

function Get-PlanPendingPath([string]$Dir) {
    # One place that names the file, so writer and readers never disagree.
    return (Join-Path $Dir 'plan-pending')
}

function Get-PlanPending([string]$Dir) {
    # The waiting-plan record, or $null when the file is missing or does not parse.
    return (Read-JsonFile (Get-PlanPendingPath $Dir))
}

function Write-PlanPending([string]$Dir, $Info) {
    # One line of JSON, UTF-8 without a byte order mark.
    Write-Text (Get-PlanPendingPath $Dir) (($Info | ConvertTo-Json -Compress -Depth 5) + "`n")
}

function Remove-PlanPending([string]$Dir) {
    # Deletes the waiting-plan record when present; never throws, so a cleanup cannot break a hook.
    try { Remove-Item -LiteralPath (Get-PlanPendingPath $Dir) -Force -ErrorAction SilentlyContinue } catch {}
}

function Get-LastApprovedPlanFromTranscript([string]$TranscriptPath) {
    # The plan of the LAST ExitPlanMode call in the transcript when that call came back approved with plan text, else $null.
    # Used when Rahul types plan approved but plan-pending is missing, because Claude Code cancelled the PostToolUse hooks
    # (seen 2026-10-21 15:00:44 when slow hooks timed out). The typed words still approve; the transcript only names the plan.
    if (-not $TranscriptPath -or -not (Test-Path -LiteralPath $TranscriptPath)) { return $null }
    try { $lines = [System.IO.File]::ReadAllLines($TranscriptPath) } catch { return $null }
    $useId = $null
    $useLine = -1
    for ($i = $lines.Count - 1; $i -ge 0; $i--) {
        if (-not $lines[$i].Contains('"name":"ExitPlanMode"')) { continue }
        # The newest matching line must parse; skipping it could reach an older approved plan.
        try { $o = $lines[$i] | ConvertFrom-Json } catch { return $null }
        foreach ($c in @($o.message.content)) { if ($c.type -eq 'tool_use' -and $c.name -eq 'ExitPlanMode') { $useId = [string]$c.id } }
        if ($useId) { $useLine = $i; break }
    }
    if (-not $useId) { return $null }
    for ($i = $useLine + 1; $i -lt $lines.Count; $i++) {
        if (-not ($lines[$i].Contains($useId) -and $lines[$i].Contains('"tool_result"'))) { continue }
        try { $o = $lines[$i] | ConvertFrom-Json } catch { return $null }
        $r = @($o.message.content | Where-Object { $_.type -eq 'tool_result' })[0]
        if ($r.is_error) { return $null }
        $tur = $o.toolUseResult
        if (-not $tur -or $tur -is [string] -or $tur.isAgent -eq $true) { return $null }
        $plan = $tur.plan
        if ($plan -isnot [string] -or -not $plan.Trim()) { return $null }
        $sha = [System.Security.Cryptography.SHA256]::Create()
        $hash = ([System.BitConverter]::ToString($sha.ComputeHash($Utf8.GetBytes($plan))) -replace '-', '').ToLowerInvariant()
        $when = $null
        try { $when = ([datetime]::Parse([string]$o.timestamp, $null, [System.Globalization.DateTimeStyles]::RoundtripKind)).ToLocalTime() } catch {}
        return [pscustomobject]@{ time = $when; plan = $plan; plan_file = [string]$tur.filePath; plan_sha256 = $hash }
    }
    return $null
}

# --- Permission helpers (permission-words.ps1, and the guard that reads the file) ---
# permissions.json is a small JSON file in the chat folder, written from Rahul's own prompt and valid for one reply.

function Get-PermissionsPath([string]$Dir) {
    return (Join-Path $Dir 'permissions.json')
}

function Get-Permissions([string]$Dir) {
    # The permission record, or $null when the file is missing or does not parse.
    return (Read-JsonFile (Get-PermissionsPath $Dir))
}

function Write-Permissions([string]$Dir, $Info) {
    # One line of JSON, UTF-8 without a byte order mark.
    Write-Text (Get-PermissionsPath $Dir) (($Info | ConvertTo-Json -Compress -Depth 5) + "`n")
}

function Remove-Permissions([string]$Dir) {
    # Deletes the permission file when present; never throws, so a cleanup cannot break a hook.
    try { Remove-Item -LiteralPath (Get-PermissionsPath $Dir) -Force -ErrorAction SilentlyContinue } catch {}
}

function Get-PendingWarningsPath([string]$Dir) {
    # Warnings the close check left for the next prompt: a JSON array of strings.
    return (Join-Path $Dir 'pending-warnings.json')
}

function Get-GuardrailsPath {
    return (Join-Path $Workspace '.claude\harness\guardrails.json')
}

# --- Close check helpers (close-check.ps1) ---

function Add-PendingWarnings([string]$Dir, [string[]]$Lines) {
    # Adds plain sentences to pending-warnings.json without losing earlier ones; the same sentence is kept once.
    $all = New-Object System.Collections.Generic.List[string]
    $old = Read-JsonFile (Get-PendingWarningsPath $Dir)
    foreach ($o in @($old)) { if ($o -is [string] -and $o.Trim() -and -not $all.Contains($o)) { $all.Add($o) } }
    foreach ($l in @($Lines)) { if ($l -and $l.Trim() -and -not $all.Contains($l)) { $all.Add($l) } }
    $items = @($all | ForEach-Object { ConvertTo-Json -InputObject ([string]$_) -Compress })
    Write-Text (Get-PendingWarningsPath $Dir) ('[' + ($items -join ',') + "]`n")
}