// What the pane shows: `buildReport` turns stored days into the numbers for
// one tab, `drawReport` lays them out at the pane's width. Neither writes.

import type { Elements, RenderNode } from 'claude-code'

import type { ReportTab } from '../types'
import {
  bigRows,
  bigWidth,
  dayKey,
  dayOfYear,
  formatDollars,
  formatHours,
  formatNumber,
  hoursFor,
  investedHours,
  lastDays,
  longDate,
  modelName,
  monthName,
  noonOf,
  rateText,
  savedHours,
  shortDate,
  streak,
  sumDays,
  tasksIn,
  weekdayName,
  ymdOf,
} from './logic'
import type { DayRecord, Kind, Settings } from './logic'

export const COLORS = {
  gold: '#F2C46D',
  hairline: '#262B33',
  muted: '#7D8590',
  text: '#E6EDF3',
  good: '#3DD68C',
  warn: '#E3B341',
  ink: '#0D1117',
  bar: '#6E7681',
}

const KIND_COLORS: Record<Kind, string> = {
  'job-research': '#56D4DD',
  'job-drafting': '#58A6FF',
  'content-research': '#D2A8FF',
  'content-drafting': '#F0883E',
  workspace: COLORS.warn,
  'off-scope': COLORS.muted,
}

// The grouped rows of "Where the time went", in the order drawn.
const SAVED_GROUPS: readonly { name: string; rows: readonly { kind: Kind; name: string }[] }[] = [
  { name: 'Job Hunt', rows: [{ kind: 'job-research', name: 'Research' }, { kind: 'job-drafting', name: 'Drafting' }] },
  { name: 'Content', rows: [{ kind: 'content-research', name: 'Research' }, { kind: 'content-drafting', name: 'Drafting' }] },
]

export const TABS: readonly { id: ReportTab; label: string }[] = [
  { id: 'today', label: 'Today' },
  { id: 'week', label: 'Week' },
  { id: 'month', label: 'Month' },
  { id: 'year', label: 'Year' },
]

// ---------- the numbers for one tab ----------

export type ChartBar = { label: string; value: number; isCurrent: boolean; isFuture: boolean }

export type Report = {
  tab: ReportTab
  title: string
  dates: string
  total: DayRecord
  tasks: number
  /** Hours saved: Job Hunt and Content. */
  hours: number
  /** Hours put into the workspace. */
  invested: number
  dollars: number
  investedDollars: number
  kindHours: Record<Kind, number>
  chart: { shape: 'days' | 'month' | 'year'; bars: ChartBar[]; from: string; to: string }
  summary: string
  isEmpty: boolean
  emptyText: string
  settings: Settings
}

const EMPTY_TEXT: Record<ReportTab, string> = {
  today: 'Nothing finished yet today. Your first finished task shows up here.',
  week: 'Nothing finished in the last 7 days. Your first finished task shows up here.',
  month: 'Nothing finished in the last 30 days. Your first finished task shows up here.',
  year: 'Nothing finished yet this year. Your first finished task shows up here.',
}

const plural = (n: number, one: string, many: string) => `${formatNumber(n)} ${n === 1 ? one : many}`

/** The stored day for a noon, or an empty one. */
type DayLookup = (noonMs: number) => DayRecord

