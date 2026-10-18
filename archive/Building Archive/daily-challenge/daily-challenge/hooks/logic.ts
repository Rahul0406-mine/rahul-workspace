// Pure rules of the mod: which challenge is today's, swaps, completing,
// undoing and streaks. Nothing here touches `$`, so drawing can call it freely.

import type { Progress } from '../types'
import { CHALLENGES, TOTAL, challengeById, type Challenge } from './challenges'

export const EMPTY: Progress = { completed: [], swap: null }

/** The local calendar day of a moment, as YYYY-MM-DD. */
export function dayKey(ms: number): string {
  const date = new Date(ms)
  return [date.getFullYear(), date.getMonth() + 1, date.getDate()]
    .map((part, index) => String(part).padStart(index === 0 ? 4 : 2, '0'))
    .join('-')
}

function toDate(day: string): Date {
  const [year = 1970, month = 1, date = 1] = day.split('-').map(Number)
  return new Date(year, month - 1, date)
}

/** The local day `count` days after `day` (before it when negative). */
export function addDays(day: string, count: number): string {
  const date = toDate(day)
  date.setDate(date.getDate() + count)
  return dayKey(date.getTime())
}

export const WEEKDAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'] as const
export const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'] as const

export function weekdayOf(day: string): string {
  return WEEKDAYS[toDate(day).getDay()] ?? ''
}

/** "Friday 16 October 2026", or shorter forms for a narrow pane. */
export function longDate(day: string, room: number): string {
  const date = toDate(day)
  const month = MONTHS[date.getMonth()] ?? ''
  const forms = [
    `${weekdayOf(day)} ${date.getDate()} ${month} ${date.getFullYear()}`,
    `${date.getDate()} ${month} ${date.getFullYear()}`,
    `${date.getDate()} ${month}`,
  ]
  return forms.find(form => form.length <= room) ?? ''
}

/** Reads whatever was saved and keeps only well-formed entries. */
export function normalize(raw: unknown): Progress {
  if (typeof raw !== 'object' || raw === null) return EMPTY
  const value = raw as { completed?: unknown; swap?: unknown }
  const seen = new Set<number>()
  const completed: Progress['completed'] = []
  if (Array.isArray(value.completed)) {
    for (const entry of value.completed) {
      const id = (entry as { id?: unknown })?.id
      const day = (entry as { day?: unknown })?.day
      if (typeof id !== 'number' || typeof day !== 'string') continue
      if (!challengeById(id) || seen.has(id) || !/^\d{4}-\d{2}-\d{2}$/.test(day)) continue
      seen.add(id)
      completed.push({ id, day })
    }
  }
  const swapRaw = value.swap as { id?: unknown; day?: unknown } | null | undefined
  const swap =
    swapRaw && typeof swapRaw.id === 'number' && typeof swapRaw.day === 'string' && challengeById(swapRaw.id)
      ? { id: swapRaw.id, day: swapRaw.day }
      : null
  return { completed, swap }
}

export function completedIds(progress: Progress): Set<number> {
  return new Set(progress.completed.map(entry => entry.id))
}

/** The first challenge, in order, that was never completed. */
export function nextInOrder(progress: Progress): Challenge | undefined {
  const done = completedIds(progress)
  return CHALLENGES.find(challenge => !done.has(challenge.id))
}

export type Today =
  | { kind: 'finished' }
  | { kind: 'challenge'; challenge: Challenge; isDone: boolean; canSwap: boolean }

/** What today holds: the challenge done today, today's swap, or the next in order. */
export function todayOf(progress: Progress, today: string): Today {
  const doneToday = progress.completed.find(entry => entry.day === today)
  if (doneToday) {
    const challenge = challengeById(doneToday.id)
    if (challenge) return { kind: 'challenge', challenge, isDone: true, canSwap: false }
  }
  const done = completedIds(progress)
  const swapped =
    progress.swap && progress.swap.day === today && !done.has(progress.swap.id) ? challengeById(progress.swap.id) : undefined
  const challenge = swapped ?? nextInOrder(progress)
  if (!challenge) return { kind: 'finished' }
  return { kind: 'challenge', challenge, isDone: false, canSwap: TOTAL - done.size > 1 }
}

