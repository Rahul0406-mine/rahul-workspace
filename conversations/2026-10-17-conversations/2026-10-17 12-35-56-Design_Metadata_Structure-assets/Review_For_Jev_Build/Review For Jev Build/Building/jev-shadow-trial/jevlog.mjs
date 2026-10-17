// Shared log for the Jev shadow trial (DEC-120), Node half. Must match jev_log.py:
// same file, same lock file, same redaction, same field cap, same rotation.
import { appendFileSync, closeSync, existsSync, mkdirSync, openSync, readFileSync, renameSync, statSync, unlinkSync, writeSync } from "node:fs"
import { homedir } from "node:os"
import { join } from "node:path"
import { randomBytes } from "node:crypto"

export const BASE = process.env.JEV_SHADOW_BASE || join(homedir(), ".foreman")
export const LOG = join(BASE, "jev-calls.jsonl")
export const LOCK = join(BASE, "jev-calls.lock")
export const DATA = join(BASE, "shadow-data")
export const OFF = join(DATA, "OFF")
export const ACTING = new Set(["inject", "block", "steer", "halt", "deny_skill", "pick_skill", "pick_subagent", "pick_tier"])
const FIELD_CAP = 4000
const ROTATE_BYTES = 50 * 1024 * 1024
const LOCK_STALE_MS = 10_000
const LOCK_WAIT_MS = 15_000

const PATTERNS = [
  /apik[A-Za-z0-9_\-]{20,}/g,
  /sk-[A-Za-z0-9_\-]{16,}/g,
  /gh[pousr]_[A-Za-z0-9]{20,}/g,
  /github_pat_[A-Za-z0-9_]{20,}/g,
  /AKIA[0-9A-Z]{16}/g,
  /bearer\s+[A-Za-z0-9._\-]{12,}/gi,
]
const NAMED = /((?:api[_-]?key|access[_-]?token|secret|password|passwd|token)["']?\s*[:=]\s*["']?)[^\s"',}]{8,}/gi

function secretValues() {
  const values = new Set()
  for (const [name, value] of Object.entries(process.env)) {
    if (value && value.length >= 12 && /KEY|TOKEN|SECRET|PASSWORD/i.test(name)) values.add(value)
  }
  return [...values].sort((a, b) => b.length - a.length)
}

export function redactText(text) {
  for (const value of secretValues()) text = text.split(value).join("[redacted]")
  for (const pattern of PATTERNS) text = text.replace(pattern, "[redacted]")
  return text.replace(NAMED, (_m, name) => `${name}[redacted]`)
}

export function clean(value, cap = FIELD_CAP) {
  if (typeof value === "string") {
    const text = redactText(value)
    return text.length > cap ? `${text.slice(0, cap)} [cut ${text.length - cap} chars]` : text
  }
  if (Array.isArray(value)) return value.map((item) => clean(item, cap))
  if (value && typeof value === "object") {
    const out = {}
    for (const [key, item] of Object.entries(value)) out[key] = clean(item, cap)
    return out
  }
  if (value === undefined) return null
  return value
}

export function newId() {
  const d = new Date()
  const pad = (n) => String(n).padStart(2, "0")
  return `j${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}${randomBytes(3).toString("hex")}`
}

export function localTime() {
  const d = new Date()
  const pad = (n) => String(n).padStart(2, "0")
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`
}

function sleep(ms) {
  Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms)
}

export function withLock(path, fn) {
  mkdirSync(join(path, ".."), { recursive: true })
  const deadline = Date.now() + LOCK_WAIT_MS
  for (;;) {
    try {
      const fd = openSync(path, "wx")
      writeSync(fd, `${process.pid} ${Date.now() / 1000}`)
      closeSync(fd)
      break
    } catch (error) {
      if (error.code !== "EEXIST") throw error
      try {
        if (Date.now() - statSync(path).mtimeMs > LOCK_STALE_MS) {
          unlinkSync(path)
          continue
        }
      } catch {}
      if (Date.now() > deadline) throw new Error(`lock busy: ${path}`)
      sleep(20)
    }
  }
  try {
    return fn()
  } finally {
    try { unlinkSync(path) } catch {}
  }
}

export function noteError(message) {
  try {
    mkdirSync(DATA, { recursive: true })
    appendFileSync(join(DATA, "errors.log"), `${localTime()} ${message}\n`)
  } catch {}
}

// Append records as JSON lines. Never throws: a failed write must not break anything.
export function append(records) {
  if (!records || records.length === 0) return
  try {
    const lines = records.map((record) => JSON.stringify(clean(record)) + "\n").join("")
    withLock(LOCK, () => {
      try {
        if (statSync(LOG).size > ROTATE_BYTES) renameSync(LOG, LOG.replace(/\.jsonl$/, `-${localTime().replace(/[-:]/g, "").replace("T", "-")}.jsonl`))
      } catch {}
      appendFileSync(LOG, lines)
    })
  } catch (error) {
    noteError(`append failed: ${error.message}`)
  }
}

export function readAll() {
  if (!existsSync(LOG)) return []
  const rows = []
  for (const line of readFileSync(LOG, "utf8").split("\n")) {
    if (!line.trim()) continue
    try { rows.push(JSON.parse(line)) } catch { rows.push({ _broken: line.slice(0, 200) }) }
  }
  return rows
}

export function isOff() {
  return existsSync(OFF) || process.env.JEV_SHADOW === "0"
}
