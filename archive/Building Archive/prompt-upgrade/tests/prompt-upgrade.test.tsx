import { describe, expect, mock, test } from 'claude-code/testing'
import type { Engine } from 'claude-code/testing'
import type { ModelCompleteResult, On, PromptSubmitInput } from 'claude-code'

import { bigDigits, readQuestions, readRewrite, route } from '../hooks/logic'

const PLUGIN = 'prompt-upgrade'
const SURFACES = ['terminal', 'desktop'] as const
const USAGE = { input_tokens: 10, output_tokens: 10, cache_read_input_tokens: 0, cache_creation_input_tokens: 0 }
const QUESTIONS = JSON.stringify({
  questions: [
    { question: 'Who is the email for?', options: ['A hiring manager', 'A founder'] },
    { question: 'How long should it be?', options: ['Under 100 words', 'Under 200 words', 'No limit'] },
  ],
})
const REWRITE = JSON.stringify({
  prompt: 'Write a cold email to [name], a hiring manager, under 100 words, that asks for a 15 minute call.',
  added: ['Who it is for', 'A length limit', 'What done looks like'],
})

type World = {
  sent: string[]
  filled: string[]
  logs: string[]
  closed: string[]
  models: string[]
  clock: ReturnType<typeof mock.clock>
}

type Options = {
  isNarrow?: boolean
  answer?: (model: string, call: number) => ModelCompleteResult | Promise<ModelCompleteResult>
}

const answered = (text: string): ModelCompleteResult => ({ isAnswered: true, text, usage: USAGE })

/** Everything beneath the plugin: the engine's answers, recorded. */
function world(on: On, options: Options = {}): World {
  mock.store(on)
  const w: World = { sent: [], filled: [], logs: [], closed: [], models: [], clock: mock.clock(on, { now: 1_000_000 }) }
  on('session.start', ($, e) => ({ cwd: e.cwd }))
  on('command.register', ($, e) => ({ value: { command: e.name } }))
  on('ui.open', () => ({ value: options.isNarrow ? { isPlaced: false as const, reason: 'too narrow' } : { isPlaced: true as const } }))
  on('ui.close', ($, e) => {
    w.closed.push(e.id)
    return { value: undefined }
  })
  on('ui.panes', () => ({ value: [] }))
  on('ui.log', ($, e) => {
    w.logs.push(e.text)
    return { value: undefined }
  })
  on('ui.copy', () => ({ value: { isCopied: true as const } }))
  on('prompt.fill', ($, e) => {
    w.filled.push(e.text)
    return { isFilled: true }
  })
  on('prompt.submit', ($, e) => {
    w.sent.push(e.text)
    return { text: e.text }
  })
  on('model.complete', async ($, e) => {
    w.models.push(e.model)
    const n = w.models.length
    const reply = options.answer ? await options.answer(e.model, n) : answered(e.model === 'haiku' ? QUESTIONS : REWRITE)
    return { value: reply }
  })
  return w
}

function reset(w: World): void {
  for (const list of [w.sent, w.filled, w.logs, w.closed, w.models]) list.length = 0
}

async function start($: Engine): Promise<void> {
  await $.session.start({ cwd: 'E:/Workspace', surface: 'terminal', isInteractive: true })
}

function better($: Engine, args: string) {
  return $.command.run({ command: 'better', args, origin: { kind: 'composer' }, presentation: { isFullscreen: true, columns: 140 } })
}

function typed($: Engine, text: string, extra: Partial<PromptSubmitInput> = {}) {
  return $.prompt.submit({ text, origin: { kind: 'composer' }, wait: false, ...extra })
}

function mountPane($: Engine, surface: (typeof SURFACES)[number], columns = 100) {
  return $.ui.mount({
    plugin: PLUGIN, surface, component: 'Pane', requestId: PLUGIN,
    viewport: { columns: columns + 4, rows: 50 },
    props: { title: 'Prompt Upgrade', isFocused: true, bodyColumns: columns, placement: 'dock', scroll: { offset: 0, bodyRows: 46 }, view: {} },
  })
}

const LONG = 'write me a cold email for a gtm engineer job'