export function buildReport(tab: ReportTab, nowMs: number, dayAt: DayLookup, settings: Settings): Report {
  const today = noonOf(nowMs)
  const span = tab === 'today' ? 1 : tab === 'week' ? 7 : tab === 'month' ? 30 : dayOfYear(nowMs)
  const noons = lastDays(nowMs, span)
  const total = sumDays(noons.map(dayAt))
  const tasks = tasksIn(total)
  const hours = savedHours(total, settings)
  const invested = investedHours(total, settings)

  const first = noons[0] ?? today
  const title = { today: 'TODAY', week: 'LAST 7 DAYS', month: 'LAST 30 DAYS', year: `${ymdOf(nowMs).year} SO FAR` }[tab]
  const dates = tab === 'today' ? longDate(today) : `${shortDate(first)} to ${shortDate(today)} ${ymdOf(today).year}`

  let chart: Report['chart']
  let summary: string
  if (tab === 'today' || tab === 'week') {
    const week = lastDays(nowMs, 7)
    chart = {
      shape: 'days',
      bars: week.map(noon => ({ label: weekdayName(noon), value: tasksIn(dayAt(noon)), isCurrent: noon === today, isFuture: false })),
      from: shortDate(week[0] ?? today),
      to: shortDate(today),
    }
    const run = streak(lastDays(nowMs, 366).map(noon => tasksIn(dayAt(noon))))
    summary = run === 0 ? 'No streak yet. Finish a task today to start one.' : `Streak: ${plural(run, 'day', 'days')} in a row`
  } else if (tab === 'month') {
    chart = {
      shape: 'month',
      bars: noons.map(noon => ({ label: String(ymdOf(noon).day), value: tasksIn(dayAt(noon)), isCurrent: noon === today, isFuture: false })),
      from: shortDate(first),
      to: shortDate(today),
    }
    const activeDays = noons.filter(noon => tasksIn(dayAt(noon)) > 0).length
    summary = bestLine(chart.bars, noons.map(shortDate), 'day', activeDays)
  } else {
    const { year, month: thisMonth } = ymdOf(nowMs)
    const byMonth = Array.from({ length: 12 }, () => 0)
    for (const noon of noons) byMonth[ymdOf(noon).month] = (byMonth[ymdOf(noon).month] ?? 0) + tasksIn(dayAt(noon))
    chart = {
      shape: 'year',
      bars: byMonth.map((value, month) => ({ label: monthName(month), value, isCurrent: month === thisMonth, isFuture: month > thisMonth })),
      from: `Jan ${year}`,
      to: `Dec ${year}`,
    }
    const activeDays = noons.filter(noon => tasksIn(dayAt(noon)) > 0).length
    summary = bestLine(chart.bars, chart.bars.map(bar => bar.label), 'month', activeDays)
  }

  return {
    tab,
    title,
    dates,
    total,
    tasks,
    hours,
    invested,
    dollars: hours * settings.rate,
    investedDollars: invested * settings.rate,
    kindHours: hoursFor(total, settings),
    chart,
    summary,
    isEmpty: tasks === 0,
    emptyText: EMPTY_TEXT[tab],
    settings,
  }
}

function bestLine(bars: readonly ChartBar[], names: readonly string[], unit: 'day' | 'month', activeDays?: number): string {
  let best = -1
  bars.forEach((bar, i) => {
    if (bar.value > 0 && (best === -1 || bar.value >= (bars[best]?.value ?? 0))) best = i
  })
  const active = activeDays === undefined ? bars.filter(bar => bar.value > 0).length : activeDays
  if (best === -1) return `No best ${unit} yet. ${plural(active, 'active day', 'active days')}`
  const top = bars[best]
  return `Best ${unit}: ${names[best] ?? ''}, ${plural(top?.value ?? 0, 'task', 'tasks')}. ${plural(active, 'active day', 'active days')}`
}

/** Looks a day up in what the store held, keyed `YYYY-MM-DD`. */
export function lookupFrom(days: ReadonlyMap<string, DayRecord>, empty: () => DayRecord): DayLookup {
  return noon => days.get(dayKey(noon)) ?? empty()
}

// ---------- drawing ----------

export type Els = Pick<Elements['terminal'], 'Box' | 'Text' | 'Button'>

const fit = (text: string, width: number) => (width <= 0 ? '' : text.length > width ? text.slice(0, Math.max(0, width - 1)) + '…' : text)
const padLeft = (text: string, width: number) => fit(text, width).padStart(width)
const padRight = (text: string, width: number) => fit(text, width).padEnd(width)

