import { expect, mock, test } from 'claude-code/testing'
import type { EngineInterface, On } from 'claude-code'

import { addTask, asSettings, classify, dayKey, dayOfYear, emptyDay, lastDays, streak, sumDays, tasksIn } from '../hooks/logic'
import type { Kind } from '../hooks/logic'
import { chatScope } from '../hooks/scope'
import { kindColumns, tilesPerRow } from '../hooks/view'

// Friday 16 October 2026, local noon.
const NOW = new Date(2026, 9, 16, 12).getTime()
const PANE = 'work-report'
const USAGE = { input_tokens: 1, output_tokens: 1, cache_creation_input_tokens: 0, cache_read_input_tokens: 0 }

const day = (kinds: Partial<Record<Kind, number>>, models: Record<string, number>) => ({
  kinds: { 'job-research': 0, 'job-drafting': 0, 'content-research': 0, 'content-drafting': 0, workspace: 0, 'off-scope': 0, ...kinds },
  models,
})

const STORED = {
  'day:2026-10-16': day({ 'job-research': 2, workspace: 1 }, { 'claude-opus-5-5': 3 }),
  'day:2026-10-15': day({ 'content-drafting': 1 }, { 'claude-sonnet-5-5': 1 }),
  'day:2026-10-14': day({ 'off-scope': 4 }, { 'claude-opus-5-5': 4 }),
  'day:2026-09-20': day({ 'job-drafting': 2 }, { 'claude-opus-5-5': 2 }),
  'day:2026-03-05': day({ 'content-research': 6 }, { 'claude-haiku-5-5': 6 }),
}

/** The engine's own behaviour beneath the plugin, for the events the counting test raises. */
function bottoms(on: On) {
  on('prompt.submit', ($, e) => ({ text: e.text }))
  on('turn.start', ($, e) => ({ turnId: e.turnId }))
  on('tool.call', () => ({ result: 'ok' }))
  on('turn.complete', ($, e) => ({ text: e.answer }))
}

const paneProps = (bodyColumns: number) => ({
  title: 'Work Report',
  isFocused: false,
  bodyColumns,
  placement: 'dock' as const,
  scroll: { offset: 0, bodyRows: 40 },
  view: {},
})

const textOf = async (ui: { findAll: (q: { type?: string }) => Promise<{ text: string }[]> }) =>
  (await ui.findAll({ type: 'Text' })).map(found => found.text)

// A workspace held in memory, as Terminal Desk's tests hold one.
const fakeEngine = (files: Record<string, string>, sessionId: string, cwd = 'E:/Workspace'): EngineInterface => {
  const isDir = (path: string): boolean => Object.keys(files).some(one => one.startsWith(`${path}/`))
  const fake = {
    session: { cwd: async () => cwd, root: async () => cwd, id: async () => sessionId },
    fs: {
      exists: async (path: string) => path in files || isDir(path),
      read: async (path: string) => {
        if (!(path in files)) throw new Error(`missing ${path}`)
        return files[path]
      },
      list: async (path: string) => {
        const names = new Set(
          Object.keys(files)
            .filter(one => one.startsWith(`${path}/`))
            .map(one => one.slice(path.length + 1).split('/')[0] ?? ''),
        )
        return [...names].map(name => ({ name, kind: isDir(`${path}/${name}`) ? 'dir' : 'file', size: 1, mtimeMs: 0, isLink: false }))
      },
    },
  }
  return fake as unknown as EngineInterface
}

const W = 'E:/Workspace'
const WORKSPACE = { [`${W}/workspace.yaml`]: 'x', [`${W}/decisions.jsonl`]: '', [`${W}/parked.jsonl`]: '' }

// ---------- sorting a task by its project and tools ----------

test('sorts a task by the chat scope, then research or drafting by its tools', () => {
  expect(classify([{ tool: 'WebSearch' }], 'job-hunt')).toBe('job-research')
  expect(classify([{ tool: 'mcp__tavily__tavily_search' }], 'job-hunt')).toBe('job-research')
  expect(classify([{ tool: 'Write', filePath: 'E:/Workspace/Work/job-radar/leads.md' }], 'job-hunt')).toBe('job-drafting')
  expect(classify([{ tool: 'mcp__context7__query-docs' }], 'content-creation')).toBe('content-research')
  expect(classify([], 'content-creation')).toBe('content-drafting')
  // Grep and ToolSearch are no research.
  expect(classify([{ tool: 'ToolSearch' }, { tool: 'Grep' }], 'content-creation')).toBe('content-drafting')
  // Workspace and off scope are one row each, whatever the tools.
  expect(classify([{ tool: 'WebSearch' }], 'workspace')).toBe('workspace')
  expect(classify([{ tool: 'Edit', filePath: 'E:/Workspace/Work/posts/a.md' }], 'off-scope')).toBe('off-scope')
  // A scope with a trailing comment or odd case still reads.
  expect(classify([], ' Job-Hunt ')).toBe('job-drafting')
})

