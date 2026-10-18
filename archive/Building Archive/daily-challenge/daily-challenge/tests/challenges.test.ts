import { describe, expect, test } from 'claude-code/testing'

import { CHALLENGES, THEMES, TOTAL } from '../hooks/challenges'
import { EMPTY, addDays, bestStreak, complete, nextInOrder, streak, swap, todayOf, undo } from '../hooks/logic'
import type { Progress } from '../types'

const DAY = '2026-10-16'

/** A small seeded random source, so every run tests the same states. */
function seeded(seed: number): () => number {
  let state = seed
  return () => {
    state = (state * 1103515245 + 12345) % 2147483648
    return state / 2147483648
  }
}

function completedSet(ids: number[], day = '2026-01-01'): Progress {
  return { completed: ids.map(id => ({ id, day })), swap: null }
}

describe('the 365 challenges', () => {
  test('there are exactly 365, with no repeated title or task', () => {
    expect(TOTAL).toBe(365)
    expect(CHALLENGES).toHaveLength(365)
    const titles = new Set(CHALLENGES.map(one => one.title.trim().toLowerCase()))
    const tasks = new Set(CHALLENGES.map(one => one.task.trim().toLowerCase()))
    expect(titles.size).toBe(365)
    expect(tasks.size).toBe(365)
    CHALLENGES.forEach((one, index) => expect(one.id).toBe(index + 1))
  })

  test('seven themes of 52, each title two to five words, each task one or two sentences', () => {
    expect(THEMES).toHaveLength(7)
    for (const theme of THEMES) expect(theme.items).toHaveLength(52)
    for (const one of CHALLENGES) {
      const words = one.title.split(/\s+/).length
      expect(words >= 2 && words <= 5, `title "${one.title}" has ${words} words`).toBe(true)
      const sentences = one.task.split(/[.!?](?:\s|$)/).filter(part => part.trim()).length
      expect(sentences >= 1 && sentences <= 2, `task of "${one.title}" has ${sentences} sentences`).toBe(true)
    }
  })

  test('nothing talks down to the person and nothing uses emoji', () => {
    for (const one of CHALLENGES) {
      const text = `${one.title} ${one.task}`
      expect(/\b(lazy|dumb|stupid|silly|idiot|obviously|simply)\b/i.test(text), text).toBe(false)
      expect(/\p{Extended_Pictographic}/u.test(text), text).toBe(false)
      expect(text.includes('—'), text).toBe(false)
    }
  })

  test('any seven days in a row touch all seven themes', () => {
    for (let start = 0; start + 7 <= CHALLENGES.length; start++) {
      const week = new Set(CHALLENGES.slice(start, start + 7).map(one => one.theme))
      expect(week.size, `days ${start + 1} to ${start + 7}`).toBe(7)
    }
  })
})

