/** One multiple-choice question the fast model asked about the rough prompt. */
export type Question = { question: string; options: string[] }

/** How one question was answered: a chip, a typed "Other", or skipped. */
export type Answer = { kind: 'option' | 'other'; value: string } | { kind: 'skip' }

/** Where an upgrade stands. `input` is the empty box that `/better` alone opens. */
export type Step = 'input' | 'reading' | 'questions' | 'rewrite' | 'review' | 'error'

/**
 * The upgrade in the pane. `pending` names the model call in flight and its
 * token: a reply is used only while the token still matches, and a reload
 * that finds a call pending starts it again under a new token.
 */
export type Flow = {
  id: string
  source: 'new' | 'history'
  original: string
  step: Step
  questions: Question[]
  answers: (Answer | null)[]
  otherOpen: number | null
  upgraded: string
  added: string[]
  editing: boolean
  copied: boolean
  pending: { kind: 'questions' | 'rewrite'; token: string } | null
  error: { during: 'questions' | 'rewrite'; message: string } | null
}

/** One finished upgrade, kept so `/better history` can reopen its review. */
export type HistoryItem = {
  id: string
  at: number
  original: string
  upgraded: string
  added: string[]
  ran: boolean
}

declare module 'claude-code' {
  interface PluginState {
    'prompt-upgrade': {
      flow: Flow | null
      auto: boolean
      history: HistoryItem[]
      view: 'flow' | 'history'
    }
  }
}
