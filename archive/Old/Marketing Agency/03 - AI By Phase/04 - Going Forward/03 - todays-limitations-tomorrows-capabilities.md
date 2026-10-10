**Overview**

You read a version of this lesson on day one. Back then it was a forecast. Now it's a service record. You've watched which limits actually held, which ones the field solved faster than expected, and which ones you stopped noticing because you built around them. This lesson is the honest month-18 update: what we said then versus what we'd say now, what's still gappy in real operation, and what arrived while you were busy shipping. The point is not to be impressed by progress. The point is to know which workarounds to retire, which autonomy caps to revisit, and which gaps to stop pretending will close soon.

---

**What We Said Then, What We'd Say Now**

The Starting Point version of this lesson worried about four things: context windows, reasoning depth, hallucinations, integration gaps. Reviewing each at month 18:

- **Context windows.** Held up better than expected. The original framing said "thousands of tokens, hopefully millions soon." Million-token context is now table stakes. Your Brain reads more in one shot than you imagined possible. Reframe: not a constraint anymore in most workflows.
- **Reasoning depth.** Held up worse than expected. Models got smarter at short reasoning, but the wall at 5-7 sequential steps is still real. We were optimistic that next-gen would fix it. It didn't fully.
- **Hallucinations.** We named the wrong problem. Hallucinations are easier to catch than we thought. The actual problem turned out to be silent confidence on edge cases the model has never seen but is willing to answer anyway. Different failure mode, different mitigation.
- **Integration gaps.** Aged well as a worry, aged badly as a permanent state. Most connectors you needed now exist. The remaining gaps are in long-tail vendors and air-gapped systems.

The Starting Point version called for revisiting workflows every 6-12 months. That cadence held. Keep it.

---

**What's Still Gappy At Month 18**

These are the limits that did not yield to scale, training, or new releases. Plan around them, do not plan past them:

- **Long-horizon planning.** Five to seven sequential steps is the soft ceiling on reliable autonomous chains. Beyond that, error compounds and the orchestrator drifts from intent. Workaround pattern: chunk long workflows into stages with human checkpoints between, and cap orchestrator depth at L2 (act with approval) for any sequence over 5 steps. Autonomy cap: L3 only inside the chunk, never across the full horizon.
- **Multi-step tool composition with large tool sets.** When the model picks among more than 20 tools per turn, selection accuracy drops noticeably. Workaround: route to a smaller sub-agent with a curated tool subset. Your Brain knows which agent owns which tools, use that. Autonomy cap: keep tool selection at L2 when the tool count exceeds 20.
- **Evaluation of genuinely subjective work.** Creative judgment, tone calibration, brand voice, design taste. Models can produce drafts and rank candidates, but the final call still needs a human with context. Workaround: AI generates and pre-scores, human picks. Autonomy cap: L1 (suggest) for final creative sign-off, no exceptions.
- **Cross-tenant memory.** Your Brain does not share with any other organisation's Brain by design. This is a feature, not a bug, but it means you cannot benchmark internally without explicit external signal. Workaround: treat your Brain as a closed system and bring outside intelligence in through vendor reports, peer conversations, and the kind of structured industry input your AI Lead curates.
- **True business-context reasoning beyond what's in your Brain.** Models reason well over what they can see. They reason poorly over what they cannot. If a key piece of context lives in a head, a Slack thread you never indexed, or a hallway conversation, the agent does not know it. Workaround: when a recommendation feels off, the first question is what context is missing from the Brain, not why the model is wrong.
- **Reliable confidence calibration.** Models still struggle to say "I don't know" cleanly. They are better at it than 12 months ago, but they will still answer a question they should refuse. Workaround: build refusal checks into your most sensitive workflows, do not rely on the model to self-flag.

---

**What Arrived While You Were Building**

Reader at month 18 gets to celebrate. Each of these opens up a backlog item, an autonomy bump, or a retired workaround:

- **Million-token context is routine.** Re-open the backlog item you parked when the Brain could not hold the whole policy library. It can now. Reconsider the workflows you split into chunks because the model could not see the full document. Many of those splits are no longer necessary.
- **Multimodal is real.** Your Brain can ingest video, screenshots, voice notes, and diagrams in production. Backlog items that read "wait until vision is good enough" are now unblocked. Sub agents that handle visual review, screen-recorded walkthroughs, and voice-captured field notes are buildable today.
- **Native tool use is mature.** Orchestrators chain tools reliably inside their step budget. The fragile glue code you wrote in month 3 to force tool selection can largely be retired. Re-test your most-used orchestrators on the current native pattern before you keep maintaining the workaround.
- **Inference cost dropped 5-10x.** Workflows you ruled out on cost are worth re-pricing. The autonomy level you capped at L1 because L2 was too expensive may now be affordable at L2. Bring the cost question back to the workflows where it was the blocker.
- **Voice agents reached production quality.** Inbound calls, outbound follow-ups, and voice-first capture are now viable surfaces. If voice was on the "someday" list, it's a real Q4 conversation now.

---

**What This Means For You**

- **CEO/Founder.** Some of the limits you accepted at month one are gone. Some are not. Push your AI Lead for the quarterly limits review, not the quarterly capabilities pitch.
- **CAIO.** The map of what AI can and cannot do for your business changed. Refresh the autonomy register. Workflows capped at L1 on old assumptions deserve a second look.
- **AI Lead.** You own the workaround inventory. Audit it every six months. Retire the ones the model now handles natively. Document the ones that are permanent so new hires do not try to remove them.
- **Department Lead.** Tell your AI Lead which workflows still feel clunky. The "still gappy" list is half-built from your team's friction.
- **AI Champion.** When a teammate says "AI can't do this," check whether that was true twelve months ago and stopped being true last quarter. Half the time it did.

---

**Apply It**

This week, list the five workarounds you built in your first six months. For each, ask: does the current model still need this, or is it residue from an older limit? Retire the residue, document the rest, and bring the list to your next AI council. Same week, pick one workflow capped at L1 on cost and re-run the math at today's prices. Decide if the cap still holds. The discipline is not chasing every release. It's noticing which old assumptions quietly expired.
