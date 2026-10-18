import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { ReportTab } from '../types'
import { addTask, asDay, asSettings, changeSetting, classify, dayKey, emptyDay, lastDays, settingsText } from './logic'
import type { DayRecord, ToolUse } from './logic'
import { chatScope } from './scope'
import { buildReport, drawReport, drawStatusButton, lookupFrom } from './view'

const PANE = 'work-report'
const TITLE = 'Work Report'
// The rows changed from tool kinds to projects; the old settings stay behind under 'settings'.
const SETTINGS_KEY = 'settings:2'
const DAY_PREFIX = 'day:'

const tab = atom({ plugin: 'work-report', key: 'tab' } as const, 'today')
const revision = atom({ plugin: 'work-report', key: 'revision' } as const, 0)

const HELP = [
  '/report                        opens the Work Report pane',
  '/report settings               lists the salary, hourly rate and minutes per task',
  '/report settings salary 120000 sets the yearly salary the hourly rate comes from',
  '/report settings rate 55       sets the hourly rate directly',
  '/report settings workspace 20  sets the minutes per Workspace task',
  'Rows: job-research, job-drafting, content-research, content-drafting, workspace.',
].join('\n')

/** Reads every stored day from the last 400 days, keyed `YYYY-MM-DD`. */
async function loadDays($: EngineInterface, nowMs: number): Promise<Map<string, DayRecord>> {
  const wanted = new Set(lastDays(nowMs, 400).map(dayKey))
  const days = new Map<string, DayRecord>()
  for (const key of await $.store.keys()) {
    if (!key.startsWith(DAY_PREFIX)) continue
    const day = key.slice(DAY_PREFIX.length)
    if (wanted.has(day)) days.set(day, asDay(await $.store.get(key)))
  }
  return days
}

function openPane($: EngineInterface): void {
  void $.ui.open({ id: PANE, title: TITLE }).catch(() => undefined)
}

export const register: Register = on => {
  // A typed prompt waiting for its turn, and the main-loop turn it started.
  let isTypedPending = false
  let active: { turnId: string; uses: ToolUse[] } | null = null

  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'report',
      description: 'Open the Work Report: tasks per project, estimated hours saved and invested, and their worth',
      argumentHint: '[settings [name value]]',
    })
    return next(e)
  })

  // Count a prompt only when the person typed it (or sent it from their phone),
  // it is no slash command, and it starts a turn of its own.
  on('prompt.submit', async ($, e, next) => {
    const isTyped =
      (e.origin.kind === 'composer' || e.origin.kind === 'bridge') &&
      e.command === undefined &&
      e.isMeta !== true &&
      e.turnId === undefined
    if (isTyped) isTypedPending = true
    const result = await next(e)
    if (result.drop !== undefined) isTypedPending = false
    return result
  }).catch(($, e, next) => next(e))

  on('turn.start', async ($, e, next) => {
    if (e.agentId === undefined) {
      active = isTypedPending ? { turnId: e.turnId, uses: [] } : null
      isTypedPending = false
    }
    return next(e)
  })

  // Only the main loop's own tool steps sort the task; helper agents are left out.
  on('tool.call', async ($, e, next) => {
    if (active !== null && e.agentId === undefined) {
      const filePath = (e as unknown as { file_path?: unknown }).file_path
      active.uses.push({ tool: String(e.tool), filePath: typeof filePath === 'string' ? filePath : undefined })
    }
    return next(e)
  }).catch(($, e, next) => next(e))

  on('turn.complete', async ($, e, next) => {
    const result = await next(e)
    if (e.agentId !== undefined || active === null || active.turnId !== e.turnId) return result
    const finished = active
    active = null
    if (e.reason !== 'answer') return result
    try {
      const key = DAY_PREFIX + dayKey(await $.clock.now())
      const day = asDay(await $.store.get(key))
      const scope = await chatScope($)
      await $.store.set(key, addTask(day, classify(finished.uses, scope), e.usage?.model ?? 'unknown'))
      await update($, revision, n => n + 1)
    } catch (error) {
      $.ui.log(`work-report: could not save a finished task (${String(error)})`, { to: 'debug' })
    }
    return result
  })

  on('command.run', { command: 'report' }, async ($, e) => {
    try {
      const words = e.args.trim().split(/\s+/).filter(word => word !== '')
      if (words.length === 0) {
        openPane($)
        return { text: 'Work Report is open.' }
      }
      if (words[0]?.toLowerCase() !== 'settings') {
        return { text: `I did not understand "${e.args.trim()}".\n${HELP}` }
      }
      const settings = asSettings(await $.store.get(SETTINGS_KEY))
      if (words.length === 1) return { text: settingsText(settings) }
      if (words.length !== 3) return { text: `Give a name and a number, like /report settings salary 120000.\n${HELP}` }
      const change = changeSetting(settings, words[1] ?? '', words[2] ?? '')
      if ('error' in change) return { text: change.error }
      await $.store.set(SETTINGS_KEY, change.settings)
      await update($, revision, n => n + 1)
      return { text: change.text }
    } catch (error) {
      return { text: `Work Report could not run that command: ${String(error)}` }
    }
  }).catch(() => ({ text: 'Work Report could not run that command. Try /report again.' }))

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const els = $.ui.resolve(e)
    await read($, revision)
    const current = await read($, tab)
    const now = await $.clock.now()
    const settings = asSettings(await $.store.get(SETTINGS_KEY))
    const days = await loadDays($, now)
    const report = buildReport(current, now, lookupFrom(days, emptyDay), settings)
    return drawReport(els, report, e.props.bodyColumns, (id: ReportTab) => {
      void update($, tab, () => id)
    })
  })

  // The status bar button: the footer's mode labels, plus one chip that opens the pane.
  on('ui.render', { component: 'SessionMode' }, async ($, e) => {
    const els = $.ui.resolve(e)
    return drawStatusButton(els, e.props.modes, () => openPane($))
  })
}
