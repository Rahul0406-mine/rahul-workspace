# test-worker-context-watch.ps1: checks the worker context watch in a sandbox workspace.
# Run: powershell -NoProfile -File Building/harness-v2/tests/old-guard/test-worker-context-watch.ps1 [-Target old|combined]
# Run placed: powershell -NoProfile -File tests/old-guard/test-worker-context-watch.ps1 [-Target old|combined]
#   old: every case runs subagent-context-watch.ps1.
#   combined: PreToolUse cases run guard-pre.ps1 (a block is a JSON deny, not exit 2); PostToolUse cases keep running subagent-context-watch.ps1.

param([ValidateSet('old', 'combined')][string]$Target = 'combined')

. (Join-Path $PSScriptRoot 'test-lib.ps1')
. (Join-Path $HarnessUnderTest 'hooks\chat-lib.ps1')

$sb = New-Sandbox
try {
    $postHook = Join-Path $sb.Hooks 'subagent-context-watch.ps1'
    $hook = Join-Path $sb.Hooks $(if ($Target -eq 'combined') { 'guard-pre.ps1' } else { 'subagent-context-watch.ps1' })
    $sid = $sb.SessionId
    $root = $sb.Root
    $enc = New-Object System.Text.UTF8Encoding $false
    $parentTranscript = Join-Path $root "proj\$sid.jsonl"
    $subDir = Join-Path $root "proj\$sid\subagents"
    New-Item -ItemType Directory -Force $subDir | Out-Null

    function Set-WorkerTokens([string]$AgentId, [int]$Tokens, [switch]$Keep) {
        # One assistant line whose usage sums to the wanted size. The saved projection state is cleared unless -Keep.
        if (-not $Keep) { Remove-Item -LiteralPath (Join-Path $sb.ChatDir "agent-context\$AgentId.json") -Force -ErrorAction SilentlyContinue }
        $line = '{"type":"assistant","message":{"usage":{"input_tokens":' + $Tokens + ',"cache_read_input_tokens":0,"cache_creation_input_tokens":0}}}' + "`n"
        [System.IO.File]::WriteAllText((Join-Path $subDir "agent-$AgentId.jsonl"), $line, $enc)
    }
    function New-Call([string]$Event, [string]$Tool, $ToolInput, [string]$AgentId = 'worker-1') {
        $c = @{ session_id = $sid; transcript_path = $parentTranscript; cwd = $root; hook_event_name = $Event; tool_name = $Tool; tool_input = $ToolInput }
        if ($AgentId) { $c.agent_id = $AgentId; $c.agent_type = 'executor' }
        return $c
    }
    function Test-Silent($R) { return ($R.ExitCode -eq 0 -and -not $R.Stdout.Trim() -and -not $R.Stderr.Trim()) }
    function Test-Warned($R) { return ($R.ExitCode -eq 0 -and $R.Stdout -match '"hookEventName":"PostToolUse"' -and $R.Stdout -match 'WORKSPACE CONTEXT WATCH: this worker is at \d+K of its \d+K limit') }
    function Test-Blocked($R) {
        if ($Target -eq 'combined') { return ((Test-Denied $R) -and $R.ExitCode -eq 0 -and (Get-DenyText $R) -match 'WORKSPACE CONTEXT WATCH: this worker is over its context limit') }
        return ($R.ExitCode -eq 2 -and $R.Stderr -match 'WORKSPACE CONTEXT WATCH: this worker is over its context limit')
    }
    function Get-HookFile($Call) { if ($Call.hook_event_name -eq 'PostToolUse') { return $postHook } else { return $hook } }
    function Invoke-Call($Call) { return (Invoke-Hook (Get-HookFile $Call) $Call) }

    $readInput = @{ file_path = (Join-Path $root 'Building\x\note.yaml') }

    # Main session call
    Set-WorkerTokens 'worker-1' 155000
    $r = Invoke-Call (New-Call 'PreToolUse' 'Read' $readInput '')
    Assert-True 'main session call passes' (Test-Silent $r)

    # Worker at 50K
    Set-WorkerTokens 'worker-1' 50000
    $r = Invoke-Call (New-Call 'PostToolUse' 'Read' $readInput)
    Assert-True 'worker at 50K PostToolUse passes' (Test-Silent $r)
    $r = Invoke-Call (New-Call 'PreToolUse' 'Read' $readInput)
    Assert-True 'worker at 50K PreToolUse passes' (Test-Silent $r)

    # Worker at 125K
    Set-WorkerTokens 'worker-1' 125000
    $r = Invoke-Call (New-Call 'PostToolUse' 'Read' $readInput)
    Assert-True 'worker at 125K PostToolUse gets the warning' (Test-Warned $r)
    Assert-True 'worker at 125K warning is valid JSON naming 125K' ((($r.Stdout | ConvertFrom-Json).hookSpecificOutput.additionalContext) -match 'at 125K of its 150K limit')
    $r = Invoke-Call (New-Call 'PreToolUse' 'Read' $readInput)
    Assert-True 'worker at 125K PreToolUse passes' (Test-Silent $r)

    # Worker at 155K
    Set-WorkerTokens 'worker-1' 155000
    $r = Invoke-Call (New-Call 'PreToolUse' 'Read' $readInput)
    Assert-True 'worker at 155K PreToolUse Read blocked with exit 2 and the message' (Test-Blocked $r)
    $r = Invoke-Call (New-Call 'PostToolUse' 'Read' $readInput)
    Assert-True 'worker at 155K PostToolUse gives no warning' (Test-Silent $r)
    $r = Invoke-Call (New-Call 'PreToolUse' 'Write' @{ file_path = (Join-Path $root 'Building\x\progress\04.yaml'); content = 'x' })
    Assert-True 'worker at 155K Write to progress/04.yaml allowed' (Test-Silent $r)
    $r = Invoke-Call (New-Call 'PreToolUse' 'Write' @{ file_path = ((Join-Path $root 'Building\x\progress\04.yaml') -replace '\\', '/'); content = 'x' })
    Assert-True 'worker at 155K Write to progress/04.yaml with forward slashes allowed' (Test-Silent $r)
    $r = Invoke-Call (New-Call 'PreToolUse' 'Edit' @{ file_path = (Join-Path $root 'Building\x\progress\04.yaml'); old_string = 'a'; new_string = 'b' })
    Assert-True 'worker at 155K Edit of progress/04.yaml allowed' (Test-Silent $r)
    $r = Invoke-Call (New-Call 'PreToolUse' 'Write' @{ file_path = (Join-Path $root 'Building\x\progress.yaml'); content = 'x' })
    Assert-True 'worker at 155K Write to progress.yaml allowed' (Test-Silent $r)
    $r = Invoke-Call (New-Call 'PreToolUse' 'Write' @{ file_path = (Join-Path $root 'Building\x\other.yaml'); content = 'x' })
    Assert-True 'worker at 155K Write to other.yaml blocked' (Test-Blocked $r)
    $r = Invoke-Call (New-Call 'PreToolUse' 'PowerShell' @{ command = 'Get-Date' })
    Assert-True 'worker at 155K PowerShell blocked' (Test-Blocked $r)

    # Limits from orchestrate.yaml
    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'orchestrate.yaml'), "orchestrate: on`nworker_warning_tokens: 1000`nworker_block_tokens: 2000`n", $enc)
    Set-WorkerTokens 'worker-1' 1500
    $r = Invoke-Call (New-Call 'PostToolUse' 'Read' $readInput)
    Assert-True 'configured limits: worker at 1500 warned' (Test-Warned $r)
    Set-WorkerTokens 'worker-1' 2500
    $r = Invoke-Call (New-Call 'PreToolUse' 'Read' $readInput)
    Assert-True 'configured limits: worker at 2500 blocked' (Test-Blocked $r)
    Remove-Item -LiteralPath (Join-Path $sb.ChatDir 'orchestrate.yaml') -Force

    # Projected context: several reads in one reply
    function Get-State([string]$AgentId) { return (Read-JsonFile (Join-Path $sb.ChatDir "agent-context\$AgentId.json")) }
    function New-ReadCall([string]$Event, [string]$Path, [string]$ToolId, $Response = $null) {
        $c = New-Call $Event 'Read' @{ file_path = $Path }
        $c.tool_use_id = $ToolId
        if ($null -ne $Response) { $c.tool_response = $Response }
        return $c
    }
    function Start-HookAsync($InputObject) {
        # Starts the hook without waiting, so two calls can run at the same time.
        $psi = New-Object System.Diagnostics.ProcessStartInfo
        $psi.FileName = 'powershell'
        $psi.Arguments = "-NoProfile -ExecutionPolicy Bypass -File `"$(Get-HookFile $InputObject)`""
        $psi.RedirectStandardInput = $true
        $psi.RedirectStandardOutput = $true
        $psi.RedirectStandardError = $true
        $psi.UseShellExecute = $false
        $psi.CreateNoWindow = $true
        $p = [System.Diagnostics.Process]::Start($psi)
        $bytes = $enc.GetBytes(($InputObject | ConvertTo-Json -Depth 8 -Compress))
        $p.StandardInput.BaseStream.Write($bytes, 0, $bytes.Length)
        $p.StandardInput.Close()
        return $p
    }

    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'orchestrate.yaml'), "orchestrate: on`ntask: x`nworker_warning_tokens: 30000`nworker_block_tokens: 40000`n", $enc)
    # Files of 390 lines of 99 characters (39000 bytes): about 9750 tokens each, so the sum stays just under the block for three calls.
    $big = @()
    for ($n = 1; $n -le 6; $n++) {
        $bf = Join-Path $root "big$n.txt"
        [System.IO.File]::WriteAllText($bf, ((('a' * 99) + "`n") * 390), $enc)
        $big += $bf
    }
    function New-PCall([string]$Event, [string]$Tool, $ToolInput, [string]$ToolId, $Response = $null) {
        $c = New-Call $Event $Tool $ToolInput 'worker-p'
        $c.tool_use_id = $ToolId
        if ($null -ne $Response) { $c.tool_response = $Response }
        return $c
    }
    Set-WorkerTokens 'worker-p' 10000
    $res = @()
    for ($n = 0; $n -lt 6; $n++) { $res += ,(Invoke-Call (New-PCall 'PreToolUse' 'Read' @{ file_path = $big[$n] } "call-$n")) }
    Assert-True 'six parallel reads: first three pass' ((Test-Silent $res[0]) -and (Test-Silent $res[1]) -and (Test-Silent $res[2]))
    Assert-True 'six parallel reads: fourth is blocked' (Test-Blocked $res[3])
    Assert-True 'six parallel reads: fifth and sixth are blocked' ((Test-Blocked $res[4]) -and (Test-Blocked $res[5]))
    Assert-True 'blocked read message names the projected size and the added size' (((Get-DenyText $res[3]) -match 'over its context limit \(4\dK of 40K\)') -and ((Get-DenyText $res[3]) -match 'This call would add about 9\.\dK\.'))
    $st = Get-State 'worker-p'
    Assert-True 'state file is written under agent-context in the chat folder' ($null -ne $st -and $st.base -eq 10000)
    Assert-True 'state file holds pending of three reads and three call estimates' ($st.pending -eq 29250 -and @($st.calls.PSObject.Properties).Count -eq 3)

    # PostToolUse corrects pending by the real response size
    $r = Invoke-Call (New-PCall 'PostToolUse' 'Read' @{ file_path = $big[0] } 'call-0' ('b' * 400))
    $st = Get-State 'worker-p'
    $real = [int](('b' * 400 | ConvertTo-Json -Compress).Length / 4)
    Assert-True 'PostToolUse swaps the estimate for the real response size' ($st.pending -eq (29250 - 9750 + $real) -and @($st.calls.PSObject.Properties).Count -eq 2)
    $r = Invoke-Call (New-PCall 'PreToolUse' 'Read' @{ file_path = $big[3] } 'call-3')
    Assert-True 'after the correction a new read passes again' (Test-Silent $r)

    # A new assistant reply with a larger usage resets pending
    Set-WorkerTokens 'worker-p' 20000 -Keep
    $r = Invoke-Call (New-PCall 'PreToolUse' 'Grep' @{ pattern = 'x' } 'call-g')
    $st = Get-State 'worker-p'
    Assert-True 'larger transcript usage resets pending to the new call only' ($st.base -eq 20000 -and $st.pending -eq 1500 -and @($st.calls.PSObject.Properties).Count -eq 1)

    # Warning from projected size
    Set-WorkerTokens 'worker-w' 25000
    $r = Invoke-Call (New-Call 'PreToolUse' 'Read' @{ file_path = $big[0] } 'worker-w')
    $r = Invoke-Call (New-Call 'PostToolUse' 'Read' @{ file_path = $big[0] } 'worker-w')
    Assert-True 'warning uses base plus pending (25K + 9.75K at 30K warning)' (Test-Warned $r)

    # Estimates of other tools
    Set-WorkerTokens 'worker-e' 1000
    $null = Invoke-Call (New-Call 'PreToolUse' 'Bash' @{ command = 'x' } 'worker-e')
    $null = Invoke-Call (New-Call 'PreToolUse' 'WebFetch' @{ url = 'x' } 'worker-e')
    $null = Invoke-Call (New-Call 'PreToolUse' 'Write' @{ file_path = (Join-Path $root 'Building\x\o.yaml'); content = ('c' * 4000) } 'worker-e')
    $null = Invoke-Call (New-Call 'PreToolUse' 'Other' @{} 'worker-e')
    $null = Invoke-Call (New-Call 'PreToolUse' 'Read' @{ file_path = $big[0]; limit = 100 } 'worker-e')
    Assert-True 'estimates: Bash 2000, WebFetch 6000, Write 1000, other 1000, Read with limit 100 lines = 2500' ((Get-State 'worker-e').pending -eq 12500)

    # Two calls at the same time both count
    Set-WorkerTokens 'worker-m' 1000
    $p1 = Start-HookAsync (New-Call 'PreToolUse' 'Bash' @{ command = 'a' } 'worker-m')
    $p2 = Start-HookAsync (New-Call 'PreToolUse' 'Bash' @{ command = 'b' } 'worker-m')
    $p1.WaitForExit(); $p2.WaitForExit()
    Assert-True 'two parallel PreToolUse calls both count' ((Get-State 'worker-m').pending -eq 4000)
    Remove-Item -LiteralPath (Join-Path $sb.ChatDir 'orchestrate.yaml') -Force
    # Missing transcript
    $r = Invoke-Call (New-Call 'PreToolUse' 'Read' $readInput 'worker-missing')
    Assert-True 'missing transcript passes' (Test-Silent $r)

    # Read estimates by file kind (a high block limit so the estimate is stored, not blocked)
    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'orchestrate.yaml'), "orchestrate: on`nworker_warning_tokens: 4000000`nworker_block_tokens: 5000000`n", $enc)
    function Get-ReadEstimate([string]$AgentId, $ToolInput) {
        Set-WorkerTokens $AgentId 1000
        $null = Invoke-Call (New-Call 'PreToolUse' 'Read' $ToolInput $AgentId)
        return (Get-State $AgentId).pending
    }
    $png = Join-Path $root 'pic.png'
    [System.IO.File]::WriteAllBytes($png, (New-Object byte[] 500000))
    Assert-True 'image Read estimates 2000' ((Get-ReadEstimate 'worker-img' @{ file_path = $png }) -eq 2000)
    $pdf = Join-Path $root 'doc.pdf'
    [System.IO.File]::WriteAllBytes($pdf, (New-Object byte[] 800000))
    Assert-True 'PDF Read with pages 1-3 estimates 9000' ((Get-ReadEstimate 'worker-pdf1' @{ file_path = $pdf; pages = '1-3' }) -eq 9000)
    Assert-True 'PDF Read with one page estimates 3000' ((Get-ReadEstimate 'worker-pdf2' @{ file_path = $pdf; pages = '2' }) -eq 3000)
    Assert-True 'PDF Read without pages estimates 20000' ((Get-ReadEstimate 'worker-pdf3' @{ file_path = $pdf }) -eq 20000)
    $longLine = 'x' * 2100
    $sbText = New-Object System.Text.StringBuilder
    for ($n = 0; $n -lt 5000; $n++) { [void]$sbText.Append($longLine).Append("`n") }
    $huge = Join-Path $root 'huge.txt'
    [System.IO.File]::WriteAllText($huge, $sbText.ToString(), $enc)
    Assert-True 'the test text file is about 10 MB' ((Get-Item -LiteralPath $huge).Length -gt 10000000)
    $est = Get-ReadEstimate 'worker-huge' @{ file_path = $huge }
    Assert-True '10 MB text file with long lines estimates at most 2000 lines of 2000 characters' ($est -gt 999000 -and $est -le 1000500)
    $est = Get-ReadEstimate 'worker-off' @{ file_path = $big[0]; offset = 381; limit = 5 }
    Assert-True 'Read with offset 381 and limit 5 estimates 5 lines' ($est -eq 125)
    Assert-True 'Read of a missing file estimates 1500' ((Get-ReadEstimate 'worker-gone' @{ file_path = (Join-Path $root 'no-such-file.txt') }) -eq 1500)
    Remove-Item -LiteralPath (Join-Path $sb.ChatDir 'orchestrate.yaml') -Force

    # Which chats are capped, and the block message by worker type
    function New-TypedCall([string]$Event, [string]$Tool, $ToolInput, [string]$AgentId, [string]$Type) {
        $c = New-Call $Event $Tool $ToolInput $AgentId
        $c.agent_type = $Type
        return $c
    }
    function Test-AnswerOnly($R) {
        $ok = if ($Target -eq 'combined') { (Test-Denied $R) -and $R.ExitCode -eq 0 } else { $R.ExitCode -eq 2 }
        $text = Get-DenyText $R
        return ($ok -and $text -match 'WORKSPACE CONTEXT WATCH: this worker is over its context limit \(\d+K of \d+K\)\. Stop now and return your final answer; end it with your progress \(done so far, next, open doubts\) because you cannot write files\.' -and $text -notmatch 'progress file')
    }
    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'orchestrate.yaml'), "orchestrate: on`nworker_warning_tokens: 120000`nworker_block_tokens: 135000`n", $enc)
    Set-WorkerTokens 'worker-r1' 140000
    $r = Invoke-Call (New-TypedCall 'PreToolUse' 'Read' $readInput 'worker-r1' 'reader')
    Assert-True 'orchestrated chat: reader at 140K with block 135K gets the answer-only message for a Read' (Test-AnswerOnly $r)
    $r = Invoke-Call (New-TypedCall 'PreToolUse' 'Write' @{ file_path = (Join-Path $root 'Building\x\progress\11.yaml'); content = 'x' } 'worker-r1' 'reader')
    if ($Target -eq 'combined') {
        # The route check runs before the context watch and already denies every write by a reader, so its message is the one shown.
        Assert-True 'orchestrated chat: reader at 140K is blocked even for a progress file write (the route check denies first)' ((Test-Denied $r) -and (Get-DenyText $r) -match 'The reader agent is read only')
    } else {
        Assert-True 'orchestrated chat: reader at 140K is blocked even for a progress file write' (Test-AnswerOnly $r)
    }
    foreach ($type in 'reviewer', 'Explore', 'Plan', 'feature-Explore-agent') {
        Set-WorkerTokens 'worker-r2' 140000
        $r = Invoke-Call (New-TypedCall 'PreToolUse' 'Grep' @{ pattern = 'x' } 'worker-r2' $type)
        Assert-True "orchestrated chat: $type at 140K gets the answer-only message" (Test-AnswerOnly $r)
    }
    Set-WorkerTokens 'worker-x1' 140000
    $r = Invoke-Call (New-TypedCall 'PreToolUse' 'Read' $readInput 'worker-x1' 'executor')
    Assert-True 'orchestrated chat: executor at 140K keeps the progress file message' ((Test-Blocked $r) -and (Get-DenyText $r) -match 'Write it now')
    Remove-Item -LiteralPath (Join-Path $sb.ChatDir 'orchestrate.yaml') -Force

    Set-WorkerTokens 'worker-r3' 140000
    $r = Invoke-Call (New-TypedCall 'PreToolUse' 'Read' $readInput 'worker-r3' 'reader')
    Assert-True 'no orchestrate.yaml: reader at 140K passes (block 150K)' (Test-Silent $r)
    Set-WorkerTokens 'worker-r3' 151000
    $r = Invoke-Call (New-TypedCall 'PreToolUse' 'Read' $readInput 'worker-r3' 'reader')
    Assert-True 'no orchestrate.yaml: reader at 151K is blocked with the answer-only message' (Test-AnswerOnly $r)
    [System.IO.File]::WriteAllText((Join-Path $sb.ChatDir 'orchestrate.yaml'), "orchestrate: off`nworker_block_tokens: 1000`n", $enc)
    Set-WorkerTokens 'worker-r4' 140000
    $r = Invoke-Call (New-TypedCall 'PreToolUse' 'Read' $readInput 'worker-r4' 'executor')
    Assert-True 'orchestrate.yaml off: executor at 140K passes (block 150K, file limits ignored)' (Test-Silent $r)
    Remove-Item -LiteralPath (Join-Path $sb.ChatDir 'orchestrate.yaml') -Force

    # Shared log rows for warnings and blocks
    $events = Join-Path $sb.ChatDir 'hook-events.jsonl'
    $rows = @([System.IO.File]::ReadAllLines($events) | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json })
    $blockRow = $rows | Where-Object { $_.event -eq 'block' -and $_.agent_id -eq 'worker-r3' } | Select-Object -Last 1
    Assert-True 'hook-events.jsonl has a row for a block' ($blockRow -and $blockRow.hook -eq 'subagent-context-watch' -and $blockRow.agent_type -eq 'reader' -and $blockRow.size -ge 151000 -and $blockRow.limit -eq 150000 -and $blockRow.time)
    $warnRow = $rows | Where-Object { $_.event -eq 'warning' } | Select-Object -First 1
    Assert-True 'hook-events.jsonl has a row for a warning' ($warnRow -and $warnRow.hook -eq 'subagent-context-watch' -and $warnRow.agent_id -and $warnRow.agent_type -and $warnRow.size -ge 120000 -and $warnRow.limit -eq 120000)

    # Broken input
    $r = Invoke-Hook $hook 'not json {'
    Assert-True 'broken input exits 0' ($r.ExitCode -eq 0)

    # Timing of main session calls (information only)
    $call = New-Call 'PreToolUse' 'Read' $readInput ''
    $total = 0
    for ($i = 0; $i -lt 10; $i++) {
        $t = [System.Diagnostics.Stopwatch]::StartNew()
        [void](Invoke-Call $call)
        $t.Stop()
        $total += $t.Elapsed.TotalMilliseconds
    }
    Write-Output ('INFO average time of 10 main session calls: ' + [int]($total / 10) + ' ms')
} finally {
    Remove-Sandbox $sb
}
Show-Summary