export function drawReport(els: Els, report: Report, columns: number, onTab: (tab: ReportTab) => void): RenderNode {
  const { Box, Text } = els
  const cols = Math.max(20, Math.floor(columns))

  const head = [drawTabs(els, report.tab, onTab), drawTitle(els, report, cols)]

  if (report.isEmpty) {
    return (
      <Box flexDirection="column" key="report">
        {head}
        <Box key="empty" marginTop={1}>
          <Text color={COLORS.muted} wrap="wrap">{report.emptyText}</Text>
        </Box>
      </Box>
    )
  }

  return (
    <Box flexDirection="column" key="report">
      {head}
      {drawTiles(els, report, cols)}
      {drawHeading(els, 'WHERE THE TIME WENT', cols)}
      {drawKinds(els, report, cols)}
      {drawHeading(els, 'WHO DID THE WORK', cols)}
      {drawModels(els, report, cols)}
      {drawHeading(els, report.tab === 'year' ? 'BY MONTH' : report.tab === 'month' ? 'BY DAY' : 'BY WEEKDAY', cols)}
      {drawChart(els, report, cols)}
      <Box key="summary" flexDirection="column">
        {splitToFit(report.summary, cols).map(line => (
          <Text color={report.summary.startsWith('Streak') ? COLORS.good : COLORS.text} wrap="truncate">
            {fit(line, cols)}
          </Text>
        ))}
      </Box>
      <Box key="note" flexDirection="column" marginTop={1}>
        {estimateNote(report.settings, cols).map(line => (
          <Text color={COLORS.muted} wrap="truncate">
            {fit(line, cols)}
          </Text>
        ))}
      </Box>
    </Box>
  )
}

/** One row when it fits; otherwise one row per sentence, so nothing wraps and little is cut. */
export function splitToFit(text: string, cols: number): string[] {
  if (text.length <= cols) return [text]
  return text.split(/(?<=\.) /)
}

function estimateNote(settings: Settings, cols: number): string[] {
  const full = `Estimates at ${rateText(settings)}. /report settings to change.`
  if (full.length <= cols) return [full]
  const rate = `Estimates at ${rateText(settings)}.`
  return [rate.length <= cols ? rate : `Estimates at ${rateText({ ...settings, salary: null })}.`, '/report settings to change.']
}

/** Dollars with the sign in front: -$296, not $-296. */
const signedDollars = (dollars: number) => (Math.round(dollars) < 0 ? `-${formatDollars(-dollars)}` : formatDollars(dollars))

function drawTabs(els: Els, current: ReportTab, onTab: (tab: ReportTab) => void): RenderNode {
  const { Box, Text, Button } = els
  return (
    <Box key="tabs" flexDirection="row" gap={1}>
      {TABS.map(({ id, label }) => {
        const isOn = id === current
        return (
          <Button key={`tab-${id}`} plain onPress={() => onTab(id)}>
            <Text backgroundColor={isOn ? COLORS.gold : COLORS.hairline} color={isOn ? COLORS.ink : COLORS.text} bold={isOn}>
              {` ${label} `}
            </Text>
          </Button>
        )
      })}
    </Box>
  )
}

function drawTitle(els: Els, report: Report, cols: number): RenderNode {
  const { Box, Text } = els
  const title = fit(report.title, cols)
  const room = cols - title.length - 2
  const shorter = report.dates.replace(/ \d{4}$/, '')
  const dates = room >= report.dates.length ? report.dates : room >= shorter.length ? shorter : ''
  const gap = Math.max(0, cols - title.length - dates.length)
  return (
    <Box key="title" flexDirection="column" marginTop={1} marginBottom={1}>
      <Text wrap="truncate">
        <Text color={COLORS.text} bold>{title}</Text>
        {' '.repeat(gap)}
        <Text color={COLORS.muted}>{dates}</Text>
      </Text>
      <Text wrap="truncate">
        <Text color={COLORS.gold}>{'━'.repeat(title.length)}</Text>
        <Text color={COLORS.hairline}>{'─'.repeat(Math.max(0, cols - title.length))}</Text>
      </Text>
    </Box>
  )
}

