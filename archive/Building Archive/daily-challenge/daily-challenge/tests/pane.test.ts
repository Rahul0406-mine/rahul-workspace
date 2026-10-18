import { describe, expect, mock, test } from 'claude-code/testing'
import type { On } from 'claude-code'

import { CHALLENGES, TOTAL } from '../hooks/challenges'

const PLUGIN = 'daily-challenge'
const SURFACES = ['terminal', 'desktop'] as const
const OCT_16 = new Date(2026, 9, 16, 12).getTime()
const ONE_DAY = 24 * 60 * 60 * 1000

function paneProps(bodyColumns: number) {
  return {
    title: 'Daily Challenge',
    isFocused: true,
    bodyColumns,
    placement: 'dock' as const,
    scroll: { offset: 0, bodyRows: 60 },
    view: {},
  }
}

/** The world beneath the mod: a store, a clock, and records of what it opened, closed, filled and toasted. */
function world(on: On, entries: Record<string, unknown> = {}, now = OCT_16) {
  const store = new Map<string, unknown>(Object.entries(entries))
  on('store.get', (_$, e) => ({ value: store.get(e.key) }))
  on('store.set', (_$, e) => {
    store.set(e.key, JSON.parse(JSON.stringify(e.value)))
    return { value: undefined }
  })
  const clock = mock.clock(on, { now })
  const seen = { opened: [] as string[], closed: [] as string[], filled: [] as string[], toasts: [] as string[] }
  on('ui.open', (_$, e) => {
    seen.opened.push(e.id)
    return { value: { isPlaced: true as const } }
  })
  on('ui.close', (_$, e) => {
    seen.closed.push(e.id)
    return { value: undefined }
  })
  on('prompt.read', () => ({ value: { text: '', cursor: 0 } }))
  on('prompt.fill', (_$, e) => {
    seen.filled.push(e.text)
    return { isFilled: true, text: e.text, cursor: e.text.length }
  })
  on('ui.toast', (_$, e) => {
    seen.toasts.push(e.text)
    return { value: undefined }
  })
  return { clock, seen, saved: () => store.get('progress') }
}

async function textOf(ui: { findAll: (query: { type?: string }) => Promise<{ text: string }[]> }): Promise<string> {
  return (await ui.findAll({ type: 'Box' }))[0]?.text ?? ''
}

