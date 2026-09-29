**Overview**

By month 12 of running Co-Pilot, Brain, and your Multi-Agent System in production, the question stops being "is this working" and becomes "what is silently decaying right now". Things degrade in a predictable order: prompt quality drifts first, knowledge goes stale, permissions rot quietly, and orchestrator chains drop steps once vendor models update under you. This lesson lays out the cadence and instruments to keep a live AI-native operation healthy. It assumes the three surfaces are shipped and now run as a permanent operating function, not a project.

---

**What Actually Breaks First (Month 6, 12, 18)**

The failure curve is not random. Roughly:

- **Month 6**: Prompt drift inside Co-Pilot Sub Agents. The business has moved, the prompts have not. Citation accuracy starts slipping on the queries that were perfect at launch.
- **Month 12**: Brain knowledge staleness. Connectors break silently, RAG retrieval starts surfacing documents from two re-orgs ago, and your Brain confidently quotes a policy that was retired in Q2.
- **Month 12-15**: Silent permission rot. People have changed teams, left, been promoted. RBAC was never re-walked, so an L2 Sub Agent now has access it should not.
- **Month 15-18**: Orchestrator chain integrity. A vendor model upgrade changes tool-use behaviour, one sub-agent in a six-step chain starts mis-calling its tool, and the orchestrator output degrades without the chain ever throwing an error.
- **Month 18+**: Employee feedback loop goes dark. Champions move on, the agent-iteration ticket queue grows, and nobody is closing the loop between "this output was wrong" and "we updated the prompt".

If you treat these as inevitable rather than surprising, the cadence below writes itself.

---

**Weekly: Co-Pilot Spot-Checks**

Co-Pilot is the surface employees touch every hour, so it is the surface that fails most visibly. Weekly is the right grain.

- **Eval scores per Sub Agent**: Run your held-out eval set against each Sub Agent. Watch the delta week-over-week, not the absolute number. A 4-point drop in two weeks is the signal.
- **Citation accuracy sample**: Pull 20 Co-Pilot answers at random, verify every cited source actually says what was claimed. Track the percentage that pass.
- **Latency p95 per Sub Agent**: Vendor-side regressions show up here first. A p95 jump from 4s to 9s often precedes a quality regression by a week.
- **Escalation rate**: What percentage of Co-Pilot sessions ended with a handoff to a human or an L2 approval ask. Rising rate means the agent is losing confidence on tasks it used to handle.
- **Prompt version diffs**: Confirm every prompt change in the last week was reviewed and logged by its Sub Agent owner. Unattributed changes are a governance smell.

---

**Monthly: Brain Freshness Audits**

The Brain is the surface that fails most quietly because nobody notices stale knowledge until they act on it.

- **Knowledge staleness scan**: For every domain the Brain covers, what percentage of the underlying documents have not been re-indexed in 60 days. Set a threshold (often 15%) and chase the owners.
- **RAG retrieval quality**: Run a fixed query set monthly. Are the top-3 retrieved chunks still the right chunks. Drift here means re-ranking or re-embedding work.
- **Broken connector audit**: Every integration that feeds the Brain. Last successful sync, last error, rows-per-day trend. Connectors die silently more often than they throw alerts.
- **Cross-Sub-Agent knowledge collisions**: Two Sub Agents grounded on overlapping corpora often start contradicting each other. Sample 10 questions both can answer, compare.
- **Cost per workflow**: Brain queries are the single largest line item by month 12. Track cost per resolved workflow, not raw token spend.

---

**Quarterly: MAS Orchestrator Re-Validation**

Multi-Agent chains are the hardest surface to keep honest because failures compound silently across steps.

- **Sub-agent chain integrity**: For every orchestrator, replay 25 production traces. Confirm each sub-agent in the chain made the same tool call type it made at launch. Tool drift is the leading indicator.
- **Tool-use stability**: Vendor model updates are the usual culprit. Re-run your tool-use eval set quarterly against the current model version. Hold a frozen previous-version comparison.
- **Autonomy-level audit**: Every L3 (act autonomously) workflow gets re-walked. Is the human-out-of-loop decision still justified given the last 90 days of outcomes. Downgrade to L2 anything where outcome quality slipped.
- **Orchestrator escalation patterns**: Which orchestrator chains are escalating most. Often the signal that a sub-agent earlier in the chain needs a prompt refresh.
- **RBAC audit logs**: Walk the access logs for every L2 and L3 agent. Anything an agent accessed but did not need is a permission to revoke.

---

**Annual: Roadmap Re-Set**

Once a year, zoom out and re-sequence.

- **Phase sequencing review**: Did the Phase 1 / Phase 2 / Phase 3 ordering hold up. What would you re-prioritise with what you now know about your org's adoption curve.
- **Vendor consolidation pass**: Tools added experimentally that should now be retired, vendors whose pricing creep no longer justifies the value, two vendors doing 80% the same job.
- **Headcount-vs-capacity rebalance**: Roles where AI now does enough that you stop hiring. Roles where AI added enough capacity that you need more humans downstream. Both are real.
- **Operating model refresh**: Is the AI Lead still the right owner. Does the AI Champion network still exist or has it quietly dissolved.

---

**What This Means For You**

- **CEO/Founder**: AI is now a permanent ops function with a measurable cadence and a budget line. Treat the maintenance org the way you treat Finance or IT, not the way you treat a quarterly initiative.
- **CAIO**: Own the four cadences end to end. Your weekly review of Co-Pilot evals is the most valuable hour in your week.
- **AI Lead**: You run the weekly and monthly cadences. Make sure every Sub Agent has a named owner who reviews its prompt diffs and escalation rate.
- **Department Lead**: Champion the feedback loop. If your team is not flagging bad outputs back into the queue, the agents serving your dept will silently rot first.
- **AI Champion**: You are the early warning system. The drift you notice in week one is the drift that hits everyone else in month three.

---

**Apply It**

This week, stand up the weekly Co-Pilot review: pick five Sub Agents, run your eval set, sample 20 outputs for citation accuracy, log p95 latency and escalation rate. Put the numbers in one document and date it. Next month, repeat and compare. The cadence is more valuable than the first reading. By month three you will see drift patterns you would have missed without the baseline, and by month six the maintenance function will be self-sustaining rather than founder-driven.
