# test-lib.ps1: shared helpers for the orchestrator kit hook tests.
# Dot-source it: . (Join-Path $PSScriptRoot 'test-lib.ps1')
# It dot-sources ..\test-paths.ps1, so the caller also gets WorkspaceRoot, HarnessUnderTest, LiveHooks and TestingBuild.
. (Join-Path $PSScriptRoot '..\test-paths.ps1')

$script:TestPass = 0
$script:TestFail = 0
$script:TestSessionId = 'sandbox-session-0001'

function New-Sandbox {
    # A temp workspace with copies of the kit hooks, one chat folder and the four empty record files.
    $root = Join-Path $env:TEMP ('kit-sandbox-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
    $hooks = Join-Path $root '.claude\hooks'
    New-Item -ItemType Directory -Force $hooks | Out-Null
    # Live hooks first, then (only when the build is under test) the built hooks over them, then the rule data of the harness under test.
    $sources = if ($TestingBuild) { @($LiveHooks, (Join-Path $HarnessUnderTest 'hooks')) } else { @($LiveHooks) }
    foreach ($source in $sources) {
        foreach ($f in Get-ChildItem -LiteralPath $source -Filter '*.ps1') { Copy-Item -LiteralPath $f.FullName -Destination $hooks -Force }
    }
    $harness = Join-Path $root '.claude\harness'
    New-Item -ItemType Directory -Force $harness | Out-Null
    Copy-Item -LiteralPath (Join-Path $HarnessUnderTest 'harness\guardrails.json') -Destination $harness -Force
    $chat = Join-Path $root ('chats\' + (Get-Date).ToString('yyyy-MM-dd') + '-sandbox')
    New-Item -ItemType Directory -Force $chat | Out-Null
    $enc = New-Object System.Text.UTF8Encoding $false
    [System.IO.File]::WriteAllText((Join-Path $chat 'session.yaml'), "id: $script:TestSessionId`n", $enc)
    foreach ($r in 'HANDOFF.md', 'decisions.jsonl', 'parked.jsonl', 'workspace.yaml') {
        [System.IO.File]::WriteAllText((Join-Path $root $r), '', $enc)
    }
    New-Item -ItemType Directory -Force (Join-Path $root 'Building') | Out-Null
    return [pscustomobject]@{ Root = $root; Hooks = $hooks; ChatDir = $chat; SessionId = $script:TestSessionId }
}

function Set-PlanApproved($Sandbox) {
    # The plan-approved file of the sandbox chat, as the rule "Plan approved before building" (guardrail-matrix.yaml, GUARD-15) needs for a write into Building/.
    $enc = New-Object System.Text.UTF8Encoding $false
    [System.IO.File]::WriteAllText((Join-Path $Sandbox.ChatDir 'plan-approved'), "{`"plan`":`"sandbox`",`"approved_by`":`"Rahul typed plan approved`"}`n", $enc)
}

function Invoke-Hook([string]$HookFile, $InputObject) {
    # Runs a hook in a child powershell with the input as UTF-8 JSON bytes on stdin.
    # A string input is sent as is (for broken JSON cases). Returns exit code, stdout and stderr.
    $json = if ($InputObject -is [string]) { $InputObject } else { $InputObject | ConvertTo-Json -Depth 8 -Compress }
    $tmp = Join-Path $env:TEMP ('hook-input-' + [guid]::NewGuid().ToString('N') + '.json')
    $bytes = (New-Object System.Text.UTF8Encoding $false).GetBytes($json)
    [System.IO.File]::WriteAllBytes($tmp, $bytes)
    try {
        $psi = New-Object System.Diagnostics.ProcessStartInfo
        $psi.FileName = 'powershell'
        $psi.Arguments = "-NoProfile -ExecutionPolicy Bypass -File `"$HookFile`""
        $psi.RedirectStandardInput = $true
        $psi.RedirectStandardOutput = $true
        $psi.RedirectStandardError = $true
        $psi.UseShellExecute = $false
        $psi.CreateNoWindow = $true
        $p = [System.Diagnostics.Process]::Start($psi)
        $outTask = $p.StandardOutput.ReadToEndAsync()
        $errTask = $p.StandardError.ReadToEndAsync()
        $stdin = $p.StandardInput.BaseStream
        $data = [System.IO.File]::ReadAllBytes($tmp)
        $stdin.Write($data, 0, $data.Length)
        $stdin.Close()
        $p.WaitForExit()
        return [pscustomobject]@{ ExitCode = $p.ExitCode; Stdout = $outTask.Result; Stderr = $errTask.Result }
    } finally {
        Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
    }
}

function Assert-True([string]$Name, [bool]$Condition) {
    if ($Condition) { $script:TestPass++; Write-Output "PASS $Name" } else { $script:TestFail++; Write-Output "FAIL $Name" }
}

function Test-Denied($Result) {
    # A deny is exit code 2, or exit code 0 with a JSON deny on stdout.
    if ($Result.ExitCode -eq 2) { return $true }
    return ($Result.ExitCode -eq 0 -and $Result.Stdout -match '"hookSpecificOutput"' -and $Result.Stdout -match '"permissionDecision"\s*:\s*"deny"')
}

function Get-DenyText($Result) {
    # The text a deny tells Claude: the reason inside a JSON deny, plus anything on stderr.
    $text = [string]$Result.Stderr
    try {
        $o = $Result.Stdout | ConvertFrom-Json
        if ($o.hookSpecificOutput.permissionDecisionReason) { $text += ' ' + $o.hookSpecificOutput.permissionDecisionReason }
    } catch {}
    return $text
}

function Show-Summary {
    Write-Output "$script:TestPass PASS, $script:TestFail FAIL"
}

function Remove-Sandbox($Sandbox) {
    if ($Sandbox -and $Sandbox.Root -and (Test-Path -LiteralPath $Sandbox.Root)) {
        Remove-Item -LiteralPath $Sandbox.Root -Recurse -Force -ErrorAction SilentlyContinue
    }
}