test('with no scope the written paths decide, else off scope', () => {
  expect(classify([{ tool: 'Write', filePath: 'E:\\Workspace\\Work\\job-radar\\run.yaml' }])).toBe('job-drafting')
  expect(classify([{ tool: 'WebFetch' }, { tool: 'Edit', filePath: 'E:/Workspace/Work/playbooks/x.md' }])).toBe('job-research')
  expect(classify([{ tool: 'Write', filePath: 'E:/Workspace/Work/posts/draft.md' }])).toBe('content-drafting')
  expect(classify([{ tool: 'Write', filePath: 'E:/Workspace/Second Brain/note.md' }, { tool: 'WebSearch' }])).toBe('content-research')
  expect(classify([{ tool: 'Edit', filePath: 'E:/Workspace/.claude/hooks/a.ps1' }])).toBe('workspace')
  expect(classify([{ tool: 'Edit', filePath: 'C:/Users/DELL/.claude/skills/work-report/hooks/view.tsx' }])).toBe('workspace')
  expect(classify([{ tool: 'Write', filePath: 'E:/Workspace/decisions.jsonl' }])).toBe('workspace')
  // Reading a file says nothing; nothing written means off scope.
  expect(classify([{ tool: 'Read', filePath: 'E:/Workspace/Work/posts/draft.md' }])).toBe('off-scope')
  expect(classify([{ tool: 'WebSearch' }])).toBe('off-scope')
  expect(classify([{ tool: 'Write', filePath: 'D:/elsewhere/notes.md' }])).toBe('off-scope')
})

test('reads the scope from this session\'s chat folder', async () => {
  const files = {
    ...WORKSPACE,
    [`${W}/chats/2026-10-16-other/session.yaml`]: 'id: zzz\nscope: job-hunt\n',
    [`${W}/chats/2026-10-16-mine/session.yaml`]: 'id: abc\ntitle: mine\nscope: content-creation   # set early\n',
    [`${W}/chats/2026-10-16-empty/session.yaml`]: 'id: empty\nscope:            # job-hunt, content-creation\n',
  }
  expect(await chatScope(fakeEngine(files, 'abc'))).toBe('content-creation')
  expect(await chatScope(fakeEngine(files, 'zzz', 'E:\\Workspace\\chats\\2026-10-16-other'))).toBe('job-hunt')
  expect(await chatScope(fakeEngine(files, 'empty'))).toBe('')
  expect(await chatScope(fakeEngine(files, 'unknown'))).toBe('')
  // Outside the workspace nothing is read.
  expect(await chatScope(fakeEngine({ 'D:/x/session.yaml': 'id: abc\nscope: workspace\n' }, 'abc', 'D:/x'))).toBe('')
})

// ---------- counting only typed prompts ----------

