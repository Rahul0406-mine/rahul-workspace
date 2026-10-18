// Pure logic: sorting tasks, dates, sums and number glyphs. No `$` here, so
// the tests can call every function directly.

// The rows of "Where the time went": Rahul's three projects, with Job Hunt
// and Content split into research and drafting. Off scope is counted, never
// priced.
export const KINDS = ['job-research', 'job-drafting', 'content-research', 'content-drafting', 'workspace', 'off-scope'] as const
export type Kind = (typeof KINDS)[number]

/** Rows whose hours count as time saved. */
export const SAVED_KINDS: readonly Kind[] = ['job-research', 'job-drafting', 'content-research', 'content-drafting']
/** Rows that carry minutes per task in the settings. */
export const PRICED_KINDS: readonly Kind[] = [...SAVED_KINDS, 'workspace']

export const KIND_NAMES: Record<Kind, string> = {
  'job-research': 'Job Hunt research',
  'job-drafting': 'Job Hunt drafting',
  'content-research': 'Content research',
  'content-drafting': 'Content drafting',
  workspace: 'Workspace',
  'off-scope': 'Off scope',
}

export type DayRecord = {
  kinds: Record<Kind, number>
  models: Record<string, number>
}

export type Settings = {
  /** Yearly salary the rate comes from, or null when the rate was set directly. */
  salary: number | null
  rate: number
  minutes: Record<Kind, number>
}

export const HOURS_A_YEAR = 2_080
export const DEFAULT_SALARY = 100_000

export const DEFAULT_SETTINGS: Settings = {
  salary: DEFAULT_SALARY,
  rate: DEFAULT_SALARY / HOURS_A_YEAR,
  minutes: { 'job-research': 25, 'job-drafting': 20, 'content-research': 25, 'content-drafting': 30, workspace: 15, 'off-scope': 0 },
}

export const DAY_MS = 86_400_000

// ---------- sorting a task by its project and tools ----------

export type ToolUse = { tool: string; filePath?: string }
export type Project = 'job-hunt' | 'content-creation' | 'workspace' | 'off-scope'

const WRITING_TOOLS = new Set(['Write', 'Edit', 'NotebookEdit'])
const RESEARCH_TOOL = /websearch|webfetch|search|fetch|scrape|crawl|extract|transcript|research|browse|navigate|page_text|read_page|youtube|query-docs/i
const NOT_RESEARCH = new Set(['ToolSearch', 'Grep', 'Glob'])

const isResearch = (use: ToolUse) => !NOT_RESEARCH.has(use.tool) && RESEARCH_TOOL.test(use.tool)

