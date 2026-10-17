# context-watch.ps1: Stop and UserPromptSubmit hook (DEC-034).
# Measures this chat's context size. From 150K: warns Rahul (Stop) and tells Claude (UserPromptSubmit)
# to run /wrap-up before /compact or /clear. Warns again every 25K above the threshold, and at 200K.

$ErrorActionPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

$Warn = 150000
$Hard = 200000
$Step = 25000

$in = Read-HookInput
if (-not $in) { exit 0 }
$ctx = Get-ContextTokens $in.transcript_path
if ($ctx -lt $Warn) { exit 0 }

$k = [int]($ctx / 1000)
if ($ctx -ge $Hard) {
    $msg = "CONTEXT ${k}K (over 200K). Every reply now re-sends ${k}K tokens. Run /wrap-up now, then /clear (new task) or /compact (same task)."
} else {
    $msg = "Context ${k}K (over 150K). Finish the current step, then run /wrap-up, then /clear or /compact."
}

if ($in.hook_event_name -eq 'Stop') {
    # Show Rahul once per 25K band, so it does not repeat after every reply.
    $dir = Get-ChatDir $in.session_id
    $band = [int][Math]::Floor($ctx / $Step)
    $mark = if ($dir) { Join-Path $dir 'context-warned.txt' } else { $null }
    $last = -1
    if ($mark -and (Test-Path $mark)) { $last = [int]([System.IO.File]::ReadAllText($mark).Trim()) }
    if ($band -gt $last) {
        if ($mark) { Write-Text $mark "$band" }
        [Console]::Out.Write((@{ systemMessage = $msg } | ConvertTo-Json -Compress))
    }
} else {
    # UserPromptSubmit: plain text is added to Claude's context.
    [Console]::Out.Write("[context-watch] $msg Tell Rahul before starting new work.")
}
exit 0
