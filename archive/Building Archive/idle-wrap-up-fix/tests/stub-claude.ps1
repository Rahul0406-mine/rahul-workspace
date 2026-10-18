# stub-claude.ps1: stands in for claude.exe in test-idle.ps1. Records how it was called, then
# behaves as set by IDLE_STUB_MODE: success, error (budget cap hit) or hang.

$call = [ordered]@{
    time = (Get-Date).ToString('o'); args = ($args -join ' '); cwd = (Get-Location).Path; argv = @($args)
    headless = [string]$env:IDLE_WRAPUP_RUNNING; mode = [string]$env:IDLE_STUB_MODE
}
if ($env:IDLE_STUB_LOG) {
    [System.IO.File]::AppendAllText($env:IDLE_STUB_LOG, (($call | ConvertTo-Json -Compress) + "`n"))
}

switch ($env:IDLE_STUB_MODE) {
    'error' {
        Write-Output '{"type":"result","subtype":"error_max_budget_usd","is_error":true,"result":"","total_cost_usd":2.01}'
        exit 1
    }
    'hang' {
        Start-Sleep -Seconds 120
        exit 0
    }
    default {
        Write-Output '{"type":"result","subtype":"success","is_error":false,"result":"Saved state.yaml (stub).","total_cost_usd":0.01}'
        exit 0
    }
}
