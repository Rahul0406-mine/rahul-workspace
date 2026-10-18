import type { EngineInterface, Register } from 'claude-code'

import type { Progress } from '../types'
import { TOTAL } from './challenges'
import { type Change, coachRequest, complete, dayKey, normalize, summary, swap, todayOf, undo } from './logic'
import { drawPane, type Actions } from './view'

const PANE = 'daily-challenge'
const TITLE = 'Daily Challenge'
const STORE_KEY = 'progress'
const PROGRESS = { plugin: 'daily-challenge', key: 'progress' } as const

const USAGE =
  'Use /challenge to open today\'s challenge, /challenge done to mark it complete, or /challenge another to swap it for a different one.'
const FAILED = 'Daily Challenge could not do that just now. Try again, and reopen Claude Code if it keeps happening.'

/** The saved progress: the session's copy once written, else the store's. Reads only. */
async function load($: EngineInterface): Promise<Progress> {
  const held = await $.state.get(PROGRESS)
  if (held.version > 0 && held.value) return normalize(held.value)
  return normalize(await $.store.get(STORE_KEY))
}

async function today($: EngineInterface): Promise<string> {
  return dayKey(await $.clock.now())
}

/** Applies one change to the progress and saves it to the session and the store. */
async function apply($: EngineInterface, change: (progress: Progress, day: string) => Change): Promise<string> {
  const day = await today($)
  const result = change(await load($), day)
  if (result.progress) {
    await $.state.set(PROGRESS, result.progress)
    await $.store.set(STORE_KEY, result.progress)
  }
  return result.text
}

function openPane($: EngineInterface): Promise<unknown> {
  return $.ui.open({ id: PANE, title: TITLE, focus: true })
}

async function describeToday($: EngineInterface): Promise<string> {
  const progress = await load($)
  const day = await today($)
  const now = todayOf(progress, day)
  if (now.kind === 'finished') return `All ${TOTAL} challenges are complete. ${summary(progress, day)}`
  const { challenge, isDone } = now
  const head = isDone ? 'Completed today' : "Today's challenge"
  return `${head} (${challenge.theme}): ${challenge.title}. ${challenge.task} ${summary(progress, day)}`
}

async function coach($: EngineInterface): Promise<void> {
  const now = todayOf(await load($), await today($))
  if (now.kind !== 'challenge') return
  const text = coachRequest(now.challenge)
  await $.ui.close({ id: PANE })
  const box = await $.prompt.read()
  await $.prompt.fill(box.text.trim() ? { text: '\n\n' + text, mode: 'append' } : { text, mode: 'replace' })
}

/** The pane's buttons. A failure is said once as a toast, since it needs the person. */
function actionsFor($: EngineInterface): Actions {
  const run = (work: () => Promise<unknown>) => () => {
    void work().catch(() => $.ui.toast(FAILED))
  }
  return {
    complete: run(() => apply($, complete)),
    swap: run(() => apply($, (progress, day) => swap(progress, day, Math.random))),
    undo: run(() => apply($, undo)),
    coach: run(() => coach($)),
  }
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    try {
      await $.command.register({
        name: 'challenge',
        description: 'Open today\'s Claude Code challenge (add "done" to complete it, "another" to swap it)',
        argumentHint: '[done | another]',
      })
      const held = await $.state.get(PROGRESS)
      if (held.version === 0) await $.state.set(PROGRESS, normalize(await $.store.get(STORE_KEY)))
    } catch {
      // The command or the saved progress could not be set up; the pane still reads the store.
    }
    return next(e)
  })

  on('command.run', { command: 'challenge' }, async ($, e) => {
    const word = e.args.trim().toLowerCase()
    if (word === '' || word === 'open') {
      const text = await describeToday($)
      void openPane($).catch(() => undefined)
      return { text }
    }
    if (word === 'done') return { text: await apply($, complete) }
    if (word === 'another') return { text: await apply($, (progress, day) => swap(progress, day, Math.random)) }
    return { text: USAGE }
  }).catch(() => ({ text: FAILED }))

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Button } = $.ui.resolve(e)
    const progress = await load($)
    const day = await today($)
    return drawPane({ Box, Text, Button }, progress, day, e.props.bodyColumns, actionsFor($))
  })

  // The status bar button: the footer's mode labels as the engine has them, then one quiet button.
  on('ui.render', { component: 'SessionMode' }, async ($, e) => {
    const { Box, Text, Button } = $.ui.resolve(e)
    const now = todayOf(await load($), await today($))
    const label = now.kind === 'finished' ? 'challenge: all done' : now.isDone ? 'challenge done' : 'challenge'
    return (
      <Box flexDirection="row" columnGap={1}>
        {e.props.modes.length > 0 ? <Text dimColor>{e.props.modes.join(' & ')}</Text> : null}
        <Button key="open-challenge" plain dimColor onPress={() => void openPane($).catch(() => undefined)}>
          {label}
        </Button>
      </Box>
    )
  }).catch(($, e, next) => next(e))
}