describe('the pane', () => {
  test('shows today\'s challenge, and Mark complete then Undo work', async ($, on) => {
    const { saved } = world(on)
    for (const surface of SURFACES) {
      const ui = await $.ui.mount({ plugin: PLUGIN, surface, component: 'Pane', requestId: PLUGIN, props: paneProps(80) })
      const first = CHALLENGES[0]!
      expect(await textOf(ui)).toContain(first.title)
      expect(await textOf(ui)).toContain("TODAY'S CHALLENGE")
      expect(await ui.find({ type: 'Button', key: 'swap' })).toBeDefined()

      await ui.press({ key: 'complete' })
      expect(await textOf(ui)).toContain('Completed today')
      expect(await textOf(ui)).toContain('A new challenge is waiting for you tomorrow.')
      expect(await ui.find({ type: 'Button', key: 'complete' })).toBeUndefined()
      expect(saved()).toEqual({ completed: [{ id: 1, day: '2026-10-16' }], swap: null })

      await ui.press({ key: 'undo' })
      expect(await textOf(ui)).not.toContain('Completed today')
      expect(await ui.find({ type: 'Button', key: 'complete' })).toBeDefined()
      await ui.unmount()
    }
  })

  test('Give me another swaps to a challenge never completed and keeps it for the day', async ($, on) => {
    const { saved: stored } = world(on, { progress: { completed: [{ id: 2, day: '2026-10-10' }, { id: 3, day: '2026-10-11' }], swap: null } })
    const ui = await $.ui.mount({ plugin: PLUGIN, surface: 'terminal', component: 'Pane', requestId: PLUGIN, props: paneProps(90) })
    expect(await textOf(ui)).toContain(CHALLENGES[0]!.title)
    await ui.press({ key: 'swap' })
    const saved = stored() as { swap: { id: number; day: string } }
    expect([1, 2, 3]).not.toContain(saved.swap.id)
    expect(saved.swap.day).toBe('2026-10-16')
    expect(await textOf(ui)).toContain(CHALLENGES[saved.swap.id - 1]!.title)
    await ui.redraw()
    expect(await textOf(ui)).toContain(CHALLENGES[saved.swap.id - 1]!.title)
  })

  test('Give me another is hidden when nothing else is left', async ($, on) => {
    const ids = CHALLENGES.slice(0, -1).map(one => ({ id: one.id, day: '2026-01-01' }))
    world(on, { progress: { completed: ids, swap: null } })
    const ui = await $.ui.mount({ plugin: PLUGIN, surface: 'terminal', component: 'Pane', requestId: PLUGIN, props: paneProps(90) })
    expect(await ui.find({ type: 'Button', key: 'complete' })).toBeDefined()
    expect(await ui.find({ type: 'Button', key: 'swap' })).toBeUndefined()
  })

  test('Coach me through it closes the pane and fills the prompt with a step-by-step request', async ($, on) => {
    const { seen } = world(on)
    const ui = await $.ui.mount({ plugin: PLUGIN, surface: 'terminal', component: 'Pane', requestId: PLUGIN, props: paneProps(80) })
    await ui.press({ key: 'coach' })
    expect(seen.closed).toEqual([PLUGIN])
    expect(seen.filled).toHaveLength(1)
    expect(seen.filled[0]).toContain(CHALLENGES[0]!.title)
    expect(seen.filled[0]).toContain('one step at a time')
    expect(seen.filled[0]).toContain('wait for me')
    expect(seen.toasts).toHaveLength(0)
  })

  test('shows the finished screen when all 365 are done', async ($, on) => {
    world(on, { progress: { completed: CHALLENGES.map(one => ({ id: one.id, day: '2026-01-01' })), swap: null } })
    const ui = await $.ui.mount({ plugin: PLUGIN, surface: 'terminal', component: 'Pane', requestId: PLUGIN, props: paneProps(80) })
    expect(await textOf(ui)).toContain(`All ${TOTAL} challenges are complete.`)
    expect(await ui.findAll({ type: 'Button' })).toHaveLength(0)
  })

  test('every row fits the pane at a narrow and a wide width', async ($, on) => {
    world(on, { progress: { completed: [{ id: 1, day: '2026-10-15' }], swap: null } })
    for (const width of [24, 36, 50, 120]) {
      const ui = await $.ui.mount({ plugin: PLUGIN, surface: 'terminal', component: 'Pane', requestId: PLUGIN, props: paneProps(width) })
      const rows = await ui.findAll({ type: 'Text' })
      expect(rows.length).toBeGreaterThan(10)
      for (const row of rows) expect(row.text.length, `"${row.text}" at width ${width}`).toBeLessThanOrEqual(width)
      await ui.unmount()
    }
  })

  test('the streak tiles follow completions across several days', async ($, on) => {
    const { clock, saved: stored } = world(on)
    const ui = await $.ui.mount({ plugin: PLUGIN, surface: 'terminal', component: 'Pane', requestId: PLUGIN, props: paneProps(80) })
    for (let day = 0; day < 3; day++) {
      await ui.press({ key: 'complete' })
      await clock.advance(ONE_DAY)
      await ui.redraw()
    }
    const saved = stored() as { completed: { id: number }[] }
    expect(saved.completed.map(entry => entry.id)).toEqual([1, 2, 3])
    expect(await textOf(ui)).toContain(CHALLENGES[3]!.title)
    expect(await textOf(ui)).toContain('keep your 3-day streak')
  })
})

describe('the command and the status bar button', () => {
  test('/challenge answers with today\'s challenge and opens the pane', async ($, on) => {
    const { seen, clock } = world(on)
    const result = await $.command.run({ command: 'challenge', args: '' })
    expect(result.text).toContain(CHALLENGES[0]!.title)
    await clock.settle()
    expect(seen.opened).toEqual([PLUGIN])
  })

  test('/challenge done and /challenge another reply with plain sentences', async ($, on) => {
    world(on)
    const swapped = await $.command.run({ command: 'challenge', args: 'another' })
    expect(swapped.text).toStartWith('Swapped.')
    const done = await $.command.run({ command: 'challenge', args: 'done' })
    expect(done.text).toContain('Day streak: 1 day. Completed: 1 of 365.')
    const again = await $.command.run({ command: 'challenge', args: 'done' })
    expect(again.text).toContain('already complete')
    const other = await $.command.run({ command: 'challenge', args: 'something' })
    expect(other.text).toContain('/challenge done')
  })

  test('a failure in the command still returns a plain sentence', async ($, on) => {
    on('store.get', () => {
      throw new Error('store is down')
    })
    mock.clock(on, { now: OCT_16 })
    on('state.get', () => {
      throw new Error('state is down')
    })
    const result = await $.command.run({ command: 'challenge', args: 'done' })
    expect(result.text).toContain('could not do that just now')
  })

  test('the status bar button opens the pane', async ($, on) => {
    const { seen } = world(on)
    for (const surface of SURFACES) {
      const ui = await $.ui.mount({ plugin: PLUGIN, surface, component: 'SessionMode', props: { modes: ['plan mode'] } })
      expect((await ui.find({ type: 'Button', key: 'open-challenge' }))?.text).toBe('challenge')
      expect(await textOf(ui)).toContain('plan mode')
      await ui.press({ key: 'open-challenge' })
      await ui.unmount()
    }
    expect(seen.opened).toEqual([PLUGIN, PLUGIN])
  })
})
