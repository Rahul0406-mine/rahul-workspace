// Prompt Upgrade: a rough prompt goes to a pane, up to three quick questions
// are asked, the prompt is rewritten and shown beside the original. Nothing
// is sent until the person presses Run.
import { atom, read, update } from 'claude-code'
import type { EngineInterface, ModelCompleteResult, Register } from 'claude-code'

import type { Answer, Flow, HistoryItem } from '../types'
import {
  QUESTIONS_SYSTEM,
  REWRITE_SYSTEM,
  bigDigits,
  countWords,
  fit,
  questionsPrompt,
  readQuestions,
  readRewrite,
  rewritePrompt,
  route,
} from './logic'

type Engine = EngineInterface

const PANE = 'prompt-upgrade'
const TITLE = 'PROMPT UPGRADE'
const QUESTIONS_MODEL = 'haiku'
const REWRITE_MODEL = 'sonnet'
const HISTORY_SIZE = 20

const GOLD = '#F2C46D'
const HAIR = '#262B33'
const MUTED = '#7D8590'
const TEXT = '#E6EDF3'
const GREEN = '#3DD68C'
const AMBER = '#E3B341'
const INK = '#0D1117'

const flowAtom = atom({ plugin: 'prompt-upgrade', key: 'flow' } as const, null)
const autoAtom = atom({ plugin: 'prompt-upgrade', key: 'auto' } as const, false)
const historyAtom = atom({ plugin: 'prompt-upgrade', key: 'history' } as const, [])
const viewAtom = atom({ plugin: 'prompt-upgrade', key: 'view' } as const, 'flow')

const NARROW_LINE = 'Prompt Upgrade: the window is too narrow for the pane, so your words are back in the prompt box.'

// Module variables are lost on a reload; only work in flight lives here.
const calls = new Map<string, AbortController>()
let draft: string | null = null
let serial = 0

async function newId($: Engine): Promise<string> {
  serial += 1
  return `${await $.clock.now()}-${serial}-${Math.floor(Math.random() * 1e6)}`
}

function fresh(id: string, original: string, step: Flow['step']): Flow {
  return {
    id, source: 'new', original, step, questions: [], answers: [], otherOpen: null,
    upgraded: '', added: [], editing: false, copied: false, pending: null, error: null,
  }
}

async function setFlow($: Engine, id: string, fn: (f: Flow) => Flow | null): Promise<void> {
  await update($, flowAtom, f => (f && f.id === id ? fn(f) : f))
}

/** Opens the pane; where it cannot be drawn, gives the words back to the prompt box. */
async function openPane($: Engine, words: string, sayWhy: boolean): Promise<boolean> {
  const opened = await $.ui.open({ id: PANE, title: 'Prompt Upgrade', focus: true, closeOnEscape: true })
  if (opened.isPlaced) return true
  await update($, flowAtom, () => null)
  await closePane($)
  if (words) await $.prompt.fill({ text: words })
  if (sayWhy) $.ui.log(NARROW_LINE)
  return false
}

async function closePane($: Engine): Promise<void> {
  try {
    await $.ui.close({ id: PANE })
  } catch {
    // A pane that is already gone needs nothing.
  }
}

/** Starts an upgrade of `original`; false when the pane could not be drawn. */
async function begin($: Engine, original: string, sayWhy: boolean): Promise<boolean> {
  const id = await newId($)
  draft = null
  await update($, viewAtom, () => 'flow')
  await update($, flowAtom, () => fresh(id, original, 'reading'))
  if (!(await openPane($, original, sayWhy))) return false
  void askQuestions($, id)
  return true
}

function failText(r: ModelCompleteResult): string {
  if (r.isAnswered) return 'the reply could not be read'
  if (r.reason === 'aborted') return 'the call took too long'
  if (r.reason === 'empty-reply') return 'the model sent back nothing'
  if (r.reason === 'api-error') return `the API answered with an error (${r.error}${r.status ? `, ${r.status}` : ''})`
  return 'the call did not go through'
}

/** Marks a call as in flight and answers its token, or undefined when the upgrade is gone. */
async function startCall($: Engine, id: string, kind: 'questions' | 'rewrite', step: Flow['step']): Promise<string | undefined> {
  const token = await newId($)
  let isLive = false
  await setFlow($, id, f => {
    isLive = true
    return { ...f, step, pending: { kind, token }, error: null }
  })
  if (!isLive) return undefined
  calls.get(id)?.abort()
  calls.set(id, new AbortController())
  return token
}

