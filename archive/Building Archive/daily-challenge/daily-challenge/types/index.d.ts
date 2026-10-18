/** One completed challenge: its id and the local day it was completed on (YYYY-MM-DD). */
export type Completion = { id: number; day: string }

/** A swap made with "Give me another": the challenge it chose and the day it holds for. */
export type Swap = { id: number; day: string }

/** Everything the mod saves. Kept in $.store under "progress" and mirrored in $.state for drawing. */
export type Progress = { completed: Completion[]; swap: Swap | null }

declare module 'claude-code' {
  interface PluginState {
    'daily-challenge': { progress: Progress }
  }
}
