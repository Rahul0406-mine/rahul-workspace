# statusline.ps1: status line (DEC-034). Shows context size, chat duration and chat title.

$ErrorActionPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
. (Join-Path $PSScriptRoot 'chat-lib.ps1')

$in = Read-HookInput
if (-not $in) { exit 0 }
$ctx = Get-ContextTokens $in.transcript_path
$k = [int]($ctx / 1000)
$flag = if ($ctx -ge 200000) { ' !! wrap-up now' } elseif ($ctx -ge 150000) { ' ! wrap-up soon' } else { '' }

$title = 'untitled'; $dur = ''
$dir = Get-ChatDir $in.session_id
if ($dir) {
    $sf = Join-Path $dir 'session.yaml'
    $t = Select-String -LiteralPath $sf -Pattern '^title:\s*([^\s#]+)' | Select-Object -First 1
    if ($t) { $title = $t.Matches[0].Groups[1].Value }
    $s = Select-String -LiteralPath $sf -Pattern '^started:\s*(\S+)' | Select-Object -First 1
    if ($s) {
        $d = (Get-Date) - [datetime]::Parse($s.Matches[0].Groups[1].Value)
        $dur = ' | {0}h{1:00}m' -f [int][Math]::Floor($d.TotalHours), $d.Minutes
    }
}
[Console]::Out.Write("ctx ${k}K$flag$dur | $title")
