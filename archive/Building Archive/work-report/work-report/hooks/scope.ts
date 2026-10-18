// The chat's scope, read from its session.yaml in Rahul's workspace. The same
// way Terminal Desk finds the chat (by the id line, so a renamed folder is
// still found), copied so the two mods stay apart. Never throws: anything
// missing reads as an empty scope.

import type { EngineInterface } from 'claude-code'

// A folder holding all of these is the workspace.
const MARKERS = ['workspace.yaml', 'decisions.jsonl', 'parked.jsonl', 'chats']

const join = (...parts: string[]): string => parts.join('/').replace(/\\/g, '/').replace(/\/+/g, '/')

/** A top-level `key: value` of a YAML file, quotes and a trailing comment taken off. */
export const scalar = (text: string, key: string): string => {
  const row = text.split(/\r?\n/).find(line => line.startsWith(`${key}:`))
  if (row === undefined) return ''
  const value = row.slice(key.length + 1).trim()
  if (value.length >= 2 && /^(["']).*\1$/.test(value)) return value.slice(1, -1)
  return value.replace(/\s*#.*$/, '').trim()
}

/** Each folder from this one up to the drive, nearest first. */
export const upward = (path: string): string[] => {
  const parts = join(path).replace(/\/$/, '').split('/')
  return parts.map((_, i) => parts.slice(0, parts.length - i).join('/')).filter(one => one !== '' && !/^[A-Za-z]:$/.test(one))
}

async function readText($: EngineInterface, path: string): Promise<string | null> {
  try {
    return await $.fs.read(path)
  } catch {
    return null
  }
}

async function findRoot($: EngineInterface): Promise<string> {
  const places = [...new Set([...upward(await $.session.cwd()), ...upward(await $.session.root())])].slice(0, 12)
  for (const place of places) {
    const checks = await Promise.all(MARKERS.map(name => $.fs.exists(join(place, name)).catch(() => false)))
    if (checks.every(Boolean)) return join(place)
  }
  return ''
}

// The chat folder found last time, kept so each turn reads one file, not all of chats/.
let known = { sessionId: '', root: '', chat: '' }

/** This session's chat scope (`job-hunt`, `content-creation`, `workspace`, `off-scope`), or '' when there is none. */
export async function chatScope($: EngineInterface): Promise<string> {
  try {
    const sessionId = await $.session.id()
    if (known.sessionId === sessionId && known.chat !== '') {
      const session = await readText($, join(known.root, 'chats', known.chat, 'session.yaml'))
      if (session !== null && scalar(session, 'id') === sessionId) return scalar(session, 'scope')
    }
    const root = await findRoot($)
    if (root === '') return ''
    const dirs = (await $.fs.list(join(root, 'chats')).catch(() => [])).filter(one => one.kind === 'dir')
    for (const dir of dirs) {
      const session = await readText($, join(root, 'chats', dir.name, 'session.yaml'))
      if (session !== null && scalar(session, 'id') === sessionId) {
        known = { sessionId, root, chat: dir.name }
        return scalar(session, 'scope')
      }
    }
    return ''
  } catch {
    return ''
  }
}