async function stillWaiting($: Engine, id: string, token: string): Promise<boolean> {
  const f = await read($, flowAtom)
  return Boolean(f && f.id === id && f.pending?.token === token)
}

async function fail($: Engine, id: string, token: string, during: 'questions' | 'rewrite', message: string): Promise<void> {
  if (!(await stillWaiting($, id, token))) return
  await setFlow($, id, f => ({ ...f, step: 'error', pending: null, error: { during, message } }))
}

async function complete($: Engine, id: string, request: Parameters<Engine['model']['complete']>[0]): Promise<ModelCompleteResult | string> {
  try {
    return await $.model.complete(request, { signal: calls.get(id)?.signal })
  } catch (err) {
    return err instanceof Error && err.message ? err.message : 'the call was refused'
  }
}

async function askQuestions($: Engine, id: string): Promise<void> {
  const token = await startCall($, id, 'questions', 'reading')
  if (!token) return
  const flow = await read($, flowAtom)
  if (!flow) return
  const r = await complete($, id, {
    model: QUESTIONS_MODEL, system: QUESTIONS_SYSTEM, prompt: questionsPrompt(flow.original),
    maxTokens: 800, effort: 'low', timeoutMs: 45000,
  })
  if (!(await stillWaiting($, id, token))) return
  if (typeof r === 'string') return fail($, id, token, 'questions', r)
  if (!r.isAnswered) return fail($, id, token, 'questions', failText(r))
  // Questions only help; an unreadable list goes straight to the rewrite.
  const questions = readQuestions(r.text) ?? []
  if (questions.length === 0) {
    await setFlow($, id, f => ({ ...f, questions: [], answers: [], pending: null }))
    return rewrite($, id)
  }
  await setFlow($, id, f => ({ ...f, step: 'questions', questions, answers: questions.map(() => null), pending: null }))
}

async function rewrite($: Engine, id: string): Promise<void> {
  const token = await startCall($, id, 'rewrite', 'rewrite')
  if (!token) return
  const flow = await read($, flowAtom)
  if (!flow) return
  const r = await complete($, id, {
    model: REWRITE_MODEL, system: REWRITE_SYSTEM,
    prompt: rewritePrompt(flow.original, flow.questions, flow.answers),
    maxTokens: 2500, timeoutMs: 90000,
  })
  if (!(await stillWaiting($, id, token))) return
  if (typeof r === 'string') return fail($, id, token, 'rewrite', r)
  if (!r.isAnswered) return fail($, id, token, 'rewrite', failText(r))
  const got = readRewrite(r.text)
  if (!got) return fail($, id, token, 'rewrite', 'the reply could not be read')
  draft = null
  await setFlow($, id, f => ({ ...f, step: 'review', pending: null, upgraded: got.upgraded, added: got.added }))
  await remember($, { id, at: await $.clock.now(), original: flow.original, upgraded: got.upgraded, added: got.added, ran: false })
}

async function remember($: Engine, item: HistoryItem): Promise<void> {
  const next = await update($, historyAtom, list => [item, ...list.filter(one => one.id !== item.id)].slice(0, HISTORY_SIZE))
  await $.store.set('history', next)
}

async function answer($: Engine, id: string, index: number, given: Answer): Promise<void> {
  let isReady = false
  await setFlow($, id, f => {
    if (f.step !== 'questions') return f
    const answers = f.answers.slice()
    answers[index] = given
    isReady = answers.every(a => a !== null)
    return { ...f, answers, otherOpen: null }
  })
  if (isReady) void rewrite($, id)
}

async function skipRest($: Engine, id: string): Promise<void> {
  await setFlow($, id, f => ({ ...f, answers: f.answers.map(a => a ?? { kind: 'skip' as const }), otherOpen: null }))
  void rewrite($, id)
}

