// The pane's drawing: a pure function of the saved progress, today's date and
// the pane's width. It never writes; the buttons call the actions it is handed.

import type { BoxProps, ButtonProps, ElementConstructor, RenderElement, TextProps } from 'claude-code'
import type { Progress } from '../types'
import { TOTAL } from './challenges'
import { addDays, bestStreak, longDate, streak, todayOf, weekdayOf, wrap } from './logic'

export const GOLD = '#F2C46D'
export const HAIRLINE = '#262B33'
export const MUTED = '#7D8590'
export const TEXT = '#E6EDF3'
export const GREEN = '#3DD68C'
export const AMBER = '#E3B341'
export const INK = '#0D1117'

export const FOOTER = 'If a command is not on your version, ask Claude how to do it.'

export type Elements = {
  Box: ElementConstructor<BoxProps>
  Text: ElementConstructor<TextProps>
  Button: ElementConstructor<ButtonProps>
}

export type Actions = {
  complete: () => void
  coach: () => void
  swap: () => void
  undo: () => void
}

// Heavy box-drawing numerals, three rows tall and three cells wide.
const DIGITS: Record<string, readonly [string, string, string]> = {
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
}

/** The three rows of a number drawn in heavy box-drawing characters. */
export function bigNumber(value: number): [string, string, string] {
  const glyphs = String(Math.max(0, Math.floor(value)))
    .split('')
    .map(digit => DIGITS[digit] ?? DIGITS['0']!)
  return [0, 1, 2].map(row => glyphs.map(glyph => glyph[row]).join(' ')) as [string, string, string]
}

function center(text: string, width: number): string {
  if (width <= 0) return ''
  if (text.length >= width) return text.slice(0, width)
  const left = Math.floor((width - text.length) / 2)
  return ' '.repeat(left) + text + ' '.repeat(width - text.length - left)
}

function spread(left: string, right: string, width: number): string {
  return ' '.repeat(Math.max(1, width - left.length - right.length))
}

type Tile = { label: string; short: string; value: number }

// Three tiles fit side by side from this width; below it they stack.
const TILE_ROW_MIN = 47
// The three chips side by side need this many cells.
const BUTTON_ROW_MIN = 57

function heading(els: Elements, label: string, width: number): RenderElement {
  const { Box, Text } = els
  return (
    <Box flexDirection="column" marginTop={1}>
      <Text wrap="truncate">
        <Text color={MUTED}>{label}</Text>
        <Text color={HAIRLINE}>{' ' + '─'.repeat(Math.max(0, width - label.length - 1))}</Text>
      </Text>
    </Box>
  )
}

function titleBar(els: Elements, today: string, width: number): RenderElement {
  const { Box, Text } = els
  const title = 'DAILY CHALLENGE'
  const date = longDate(today, width - title.length - 2)
  const rule = Math.min(title.length, width)
  return (
    <Box flexDirection="column">
      <Text wrap="truncate">
        <Text color={TEXT} bold>{title}</Text>
        {date ? spread(title, date, width) : ''}
        <Text color={MUTED}>{date}</Text>
      </Text>
      <Text wrap="truncate">
        <Text color={GOLD}>{'━'.repeat(rule)}</Text>
        <Text color={HAIRLINE}>{'─'.repeat(Math.max(0, width - rule))}</Text>
      </Text>
    </Box>
  )
}

function tiles(els: Elements, items: Tile[], width: number): RenderElement {
  const { Box, Text } = els
  const isRow = width >= TILE_ROW_MIN
  const tileWidth = isRow ? Math.floor((width - 2) / 3) : width
  const inner = Math.max(1, tileWidth - 4)
  return (
    <Box flexDirection={isRow ? 'row' : 'column'} columnGap={1} marginTop={1}>
      {items.map(item => (
        <Box borderStyle="round" borderColor={HAIRLINE} flexDirection="column" paddingX={1} width={tileWidth}>
          {bigNumber(item.value).map(row => (
            <Text color={TEXT} bold wrap="truncate">{center(row, inner)}</Text>
          ))}
          <Text color={MUTED} wrap="truncate">{center(item.label.length <= inner ? item.label : item.short, inner)}</Text>
        </Box>
      ))}
    </Box>
  )
}

function chip(els: Elements, key: string, label: string, isMain: boolean, onPress: () => void): RenderElement {
  const { Button, Text } = els
  return (
    <Button key={key} plain onPress={onPress}>
      <Text backgroundColor={isMain ? GOLD : HAIRLINE} color={isMain ? INK : TEXT} bold={isMain}>{` ${label} `}</Text>
    </Button>
  )
}

function lastDays(els: Elements, progress: Progress, today: string, width: number): RenderElement {
  const { Box, Text } = els
  const cell = width >= 42 ? 3 : 2
  const count = Math.max(1, Math.min(14, Math.floor(width / cell)))
  const doneDays = new Set(progress.completed.map(entry => entry.day))
  const days = Array.from({ length: count }, (_, index) => addDays(today, index - count + 1))
  const gap = ' '.repeat(cell - 1)
  return (
    <Box flexDirection="column">
      {heading(els, 'LAST 14 DAYS', width)}
      <Text wrap="truncate">
        {days.map(day =>
          doneDays.has(day) ? <Text color={GREEN}>{'■' + gap}</Text> : <Text color={MUTED}>{'□' + gap}</Text>,
        )}
      </Text>
      <Text wrap="truncate">
        {days.map(day => (
          <Text color={day === today ? TEXT : MUTED} bold={day === today}>{weekdayOf(day).charAt(0) + gap}</Text>
        ))}
      </Text>
    </Box>
  )
}