describe('which prompts the automatic mode takes', () => {
  const base: PromptSubmitInput = { text: LONG, origin: { kind: 'composer' }, wait: false }

  test('takes an ordinary typed prompt, only while on', () => {
    expect(route(base, true)).toEqual({ kind: 'take' })
    expect(route(base, false)).toEqual({ kind: 'pass' })
  })

  test('lets the listed kinds through untouched', () => {
    expect(route({ ...base, text: '/compact', command: { name: 'compact', args: '' } }, true).kind).toBe('pass')
    expect(route({ ...base, attachments: [{ type: 'image' }] }, true).kind).toBe('pass')
    expect(route({ ...base, turnId: 'turn-1' }, true).kind).toBe('pass')
    expect(route({ ...base, text: 'yes' }, true).kind).toBe('pass')
    expect(route({ ...base, text: 'Keep going!' }, true).kind).toBe('pass')
    expect(route({ ...base, origin: { kind: 'plugin', name: PLUGIN, asUser: true } }, true).kind).toBe('pass')
    expect(route({ ...base, text: '> send this as it is' }, true)).toEqual({ kind: 'strip', text: 'send this as it is' })
  })

  test('in a session: taken prompts are dropped into the pane, the rest reach the engine', async ($, on) => {
    const w = world(on)
    await start($)
    await better($, 'on')
    expect(await typed($, LONG)).toHaveProperty('drop')
    expect(await typed($, 'yes')).toEqual(expect.objectContaining({ text: 'yes' }))
    await typed($, '> as typed please')
    await typed($, 'please do this while you work on that', { turnId: 'turn-1' })
    expect(w.sent).toEqual(['yes', 'as typed please', 'please do this while you work on that'])
  })
})

describe('reading the model replies', () => {
  test('reads up to three questions with two to four options', () => {
    const reply = '```json\n' + JSON.stringify({
      questions: [
        { question: 'One?', options: ['a', 'b', 'c', 'd', 'e'] },
        { question: 'Too few options?', options: ['only'] },
        { question: 'Two?', options: ['x', 'x', 'y'] },
        { question: 'Three?', options: ['p', 'q'] },
        { question: 'Four?', options: ['r', 's'] },
      ],
    }) + '\n```'
    const questions = readQuestions(reply)
    expect(questions).toHaveLength(3)
    expect(questions?.[0]?.options).toEqual(['a', 'b', 'c', 'd'])
    expect(questions?.[1]).toEqual({ question: 'Two?', options: ['x', 'y'] })
    expect(readQuestions('{"questions":[]}')).toEqual([])
    expect(readQuestions('no json here')).toBeUndefined()
  })

  test('reads the rewrite and what was added', () => {
    expect(readRewrite(REWRITE)).toEqual({
      upgraded: 'Write a cold email to [name], a hiring manager, under 100 words, that asks for a 15 minute call.',
      added: ['Who it is for', 'A length limit', 'What done looks like'],
    })
    const dashed = JSON.stringify({ prompt: `Write it${String.fromCharCode(0x2014)}short`, added: [] })
    expect(readRewrite(dashed)?.upgraded).toBe('Write it, short')
    expect(readRewrite('{"prompt":"  "}')).toBeUndefined()
    expect(readRewrite('sorry')).toBeUndefined()
  })

  test('draws big digits three rows tall', () => {
    expect(bigDigits(40)).toEqual(['╻ ╻ ┏━┓', '┗━┫ ┃ ┃', '  ╹ ┗━┛'])
  })
})

