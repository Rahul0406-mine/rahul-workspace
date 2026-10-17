// jev-for-all side of the Jev shadow trial (DEC-120).
// Runs jev-for-all's own Claude Code decisions (skill, subagent, model tier) for one queued prompt with
// the same thresholds and spend cap it uses live, logs every Jev call, and emits nothing.
// Jev is reached through jev-for-all's Laya setting on the TypeSafe endpoint with the TypeSafe key.
// Build: from repos/jev-for-all, npx esbuild <this file> --bundle --platform=node --format=cjs --outfile=jfa-shadow.cjs
import { readFileSync } from "node:fs"
import { homedir } from "node:os"
import { join } from "node:path"
import { createJev, type Ask } from "../../repos/jev-for-all/src/jev"
import { policy } from "../../repos/jev-for-all/src/policy"
import { agentHint, lightHint, selectAgent } from "../../repos/jev-for-all/src/agents"
import { resolvePlan, selectTier } from "../../repos/jev-for-all/src/models"
import { NONE_CONTEXT, decide, injectionFor } from "../../repos/jev-for-all/adapters/claude-code/lib/decide"
import { defaultAgentDirs, defaultSkillDirs, scanAgentDirs, scanSkillDirs } from "../../repos/jev-for-all/adapters/claude-code/lib/roster"
import { readState, writeState } from "../../repos/jev-for-all/adapters/claude-code/lib/state"
import { BASE, append, clean, localTime, newId, noteError } from "./jevlog.mjs"

const TIMEOUT_MS = 10_000
const CAP = policy.spend.maxCallsPerSession

type DecisionType = "skill" | "subagent" | "tier"

interface Call {
  decision_type: DecisionType
  state: unknown
  questions: unknown
  answers: unknown
  jev_model: string | null
  tokens: { input?: number; output?: number } | null
  seconds: number
  error: string | null
}

function setup(): void {
  process.env.HOME ||= homedir()
  process.env.LAYA_BASE_URL ||= "https://api.typesafe.ai"
  process.env.LAYA_MODEL ||= "jev-latest"
  if (!process.env.LAYA_API_KEY && process.env.TYPESAFE_API_KEY) process.env.LAYA_API_KEY = process.env.TYPESAFE_API_KEY
  process.env.SYSTEM_ONE_STATE_DIR = join(BASE, "jev-for-all")
}

function loggedAsk(type: DecisionType, calls: Call[]): Ask {
  return async ({ state, questions }) => {
    const meta: { model?: string; inputTokens?: number; outputTokens?: number } = {}
    const ask = createJev({ apiKey: "laya", timeoutMs: TIMEOUT_MS, onMeta: (info) => Object.assign(meta, info) })
    const sent = clean(state, 1e9)
    const started = Date.now()
    const call: Call = { decision_type: type, state: sent, questions, answers: null, jev_model: null, tokens: null, seconds: 0, error: null }
    try {
      const answers = await ask({ state: sent, questions })
      call.answers = answers
      return answers
    } catch (error) {
      call.error = error instanceof Error ? error.message : String(error)
      throw error
    } finally {
      call.seconds = (Date.now() - started) / 1000
      call.jev_model = meta.model ?? null
      call.tokens = meta.inputTokens !== undefined ? { input: meta.inputTokens, output: meta.outputTokens } : null
      calls.push(call)
    }
  }
}

async function main(): Promise<void> {
  setup()
  const item = JSON.parse(readFileSync(0, "utf8")) as { received?: string; received_ms?: number; payload?: Record<string, any> }
  const payload = item.payload ?? {}
  const prompt = String(payload.prompt ?? "").trim()
  if (payload.hook_event_name !== "UserPromptSubmit" || !prompt || prompt.startsWith("/")) return
  if (!process.env.LAYA_API_KEY) {
    noteError("jev-for-all: no TypeSafe key in the environment")
    return
  }
  const sessionID = String(payload.session_id ?? "unknown")
  const cwd = String(payload.cwd ?? process.cwd())
  const session = readState(sessionID) ?? { at: Date.now(), calls: 0 }
  if (session.calls >= CAP) return

  const skills = scanSkillDirs(defaultSkillDirs(cwd))
  const agents = scanAgentDirs(defaultAgentDirs(cwd))
  const calls: Call[] = []
  const started = Date.now()
  const [decision, agent, tier] = await Promise.all([
    decide(loggedAsk("skill", calls), prompt, skills),
    selectAgent(loggedAsk("subagent", calls), { request: prompt, agents }).catch(() => null),
    selectTier(loggedAsk("tier", calls), prompt).catch(() => null),
  ])
  writeState(sessionID, { at: Date.now(), calls: session.calls + calls.length, messages: (session.messages ?? 0) + 1 })

  // Same choices as adapters/claude-code/hooks/system-one.ts userPromptSubmit, recorded instead of emitted.
  const plan = resolvePlan(tier)
  const skill = decision.kind === "skill" ? skills.find((candidate) => candidate.id === decision.id) : undefined
  const outcome: Record<DecisionType, { would_do: string; value: string | null; say: string | null }> = {
    skill:
      decision.kind === "skill"
        ? { would_do: "pick_skill", value: decision.id, say: skill ? injectionFor(skill).slice(0, 300) : null }
        : decision.kind === "none"
          ? { would_do: "deny_skill", value: "none", say: NONE_CONTEXT }
          : { would_do: "continue", value: null, say: null },
    subagent: { would_do: "continue", value: agent?.id ?? null, say: null },
    tier: { would_do: "continue", value: tier ? plan.tier : null, say: null },
  }
  if (tier && plan.tier === "light") {
    outcome.tier = {
      would_do: "pick_tier",
      value: `light (${plan.model}, ${plan.harness})`,
      say: plan.harness === "opencode" ? lightHint() : agentHint({ id: "general-purpose" }, plan.model),
    }
  } else if (agent) {
    outcome.subagent = {
      would_do: "pick_subagent",
      value: agent.id,
      say: agentHint(agent, agent.id === "Explore" ? undefined : plan.harness === "claude" ? plan.model : undefined),
    }
  }

  const now = localTime()
  append(
    calls.map((call) => ({
      id: newId(),
      time: now,
      tool: "jev-for-all",
      decision_type: call.decision_type,
      session_id: sessionID,
      cwd,
      agent: payload.agent_type ?? payload.agent_id ?? "main",
      event: "UserPromptSubmit",
      tool_name: null,
      prompt,
      queued: item.received ?? null,
      queue_delay_seconds: item.received_ms ? Math.round((Date.now() - item.received_ms) / 100) / 10 : null,
      event_seconds: (Date.now() - started) / 1000,
      would_do: outcome[call.decision_type].would_do,
      would_value: outcome[call.decision_type].value,
      would_say: outcome[call.decision_type].say,
      state: call.state,
      questions: call.questions,
      answers: call.answers,
      jev_model: call.jev_model,
      tokens: call.tokens,
      error: call.error,
      seconds: call.seconds,
      skills_seen: skills.length,
      claude_verdict: null,
      claude_decision: null,
      claude_reason: null,
    })),
  )
}

main().catch((error) => noteError(`jev-for-all shadow failed: ${error instanceof Error ? error.message : String(error)}`))