/** Sends `text` as the person's own words and closes the pane. */
async function runIt($: Engine, text: string): Promise<void> {
  const f = await read($, flowAtom)
  const sent = text.trim()
  if (!f || !sent) return
  draft = null
  calls.get(f.id)?.abort()
  const list = await read($, historyAtom)
  if (list.some(one => one.id === f.id)) {
    await remember($, { ...list.find(one => one.id === f.id)!, upgraded: sent, ran: true })
  }
  await update($, flowAtom, () => null)
  await update($, viewAtom, () => 'flow')
  await closePane($)
  // A plugin's prompt arrives with origin `plugin`, which the automatic mode never takes.
  void $.prompt.submit({ text: sent, asUser: true })
}

/** Ends the upgrade; the original goes back to the prompt box so nothing is lost. */
async function cancel($: Engine, shouldClose: boolean): Promise<void> {
  const f = await read($, flowAtom)
  if (f) calls.get(f.id)?.abort()
  draft = null
  await update($, flowAtom, () => null)
  await update($, viewAtom, () => 'flow')
  if (shouldClose) await closePane($)
  if (f && f.source === 'new' && f.original) await $.prompt.fill({ text: f.original })
}

async function openFromHistory($: Engine, item: HistoryItem): Promise<void> {
  draft = null
  await update($, flowAtom, () => ({
    ...fresh(item.id, item.original, 'review'), source: 'history' as const, upgraded: item.upgraded, added: item.added,
  }))
  await update($, viewAtom, () => 'flow')
}

async function setAuto($: Engine, isOn: boolean): Promise<void> {
  await update($, autoAtom, () => isOn)
  await $.store.set('auto', isOn)
}

