**Overview**

AI rollouts fail in the gap between "the tool is live" and "the team uses it well". Effective department training closes that gap. It's not a launch webinar - it's an ongoing rhythm of role-specific practice, escalation playbooks, and feedback loops that compound over months. Each team interacts with AI differently, and each needs a training pathway that maps to *their* workflows, not a generic AI literacy course.

---

**Why It Matters**

- **The pilot-to-production cliff is real.** Most AI initiatives stall not because the tech doesn't work - but because the team didn't develop the muscle to use it well.
- **One-time training decays fast.** Without ongoing reinforcement, usage halves within 60 days. Training is a rhythm, not an event.
- **Role-relevance drives adoption.** A salesperson watching a generic "intro to AI" video learns nothing useful. A salesperson reviewing how to prompt the Lead Enrichment agent for their own accounts learns immediately.

---

**Best Practices**

1. **Role-Specific Training Modules.**
2. - Build training pathways for each role × workflow combination: "How a CSM uses the Account Risk agent", "How a Recruiter uses the Job Ad Writer", "How a Compliance Officer uses the Buyer KYC agent".
   - Use the role's actual work as examples - real accounts (anonymised), real calls, real PRs, real candidate pipelines. Generic examples teach generic outcomes.
   - Keep each module short (15-30 min) and tied to a specific skill. A library of 30 micro-modules beats one 6-hour course.
3. **Hands-On Practice in Safe Environments.**
4. - Run "sandbox" sessions where users can practice with the agent against real data, without affecting production. The first time someone uses a new agent shouldn't be on a live customer.
   - Pair sessions: one person uses the agent, one observes and asks questions. Both learn faster than solo practice.
   - After every training, the user runs the agent on three real items of their own work that day - training only sticks if it's applied within 24 hours.
5. **Escalation Playbooks.**
6. - Document what to do when the agent gets it wrong: who to flag, how to capture the error, what the user does in the meantime.
   - Document what to do when the agent gets it *almost right* - the harder case. Where's the override threshold? What gets escalated, what gets locally corrected?
   - Document the human-in-the-loop boundary: which decisions the agent never makes, which require human approval, which it can take autonomously.
7. **Red-Team Drills.**
8. - Run quarterly sessions where the team intentionally tries to break the agent. Adversarial prompts, edge cases, malformed inputs.
   - Capture the failures as training data and prompt updates - the team learns the agent's weaknesses; the agent gets more robust.
   - Adversarial culture beats brittle deployment.
9. **Cross-Department Knowledge Sharing.**
10. - Run monthly cross-team show-and-tells. The Sales team's prompt-engineering tricks help Marketing. The Compliance team's escalation playbook informs Operations.
    - Maintain a central index of "what we've learned" across departments. AI literacy compounds when teams share.
11. **Ongoing Refresh.**
12. - New agents ship; existing agents update; capabilities expand. Build a quarterly refresh rhythm so the team's mental model stays current.
    - Time training to capability changes - a new model release is a great forcing function for a 30-minute team session.

---

**Implementation**

- Build the **role × workflow training matrix**: every role × every agent they touch gets a training pathway.
- Stand up the **sandbox environment** before any agent goes live in production.
- Document the **escalation playbook** per agent and link it from the agent's UI.
- Schedule **quarterly red-team drills** and a **monthly cross-team show-and-tell**.
- Track training as a measured workflow: completion rate, time-to-first-use, override rate over time.

---

**Impact**

- Faster ramp from "tool exists" to "tool produces value".
- Higher quality outputs as users develop better prompting + verification habits.
- Lower override rates over time as the team trains the agents through use.
- Cross-team transfer: lessons learned in one department accelerate adoption in the next.
- ROI on AI investment realised, not just promised.

---

**Conservative Development Route:** Start with one team. Build the role × workflow matrix for them, run training, document what works. Scale to the next team using what you learned.

---

**Aggressive Development Route:** Stand up a central enablement function (training lead + curriculum + sandbox environment) before any agent ships. Every agent launches with a training pathway and escalation playbook in place from day one. Quarterly company-wide red-team drills.
