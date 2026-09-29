**Overview**

Out of the box, AI agents ship work at whatever quality the underlying model defaults to. That default is usually fine. It is rarely great. The gap between fine and great is exactly the gap between "we have AI tools" and "our AI work is indistinguishable from our best people." Closing that gap is a Department Lead job, not a model job. This lesson walks through the partnership pattern between Department Lead and AI Lead that calibrates each agent to the function's actual quality bar, using a small set of historical examples as the evaluation set.

---

**Why Default Quality Is Not Your Quality**

A general-purpose model has no opinion about what good looks like inside your function. It does not know that your team rewrites every email opener three times before sending. It does not know that your senior IC's framework deck always starts with the customer's own words. It does not know that your incident reports always include a counterfactual section. None of this is in the model's training. All of it is in the Department Lead's head, the senior ICs' habits, and the artifacts already sitting in shared drives. The AI Lead has the technical skill to wire an agent up. They do not have the functional taste to know whether the agent's output would pass the Department Lead's sniff test. That taste has to be transferred, deliberately, in artifact form.

---

**The Examples Pattern**

The core mechanic is simple and repeats across every agent the function adopts. The Department Lead collects two small sets of historical work:

- **5 to 10 examples of "great" output**: real artifacts the Department Lead would happily put their name on. Pulled from the last six to twelve months. Span the range of work the agent will do, not just one shape. Each example gets a one-line annotation explaining what makes it great (the specific structural or stylistic move that elevates it).
- **5 to 10 examples of "unacceptable" output**: real artifacts that missed the bar, ideally early drafts the Department Lead sent back for rework. Each example gets a one-line annotation explaining what went wrong (the specific failure mode the agent must learn to avoid).

Ten plus ten is enough. The temptation is to gather fifty of each in pursuit of completeness. Resist it. Twenty annotated examples beat fifty unannotated ones, because the annotations are what carry the taste. The AI Lead does not need a corpus. They need a calibrated rubric.

---

**How the AI Lead Uses the Set**

The AI Lead turns the example set into an evaluation harness, which is the unsexy backbone of every well-tuned agent. Three things happen with the set:

- **Prompt grounding**: the great examples (or excerpts from them) get embedded directly in the agent's system prompt or context as worked examples. The agent sees the function's house style before it generates anything.
- **Eval scoring**: when the AI Lead changes the prompt, swaps a model, or adjusts a tool, they re-run the agent against the unacceptable-output scenarios and check that the failure modes do not return. They also re-run against prompts that should produce great-style outputs and check that the bar is held.
- **Regression protection**: the eval set becomes a permanent unit test. Every future change to the agent runs against the same set, so quality cannot silently drift downward when a model updates or a prompt gets tweaked.

This is what separates an agent that was set up once from an agent that stays at the function's quality bar over time. The Department Lead never has to write a prompt. They write the rubric, in artifact form, and the AI Lead translates it into a running system.

---

**Quarterly Re-Grading as Standards Evolve**

Functional quality bars move. A great deck from last year may now feel dated because the strategy shifted, a new competitor reframed the category, or the leadership team's taste matured. Build a quarterly re-grading ritual into the Department Lead's cadence. Once a quarter, sit with the AI Lead, walk through the example set, retire examples that no longer represent the current bar, add two or three new ones that do, and re-annotate any whose "what makes this great" line has changed. Thirty minutes per agent. The AI Lead re-runs evals against the updated set and reports any quality drops. This keeps agents pinned to the function's evolving standard rather than the standard you happened to have when you first set them up.

---

**What This Means For You**

- **CEO / Founder**: this is the cheapest, highest-impact quality move you can make. Twenty annotated examples per agent, per function, is the difference between adequate AI and a competitive moat. Make it a leadership ritual, not a nice-to-have.
- **CAIO**: bake the examples-set requirement into the agent rollout playbook. No agent goes from pilot to general availability inside a function without a signed-off example set from the Department Lead. Track set freshness as a portfolio health metric.
- **AI Lead**: design your eval harness to take the example set as a first-class input. Make it trivial for Department Leads to hand you twenty annotated artifacts and get back a calibrated agent. The friction of this handoff determines whether the pattern actually happens.
- **Department Lead**: this is your highest-impact AI activity. You do not need to learn prompting. You need to do what you already do (judge work) on a small batch of historical artifacts, once per quarter. Block ninety minutes per agent and treat it as core leadership work.
- **AI Champion**: you can accelerate this by pre-collecting candidate examples for your Department Lead to review and annotate, rather than asking them to start from a blank page. Pull from Slack, shared drives, and email archives. Hand them a shortlist.

---

**Apply It**

Pick the single agent your function uses most. This week, the Department Lead pulls five great outputs and five unacceptable outputs from the last six months, with a one-line annotation on each. Hand the set to the AI Lead. Ask them to re-ground the agent's prompt against the greats and build a regression eval against the unacceptables. Schedule a thirty-minute quarterly review on the calendar now, recurring. Then repeat the pattern with the next agent. Twenty annotated examples per agent is the floor for shipping at function-grade quality.
