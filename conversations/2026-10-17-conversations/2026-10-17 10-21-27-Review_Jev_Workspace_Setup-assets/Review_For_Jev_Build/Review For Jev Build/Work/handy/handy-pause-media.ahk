; handy-pause-media.ahk: pause media while Handy records, resume it when Handy stops.
; Handy keeps its own Ctrl+Space (toggle) shortcut; the ~ prefix lets the key reach Handy
; unchanged, and this script only adds the pause and resume around it.
; Escape is Handy's cancel key: if a recording is open, it resumes media too.
; Media logic lives in media.ps1 (method copied from Handy pull request 1028).

#Requires AutoHotkey v2.0
#SingleInstance Force

global recording := false
global startedAt := 0
mediaScript := A_ScriptDir "\media.ps1"

RunMedia(action) {
    Run('powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "' mediaScript '" ' action, , "Hide")
}

~^Space:: {
    global recording, startedAt
    ; A recording longer than 15 minutes means the state drifted (Handy ignored a press); start fresh.
    if (recording && (A_TickCount - startedAt) > 15 * 60 * 1000)
        recording := false
    if (!recording) {
        recording := true
        startedAt := A_TickCount
        RunMedia("pause")
    } else {
        recording := false
        RunMedia("resume")
    }
}

~Escape:: {
    global recording
    if (recording) {
        recording := false
        RunMedia("resume")
    }
}
