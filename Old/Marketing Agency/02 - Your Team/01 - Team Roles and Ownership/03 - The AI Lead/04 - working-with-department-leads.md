**Overview**

SOPs written for humans assume context. They lean on the writer's experience, the team's unspoken norms, and the reader's ability to ask a colleague when something is unclear. Agents have none of that. The AI Lead's job in this collaboration is to sit with the Department Lead, walk a human-written SOP step-by-step, and surface every place an agent would stall, guess, or escalate. The output is a tightened SOP that a Sub Agent can execute reliably without a human in the loop for every edge case. This lesson covers the working pattern, the gaps to look for, the gotchas on both sides, and how to know when an SOP is automation-ready.

---

**The translation gap most teams underestimate**

A working SOP for humans says things like "review the brief and flag anything unusual." A human knows what unusual looks like after six months on the job. An agent does not. The gap between human-grade and agent-grade documentation is almost always in four places: decision criteria (what counts as "unusual"), escalation rules (who gets pinged and when), implicit context (what files, systems, or prior conversations the agent needs access to), and input shape (is the brief a PDF, a Notion page, a Slack thread, a voice note). The AI Lead is the person who notices these gaps because they are thinking about execution, not intent. The Department Lead owns the function and knows the right answers, but rarely volunteers the rules unprompted because the rules feel obvious to them.

---

**The walk-through pattern**

The reliable working pattern is a 60-90 minute working session per SOP, with the AI Lead driving and the Department Lead answering.

- **Read the SOP aloud, one step at a time.** Reading aloud surfaces vagueness that the eye skims past.
- **At every step, ask the new-hire question.** "What would a new hire need to know to do this without asking you?" If the Dept Lead pauses, that is a gap. Capture it.
- **Name the inputs explicitly.** What document, system, conversation, or signal triggers this step. Where does it live. What format is it in.
- **Name the decision criteria.** If the SOP says "decide whether to proceed," ask what the decision actually depends on. Three to five criteria is usually enough.
- **Name the escalation rules.** When does this step stop being automatable. Who picks it up. What does the agent hand over.
- **Name the done condition.** How does the agent know the step is complete. What does the output look like.

The deliverable from the session is a redlined SOP with the gaps filled in, ready for the AI Lead to convert into agent instructions or vendor configuration.

---

**Common gotchas on both sides**

Two failure modes show up in almost every team that runs this for the first time.

- **The Department Lead under-specifies.** They have ten years of context in their head and answer questions at the altitude they would brief a senior IC. The AI Lead has to keep pushing down: "but how specifically." This is not the Dept Lead being unhelpful, it is the curse of expertise. Plan for it.
- **The AI Lead over-engineers the rewrite.** Faced with vague criteria, the AI Lead sometimes invents a 12-point decision framework where the Dept Lead's actual rule is "three of these five things." Over-engineered SOPs are brittle and the Dept Lead will not recognise them as their own work. Keep the rewrite as close to the Dept Lead's voice as possible.
- **Neither side tests the SOP on a real case.** The session feels done, but the SOP has never been run end-to-end on a live input. Always close the session by walking through one recent real example against the rewritten SOP. Gaps surface immediately.

---

**How to know an SOP is automation-ready**

A good signal: a Sub Agent could execute the SOP from the document alone, with access to the named systems and inputs, without messaging a human for clarification on the routine cases. Edge cases will still escalate, and that is correct. The bar is not zero escalations, it is zero escalations on the cases the Dept Lead would call routine. A second signal: the AI Champion in the function reads the rewritten SOP and says "yes, that is how I do it." If the Champion does not recognise it, the rewrite drifted.

---

**What This Means For You**

- **CEO / Founder:** This is the unglamorous, high-impact work that determines whether your AI rollout produces real autonomy or just dashboards. Protect the time for it on the calendar.
- **CAIO:** SOP-to-agent translation is the bottleneck in Phase 2 and Phase 3, not model quality. Budget AI Lead time for it the same way you budget engineering time for a launch.
- **AI Lead:** Your job in these sessions is to listen for vagueness, not to redesign the function. Keep the rewrite in the Dept Lead's voice, not yours.
- **Department Lead:** Expect to feel like you are over-explaining. You are not. The agent needs the rules you never had to write down.
- **AI Champion:** You are the final reader. If the rewritten SOP does not match how you actually do the work, say so before it goes live.

---

**Apply It**

Pick one SOP in your function that an agent should be running but currently is not. Book a 90-minute working session this week with the Department Lead and the AI Lead, with the AI Champion joining for the last 15 minutes. Walk the SOP step-by-step, capture every gap, redline in place, then run one real recent case against the rewritten version. If the agent could execute it cleanly on that case, ship it to the Sub Agent. If not, you have your next session's agenda.
