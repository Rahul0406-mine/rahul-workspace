// Hook entry for the Jev shadow trial (DEC-120). Registered as a background (async) command hook on
// SessionStart, UserPromptSubmit, PreToolUse, PostToolUse and Stop in user settings.
// It only queues the event and makes sure the worker runs. It prints nothing and always exits 0,
// so it can never change what Claude Code does.
import { spawn } from "node:child_process"
import { appendFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath } from "node:url"
import { DATA, isOff, localTime, noteError, withLock } from "./jevlog.mjs"

const HERE = dirname(fileURLToPath(import.meta.url))
const QUEUE = join(DATA, "queue.jsonl")
const QUEUE_LOCK = join(DATA, "queue.lock")
const WORKER_PID = join(DATA, "worker.pid")
const WORKER_STALE_MS = 60_000
// pythonw.exe has no console, so starting the worker never opens a terminal window.
const PYTHON = process.env.JEV_SHADOW_PYTHON || "E:/Workspace/repos/foreman/.venv/Scripts/pythonw.exe"
const RESPONSE_CAP = 20_000

function workerAlive() {
  try {
    return Date.now() - statSync(WORKER_PID).mtimeMs < WORKER_STALE_MS
  } catch {
    return false
  }
}

function startWorker() {
  if (!existsSync(PYTHON)) {
    noteError(`python not found: ${PYTHON}`)
    return
  }
  const child = spawn(PYTHON, [join(HERE, "worker.py")], {
    cwd: DATA,
    detached: true,
    stdio: "ignore",
    windowsHide: true,
    env: { ...process.env, JEV_SHADOW_CHILD: "1", PYTHONIOENCODING: "utf-8" },
  })
  child.on("error", (error) => noteError(`worker start failed: ${error.message}`))
  child.unref()
}

function main() {
  if (isOff() || process.env.JEV_SHADOW_CHILD === "1") return
  let payload
  try {
    payload = JSON.parse(readFileSync(0, "utf8"))
  } catch {
    return
  }
  if (!payload || typeof payload !== "object") return
  if (typeof payload.tool_response === "string" && payload.tool_response.length > RESPONSE_CAP) {
    payload.tool_response = payload.tool_response.slice(0, RESPONSE_CAP)
  } else if (payload.tool_response && typeof payload.tool_response === "object") {
    const text = JSON.stringify(payload.tool_response)
    if (text.length > RESPONSE_CAP) payload.tool_response = text.slice(0, RESPONSE_CAP)
  }
  mkdirSync(DATA, { recursive: true })
  const line = JSON.stringify({ received: localTime(), received_ms: Date.now(), payload }) + "\n"
  withLock(QUEUE_LOCK, () => appendFileSync(QUEUE, line))
  if (!workerAlive()) startWorker()
}

try {
  main()
} catch (error) {
  noteError(`enqueue failed: ${error.message}`)
}
process.exitCode = 0
