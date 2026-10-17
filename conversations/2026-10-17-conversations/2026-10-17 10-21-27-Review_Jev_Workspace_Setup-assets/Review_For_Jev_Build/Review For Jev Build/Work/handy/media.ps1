# media.ps1: pause everything that is playing when Handy starts recording, resume it when Handy stops.
# Method from Handy pull request 1028 (src-tauri/src/media_control_windows.rs), widened from one
# session to all: pause every playing Windows media session and remember each app id; on resume,
# resume each remembered session only if it is not already playing and still supports play.
# Nothing playing at pause time means nothing resumes. Every call logs the state of every session.
#
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File media.ps1 pause|resume

param([Parameter(Mandatory)][ValidateSet('pause', 'resume')][string]$Action)

$ErrorActionPreference = 'Stop'
$stateFile = Join-Path $env:TEMP 'handy-paused-media.txt'
$logFile = Join-Path $PSScriptRoot 'media.log'

function Write-Log([string]$msg) {
    try { Add-Content -Path $logFile -Value ("{0} {1} {2}" -f (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss'), $Action, $msg) } catch {}
}

Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
} | Select-Object -First 1

function Await($operation, [type]$resultType) {
    $task = $asTaskGeneric.MakeGenericMethod($resultType).Invoke($null, @($operation))
    $task.Wait(2000) | Out-Null
    $task.Result
}

[Windows.Media.Control.GlobalSystemMediaTransportControlsSessionManager, Windows.Media.Control, ContentType = WindowsRuntime] | Out-Null
$playing = [Windows.Media.Control.GlobalSystemMediaTransportControlsSessionPlaybackStatus]::Playing

try {
    $manager = Await ([Windows.Media.Control.GlobalSystemMediaTransportControlsSessionManager]::RequestAsync()) ([Windows.Media.Control.GlobalSystemMediaTransportControlsSessionManager])
    $sessions = @($manager.GetSessions())

    $current = $manager.GetCurrentSession()
    $seen = ($sessions | ForEach-Object { "$($_.SourceAppUserModelId)=$($_.GetPlaybackInfo().PlaybackStatus)" }) -join ', '
    Write-Log ("sessions: [{0}] current: {1}" -f $seen, $(if ($current) { $current.SourceAppUserModelId } else { 'none' }))

    if ($Action -eq 'pause') {
        Remove-Item $stateFile -ErrorAction SilentlyContinue
        $paused = @()
        foreach ($session in $sessions) {
            $info = $session.GetPlaybackInfo()
            if ($info.PlaybackStatus -ne $playing) { continue }
            if (-not $info.Controls.IsPauseEnabled) { Write-Log "$($session.SourceAppUserModelId) cannot pause"; continue }
            if (Await ($session.TryPauseAsync()) ([bool])) {
                $paused += $session.SourceAppUserModelId
                Write-Log "paused $($session.SourceAppUserModelId)"
            } else {
                Write-Log "pause refused by $($session.SourceAppUserModelId)"
            }
        }
        if ($paused.Count -gt 0) { Set-Content -Path $stateFile -Value $paused -Encoding utf8 }
        else { Write-Log 'nothing playing' }
    }
    else {
        if (-not (Test-Path $stateFile)) { Write-Log 'nothing to resume'; exit 0 }
        $appIds = @(Get-Content $stateFile | ForEach-Object { $_.Trim() } | Where-Object { $_ })
        Remove-Item $stateFile -ErrorAction SilentlyContinue
        foreach ($appId in $appIds) {
            $session = $sessions | Where-Object { $_.SourceAppUserModelId -eq $appId } | Select-Object -First 1
            if (-not $session) { Write-Log "$appId gone"; continue }
            $info = $session.GetPlaybackInfo()
            if ($info.PlaybackStatus -eq $playing) { Write-Log "$appId already playing"; continue }
            if (-not $info.Controls.IsPlayEnabled) { Write-Log "$appId cannot play"; continue }
            $ok = Await ($session.TryPlayAsync()) ([bool])
            Write-Log ("resumed {0}: {1}" -f $appId, $ok)
        }
    }
}
catch {
    Write-Log "error: $($_.Exception.Message)"
    exit 1
}
