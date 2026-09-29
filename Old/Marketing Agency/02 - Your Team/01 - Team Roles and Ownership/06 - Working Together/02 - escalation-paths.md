**Overview**

Escalation is the connective tissue of the four-role structure. A Champion notices that an agent is hallucinating account names, or a workflow is taking longer with AI than without, or a draft email referenced a customer that does not exist. What happens next decides whether your AI program learns or rots. This lesson lays out the default escalation tree, the four severity lanes (process, technical, strategic, incident), and the single biggest thing that slows escalations down: role ambiguity. The four-role framing is not a bureaucratic nicety. It is the routing table that turns a Champion's "hey, something is off" into a fix.

---

**The Default Escalation Tree**

Escalations should follow a predictable path so nobody has to guess who to ping. The tree starts shallow and only deepens when the issue truly requires it.

- **Champion notices first**: Champions are the front-line sensor. They are in the agent dozens of times per day, so they spot drift, regressions, and missing capabilities before anyone else.
- **First triage with the Department Lead**: The Champion brings the observation to their Dept Lead within 24 hours for routine issues, immediately for anything customer-affecting. The triage question is simple: is this a process issue or a technical issue?
- **Process issues stay with the Dept Lead**: If the agent is doing what it was built to do but the SOP behind it is wrong, outdated, or missing a step, the Dept Lead owns the fix. They update the SOP, retrain the agent on the new gold standard, and notify the function.
- **Technical issues escalate to the AI Lead**: If the agent is broken (wrong tool call, stale context, prompt regression, integration failure), the Dept Lead routes it to the AI Lead. The AI Lead diagnoses, fixes or reroutes to vendor support, and posts the resolution in the build log.
- **Strategic issues escalate to the CAIO**: Vendor switch decisions, autonomy-level changes, cross-function tradeoffs, and anything that touches budget or roadmap go from the AI Lead to the CAIO. The CAIO holds the strategic altitude to weigh second-order effects.

---

**The Four Severity Lanes**

Not every escalation deserves the same urgency. Naming the lanes prevents both over-reaction and under-reaction.

- **Process lane**: The agent is fine, the underlying process needs updating. Owner: Dept Lead. Typical resolution: days. Example: a Champion notices the agent uses last quarter's pricing because the SOP was never refreshed.
- **Technical lane**: The agent itself is misbehaving. Owner: AI Lead with Dept Lead input. Typical resolution: hours to days. Example: a sub-agent stopped pulling from the CRM after an API change.
- **Strategic lane**: A decision needs to be made at the program level. Owner: CAIO with AI Lead recommendation. Typical resolution: a weekly or fortnightly cycle. Example: should this function move from autonomy L2 to L3, and what does that cost in oversight?
- **Incident lane**: Something is actively harming the business, a customer, or compliance posture. Owner: AI Lead plus CAIO plus General Counsel, simultaneously. Typical resolution: minutes to hours. Example: a customer-facing agent surfaced PII it should not have, or an output triggered a regulator-reportable event.

---

**Why Incidents Skip the Tree**

For Sev 1 incidents, the linear Champion to Dept Lead to AI Lead to CAIO path is too slow. The default rule: any incident that could trigger regulator contact, customer harm, contractual breach, or a public trust event is paged to the AI Lead, the CAIO, and the General Counsel at the same moment by whoever notices it first. The Dept Lead gets a parallel notification, not a sequential one. The first 30 minutes are about containment (pause the agent, revoke its tool access, freeze the autonomy level) and the next 24 hours are about root cause and disclosure decisions. Treat incident escalation as a fire alarm, not a ticket.

---

**What Slows Escalation Down**

Escalations stall on one root cause: ambiguity about who owns what. When a Champion is not sure whether their issue is process or technical, they default to silence. When a Dept Lead is not sure whether an issue is technical or strategic, they sit on it. When the AI Lead is not sure if a decision belongs to them or the CAIO, the decision drifts. The fix is operational, not philosophical:

- **Publish the escalation tree somewhere everyone can see it**, with example issues mapped to lanes.
- **Make "triage with Dept Lead within 24 hours" the default Champion behaviour**, even when the Champion is not sure the issue is real.
- **Time-box decisions at each level** (Dept Lead: 48 hours to triage; AI Lead: 5 business days to resolve or escalate; CAIO: weekly strategic review).
- **Run a monthly escalation retro** so the four roles can see where the tree is working and where issues are getting stuck.

---

**What This Means For You**

- **CEO / Founder**: You do not sit on the escalation tree, but you should know it exists and ask the CAIO about incident drills. If your team cannot describe the escalation path in 30 seconds, that is a signal the four roles are not yet operational.
- **CAIO**: You own the tree's design and its review cadence. Run a tabletop incident exercise every quarter. Be explicit about which decisions you reserve (vendor switches, autonomy changes) and which you delegate to the AI Lead.
- **AI Lead**: You are the busiest node on the tree. Build a lightweight intake (a single Slack channel, a shared queue) so Dept Leads know exactly where to route technical issues, and post resolutions publicly so the org learns.
- **Department Lead**: Your job at triage is the process-vs-technical call. Get this wrong and you either burden the AI Lead with SOP work or sit on a real bug. When in doubt, pull the AI Lead in for a 10-minute joint review.
- **AI Champion**: Your job is to flag fast, not to be right. Bring observations to your Dept Lead within 24 hours even if you are unsure. Silence is the most expensive failure mode in this whole system.

---

**Apply It**

This week, draft your escalation tree on a single page. List the four roles, the four severity lanes, and three example issues per lane. Walk it through with your CAIO and AI Lead, then publish it to the whole company. Run one tabletop incident drill in the next 30 days using a plausible Sev 1 (an agent leaking customer data, for example) and time how long it takes from "first notice" to "agent paused." If it takes longer than 30 minutes, the tree is not yet wired correctly.
