// Pure helpers: which prompts the automatic mode takes, the two model
// requests, reading their replies, and the big digits. No `$` here.
import type { PromptSubmitInput } from 'claude-code'

import type { Answer, Question } from '../types'

/** Replies that mean "go on" and are never worth upgrading. */
const SHORT_REPLIES = new Set([
  'yes', 'y', 'yep', 'yeah', 'no', 'n', 'nope', 'ok', 'okay', 'sure', 'thanks', 'thank you',
  'keep going', 'continue', 'go on', 'go ahead', 'do it', 'proceed', 'next', 'done', 'stop',
  'retry', 'try again', 'sounds good', 'looks good', 'perfect', 'great', 'good', 'agreed',
])

/**
 * What the automatic mode does with a submitted prompt: send it as typed,
 * send it with a leading ">" taken off, or take it into the pane.
 */
export type Route = { kind: 'pass' } | { kind: 'strip'; text: string } | { kind: 'take' }

export function route(e: PromptSubmitInput, isAuto: boolean): Route {
  if (!isAuto) return { kind: 'pass' }
  // Only the person's own Enter. A plugin's prompt, this mod's own upgrade
  // included, has origin `plugin`, so an upgrade can never loop back here.
  if (e.origin.kind !== 'composer') return { kind: 'pass' }
  if (e.command || e.isMeta) return { kind: 'pass' }
  if (e.attachments && e.attachments.length > 0) return { kind: 'pass' }
  // Typed while Claude is working.
  if (e.turnId !== undefined) return { kind: 'pass' }
  const text = e.text.trim()
  if (text === '') return { kind: 'pass' }
  if (text.startsWith('/')) return { kind: 'pass' }
  if (text.startsWith('>')) return { kind: 'strip', text: text.slice(1).trimStart() }
  if (isShortReply(text)) return { kind: 'pass' }
  return { kind: 'take' }
}

export function isShortReply(text: string): boolean {
  const plain = text.toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim()
  if (SHORT_REPLIES.has(plain)) return true
  return plain.split(' ').filter(Boolean).length <= 2
}

export function countWords(text: string): number {
  return text.split(/\s+/).filter(Boolean).length
}

export const QUESTIONS_SYSTEM =
  'You help a person sharpen a prompt before they send it to an AI assistant. ' +
  'You reply with JSON only, no code fence and no other text.'

export function questionsPrompt(original: string): string {
  return [
    'Here is the rough prompt, between the markers:',
    '<<<',
    original,
    '>>>',
    '',
    'Ask at most three multiple-choice questions whose answers would most improve the result.',
    'Ask only what the prompt leaves open and what changes the answer: the goal, who it is for, the format, the scope, what done looks like.',
    'Each question is at most 12 words. Each has two to four options of at most 6 words.',
    'If no question would help, return an empty list.',
    '',
    'Reply exactly in this shape:',
    '{"questions":[{"question":"...","options":["...","..."]}]}',
  ].join('\n')
}

export const REWRITE_SYSTEM =
  'You rewrite a rough prompt into a clear one that the same person could have typed. ' +
  'You reply with JSON only, no code fence and no other text.'

export function rewritePrompt(original: string, questions: Question[], answers: (Answer | null)[]): string {
  const answered = questions
    .map((q, i) => ({ q, a: answers[i] }))
    .filter(({ a }) => a && a.kind !== 'skip')
    .map(({ q, a }) => `- ${q.question} ${a && a.kind !== 'skip' ? a.value : ''}`)
  return [
    'The rough prompt, between the markers:',
    '<<<',
    original,
    '>>>',
    '',
    answered.length ? 'What the person answered:' : 'The person answered no questions.',
    ...answered,
    '',
    'Rules for the rewrite:',
    '- Keep exactly what the person meant. Do not change the task.',
    '- Add a clear goal, who it is for, the format of the answer, and what done looks like.',
    '- Use what the person answered. Leave out anything they skipped.',
    '- Never invent facts, names, numbers or prices. Where something is unknown, leave a placeholder in square brackets, like [deadline].',
    '- Write it as one request in plain language, in the first person, as the person would type it. No headings. No em dashes.',
    '',
    'Also list what you added, each item at most 8 words.',
    '',
    'Reply exactly in this shape:',
    '{"prompt":"...","added":["...","..."]}',
  ].join('\n')
}