test('counts only typed prompts that finish with an answer', async ($, on) => {
  mock.store(on)
  mock.clock(on, { now: NOW })
  bottoms(on)

  const typed = { origin: { kind: 'composer' as const }, wait: false }
  const finish = (turnId: string, reason: 'answer' | 'aborted' = 'answer', agentId?: string) =>
    $.turn.complete({ answer: 'done', durationMs: 5, isAborted: reason === 'aborted', turnId, reason, agentId, usage: { ...USAGE, model: 'claude-opus-5-5' } })

  // 1. A typed prompt that searched the web and wrote a job radar file: Job Hunt research.
  await $.prompt.submit({ text: 'find GTM roles', ...typed })
  await $.turn.start({ text: 'find GTM roles', turnId: 't1' })
  await $.tool.call({ tool: 'WebSearch', tool_use_id: 'u1', query: 'gtm engineer' } as never)
  await $.tool.call({ tool: 'Write', tool_use_id: 'u1b', file_path: 'E:/Workspace/Work/job-radar/leads.md' } as never)
  // A helper agent's tool step does not sort the task, and its turn is no task.
  await $.turn.start({ text: 'helper', turnId: 'a1-t', agentId: 'a1' })
  await $.tool.call({ tool: 'Write', tool_use_id: 'u2', agentId: 'a1', file_path: 'E:/Workspace/Work/posts/x.md' } as never)
  await finish('a1-t', 'answer', 'a1')
  await finish('t1')

  // 2. A slash command: not counted.
  await $.prompt.submit({ text: '/report', command: { name: 'report', args: '' }, ...typed })
  await $.turn.start({ text: '/report', turnId: 't2' })
  await finish('t2')

  // 3. A background task's notification: not counted.
  await $.prompt.submit({ text: 'task done', origin: { kind: 'task-notification' }, wait: false })
  await $.turn.start({ text: 'task done', turnId: 't3' })
  await finish('t3')

  // 4. A typed prompt that was cancelled: not counted.
  await $.prompt.submit({ text: 'write a post', ...typed })
  await $.turn.start({ text: 'write a post', turnId: 't4' })
  await finish('t4', 'aborted')

  // 5. A typed prompt with no tools and no chat scope: off scope.
  await $.prompt.submit({ text: 'hello', ...typed })
  await $.turn.start({ text: 'hello', turnId: 't5' })
  await finish('t5')

  // Read the saved day back through the pane, as the person sees it.
  const ui = await $.ui.mount({ plugin: 'work-report', surface: 'terminal', component: 'Pane', requestId: PANE, props: paneProps(100) })
  const texts = await textOf(ui)
  const jobResearch = texts.find(t => t.startsWith('    Research') && t.includes('h'))
  expect(jobResearch).toMatch(/━ +1 +0\.4h +\$20$/)
  expect(texts.some(t => t.startsWith('    Drafting') && / +0 +0h +\$0$/.test(t))).toBe(true)
  expect(texts).toContain('Off scope: 1 task (not counted)')
  expect(texts.some(t => t.startsWith('Opus 5.5') && /━ +2$/.test(t))).toBe(true)
  expect(texts.some(t => t.startsWith('Sonnet'))).toBe(false)
})

// ---------- streak, sums, day of the year ----------

test('counts the streak of days in a row', () => {
  expect(streak([])).toBe(0)
  expect(streak([0, 0, 0])).toBe(0)
  expect(streak([1, 0, 2, 3, 1])).toBe(3)
  // Today has nothing yet: the streak up to yesterday still stands.
  expect(streak([4, 2, 1, 0])).toBe(3)
  expect(streak([1, 0, 0])).toBe(0)
})

test('adds days together', () => {
  const one = addTask(addTask(emptyDay(), 'job-research', 'claude-opus-5-5'), 'workspace', 'claude-sonnet-5-5')
  const two = addTask(emptyDay(), 'job-research', 'claude-opus-5-5')
  const total = sumDays([one, two, emptyDay()])
  expect(total.kinds).toEqual({ 'job-research': 2, 'job-drafting': 0, 'content-research': 0, 'content-drafting': 0, workspace: 1, 'off-scope': 0 })
  expect(total.models).toEqual({ 'claude-opus-5-5': 2, 'claude-sonnet-5-5': 1 })
  expect(tasksIn(total)).toBe(3)
})

test('the rate comes from a $100,000 salary over 2,080 hours', () => {
  expect(Math.round(asSettings(undefined).rate * 100) / 100).toBe(48.08)
  expect(asSettings(undefined).salary).toBe(100_000)
  // The old settings shape (rate only, old kinds) reads as the new defaults.
  expect(Math.round(asSettings({ rate: 50, minutes: { emails: 10 } }).rate * 100) / 100).toBe(48.08)
  expect(asSettings({ salary: null, rate: 55 }).rate).toBe(55)
  expect(Math.round(asSettings({ salary: 120_000 }).rate * 100) / 100).toBe(57.69)
  expect(asSettings({ minutes: { workspace: 40 } }).minutes.workspace).toBe(40)
})