describe('never repeat', () => {
  test('the next pick is always the first challenge never completed', () => {
    const random = seeded(7)
    for (let round = 0; round < 200; round++) {
      const ids = CHALLENGES.filter(() => random() < 0.5).map(one => one.id)
      const progress = completedSet(ids)
      const next = nextInOrder(progress)
      if (ids.length === TOTAL) {
        expect(next).toBeUndefined()
        continue
      }
      expect(ids.includes(next!.id)).toBe(false)
      for (let id = 1; id < next!.id; id++) expect(ids.includes(id)).toBe(true)
    }
  })

  test('a missed day keeps the same challenge waiting, and only the streak resets', () => {
    let progress = EMPTY
    progress = complete(progress, '2026-10-01').progress!
    progress = complete(progress, '2026-10-02').progress!
    const waiting = todayOf(progress, '2026-10-03')
    expect(streak(progress, '2026-10-03')).toBe(2)
    const later = todayOf(progress, '2026-10-06')
    expect(later).toEqual(waiting)
    expect(streak(progress, '2026-10-06')).toBe(0)
    expect(bestStreak(progress)).toBe(2)
  })

  test('the swap never offers a completed challenge, nor today\'s own', () => {
    const random = seeded(11)
    for (let round = 0; round < 300; round++) {
      const ids = CHALLENGES.filter(() => random() < 0.9).map(one => one.id)
      const progress = completedSet(ids)
      const before = todayOf(progress, DAY)
      const result = swap(progress, DAY, random)
      if (!result.progress) continue
      const picked = result.progress.swap!.id
      expect(ids.includes(picked)).toBe(false)
      if (before.kind === 'challenge') expect(picked).not.toBe(before.challenge.id)
    }
  })

  test('the swap is remembered for the rest of the day and lapses the next day', () => {
    const result = swap(EMPTY, DAY, () => 0.5)
    const swapped = result.progress!
    const first = todayOf(swapped, DAY)
    expect(first.kind === 'challenge' && first.challenge.id).toBe(swapped.swap!.id)
    expect(todayOf(swapped, DAY)).toEqual(first)
    const tomorrow = todayOf(swapped, addDays(DAY, 1))
    expect(tomorrow.kind === 'challenge' && tomorrow.challenge.id).toBe(1)
  })

  test('completing a swapped challenge records that one, and it never comes back', () => {
    let progress = swap(EMPTY, DAY, () => 0.25).progress!
    const picked = progress.swap!.id
    progress = complete(progress, DAY).progress!
    expect(progress.completed).toEqual([{ id: picked, day: DAY }])
    let day = DAY
    for (let index = 0; index < 400; index++) {
      day = addDays(day, 1)
      const now = todayOf(progress, day)
      if (now.kind === 'finished') break
      expect(now.challenge.id).not.toBe(picked)
      progress = complete(progress, day).progress!
    }
    expect(progress.completed).toHaveLength(TOTAL)
  })

  test('the swap is refused when only today\'s challenge is left', () => {
    const progress = completedSet(CHALLENGES.slice(0, -1).map(one => one.id))
    const now = todayOf(progress, DAY)
    expect(now.kind === 'challenge' && now.canSwap).toBe(false)
    expect(swap(progress, DAY, Math.random).progress).toBeUndefined()
  })

  test('with all 365 done the day is finished and nothing can be marked or swapped', () => {
    const progress = completedSet(CHALLENGES.map(one => one.id))
    expect(todayOf(progress, DAY)).toEqual({ kind: 'finished' })
    expect(complete(progress, DAY).progress).toBeUndefined()
    expect(swap(progress, DAY, Math.random).progress).toBeUndefined()
  })
})

describe('streaks', () => {
  test('count days in a row ending today, or yesterday while today is open', () => {
    let progress = EMPTY
    for (const day of ['2026-10-01', '2026-10-02', '2026-10-03', '2026-10-05', '2026-10-06']) {
      progress = complete(progress, day).progress!
    }
    expect(streak(progress, '2026-10-06')).toBe(2)
    expect(streak(progress, '2026-10-07')).toBe(2)
    expect(streak(progress, '2026-10-08')).toBe(0)
    expect(bestStreak(progress)).toBe(3)
    progress = complete(progress, '2026-10-07').progress!
    progress = complete(progress, '2026-10-08').progress!
    expect(streak(progress, '2026-10-08')).toBe(4)
    expect(bestStreak(progress)).toBe(4)
  })

  test('a streak runs across a month and a year end', () => {
    let progress = EMPTY
    for (const day of ['2026-12-30', '2026-12-31', '2027-01-01', '2027-01-02']) {
      progress = complete(progress, day).progress!
    }
    expect(streak(progress, '2027-01-02')).toBe(4)
  })

  test('one completion a day, and undo gives the same challenge back', () => {
    const done = complete(EMPTY, DAY).progress!
    expect(complete(done, DAY).progress).toBeUndefined()
    const undone = undo(done, DAY).progress!
    expect(undone.completed).toHaveLength(0)
    const now = todayOf(undone, DAY)
    expect(now.kind === 'challenge' && now.challenge.id).toBe(1)
    expect(undo(undone, DAY).progress).toBeUndefined()
  })
})