function drawHeading(els: Els, label: string, cols: number): RenderNode {
  const { Box, Text } = els
  const name = fit(label, cols)
  return (
    <Box key={`heading-${label}`} marginTop={1}>
      <Text wrap="truncate">
        <Text color={COLORS.muted}>{name}</Text>
        <Text color={COLORS.hairline}>{name.length + 1 < cols ? ' ' + '─'.repeat(cols - name.length - 1) : ''}</Text>
      </Text>
    </Box>
  )
}

/** Tiles across a row: three, then two, then one as the pane narrows. */
export const tilesPerRow = (cols: number) => (cols >= 66 ? 3 : cols >= 44 ? 2 : 1)

function drawTiles(els: Els, report: Report, cols: number): RenderNode {
  const { Box } = els
  const tiles = [
    { key: 'hours', label: 'HOURS SAVED', value: formatHours(report.hours), note: 'estimate', color: COLORS.gold },
    { key: 'dollars', label: 'WORTH', value: formatDollars(report.dollars), note: `saved, at $${formatNumber(Math.round(report.settings.rate))}/hour`, color: COLORS.good },
    {
      key: 'net',
      label: 'NET',
      value: signedDollars(report.dollars - report.investedDollars),
      note: 'saved minus workspace',
      color: report.dollars - report.investedDollars < 0 ? COLORS.warn : COLORS.text,
    },
  ]
  const perRow = tilesPerRow(cols)
  const width = Math.floor((cols - (perRow - 1)) / perRow)
  const rows: (typeof tiles)[] = []
  for (let i = 0; i < tiles.length; i += perRow) rows.push(tiles.slice(i, i + perRow))
  return (
    <Box key="tiles" flexDirection="column">
      {rows.map((row, r) => (
        <Box key={`tile-row-${r}`} flexDirection="row" gap={1}>
          {row.map(tile => drawTile(els, tile, width))}
        </Box>
      ))}
    </Box>
  )
}

function drawTile(els: Els, tile: { key: string; label: string; value: string; note: string; color: string }, width: number): RenderNode {
  const { Box, Text } = els
  const inner = Math.max(1, width - 4)
  const big = bigWidth(tile.value) <= inner ? bigRows(tile.value) : null
  return (
    <Box key={`tile-${tile.key}`} width={width} borderStyle="round" borderColor={COLORS.hairline} paddingX={1} flexDirection="column">
      <Text color={COLORS.muted} wrap="truncate">{fit(tile.label, inner)}</Text>
      {big === null ? (
        <Box flexDirection="column">
          <Text> </Text>
          <Text color={tile.color} bold wrap="truncate">{fit(tile.value, inner)}</Text>
          <Text> </Text>
        </Box>
      ) : (
        <Box flexDirection="column">
          {big.map(line => (
            <Text color={tile.color} wrap="truncate">{line}</Text>
          ))}
        </Box>
      )}
      <Text color={COLORS.muted} wrap="truncate">{fit(tile.note, inner)}</Text>
    </Box>
  )
}

/** Column widths for the grouped rows: the bar goes first as the pane narrows, then the worth. */
export function kindColumns(cols: number) {
  const nameW = 14
  const countW = 5
  const hoursW = 7
  const worthW = 8
  const fixed = nameW + countW + hoursW + worthW + 3
  if (cols - fixed >= 5) return { nameW, countW, hoursW, worthW, barW: cols - fixed - 1 }
  if (cols >= fixed) return { nameW, countW, hoursW, worthW, barW: 0 }
  return { nameW: Math.max(6, cols - countW - hoursW - 2), countW, hoursW, worthW: 0, barW: 0 }
}