// Where a written file sits says the project when the chat has no scope yet.
const PATH_PROJECTS: readonly [RegExp, Project][] = [
  [/(^|\/)Work\/(job-radar|playbooks)\//i, 'job-hunt'],
  [/(^|\/)Work\/posts\/|(^|\/)Second Brain\//i, 'content-creation'],
  [/(^|\/)(\.claude|scripts|Building|chats)\/|(^|\/)(workspace\.yaml|decisions\.jsonl|parked\.jsonl|HANDOFF\.md|CLAUDE\.md)$/i, 'workspace'],
]

/** The chat's `scope` as a project, or null when it is empty or unknown. */
export function projectOfScope(scope: string): Project | null {
  const word = scope.trim().toLowerCase()
  return word === 'job-hunt' || word === 'content-creation' || word === 'workspace' || word === 'off-scope' ? word : null
}

/** The project the written files point to, the first match winning; off scope when none does. */
export function projectOfPaths(uses: readonly ToolUse[]): Project {
  for (const use of uses) {
    if (use.filePath === undefined || !WRITING_TOOLS.has(use.tool)) continue
    const path = use.filePath.replace(/\\/g, '/')
    for (const [pattern, project] of PATH_PROJECTS) if (pattern.test(path)) return project
  }
  return 'off-scope'
}

/** One row per task: the project from the chat's scope (else the paths), then research or drafting by the tools. */
export function classify(uses: readonly ToolUse[], scope = ''): Kind {
  const project = projectOfScope(scope) ?? projectOfPaths(uses)
  if (project === 'workspace' || project === 'off-scope') return project
  const researched = uses.some(isResearch)
  if (project === 'job-hunt') return researched ? 'job-research' : 'job-drafting'
  return researched ? 'content-research' : 'content-drafting'
}

// ---------- dates, stepped at local noon ----------

export type Ymd = { year: number; month: number; day: number }

export function noonOf(ms: number): number {
  const d = new Date(ms)
  return new Date(d.getFullYear(), d.getMonth(), d.getDate(), 12).getTime()
}

export function ymdOf(ms: number): Ymd {
  const d = new Date(ms)
  return { year: d.getFullYear(), month: d.getMonth(), day: d.getDate() }
}

const pad = (n: number) => String(n).padStart(2, '0')

export function dayKey(ms: number): string {
  const { year, month, day } = ymdOf(ms)
  return `${year}-${pad(month + 1)}-${pad(day)}`
}

/** The local noons of the last `count` days, oldest first, today last. */
export function lastDays(nowMs: number, count: number): number[] {
  const today = noonOf(nowMs)
  const out: number[] = []
  for (let i = count - 1; i >= 0; i--) out.push(noonOf(today - i * DAY_MS))
  return out
}

/** 1 for January 1. Counted in noons, so a clock change does not move it. */
export function dayOfYear(ms: number): number {
  const { year } = ymdOf(ms)
  const first = new Date(year, 0, 1, 12).getTime()
  return Math.round((noonOf(ms) - first) / DAY_MS) + 1
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
const WEEKDAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']

export const monthName = (month: number) => MONTHS[month] ?? ''
export const weekdayName = (ms: number) => WEEKDAYS[new Date(ms).getDay()] ?? ''
export const shortDate = (ms: number) => `${ymdOf(ms).day} ${monthName(ymdOf(ms).month)}`
export const longDate = (ms: number) => `${weekdayName(ms)} ${shortDate(ms)} ${ymdOf(ms).year}`

// ---------- records ----------

export function emptyDay(): DayRecord {
  return { kinds: { 'job-research': 0, 'job-drafting': 0, 'content-research': 0, 'content-drafting': 0, workspace: 0, 'off-scope': 0 }, models: {} }
}

/** Reads a stored value as a day record, whatever shape it came back in. */
export function asDay(value: unknown): DayRecord {
  const day = emptyDay()
  if (value === null || typeof value !== 'object') return day
  const raw = value as { kinds?: Record<string, unknown>; models?: Record<string, unknown> }
  for (const kind of KINDS) {
    const n = Number(raw.kinds?.[kind] ?? 0)
    day.kinds[kind] = Number.isFinite(n) && n > 0 ? Math.floor(n) : 0
  }
  for (const [model, count] of Object.entries(raw.models ?? {})) {
    const n = Number(count)
    if (Number.isFinite(n) && n > 0) day.models[model] = Math.floor(n)
  }
  return day
}

export function addTask(day: DayRecord, kind: Kind, model: string): DayRecord {
  return {
    kinds: { ...day.kinds, [kind]: day.kinds[kind] + 1 },
    models: { ...day.models, [model]: (day.models[model] ?? 0) + 1 },
  }
}

export const tasksIn = (day: DayRecord) => KINDS.reduce((sum, kind) => sum + day.kinds[kind], 0)

/** Adds days together: counts per kind and per model. */
export function sumDays(days: readonly DayRecord[]): DayRecord {
  const total = emptyDay()
  for (const day of days) {
    for (const kind of KINDS) total.kinds[kind] += day.kinds[kind]
    for (const [model, count] of Object.entries(day.models)) {
      total.models[model] = (total.models[model] ?? 0) + count
    }
  }
  return total
}

export function hoursFor(day: DayRecord, settings: Settings): Record<Kind, number> {
  const out = {} as Record<Kind, number>
  for (const kind of KINDS) out[kind] = kind === 'off-scope' ? 0 : (day.kinds[kind] * settings.minutes[kind]) / 60
  return out
}

/** Hours saved: Job Hunt and Content only. */
export const savedHours = (day: DayRecord, settings: Settings) => {
  const hours = hoursFor(day, settings)
  return SAVED_KINDS.reduce((sum, kind) => sum + hours[kind], 0)
}

/** Hours put into the workspace itself. */
export const investedHours = (day: DayRecord, settings: Settings) => hoursFor(day, settings).workspace

/**
 * Days in a row with at least one task, ending today; when today has none
 * yet, ending yesterday, so a streak is not lost before the first task.
 * `counts` is oldest first, today last.
 */
export function streak(counts: readonly number[]): number {
  let end = counts.length - 1
  if (end >= 0 && (counts[end] ?? 0) === 0) end -= 1
  let run = 0
  for (let i = end; i >= 0 && (counts[i] ?? 0) > 0; i--) run += 1
  return run
}

// ---------- settings ----------

export function asSettings(value: unknown): Settings {
  const out: Settings = { ...DEFAULT_SETTINGS, minutes: { ...DEFAULT_SETTINGS.minutes } }
  if (value === null || typeof value !== 'object') return out
  const raw = value as { salary?: unknown; rate?: unknown; minutes?: Record<string, unknown> }
  const salary = Number(raw.salary)
  const rate = Number(raw.rate)
  if (raw.salary === null && Number.isFinite(rate) && rate >= 0) {
    out.salary = null
    out.rate = rate
  } else if (raw.salary !== undefined && Number.isFinite(salary) && salary >= 0) {
    out.salary = salary
    out.rate = salary / HOURS_A_YEAR
  }
  for (const kind of PRICED_KINDS) {
    const n = Number(raw.minutes?.[kind])
    if (raw.minutes?.[kind] !== undefined && Number.isFinite(n) && n >= 0) out.minutes[kind] = n
  }
  return out
}

const SETTING_NAMES: Record<string, Kind | 'rate' | 'salary'> = {
  rate: 'rate',
  salary: 'salary',
  'job-research': 'job-research',
  'job-drafting': 'job-drafting',
  'content-research': 'content-research',
  'content-drafting': 'content-drafting',
  workspace: 'workspace',
}

export type SettingsChange = { settings: Settings; text: string } | { error: string }

/** The rate in words, with the salary it comes from when there is one. */
export function rateText(settings: Settings): string {
  const rate = `$${formatNumber(Math.round(settings.rate))} an hour`
  return settings.salary === null ? rate : `${rate} ($${formatNumber(settings.salary)} a year over ${formatNumber(HOURS_A_YEAR)} hours)`
}

/** Applies `salary 120000`, `rate 55` or `job-research 30`; anything else is an error sentence. */
export function changeSetting(settings: Settings, name: string, value: string): SettingsChange {
  const which = SETTING_NAMES[name.toLowerCase()]
  if (which === undefined) {
    return {
      error: `There is no setting called "${name}". Use salary, rate, job-research, job-drafting, content-research, content-drafting or workspace.`,
    }
  }
  const n = Number(value)
  const max = which === 'salary' ? 10_000_000 : which === 'rate' ? 100_000 : 1_440
  if (value.trim() === '' || !Number.isFinite(n) || n < 0 || n > max) {
    return { error: `"${value}" is not a number from 0 to ${formatNumber(max)}.` }
  }
  if (which === 'salary') {
    const rate = n / HOURS_A_YEAR
    return {
      settings: { ...settings, salary: n, rate },
      text: `Salary is now $${formatNumber(n)} a year, so the rate is $${formatCents(rate)} an hour (an estimate).`,
    }
  }
  if (which === 'rate') {
    return { settings: { ...settings, salary: null, rate: n }, text: `Hourly rate is now $${formatNumber(n)} (an estimate).` }
  }
  return {
    settings: { ...settings, minutes: { ...settings.minutes, [which]: n } },
    text: `${KIND_NAMES[which]} now counts as ${formatNumber(n)} minutes per task (an estimate).`,
  }
}

export function settingsText(settings: Settings): string {
  const rows = PRICED_KINDS.map(kind => `  ${KIND_NAMES[kind].padEnd(18)} ${formatNumber(settings.minutes[kind])} minutes per task`)
  return [
    'Work Report settings (used for the estimates):',
    `  Salary             ${settings.salary === null ? 'not set' : `$${formatNumber(settings.salary)} a year`}`,
    `  Hourly rate        $${formatCents(settings.rate)}`,
    ...rows,
    'Change one with /report settings salary 120000, rate 55 or job-research 30.',
  ].join('\n')
}

// ---------- numbers ----------

export function formatNumber(n: number): string {
  const rounded = Math.round(n * 10) / 10
  const isWhole = Number.isInteger(rounded)
  const [whole = '0', part] = (isWhole ? String(rounded) : rounded.toFixed(1)).split('.')
  const grouped = whole.replace(/\B(?=(\d{3})+(?!\d))/g, ',')
  return part === undefined ? grouped : `${grouped}.${part}`
}

export const formatHours = (hours: number) =>
  hours >= 100 ? formatNumber(Math.round(hours)) : formatNumber(Math.round(hours * 10) / 10)

export const formatDollars = (dollars: number) => `$${formatNumber(Math.round(dollars))}`

/** A money amount to the cent: 48.08, or 75 when it is whole. */
export function formatCents(n: number): string {
  const cents = Math.round(n * 100)
  if (cents % 100 === 0) return formatNumber(cents / 100)
  const [whole = '0', part = '00'] = (cents / 100).toFixed(2).split('.')
  return `${whole.replace(/\B(?=(\d{3})+(?!\d))/g, ',')}.${part}`
}

/** Pretty model name: `claude-opus-5-5` is `Opus 5.5`; an unknown id stays as is. */
export function modelName(id: string): string {
  const match = /^claude-([a-z]+)-(\d+)(?:-(\d{1,2}))?(?:-\d{8})?(?:\[.*\])?$/i.exec(id)
  if (match === null) return id
  const [, family = '', major, minor] = match
  const name = family.charAt(0).toUpperCase() + family.slice(1)
  return minor === undefined ? `${name} ${major}` : `${name} ${major}.${minor}`
}

// ---------- big numerals, three rows tall ----------

const GLYPHS: Record<string, readonly [string, string, string]> = {
  '0': ['┏━┓', '┃ ┃', '┗━┛'],
  '1': ['╺┓ ', ' ┃ ', '╺┻╸'],
  '2': ['╺━┓', '┏━┛', '┗━╸'],
  '3': ['╺━┓', ' ━┫', '╺━┛'],
  '4': ['╻ ╻', '┗━┫', '  ╹'],
  '5': ['┏━╸', '┗━┓', '╺━┛'],
  '6': ['┏━╸', '┣━┓', '┗━┛'],
  '7': ['╺━┓', '  ┃', '  ╹'],
  '8': ['┏━┓', '┣━┫', '┗━┛'],
  '9': ['┏━┓', '┗━┫', '╺━┛'],
  '.': [' ', ' ', '╻'],
  ',': [' ', ' ', '┛'],
  '$': ['┏╋╸', '┗╋┓', '╺╋┛'],
}

/** The three rows of `text` in heavy box-drawing glyphs, or null when a character has no glyph. */
export function bigRows(text: string): [string, string, string] | null {
  const rows: [string[], string[], string[]] = [[], [], []]
  for (const char of text) {
    const glyph = GLYPHS[char]
    if (glyph === undefined) return null
    rows[0].push(glyph[0])
    rows[1].push(glyph[1])
    rows[2].push(glyph[2])
  }
  return [rows[0].join(' '), rows[1].join(' '), rows[2].join(' ')]
}

export const bigWidth = (text: string) => bigRows(text)?.[0].length ?? Infinity