export type Change = { progress?: Progress; text: string }

export function complete(progress: Progress, today: string): Change {
  const now = todayOf(progress, today)
  if (now.kind === 'finished') return { text: 'All 365 challenges are complete. There is nothing left to mark.' }
  if (now.isDone) return { text: `Today's challenge is already complete. ${summary(progress, today)}` }
  const next: Progress = { ...progress, completed: [...progress.completed, { id: now.challenge.id, day: today }] }
  return { progress: next, text: `Completed "${now.challenge.title}". ${summary(next, today)}` }
}

export function undo(progress: Progress, today: string): Change {
  const entry = progress.completed.find(one => one.day === today)
  if (!entry) return { text: 'Nothing was completed today, so there is nothing to undo.' }
  const next: Progress = { ...progress, completed: progress.completed.filter(one => one !== entry) }
  return { progress: next, text: `Undone. "${challengeById(entry.id)?.title ?? 'The challenge'}" is today's challenge again.` }
}

/** Swaps today's challenge for a random one never completed; `random` returns 0 to 1. */
export function swap(progress: Progress, today: string, random: () => number): Change {
  const now = todayOf(progress, today)
  if (now.kind === 'finished') return { text: 'All 365 challenges are complete. There is nothing left to swap to.' }
  if (now.isDone) return { text: 'Today\'s challenge is already complete. A new one is waiting tomorrow.' }
  const done = completedIds(progress)
  const pool = CHALLENGES.filter(challenge => !done.has(challenge.id) && challenge.id !== now.challenge.id)
  if (pool.length === 0) return { text: 'This is the last challenge left, so there is nothing to swap to.' }
  const pick = pool[Math.min(pool.length - 1, Math.floor(random() * pool.length))] ?? pool[0]!
  const next: Progress = { ...progress, swap: { id: pick.id, day: today } }
  return { progress: next, text: `Swapped. Today's challenge is now "${pick.title}" (${pick.theme}): ${pick.task}` }
}

function daySet(progress: Progress): Set<string> {
  return new Set(progress.completed.map(entry => entry.day))
}

/** Days in a row with a completion, ending today, or yesterday while today is still open. */
export function streak(progress: Progress, today: string): number {
  const days = daySet(progress)
  let cursor = days.has(today) ? today : addDays(today, -1)
  let count = 0
  while (days.has(cursor)) {
    count++
    cursor = addDays(cursor, -1)
  }
  return count
}

/** The longest run of days in a row ever. */
export function bestStreak(progress: Progress): number {
  const days = [...daySet(progress)].sort()
  let best = 0
  let run = 0
  let previous: string | undefined
  for (const day of days) {
    run = previous !== undefined && addDays(previous, 1) === day ? run + 1 : 1
    best = Math.max(best, run)
    previous = day
  }
  return best
}

export function summary(progress: Progress, today: string): string {
  const days = streak(progress, today)
  return `Day streak: ${days} ${days === 1 ? 'day' : 'days'}. Completed: ${progress.completed.length} of ${TOTAL}.`
}

/** The request Coach me through it puts in the prompt box. */
export function coachRequest(challenge: Challenge): string {
  return (
    `Please coach me through today's Claude Code challenge, one step at a time. ` +
    `The challenge is "${challenge.title}" (${challenge.theme}): ${challenge.task} ` +
    `Give me only the first step, then stop and wait for me to say I am ready before you give the next one.`
  )
}

/** Splits text into lines no wider than `width`, breaking long words. */
export function wrap(text: string, width: number): string[] {
  const room = Math.max(1, width)
  const lines: string[] = []
  let line = ''
  for (const word of text.split(/\s+/).filter(Boolean)) {
    let rest = word
    while (rest.length > room) {
      if (line) {
        lines.push(line)
        line = ''
      }
      lines.push(rest.slice(0, room))
      rest = rest.slice(room)
    }
    if (!line) line = rest
    else if (line.length + 1 + rest.length <= room) line += ' ' + rest
    else {
      lines.push(line)
      line = rest
    }
  }
  if (line) lines.push(line)
  return lines
}