function drawKinds(els: Els, report: Report, cols: number): RenderNode {
  const { Box, Text } = els
  const { nameW, countW, hoursW, worthW, barW } = kindColumns(cols)
  const rate = report.settings.rate
  const most = Math.max(...SAVED_GROUPS.flatMap(group => group.rows.map(row => report.kindHours[row.kind])), report.kindHours.workspace, 0)

  // name, bar, tasks, hours, worth: one line, cut to the pane.
  const line = (key: string, name: string, color: string, parts: { kind?: Kind; tasks?: number; hours?: number; bold?: boolean }) => {
    const kind = parts.kind
    const filled = kind !== undefined && most > 0 ? Math.round((report.kindHours[kind] / most) * barW) : 0
    return (
      <Text key={key} wrap="truncate">
        <Text color={color} bold={parts.bold === true}>{padRight(name, nameW)}</Text>
        {barW > 0 && kind !== undefined ? (
          <Text>
            <Text> </Text>
            <Text color={KIND_COLORS[kind]}>{'━'.repeat(filled)}</Text>
            <Text color={COLORS.hairline}>{'━'.repeat(barW - filled)}</Text>
          </Text>
        ) : (
          <Text>{barW > 0 ? ' '.repeat(barW + 1) : ''}</Text>
        )}
        <Text color={COLORS.text}> {padLeft(parts.tasks === undefined ? '' : formatNumber(parts.tasks), countW)}</Text>
        <Text color={COLORS.muted}> {padLeft(parts.hours === undefined ? '' : `${formatHours(parts.hours)}h`, hoursW)}</Text>
        {worthW > 0 ? <Text color={color}> {padLeft(parts.hours === undefined ? '' : signedDollars(parts.hours * rate), worthW)}</Text> : null}
      </Text>
    )
  }

  const header = (key: string, label: string) => (
    <Text key={key} wrap="truncate">
      <Text color={COLORS.muted}>{padRight(label, nameW + (barW > 0 ? barW + 1 : 0))}</Text>
      <Text color={COLORS.muted}>
        {` ${padLeft('tasks', countW)} ${padLeft('hours', hoursW)}${worthW > 0 ? ` ${padLeft('worth', worthW)}` : ''}`}
      </Text>
    </Text>
  )

  const savedTasks = SAVED_GROUPS.reduce((sum, group) => sum + group.rows.reduce((n, row) => n + report.total.kinds[row.kind], 0), 0)
  const offScope = report.total.kinds['off-scope']
  const net = report.hours - report.invested

  return (
    <Box key="kinds" flexDirection="column">
      {header('saved-head', 'TIME SAVED')}
      {SAVED_GROUPS.flatMap(group => [
        line(`group-${group.name}`, `  ${group.name}`, COLORS.text, { bold: true }),
        ...group.rows.map(row =>
          line(`row-${row.kind}`, `    ${row.name}`, COLORS.text, { kind: row.kind, tasks: report.total.kinds[row.kind], hours: report.kindHours[row.kind] }),
        ),
      ])}
      {line('saved-total', '  Saved', COLORS.gold, { tasks: savedTasks, hours: report.hours, bold: true })}
      {header('invested-head', 'TIME INVESTED')}
      {line('row-workspace', '  Workspace', COLORS.text, { kind: 'workspace', tasks: report.total.kinds.workspace, hours: report.invested })}
      {line('net', 'NET', net < 0 ? COLORS.warn : COLORS.good, { hours: net, bold: true })}
      <Text key="off-scope" color={COLORS.muted} wrap="truncate">
        {fit(`Off scope: ${plural(offScope, 'task', 'tasks')} (not counted)`, cols)}
      </Text>
    </Box>
  )
}