/** The JSON object inside a reply, code fences and stray words around it ignored. */
function jsonIn(text: string): unknown {
  const start = text.indexOf('{')
  const end = text.lastIndexOf('}')
  if (start < 0 || end <= start) return undefined
  try {
    return JSON.parse(text.slice(start, end + 1))
  } catch {
    return undefined
  }
}

function clean(value: unknown, max: number): string {
  return typeof value === 'string' ? value.replace(/\s+/g, ' ').trim().slice(0, max) : ''
}

/** The questions in a reply, at most three, each with two to four options; undefined when unreadable. */
export function readQuestions(text: string): Question[] | undefined {
  const data = jsonIn(text)
  if (!data || typeof data !== 'object' || !Array.isArray((data as { questions?: unknown }).questions)) return undefined
  const out: Question[] = []
  for (const raw of (data as { questions: unknown[] }).questions) {
    if (!raw || typeof raw !== 'object') continue
    const question = clean((raw as { question?: unknown }).question, 140)
    const rawOptions = (raw as { options?: unknown }).options
    const options = (Array.isArray(rawOptions) ? rawOptions : [])
      .map(o => clean(o, 48))
      .filter(Boolean)
      .filter((o, i, all) => all.indexOf(o) === i)
      .slice(0, 4)
    if (question && options.length >= 2) out.push({ question, options })
    if (out.length === 3) break
  }
  return out
}

/** Rahul's writing rule: no em dashes, so one the model slips in becomes a comma. */
const EM_DASH = String.fromCharCode(0x2014)

/** The upgraded prompt and what was added; undefined when the reply has no usable prompt. */
export function readRewrite(text: string): { upgraded: string; added: string[] } | undefined {
  const data = jsonIn(text)
  if (!data || typeof data !== 'object') return undefined
  const prompt = (data as { prompt?: unknown }).prompt
  if (typeof prompt !== 'string' || prompt.trim() === '') return undefined
  const rawAdded = (data as { added?: unknown }).added
  const added = (Array.isArray(rawAdded) ? rawAdded : []).map(a => clean(a, 80)).filter(Boolean).slice(0, 8)
  return { upgraded: prompt.trim().split(EM_DASH).join(', '), added }
}

/** Heavy box-drawing digits, three cells wide and three rows tall. */
const DIGITS: Record<string, [string, string, string]> = {
  '0': ['┏━┓', '┃ ┃', '┗━┛'],
  '1': [' ┓ ', ' ┃ ', '╺┻╸'],
  '2': ['╺━┓', '┏━┛', '┗━╸'],
  '3': ['╺━┓', ' ━┫', '╺━┛'],
  '4': ['╻ ╻', '┗━┫', '  ╹'],
  '5': ['┏━╸', '┗━┓', '╺━┛'],
  '6': ['┏━╸', '┣━┓', '┗━┛'],
  '7': ['╺━┓', '  ┃', '  ╹'],
  '8': ['┏━┓', '┣━┫', '┗━┛'],
  '9': ['┏━┓', '┗━┫', '╺━┛'],
}

/** A number as three rows of big digits. */
export function bigDigits(n: number): [string, string, string] {
  const chars = String(Math.max(0, Math.round(n))).split('')
  const rows: [string, string, string] = ['', '', '']
  for (let r = 0; r < 3; r++) rows[r] = chars.map(c => DIGITS[c]?.[r] ?? '   ').join(' ')
  return rows
}

/** Text cut to `width` cells with an ellipsis, so a row never wraps. */
export function fit(text: string, width: number): string {
  const one = text.replace(/\s+/g, ' ')
  if (width <= 0) return ''
  return one.length <= width ? one : one.slice(0, Math.max(0, width - 1)) + '…'
}
