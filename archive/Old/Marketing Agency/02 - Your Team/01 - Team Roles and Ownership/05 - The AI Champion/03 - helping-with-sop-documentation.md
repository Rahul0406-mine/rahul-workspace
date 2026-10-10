**Overview**

Standard Operating Procedures written from memory are almost always wrong. They describe how leaders think the work happens, not how it actually happens at the desk on a Tuesday afternoon when the customer is annoyed and the data is messy. AI Champions exist to close that gap. Because they live inside the workflow every day, they are the only people who can capture the unwritten rules, conditional branches, and judgement calls that make a process actually run. This lesson walks through how a Champion partners with the Department Lead and AI Lead to produce SOPs at the depth an agent build can actually consume.

---

**Why the Champion is the keystone of SOP capture**

Department Leads have forgotten the operational detail. That is not a criticism, it is the natural outcome of a promotion path. Two years away from the keyboard and the muscle memory fades. They remember the strategy and the exceptions worth escalating, but not the seven micro-decisions that happen between opening a ticket and resolving it. ICs without the Champion mindset under-document for the opposite reason: it all feels redundant to them. "Of course you check the account tier first" is exactly the line that gets skipped, and exactly the line an agent needs to behave correctly. Champions sit in the sweet spot. They still do the work, and they have been coached to notice the parts that feel obvious.

---

**The capture session: do the work, narrate the why**

The format that works is simple and worth defending against well-meaning attempts to over-engineer it. The Champion picks a real piece of live work, not a hypothetical example. They open a screen recorder, a transcription tool, and a dictation pad. They do the workflow start to finish on the actual task. As they go, they narrate the why at each step, not just the what. "I am clicking this because if the contact was created in the last 30 days I need to attribute the deal differently." "I am pausing here because this customer has a custom contract and the standard pricing logic does not apply." The recording is the raw material. The transcript is the first draft of the SOP. The Champion does this once or twice per workflow, with different cases if the work branches meaningfully.

---

**Surface the unwritten rules**

The single highest-value output of a capture session is the list of conditional rules that nobody wrote down. Champions should be explicitly tasked with flagging these:

- **The "only if" clauses**: "we only run this check if the customer is enterprise tier" or "we skip the second approval if the spend is under a certain threshold". Agents need every branch.
- **The "always escalate" patterns**: cases that look routine on paper but are known landmines internally. The Champion knows which customer types, deal shapes, or request flavours trigger an immediate handoff.
- **The judgement calls**: places where two experienced people would do the same thing and could not fully explain why. These are signals that a heuristic exists in the team's collective head and needs to be made explicit so an agent can apply it consistently.
- **The tribal shortcuts**: the keyboard moves, the saved view nobody documented, the colleague who always gets pinged for a specific sub-task. These tell the AI Lead what to automate first and what to leave alone.

---

**The handoff: Champion to Department Lead to AI Lead**

Once the raw capture is done, the artefact moves up. The Department Lead reviews and adds strategic context: which steps map to the function's quarterly priorities, which outputs feed which downstream team, which exceptions matter to the business and which are just noise that the Champion is too close to filter. The Department Lead is also the one who confirms the gold-standard version of each output, so the agent has a target to match. The AI Lead then takes the Champion's operational capture plus the Department Lead's strategic overlay and turns it into the spec for the build: the prompts, the tool calls, the guardrails, the evaluation cases. Each role contributes a layer the others genuinely cannot produce.

---

**What This Means For You**

- **CAIO**: SOP capture is the rate limiter on your roadmap. If Champions are not protected with time to record real work, the build queue will stall regardless of how well-funded the AI Lead is. Make capture time a budgeted line item, not a favour.
- **AI Lead**: Build a lightweight capture kit (screen recorder, transcription, a shared folder, a one-page template for unwritten rules) so Champions are not inventing the workflow each time. Standardise the input so your build pipeline can consume it without rework.
- **Department Lead**: You are the strategic reviewer, not the author. Resist the urge to rewrite what the Champion captured into your own polished prose. The roughness is the point. Your job is to confirm priorities, add business context, and approve the gold-standard output.
- **AI Champion**: Your superpower is noticing the obvious. Every time you catch yourself thinking "everyone knows this", write it down anyway. Narrate the why, not just the what. You are translating tacit expertise into something a teammate, human or agent, can actually use.

---

**Apply It**

Pick one workflow you run weekly. Block 45 minutes on your calendar this week. Open a screen recorder and a transcript tool, then do the work on a real piece of live input while narrating the why at each step. After the session, write a short list of every "only if", "always escalate", and "we just know" rule that came up. Send the recording, the transcript, and the rule list to your AI Lead and Department Lead. That single session is enough raw material to spec a meaningful first agent build for your function.
