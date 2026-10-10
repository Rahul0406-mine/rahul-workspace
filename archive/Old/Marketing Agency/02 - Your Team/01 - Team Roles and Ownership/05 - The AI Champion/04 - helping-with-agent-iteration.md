**Overview**

Agents do not improve on their own. They improve because someone who uses them every day notices the gap between what the agent produced and what a senior practitioner would have produced, then writes that gap down in a place the AI Lead can act on. That someone is the AI Champion. Without a steady feed of broken outputs, missed steps, and adjacent opportunities flowing back to the build team, agents stall at v1 quality forever. This lesson covers the three categories of feedback every Champion should be capturing, how to log it without adding bureaucracy, and why every Champion is effectively the product manager for AI inside their function.

---

**Why the Iteration Loop Exists**

The first version of any agent is a draft. It was built from a Standard Operating Procedure, a handful of gold-standard examples, and a few hours of the AI Lead's attention. It cannot know the long tail of edge cases, the unwritten rules of the function, or the way a real customer phrases a real question on a real Tuesday. The Champion sees all of that. They are the closing feedback loop that turns a generic agent into a function-specific one. Skip this loop and the agent stays mediocre, adoption plateaus, and the function quietly stops trusting it.

---

**The Three Categories of Feedback**

Every observation a Champion logs should fit into one of three buckets. Keeping the categories crisp makes triage faster for the AI Lead and prevents the feedback channel from becoming a venting pit.

- **Broken**: The agent did the wrong thing. Wrong tone for the audience, wrong data pulled from the wrong source, wrong recipient on the email, a hallucinated statistic, a fabricated citation, a step executed out of order. Broken is the highest-priority bucket because it erodes trust fastest. Log the prompt, the output, what should have happened, and a one-line theory of why it went wrong.
- **Missing**: The agent should have done something and did not. It failed to escalate a borderline case, ignored prior context from the same thread, skipped a follow-up that the SOP explicitly requires, did not flag a compliance risk it was trained to flag. Missing is sneakier than Broken because the output looks fine in isolation. You only catch it if you know the function deeply.
- **Extension**: The agent is doing its job well, and a Champion sees that with a small addition it could do an adjacent job too. "If you gave it read access to the renewal calendar, it could draft the renewal note as well." "If it could see the last three meeting transcripts, the recap would be twice as useful." These high-impact suggestions are how a Phase 1 Co-Pilot evolves into a Phase 2 Brain and eventually a Phase 3 Multi-Agent System worth running autonomously.

---

**How to Log Without Building Bureaucracy**

The lightest channel that works is the one that gets used. Most teams land on a dedicated chat channel for raw observations, a simple form for structured submissions, and a weekly 30-minute review with the AI Lead to triage what came in. The channel captures the moment of frustration or insight while it is still vivid. The form forces enough structure that the AI Lead can act without a back-and-forth. The weekly review converts the backlog into a prioritised list of agent updates for the next sprint. Anything heavier than this dies within a month.

---

**The AI Lead's Half of the Loop**

Champions surface; the AI Lead prioritises and ships. The AI Lead should be visibly closing the loop in public: "Broken case from last Thursday, fixed in v1.4, here is the before and after." This single behaviour is what keeps Champions logging. The moment a Champion feels their feedback disappears into a void, the channel goes quiet and the function's agents freeze at their current quality bar. In Phase 2 and Phase 3 rollouts where agents are taking more autonomous action, this loop becomes the primary safety mechanism, not just a quality mechanism.

---

**Champion as Function PM**

The cleanest mental model is this: every Champion is the product manager for AI inside their function. They do not write the code. They do not run the model. They decide what gets built next by virtue of what they choose to write down. Treat the role with that weight. A Champion who logs ten thoughtful observations a week is shaping the function's AI roadmap far more than any executive memo.

---

**What This Means For You**

- **CAIO**: Make the iteration loop a visible KPI. Track feedback volume per function and closure rate per AI Lead. Functions with quiet channels are functions whose agents are stalling.
- **AI Lead**: Run the weekly triage religiously and publish the changelog. Your credibility with Champions is built on visible closure, not on the elegance of the underlying model.
- **Department Lead**: Protect your Champions' time to log. Fifteen minutes a day is not a luxury; it is the price of agents that actually work in your function.
- **AI Champion**: Pick a logging habit and keep it. One observation a day in the channel, one form submission a week. Use the three categories. Be specific about the prompt, the output, and what should have happened.

---

**Apply It**

This week, set up the channel and the form if they do not exist. Pick one Broken case, one Missing case, and one Extension you have noticed in the last fortnight and log them in the right category with full context. Show the entries to your AI Lead and agree on a weekly 30-minute triage slot. The goal is not perfect feedback; it is a heartbeat. Once the loop is beating, the agents in your function will start improving every sprint instead of every quarter.
