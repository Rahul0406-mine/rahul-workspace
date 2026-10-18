export type ReportTab = 'today' | 'week' | 'month' | 'year'

declare module 'claude-code' {
  interface PluginState {
    'work-report': {
      /** The tab the pane shows. */
      tab: ReportTab
      /** Bumped after each saved task or settings change, so the pane redraws. */
      revision: number
    }
  }
}
