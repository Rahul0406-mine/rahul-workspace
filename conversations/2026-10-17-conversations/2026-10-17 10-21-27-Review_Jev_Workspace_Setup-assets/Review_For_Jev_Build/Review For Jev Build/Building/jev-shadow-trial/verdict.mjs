// Verdict hook for the Jev shadow trial (DEC-120). Registered in line (not in the background) on Stop.
// If this session has log lines where a tool would have acted and Claude has not judged them yet,
// it asks Claude, once per line, to judge up to MAX_LINES of them before stopping.
// Never loops: it stays quiet when stop_hook_active is set, and a line is never shown twice.
import { closeSync, existsSync, openSync, readFileSync, readSync, statSync, writeFileSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath } from "node:url"
import { ACTING, DATA, LOG, isOff, noteError } from "./jevlog.mjs"

const HERE = dirname(fileURLToPath(import.meta.url))
const SHOWN = join(DATA, "verdict-shown.json")
const PYTHON = process.env.JEV_SHADOW_PYTHON || "E:/Workspace/repos/foreman/.venv/Scripts/python.exe"
const MAX_LINES = 5
const TAIL_BYTES = 4 * 1024 * 1024
const KEEP_SHOWN = 5000

function tailRows() {
  if (!existsSync(LOG)) return []
  const size = statSync(LOG).size
  const start = Math.max(0, size - TAIL_BYTES)
  const buffer = Buffer.alloc(size - start)
  const fd = openSync(LOG, "r")
  try { readSync(fd, buffer, 0, buffer.length, start) } finally { closeSync(fd) }
  const lines = buffer.toString("utf8").split("\n")
  if (start > 0) lines.shift()
  const rows = []
  for (const line of lines) {
    if (!line.trim()) continue
    try { rows.push(JSON.parse(line)) } catch {}
  }
  return rows
}

function topAnswers(answers) {
  if (!answers || typeof answers !== "object") return ""
  const parts = []
  for (const [key, value] of Object.entries(answers)) {
    if (typeof value === "number") parts.push([key, value])
    else if (value && typeof value === "object" && typeof value.noul === "number") parts.push([key, value.noul])
    else if (value && typeof value === "object" && value.choice) parts.push([`${key}=${value.choice}`, value.confidence ?? 0])
  }
  return parts.sort((a, b) => b[1] - a[1]).slice(0, 3).map(([k, v]) => `${k} ${Number(v).toFixed(2)}`).join(", ")
}

function describe(row) {
  const where = [row.tool, row.decision_type, row.event, row.tool_name].filter(Boolean).join(" ")
  const would = [row.would_do, row.would_value].filter(Boolean).join(" ")
  const say = String(row.would_say ?? "").replace(/\s+/g, " ").slice(0, 160)
  const context = String(row.prompt ?? row.state?.work ?? "").replace(/\s+/g, " ").slice(0, 120)
  return `- ${row.id} | ${where} | would ${would}${say ? `: "${say}"` : ""} | Jev: ${topAnswers(row.answers)}${context ? ` | prompt: "${context}"` : ""}`
}

function main() {
  if (isOff() || process.env.JEV_SHADOW_CHILD === "1") return
  let input
  try { input = JSON.parse(readFileSync(0, "utf8")) } catch { return }
  if (!input || input.stop_hook_active) return
  const session = input.session_id
  if (!session) return
  let shown = {}
  try { shown = JSON.parse(readFileSync(SHOWN, "utf8")) } catch {}
  const pending = tailRows().filter(
    (row) => row.session_id === session && ACTING.has(row.would_do) && !row.claude_verdict && !shown[row.id],
  )
  if (pending.length === 0) return
  const batch = pending.slice(-MAX_LINES)
  const now = Date.now()
  for (const row of batch) shown[row.id] = now
  const kept = Object.entries(shown).sort((a, b) => b[1] - a[1]).slice(0, KEEP_SHOWN)
  writeFileSync(SHOWN, JSON.stringify(Object.fromEntries(kept)))
  const command = `"${PYTHON}" "${join(HERE, "jev_log.py")}" verdict <id> agree|disagree "<what you would do instead, or the same>" "<one line why>"`
  const reason = [
    `Jev shadow trial: ${batch.length} Jev call(s) in this session where a tool would have acted. Nothing was applied.`,
    "Judge each one in one short command, then stop. Do not redo or change your earlier work, and do not mention this in your reply unless asked.",
    `Command: ${command}`,
    ...batch.map(describe),
    pending.length > batch.length ? `(${pending.length - batch.length} older ones wait for a later turn)` : "",
  ].filter(Boolean).join("\n")
  process.stdout.write(JSON.stringify({ decision: "block", reason }) + "\n")
}

try {
  main()
} catch (error) {
  noteError(`verdict hook failed: ${error.message}`)
}
process.exitCode = 0