test('the grouped rows show saved, invested and net', async ($, on) => {
  mock.store(on, STORED)
  mock.clock(on, { now: NOW })
  const ui = await $.ui.mount({ plugin: 'work-report', surface: 'terminal', component: 'Pane', requestId: PANE, props: paneProps(80) })
  const texts = await textOf(ui)
  // Today: 2 Job Hunt research (50 minutes) and 1 Workspace (15 minutes) at $48.08.
  expect(texts.some(t => t.startsWith('TIME SAVED') && /tasks +hours +worth$/.test(t))).toBe(true)
  expect(texts.some(t => t.startsWith('  Job Hunt'))).toBe(true)
  expect(texts.find(t => t.startsWith('    Research'))).toMatch(/━ +2 +0\.8h +\$40$/)
  expect(texts.find(t => t.startsWith('  Saved'))).toMatch(/ +2 +0\.8h +\$40$/)
  expect(texts.some(t => t.startsWith('TIME INVESTED'))).toBe(true)
  expect(texts.find(t => t.startsWith('  Workspace'))).toMatch(/━ +1 +0\.3h +\$12$/)
  expect(texts.find(t => t.startsWith('NET ') && t.includes('h'))).toMatch(/ +0\.6h +\$28$/)
  expect(texts).toContain('Off scope: 0 tasks (not counted)')
  expect(texts.some(t => t.startsWith('Estimates at $48 an hour ($100,000 a year over 2,080 hours).'))).toBe(true)
  // The week: 80 minutes saved, 15 invested.
  await ui.press({ key: 'tab-week' })
  expect((await textOf(ui)).find(t => t.startsWith('NET ') && t.includes('h'))).toMatch(/ +1\.1h +\$52$/)
})

test('the grouped rows drop the bar, then the worth, as the pane narrows', () => {
  expect(kindColumns(80).barW).toBe(42)
  expect(kindColumns(40)).toEqual({ nameW: 14, countW: 5, hoursW: 7, worthW: 8, barW: 0 })
  expect(kindColumns(30)).toEqual({ nameW: 16, countW: 5, hoursW: 7, worthW: 0, barW: 0 })
})

test('finds the day of the year and steps days at local noon', () => {
  expect(dayOfYear(new Date(2026, 0, 1, 0, 5).getTime())).toBe(1)
  expect(dayOfYear(NOW)).toBe(289)
  expect(dayOfYear(new Date(2026, 11, 31, 23, 59).getTime())).toBe(365)
  expect(dayOfYear(new Date(2028, 11, 31, 12).getTime())).toBe(366)
  // Seven days back across the March clock change in Europe and the US stays on whole dates.
  const week = lastDays(new Date(2026, 2, 31, 1).getTime(), 7).map(dayKey)
  expect(week).toEqual(['2026-03-25', '2026-03-26', '2026-03-27', '2026-03-28', '2026-03-29', '2026-03-30', '2026-03-31'])
  expect(new Set(lastDays(NOW, 366).map(dayKey)).size).toBe(366)
})

// ---------- the pane ----------


test('each tab draws its own title and chart', async ($, on) => {
  mock.store(on, STORED)
  mock.clock(on, { now: NOW })
  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ plugin: 'work-report', surface, component: 'Pane', requestId: PANE, props: paneProps(100) })

    let texts = await textOf(ui)
    expect(texts.some(t => t.startsWith('TODAY') && t.includes('Fri 16 Oct 2026'))).toBe(true)
    expect(texts.some(t => t.includes('Sat') && t.includes('Fri'))).toBe(true)
    expect(texts.some(t => t.startsWith('Streak: 3 days in a row'))).toBe(true)

    await ui.press({ key: 'tab-week' })
    texts = await textOf(ui)
    expect(texts.some(t => t.startsWith('LAST 7 DAYS') && t.includes('10 Oct to 16 Oct 2026'))).toBe(true)
    expect(texts.some(t => t.includes('Sat') && t.includes('Fri'))).toBe(true)

    await ui.press({ key: 'tab-month' })
    texts = await textOf(ui)
    expect(texts.some(t => t.startsWith('LAST 30 DAYS') && t.includes('17 Sep to 16 Oct 2026'))).toBe(true)
    expect(texts.some(t => t.startsWith('17 Sep') && t.trimEnd().endsWith('16 Oct'))).toBe(true)
    expect(texts.some(t => t.startsWith('Best day: 14 Oct, 4 tasks. 4 active days'))).toBe(true)

    await ui.press({ key: 'tab-year' })
    texts = await textOf(ui)
    expect(texts.some(t => t.startsWith('2026 SO FAR') && t.includes('1 Jan to 16 Oct 2026'))).toBe(true)
    expect(texts.some(t => t.startsWith('Jan') && t.includes('Oct') && t.includes('Dec'))).toBe(true)
    expect(texts.some(t => t.startsWith('Best month: Oct, 8 tasks. 5 active days'))).toBe(true)

    // Back to Today so the next surface starts where a new session does.
    await ui.press({ key: 'tab-today' })
    await ui.unmount()
  }
})