function drawModels(els: Els, report: Report, cols: number): RenderNode {
  const { Box, Text } = els
  const models = Object.entries(report.total.models).sort((a, b) => b[1] - a[1])
  const nameW = Math.min(14, Math.max(6, cols - 16))
  const countW = 5
  const barW = Math.max(1, cols - nameW - countW - 2)
  const most = Math.max(...models.map(([, n]) => n), 0)
  return (
    <Box key="models" flexDirection="column">
      {models.map(([model, count]) => {
        const filled = most > 0 ? Math.round((count / most) * barW) : 0
        return (
          <Text wrap="truncate">
            <Text color={COLORS.text}>{padRight(modelName(model), nameW)} </Text>
            <Text color={COLORS.gold}>{'━'.repeat(filled)}</Text>
            <Text color={COLORS.hairline}>{'━'.repeat(barW - filled)}</Text>
            <Text color={COLORS.text}> {padLeft(formatNumber(count), countW)}</Text>
          </Text>
        )
      })}
    </Box>
  )
}

const LEVELS = ['▁', '▂', '▃', '▄', '▅', '▆', '▇', '█']

/** The chart's three rows and label row as plain strings per slot, for drawing and tests. */
export function chartLayout(report: Report, cols: number) {
  const bars = report.chart.shape === 'month' && cols < 30 ? report.chart.bars.slice(-cols) : report.chart.bars
  const n = bars.length
  const slot = report.chart.shape === 'month' ? (cols >= n * 2 ? 2 : 1) : Math.max(1, Math.min(6, Math.floor(cols / n)))
  const barW = report.chart.shape === 'month' ? 1 : Math.max(1, Math.min(3, slot - 1))
  const most = Math.max(...bars.map(bar => bar.value), 0)
  const cells = bars.map(bar => {
    const level = most > 0 ? Math.round((bar.value / most) * 24) : 0
    const rows = [2, 1, 0].map(r => {
      if (bar.isFuture) return ' '.repeat(barW)
      const fill = Math.max(0, Math.min(8, level - r * 8))
      if (fill === 0) return r === 0 && bar.value === 0 ? '▁'.repeat(barW) : ' '.repeat(barW)
      return (LEVELS[fill - 1] ?? '█').repeat(barW)
    })
    return { bar, rows: rows.map(row => row.padEnd(slot)) }
  })
  const labelW = slot
  const labels =
    report.chart.shape === 'month'
      ? null
      : cells.map(({ bar }) => (labelW >= 4 ? bar.label.slice(0, 3) : bar.label.slice(0, 1)).padEnd(labelW))
  return { cells, slot, labels }
}

function drawChart(els: Els, report: Report, cols: number): RenderNode {
  const { Box, Text } = els
  const { cells, labels } = chartLayout(report, cols)
  const colorOf = (bar: ChartBar, row: number) =>
    bar.isCurrent ? COLORS.gold : bar.value === 0 && row === 2 ? COLORS.hairline : COLORS.bar
  const axis =
    labels === null
      ? (() => {
          const used = cells.reduce((sum, cell) => sum + (cell.rows[0]?.length ?? 0), 0)
          const gap = Math.max(1, used - report.chart.from.length - report.chart.to.length)
          return fit(`${report.chart.from}${' '.repeat(gap)}${report.chart.to}`, cols)
        })()
      : labels.join('')
  return (
    <Box key="chart" flexDirection="column">
      {[0, 1, 2].map(row => (
        <Text wrap="truncate">
          {cells.map(({ bar, rows }) => (
            <Text color={colorOf(bar, row)}>{rows[row] ?? ''}</Text>
          ))}
        </Text>
      ))}
      <Text color={COLORS.muted} wrap="truncate">{fit(axis, cols)}</Text>
    </Box>
  )
}

/** The status bar button: a dim chip that opens the pane, beside the engine's own mode labels. */
export function drawStatusButton(els: Els, modes: readonly string[], onOpen: () => void): RenderNode {
  const { Box, Text, Button } = els
  return (
    <Box key="work-report-status" flexDirection="row" gap={1}>
      {modes.length > 0 ? <Text dimColor>{modes.join(' & ')}</Text> : null}
      <Button key="open-report" plain onPress={() => onOpen()}>
        <Text color={COLORS.gold}>Work Report</Text>
      </Button>
    </Box>
  )
}

