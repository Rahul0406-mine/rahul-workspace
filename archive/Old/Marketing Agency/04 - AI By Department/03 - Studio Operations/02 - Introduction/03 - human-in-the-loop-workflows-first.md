**Overview**

When you deploy your first AI Sub Agents and automations, the golden rule is: start internal, not external. It's tempting to think of AI as immediately ready to draft proposals, send outbound emails, or handle live customer interactions. The reality is that customer-facing AI requires extremely high accuracy, trust, and consistency. At this stage, treat AI as a support system for your team - not as the team member itself.

---

**Why This Matters**

- **Trust is earned, not assumed.** Early-stage automations may produce errors, hallucinations, or tone mismatches. Keeping a human in the loop ensures quality control before anything reaches a customer or makes a consequential decision.
- **Cultural adoption depends on safety.** Your team is more likely to embrace AI if they see it as a tool that helps them, not a replacement that operates without their oversight.
- **Most Sub Agent failures aren't model failures - they're data or context failures.** A confident hallucination often traces back to a stale CRM field, a missing context window, or an undefined edge case. Internal workflows let your team catch these before they leak.
- **Liability lives at the customer-facing edge.** A wrong internal CRM update is recoverable. A wrong message sent to a customer is not.

---

**Three Internal Patterns to Start With**

1. **Research and Enrichment.**
2. - The Sub Agent gathers context (account history, prior interactions, public signals, ICP fit) and produces a brief.
   - Your team reviews, edits, and uses the brief in their work. No external action without review.
3. **Drafting and Summarization.**
4. - The Sub Agent drafts the first version (email, meeting summary, proposal section, candidate brief, audit memo).
   - Your team edits and sends. The Sub Agent never sends directly.
5. **Triage and Routing.**
6. - The Sub Agent classifies incoming work (tickets, leads, applications, requests) and routes to the right human.
   - The Sub Agent flags, the human decides.

In each pattern, the human is the final step before anything customer-facing happens. The Sub Agent compresses 20 minutes of prep into 2 - but the judgment call is yours.

---

**Guardrails to Set Before Day One**

- **Named approval gates.** Decide which actions require human approval (any outbound message, any CRM stage change above $X, any candidate rejection, any compliance flag).
- **Schema-constrained outputs.** Sub Agents return structured outputs (fields, scores, drafts) that fit your existing review surfaces. No free-form text where structured data is expected.
- **Audit logs by default.** Every Sub Agent action and human override is logged. You need this for trust, debugging, and (in regulated industries) compliance.
- **Brand-voice and factual-grounding checks.** Drafts cite their sources. Anything the Sub Agent claims about a customer or candidate should be traceable to a field in your system.

---

**What This Means For You**

If you're the person whose workflow is changing, you're still in charge of every decision that matters. The Sub Agent drafts; you decide. The Sub Agent flags; you triage. The Sub Agent suggests; you choose. If the Sub Agent gets it wrong, you override - and your override teaches it to get it right next time. You can refuse to use any Sub Agent output with no career consequences. The whole point of starting with human-in-the-loop is that the system is designed around your judgment, not around removing it.

---

**Apply It**

Pick one workflow where AI does the prep and your team does the customer-facing action. Run it for two weeks. Measure: how much time did it save? What did your team override? What patterns emerged? Iterate from there - never start with the customer-facing version.