/** After a reload: the pane comes back and a call that was in flight starts again. */
async function resume($: Engine): Promise<void> {
  const f = await read($, flowAtom)
  if (!f) return
  const panes = await $.ui.panes()
  if (!panes.some(p => p.id === PANE)) await $.ui.open({ id: PANE, title: 'Prompt Upgrade' })
  if (f.pending?.kind === 'questions') void askQuestions($, f.id)
  else if (f.pending?.kind === 'rewrite') void rewrite($, f.id)
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const r = await next(e)
    try {
      await $.command.register({
        name: 'better',
        description: 'Upgrade a rough prompt before sending it: /better <prompt>, on, off, or history (Prompt Upgrade)',
        argumentHint: '[prompt | on | off | history]',
        immediate: true,
      })
      const savedAuto = await $.store.get('auto')
      const savedHistory = await $.store.get('history')
      await update($, autoAtom, () => savedAuto === true)
      await update($, historyAtom, () => (Array.isArray(savedHistory) ? (savedHistory as HistoryItem[]).slice(0, HISTORY_SIZE) : []))
      void resume($)
    } catch (err) {
      $.ui.log(`Prompt Upgrade could not start: ${err instanceof Error ? err.message : String(err)}`)
    }
    return r
  })

  on('command.run', { command: 'better' }, async ($, e) => {
    const args = e.args.trim()
    const word = args.toLowerCase()
    if (word === 'on') {
      await setAuto($, true)
      return { text: 'Prompt Upgrade automatic mode is on: prompts you type open in the pane first. Start a prompt with > to send it as typed.' }
    }
    if (word === 'off') {
      await setAuto($, false)
      return { text: 'Prompt Upgrade automatic mode is off: prompts are sent as typed.' }
    }
    if (word === 'history') {
      await update($, viewAtom, () => 'history')
      void openPane($, '', true)
      return { text: 'Prompt Upgrade: your last upgrades are in the pane.' }
    }
    if (args === '') {
      const id = await newId($)
      draft = null
      await update($, viewAtom, () => 'flow')
      await update($, flowAtom, () => fresh(id, '', 'input'))
      void openPane($, '', true)
      return { text: 'Prompt Upgrade: type your rough prompt in the pane.' }
    }
    void begin($, args, true)
    return { text: 'Prompt Upgrade: upgrading your prompt in the pane. Nothing is sent until you press Run.' }
  }).catch(() => ({ text: 'Prompt Upgrade could not run that command. Nothing was sent.' }))

  on('prompt.submit', async ($, e, next) => {
    const way = route(e, await read($, autoAtom))
    if (way.kind === 'pass') return next(e)
    if (way.kind === 'strip') return next({ ...e, text: way.text })
    const isPlaced = await begin($, e.text.trim(), false)
    return { drop: isPlaced ? 'Prompt Upgrade: this prompt is in the pane. Nothing is sent until you press Run.' : NARROW_LINE }
  }).catch(($, e, next) => next(e))

  on('ui.close', async ($, e, next) => {
    const r = await next(e)
    if (e.id === PANE && e.origin.kind === 'person') await cancel($, false)
    return r
  }).catch(($, e, next) => next(e))

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    if (e.surface === 'mobile') {
      const { Text } = $.ui.resolve(e)
      return <Text>Prompt Upgrade needs a surface that can type: open it in the terminal or the desktop app.</Text>
    }
    const { Box, Text, Button, Input } = $.ui.resolve(e)
    const width = Math.max(24, e.props.bodyColumns)
    const flow = await read($, flowAtom)
    const view = await read($, viewAtom)
    const history = await read($, historyAtom)

    const gold = (label: string, key: string, onPress: () => unknown, isFirst = false) => (
      <Button key={key} plain autoFocus={isFirst ? true : undefined} onPress={() => void onPress()}>
        <Text backgroundColor={GOLD} color={INK} bold>{` ${label} `}</Text>
      </Button>
    )
    const slate = (label: string, key: string, onPress: () => unknown) => (
      <Button key={key} plain onPress={() => void onPress()}>
        <Text backgroundColor={HAIR} color={TEXT}>{` ${fit(label, width - 4)} `}</Text>
      </Button>
    )
    const quiet = (label: string, key: string, onPress: () => unknown) => (
      <Button key={key} plain onPress={() => void onPress()}>
        <Text color={MUTED}>{label}</Text>
      </Button>
    )

    const title = (
      <Box flexDirection="column">
        <Text bold color={TEXT} wrap="truncate">{TITLE}</Text>
        <Text wrap="truncate">
          <Text color={GOLD}>{'━'.repeat(TITLE.length)}</Text>
          <Text color={HAIR}>{'─'.repeat(Math.max(0, width - TITLE.length))}</Text>
        </Text>
      </Box>
    )
    const heading = (label: string) => (
      <Text wrap="truncate">
        <Text color={MUTED}>{label} </Text>
        <Text color={HAIR}>{'─'.repeat(Math.max(0, width - label.length - 1))}</Text>
      </Text>
    )
    const card = (label: string, body: string, border: string, cardWidth: number) => (
      <Box flexDirection="column" borderStyle="round" borderColor={border} paddingX={1} width={cardWidth}>
        <Text color={MUTED} wrap="truncate">{label}</Text>
        <Text color={TEXT}>{body || ' '}</Text>
      </Box>
    )

    if (view === 'history') {
      return (
        <Box flexDirection="column" width={width}>
          {title}
          {heading('LAST UPGRADES')}
          {history.length === 0 && <Text color={MUTED}>No upgrades yet. Run /better with a prompt to make one.</Text>}
          {history.map(item => (
            <Button key={`item-${item.id}`} plain onPress={() => void openFromHistory($, item)}>
              <Text color={item.ran ? GREEN : MUTED}>{item.ran ? '✓ ' : '  '}</Text>
              <Text color={TEXT}>{fit(item.original, width - 3)}</Text>
            </Button>
          ))}
          <Box marginTop={1}>
            {quiet(flow ? 'Back' : 'Close', 'back', () =>
              flow ? update($, viewAtom, () => 'flow' as const) : closePane($))}
          </Box>
        </Box>
      )
    }

    if (!flow) {
      return (
        <Box flexDirection="column" width={width}>
          {title}
          <Text color={MUTED}>Nothing to upgrade. Run /better with a prompt.</Text>
          {quiet('Close', 'close', () => closePane($))}
        </Box>
      )
    }

    const at = flow.step === 'input' || flow.step === 'reading' ? 0
      : flow.step === 'questions' ? 1
      : flow.step === 'rewrite' ? 2
      : flow.step === 'review' ? 3
      : flow.error?.during === 'rewrite' ? 2 : 1
    const longNames = ['YOUR PROMPT', 'QUESTIONS', 'REWRITE', 'REVIEW']
    const shortNames = ['PROMPT', 'ASK', 'WRITE', 'REVIEW']
    const trackerLength = (names: string[]) => names.reduce((n, s) => n + s.length + 2, 0) + 3 * 4
    const names = trackerLength(longNames) <= width ? longNames : trackerLength(shortNames) <= width ? shortNames : ['1', '2', '3', '4']
    const tracker = (
      <Text wrap="truncate">
        {names.map((name, i) => (
          <Text>
            {i > 0 && <Text color={HAIR}>{' ── '}</Text>}
            <Text color={i < at ? GREEN : i === at ? GOLD : MUTED} bold={i === at}>
              {`${i < at ? '✓' : i === at ? '●' : '○'} ${name}`}
            </Text>
          </Text>
        ))}
      </Text>
    )
    const top = (
      <Box flexDirection="column" width={width}>
        {title}
        {tracker}
        <Text> </Text>
      </Box>
    )

    if (flow.step === 'input') {
      return (
        <Box flexDirection="column" width={width}>
          {top}
          {heading('YOUR PROMPT')}
          <Input key="rough" rows={4} autoFocus placeholder="Type the rough prompt, then press Enter" submitLabel="upgrade"
            onSubmit={text => { if (text.trim()) void begin($, text.trim(), true) }} />
          <Box marginTop={1}>{quiet('Cancel', 'cancel', () => cancel($, true))}</Box>
        </Box>
      )
    }

    if (flow.step === 'reading' || flow.step === 'rewrite') {
      return (
        <Box flexDirection="column" width={width}>
          {top}
          {card('YOUR PROMPT', flow.original, HAIR, width)}
          <Text color={MUTED} wrap="truncate">
            {flow.step === 'reading' ? 'Reading your prompt and choosing the questions that would help most.' : 'Rewriting your prompt with what you answered.'}
          </Text>
          <Box marginTop={1}>{quiet('Cancel', 'cancel', () => cancel($, true))}</Box>
        </Box>
      )
    }

    if (flow.step === 'error') {
      return (
        <Box flexDirection="column" width={width}>
          {top}
          <Box flexDirection="column" borderStyle="round" borderColor={AMBER} paddingX={1} width={width}>
            <Text color={AMBER} bold>The {flow.error?.during === 'rewrite' ? 'rewrite' : 'questions'} did not come back</Text>
            <Text color={TEXT}>{`Your prompt is safe. The reason: ${flow.error?.message ?? 'unknown'}.`}</Text>
          </Box>
          <Box flexDirection="row" flexWrap="wrap" gap={1} marginTop={1}>
            {gold('Try again', 'retry', () => (flow.error?.during === 'rewrite' ? rewrite($, flow.id) : askQuestions($, flow.id)), true)}
            {slate('Send my original', 'original', () => runIt($, flow.original))}
            {quiet('Cancel', 'cancel', () => cancel($, true))}
          </Box>
        </Box>
      )
    }

    if (flow.step === 'questions') {
      const done = flow.answers.filter(a => a !== null).length
      return (
        <Box flexDirection="column" width={width}>
          {top}
          {heading('QUESTIONS')}
          {flow.questions.map((q, i) => {
            const given = flow.answers[i]
            return (
              <Box flexDirection="column" marginBottom={1}>
                <Text wrap="truncate">
                  {given
                    ? <Text backgroundColor={GREEN} color={INK} bold>{' ✓ '}</Text>
                    : <Text backgroundColor={GOLD} color={INK} bold>{` ${i + 1} `}</Text>}
                  <Text color={TEXT} bold>{` ${fit(q.question, width - 4)}`}</Text>
                </Text>
                <Box flexDirection="row" flexWrap="wrap" gap={1}>
                  {q.options.map((option, j) => {
                    const isPicked = given?.kind === 'option' && given.value === option
                    return isPicked
                      ? gold(option, `q${i}-o${j}`, () => answer($, flow.id, i, { kind: 'option', value: option }))
                      : slate(option, `q${i}-o${j}`, () => answer($, flow.id, i, { kind: 'option', value: option }))
                  })}
                  {given?.kind === 'other'
                    ? gold(fit(given.value, width - 4), `q${i}-other`, () => setFlow($, flow.id, f => ({ ...f, otherOpen: i })))
                    : slate('Other (type it)', `q${i}-other`, () => setFlow($, flow.id, f => ({ ...f, otherOpen: i })))}
                  {given?.kind === 'skip'
                    ? <Text color={MUTED}>skipped</Text>
                    : quiet('Skip', `q${i}-skip`, () => answer($, flow.id, i, { kind: 'skip' }))}
                </Box>
                {flow.otherOpen === i && (
                  <Input key={`q${i}-text`} autoFocus placeholder="Type your answer, then press Enter" submitLabel="answer"
                    onSubmit={text => { if (text.trim()) void answer($, flow.id, i, { kind: 'other', value: text.trim() }) }} />
                )}
              </Box>
            )
          })}
          <Text color={MUTED} wrap="truncate">{`${done} of ${flow.questions.length} answered`}</Text>
          <Box flexDirection="row" flexWrap="wrap" gap={1} marginTop={1}>
            {gold('Skip the rest, upgrade now', 'upgrade-now', () => skipRest($, flow.id))}
            {quiet('Cancel', 'cancel', () => cancel($, true))}
          </Box>
        </Box>
      )
    }

    // Review.
    const before = countWords(flow.original)
    const after = countWords(flow.upgraded)
    const numbers = [
      { label: 'WORDS BEFORE', value: before, color: TEXT },
      { label: 'WORDS AFTER', value: after, color: GOLD },
      { label: 'DETAILS ADDED', value: flow.added.length, color: GREEN },
    ]
    const tileWidths = numbers.map(n => Math.max(n.label.length, bigDigits(n.value)[0].length) + 4)
    const isTiled = tileWidths.reduce((a, b) => a + b, 0) + 2 <= width
    const tiles = isTiled
      ? (
        <Box flexDirection="row" gap={1}>
          {numbers.map((n, i) => (
            <Box key={`tile-${i}`} flexDirection="column" alignItems="center" borderStyle="round" borderColor={HAIR} width={tileWidths[i]}>
              {bigDigits(n.value).map(row => <Text color={n.color}>{row}</Text>)}
              <Text color={MUTED}>{n.label}</Text>
            </Box>
          ))}
        </Box>
      )
      : (
        <Text wrap="truncate">
          <Text color={TEXT} bold>{String(before)}</Text><Text color={MUTED}> words before   </Text>
          <Text color={GOLD} bold>{String(after)}</Text><Text color={MUTED}> after   </Text>
          <Text color={GREEN} bold>{String(flow.added.length)}</Text><Text color={MUTED}> details added</Text>
        </Text>
      )
    const isSideBySide = width >= 60
    const cardWidth = isSideBySide ? Math.floor((width - 1) / 2) : width

    return (
      <Box flexDirection="column" width={width}>
        {top}
        {tiles}
        <Box flexDirection="row" flexWrap="wrap" gap={1} marginTop={1}>
          {gold('Run it', 'run', () => runIt($, flow.editing && draft !== null ? draft : flow.upgraded), !flow.editing)}
          {slate(flow.editing ? 'Done editing' : 'Edit', 'edit', () => setFlow($, flow.id, f => ({ ...f, editing: !f.editing, copied: false })))}
          {slate(flow.copied ? 'Copied' : 'Copy', 'copy', async () => {
            const text = flow.editing && draft !== null ? draft : flow.upgraded
            const copied = await $.ui.copy({ text, surface: e.surface })
            if (copied.isCopied) await setFlow($, flow.id, f => ({ ...f, copied: true }))
          })}
          {quiet('Cancel', 'cancel', () => cancel($, true))}
        </Box>
        {flow.editing && (
          <Box flexDirection="column" marginTop={1}>
            {heading('EDIT THE UPGRADE')}
            <Input key="edit" rows={6} autoFocus value={draft ?? flow.upgraded} submitLabel="run"
              onInput={text => { draft = text }}
              onSubmit={text => void runIt($, text)} />
          </Box>
        )}
        <Box flexDirection="column" marginTop={1}>
          {heading('WHAT I ADDED')}
          {flow.added.length === 0 && <Text color={MUTED}>Nothing listed.</Text>}
          {flow.added.map(item => (
            <Text wrap="truncate"><Text color={GREEN}>+ </Text><Text color={TEXT}>{fit(item, width - 2)}</Text></Text>
          ))}
        </Box>
        <Box flexDirection={isSideBySide ? 'row' : 'column'} gap={1} marginTop={1}>
          {card('YOUR PROMPT', flow.original, HAIR, cardWidth)}
          {card('THE UPGRADE', flow.upgraded, GOLD, cardWidth)}
        </Box>
      </Box>
    )
  })
}