function year(els: Elements, progress: Progress, width: number): RenderElement {
  const { Box, Text } = els
  const done = progress.completed.length
  const filled = done === 0 ? 0 : done >= TOTAL ? width : Math.max(1, Math.round((done / TOTAL) * width))
  const left = `${done} done`
  const right = `${TOTAL - done} to go`
  return (
    <Box flexDirection="column">
      {heading(els, 'YOUR YEAR', width)}
      <Text wrap="truncate">
        <Text color={GOLD}>{'━'.repeat(filled)}</Text>
        <Text color={HAIRLINE}>{'━'.repeat(Math.max(0, width - filled))}</Text>
      </Text>
      <Text wrap="truncate">
        <Text color={GREEN}>{left}</Text>
        {spread(left, right, width)}
        <Text color={MUTED}>{right}</Text>
      </Text>
    </Box>
  )
}

/** The whole pane for `progress` on `today`, every row sized to `columns`. */
export function drawPane(els: Elements, progress: Progress, today: string, columns: number, actions: Actions): RenderElement {
  const { Box, Text, Button } = els
  const width = Math.max(16, Math.floor(columns))
  const now = todayOf(progress, today)
  const current = streak(progress, today)
  const counts: Tile[] = [
    { label: 'DAY STREAK', short: 'STREAK', value: current },
    { label: `COMPLETED OF ${TOTAL}`, short: 'COMPLETED', value: progress.completed.length },
    { label: 'BEST STREAK', short: 'BEST', value: bestStreak(progress) },
  ]
  const inner = width - 4

  let body: RenderElement
  if (now.kind === 'finished') {
    body = (
      <Box flexDirection="column">
        {heading(els, 'ALL DONE', width)}
        <Box borderStyle="round" borderColor={GREEN} flexDirection="column" paddingX={1} width={width}>
          {wrap(`All ${TOTAL} challenges are complete.`, inner).map(line => (
            <Text color={GREEN} bold wrap="truncate">{line}</Text>
          ))}
          {wrap('You practised Claude Code every day of a full year of challenges. Nothing repeats, so there is nothing new to offer here.', inner).map(line => (
            <Text color={TEXT} wrap="truncate">{line}</Text>
          ))}
        </Box>
      </Box>
    )
  } else {
    const { challenge, isDone, canSwap } = now
    const label = challenge.theme.toUpperCase()
    const number = `Challenge ${challenge.id} of ${TOTAL}`
    const fitsRow = width >= BUTTON_ROW_MIN
    body = (
      <Box flexDirection="column">
        {heading(els, "TODAY'S CHALLENGE", width)}
        <Box borderStyle="round" borderColor={isDone ? GREEN : GOLD} flexDirection="column" paddingX={1} width={width}>
          <Text wrap="truncate">
            <Text color={challenge.color} bold>{label}</Text>
            {label.length + number.length + 1 <= inner ? spread(label, number, inner) : ''}
            <Text color={MUTED}>{label.length + number.length + 1 <= inner ? number : ''}</Text>
          </Text>
          {wrap(challenge.title, inner).map(line => (
            <Text color={TEXT} bold wrap="truncate">{line}</Text>
          ))}
          <Text> </Text>
          {wrap(challenge.task, inner).map(line => (
            <Text color={TEXT} wrap="truncate">{line}</Text>
          ))}
        </Box>
        {isDone ? (
          <Box flexDirection="column" marginTop={1}>
            <Text color={GREEN} bold wrap="truncate">Completed today</Text>
            {wrap('A new challenge is waiting for you tomorrow.', width).map(line => (
              <Text color={MUTED} wrap="truncate">{line}</Text>
            ))}
            <Box marginTop={1}>
              <Button key="undo" plain onPress={actions.undo}>
                <Text color={MUTED}>Undo</Text>
              </Button>
            </Box>
          </Box>
        ) : (
          <Box flexDirection="column" marginTop={1}>
            <Box flexDirection={fitsRow ? 'row' : 'column'} columnGap={1}>
              {chip(els, 'complete', 'Mark complete', true, actions.complete)}
              {chip(els, 'coach', 'Coach me through it', false, actions.coach)}
              {canSwap ? chip(els, 'swap', 'Give me another', false, actions.swap) : null}
            </Box>
            {current > 0
              ? wrap(`Complete today's challenge to keep your ${current}-day streak going.`, width).map(line => (
                  <Text color={AMBER} wrap="truncate">{line}</Text>
                ))
              : null}
          </Box>
        )}
      </Box>
    )
  }

  return (
    <Box flexDirection="column" width={width}>
      {titleBar(els, today, width)}
      {tiles(els, counts, width)}
      {body}
      {lastDays(els, progress, today, width)}
      {year(els, progress, width)}
      <Box flexDirection="column" marginTop={1}>
        {wrap(FOOTER, width).map(line => (
          <Text color={MUTED} wrap="truncate">{line}</Text>
        ))}
      </Box>
    </Box>
  )
}