test('shows a clean empty state', async ($, on) => {
  mock.store(on)
  mock.clock(on, { now: NOW })
  const ui = await $.ui.mount({ plugin: 'work-report', surface: 'terminal', component: 'Pane', requestId: PANE, props: paneProps(80) })
  const texts = await textOf(ui)
  expect(texts).toContain('Nothing finished yet today. Your first finished task shows up here.')
  expect(await ui.find({ key: 'tiles' })).toBeUndefined()
  expect(await ui.find({ key: 'tab-today' })).toBeDefined()
})

test('fits a narrow pane and a wide one', async ($, on) => {
  mock.store(on, STORED)
  mock.clock(on, { now: NOW })
  expect([tilesPerRow(120), tilesPerRow(50), tilesPerRow(30)]).toEqual([3, 2, 1])
  for (const columns of [30, 50, 120]) {
    const ui = await $.ui.mount({ plugin: 'work-report', surface: 'terminal', component: 'Pane', requestId: PANE, props: paneProps(columns) })
    for (const text of await textOf(ui)) expect(text.length).toBeLessThanOrEqual(columns)
    const rows = (await ui.findAll({ type: 'Box' })).filter(found => found.key?.startsWith('tile-row-')).length
    expect(rows).toBe(Math.ceil(3 / tilesPerRow(columns)))
    await ui.unmount()
  }
})

test('/report answers at once and changes settings', async ($, on) => {
  mock.store(on)
  mock.clock(on, { now: NOW })
  const run = (args: string) => $.command.run({ command: 'report', args, origin: { kind: 'composer' }, presentation: { isFullscreen: true, columns: 120 } })
  expect((await run('')).text).toBe('Work Report is open.')
  let text = (await run('settings')).text
  expect(text).toContain('Salary             $100,000 a year')
  expect(text).toContain('Hourly rate        $48.08')
  expect((await run('settings salary 120000')).text).toBe('Salary is now $120,000 a year, so the rate is $57.69 an hour (an estimate).')
  expect((await run('settings rate 75')).text).toBe('Hourly rate is now $75 (an estimate).')
  expect((await run('settings workspace 20')).text).toBe('Workspace now counts as 20 minutes per task (an estimate).')
  expect((await run('settings emails 15')).text).toContain('There is no setting called "emails"')
  expect((await run('settings workspace lots')).text).toContain('is not a number')
  text = (await run('settings')).text
  expect(text).toContain('Salary             not set')
  expect(text).toContain('Hourly rate        $75')
  expect(text).toContain('Workspace          20 minutes per task')
})

test('the status bar button keeps the mode labels and opens the pane', async ($, on) => {
  mock.store(on)
  mock.clock(on, { now: NOW })
  const ui = await $.ui.mount({ plugin: 'work-report', surface: 'terminal', component: 'SessionMode', props: { modes: ['focus'] } })
  expect(await ui.find({ type: 'Text', text: 'focus' })).toBeDefined()
  expect(await ui.find({ key: 'open-report' })).toBeDefined()
  await ui.press({ key: 'open-report' })
})

test('the current month is gold on the Year chart and big numerals fit their tiles', async ($, on) => {
  mock.store(on, STORED)
  mock.clock(on, { now: NOW })
  const ui = await $.ui.mount({ plugin: 'work-report', surface: 'terminal', component: 'Pane', requestId: PANE, props: paneProps(100) })
  await ui.press({ key: 'tab-year' })
  const gold = (await ui.findAll({ type: 'Text' })).filter(t => t.props.color === '#F2C46D' && /[▁-█]/.test(t.text))
  expect(gold.length).toBeGreaterThan(0)
  // This year: 270 minutes saved and 15 invested, so net is $204. The tiles show them in heavy glyphs.
  expect((await ui.findAll({ type: 'Text' })).some(t => t.text.includes('┏━┓'))).toBe(true)
})