describe('the pane', () => {
  test('the full flow from /better to Run sends the upgrade once', async ($, on) => {
    const w = world(on)
    await start($)
    for (const surface of SURFACES) {
      reset(w)
      await better($, 'on')
      const reply = await better($, LONG)
      expect(reply.text).toContain('upgrading your prompt')
      await w.clock.settle()
      const ui = await mountPane($, surface)
      expect(await ui.find({ text: 'Who is the email for?' })).toBeDefined()
      await ui.press({ key: 'q0-o0' })
      expect(await ui.find({ text: '1 of 2 answered' })).toBeDefined()
      await ui.press({ key: 'upgrade-now' })
      await w.clock.settle()
      expect(await ui.find({ key: 'run' })).toBeDefined()
      expect(await ui.find({ text: 'A length limit' })).toBeDefined()
      expect(w.models).toEqual(['haiku', 'sonnet'])
      await ui.press({ key: 'run' })
      await w.clock.settle()
      // Sent once, as typed by the mod, and never taken back into the pane.
      expect(w.sent).toEqual([JSON.parse(REWRITE).prompt])
      expect(w.closed).toContain(PLUGIN)
      await ui.unmount()
      await better($, 'off')
    }
  })

  test('Cancel closes the pane and gives the prompt back', async ($, on) => {
    const w = world(on)
    await start($)
    for (const surface of SURFACES) {
      reset(w)
      await better($, 'on')
      await typed($, LONG)
      await w.clock.settle()
      const ui = await mountPane($, surface)
      await ui.press({ key: 'cancel' })
      expect(w.filled).toEqual([LONG])
      expect(w.closed).toContain(PLUGIN)
      expect(w.sent).toEqual([])
      await ui.unmount()
      await better($, 'off')
    }
  })

  test('a failed call shows Try again, Send my original and Cancel', async ($, on) => {
    const w = world(on, {
      answer: () => ({ isAnswered: false, reason: 'api-error', status: 529, error: 'overloaded', usage: USAGE }),
    })
    await start($)
    await better($, LONG)
    await w.clock.settle()
    const ui = await mountPane($, 'terminal')
    expect(await ui.find({ text: /Your prompt is safe/ })).toBeDefined()
    expect(await ui.find({ key: 'retry' })).toBeDefined()
    await ui.press({ key: 'original' })
    await w.clock.settle()
    expect(w.sent).toEqual([LONG])
  })

  test('a narrow window puts the words back and says so in one line', async ($, on) => {
    const w = world(on, { isNarrow: true })
    await start($)
    await better($, 'on')
    const r = await typed($, LONG)
    expect(r).toHaveProperty('drop', expect.stringContaining('too narrow'))
    expect(w.filled).toEqual([LONG])
    expect(w.models).toEqual([])
  })

  test('history keeps the upgrade and reopens its review', async ($, on) => {
    const w = world(on)
    await start($)
    await better($, LONG)
    await w.clock.settle()
    const ui = await mountPane($, 'terminal')
    await ui.press({ key: 'upgrade-now' })
    await w.clock.settle()
    await ui.press({ key: 'cancel' })
    await better($, 'history')
    await w.clock.settle()
    const list = await ui.findAll({ type: 'Button', text: /cold email/ })
    expect(list).toHaveLength(1)
    await ui.press({ key: list[0]!.key! })
    expect(await ui.find({ key: 'run' })).toBeDefined()
  })

  test('fits a narrow pane and a wide one', async ($, on) => {
    const w = world(on)
    await start($)
    await better($, LONG)
    await w.clock.settle()
    for (const columns of [36, 140]) {
      const ui = await mountPane($, 'terminal', columns)
      const rule = await ui.findAll({ type: 'Text', text: /━+─*/ })
      expect(Math.max(...rule.map(one => one.text.length))).toBe(columns)
      await ui.unmount()
    }
  })
})

describe('the switch and a reload', () => {
  test('on and off flip the automatic mode', async ($, on) => {
    const w = world(on)
    await start($)
    await typed($, LONG)
    await better($, 'on')
    await typed($, LONG)
    await better($, 'off')
    await typed($, LONG)
    expect(w.sent).toEqual([LONG, LONG])
  })

  test('a reload mid-step starts the lost call again', async ($, on) => {
    let release: (() => void) | undefined
    const w = world(on, {
      answer: (model, n) => (n === 1
        ? new Promise<ModelCompleteResult>(done => { release = () => done(answered(QUESTIONS)) })
        : answered(model === 'haiku' ? QUESTIONS : REWRITE)),
    })
    await start($)
    await better($, LONG)
    await w.clock.settle()
    expect(w.models).toEqual(['haiku'])
    // A reload runs session.start again with the state kept.
    await start($)
    await w.clock.settle()
    expect(w.models).toEqual(['haiku', 'haiku'])
    const ui = await mountPane($, 'terminal')
    expect(await ui.find({ text: 'Who is the email for?' })).toBeDefined()
    release?.()
    await w.clock.settle()
    expect(await ui.find({ text: '0 of 2 answered' })).toBeDefined()
  })
})
