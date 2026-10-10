**Overview**

The PR Crisis Response Orchestrator is the lowest-frequency, highest-stakes orchestrator in the marketing-agency Phase 3 footprint. Most weeks it sits dark. The week it fires, an account team has six to twenty-four hours to land a defensible client response on a negative news story, a viral social incident, an executive misstep, a product recall, or a regulator letter. It coordinates situation assessment, stakeholder mapping, holding-statement drafting, channel-specific messaging, real-time monitoring, and escalation routing across Sub Agents the agency already shipped in Phase 1 and Phase 2. Unlike the four prior orchestrators (Pitch-to-Win, Content Production, Account Health Save, Brand Strategy Cycle), this one runs hot from the moment it triggers and pulls in not just the PR Lead and Account Director but, depending on severity, the Managing Director, the client's General Counsel, Head of Comms, and sometimes the CEO. Every external statement runs through a mandatory human approval gate. The autonomy ratchet stays low and stays there. This lesson walks through what the orchestrator owns, who it calls, where the gates sit, how it fails safely, and what the compliance overlay looks like when defamation risk, regulator-notification timing, and listed-company disclosure rules are all in play at once.

---

**The Workflow This Orchestrator Owns**

The orchestrator's scope starts when a crisis is detected (or reported to the agency by the client) and ends when the holding posture is replaced by a longer-form response or post-mortem, and the agency hands back to business-as-usual account work.

- **Trigger.** A monitoring alert from the Crisis Detector Sub Agent (mention-volume spike, sentiment cliff, regulator-handle mention, flagged keyword combination), a direct call from the client's Head of Comms or General Counsel, or a journalist's request-for-comment landing in the agency or client inbox.
- **Situation assessment.** Structured intake of what is known, unverified, rumour. Severity classified on a defined scale (P1 to P4) that drives the rest of the orchestrator's behaviour.
- **Stakeholder mapping.** Who needs to be told, in what order, in what channel: board, employees, regulators, key customers, partners, media, social audiences, investor relations if listed.
- **Holding statement drafting.** A short, factual, defensible holding statement that buys time and does not concede legal ground. Drafted against the client's brand voice, with defamation and regulator-notification overlays applied.
- **Channel-specific messaging.** The holding line adapted per channel: press, internal Slack or email, owned social, board memo, investor line if applicable, regulator-facing line if a notification window is open.
- **Monitoring.** Continuous mention, sentiment, and influencer tracking from the moment the holding line lands. Surfaces second-order narratives, hostile influencer accounts gaining traction, new factual revelations.
- **Escalation routing.** If severity rises, additional stakeholders are pulled in; if it falls, the cascade narrows. The state is observable in one workflow view at every moment.
- **End state.** Holding posture replaced by the next-stage response (apology, recall communication, leadership change announcement, regulator filing), and the orchestrator hands the file to the post-crisis review owner and closes.

The compression this orchestrator delivers is not measured in days. It is measured in the first 90 minutes after the alert: how fast a defensible holding line is in the client's hands.

---

**Participating Sub Agents**

The orchestrator does not introduce new Sub Agents. It calls the ones the PR practice and the Account Management dept already ship in Phase 1 and Phase 2, now coordinated under crisis time pressure.

- **Crisis Detector Sub Agent (PR & Influencer, shipped Phase 2).** Runs continuous monitoring across earned media, social platforms, regulator feeds, review sites. Triggers on threshold breaches: mention-volume spike above 3x the rolling baseline, sentiment cliff inside a 60-minute window, or any mention of the client by a regulator handle or named hostile journalist. L2 on detection, L1 on the alert escalation.
- **Stakeholder Mapper Sub Agent (Account Management, shipped Phase 1).** Pulls the live stakeholder map for this client: board, executive team, key customers, regulator contacts, investor relations, internal-comms channels, agency-side counterparts. Produces the cascade order for the holding line, ranked by severity.
- **Holding Statement Drafter Sub Agent (PR & Influencer, shipped Phase 2).** Drafts the holding statement grounded in the client's brand-voice corpus, prior crisis-response patterns, and the defamation and regulator overlays from the Operations & Compliance Brain. L1 always; every draft consultant-reviewed before any external eye sees it.
- **Channel Messaging Drafter Sub Agent (PR & Influencer plus Account Management, shipped Phase 2).** Adapts the approved holding line into channel-specific drafts: press, internal, social, board, investor, regulator. Each draft inherits the holding line's factual core and adjusts register, length, and framing per audience. L1 across the board.
- **Monitoring Agent Sub Agent (PR & Influencer, shipped Phase 2).** Runs continuous post-statement monitoring once the holding line is live. Surfaces second-order narratives, hostile influencer activity, journalist follow-up requests, and factual contradictions in the public record. L2 on monitoring, L1 on every surfaced alert that may shift the response posture.
- **Escalation Router Sub Agent (Account Management, shipped Phase 1).** Maintains the live severity score and routes the cascade. On a severity upgrade (P3 to P2 to P1), pages additional stakeholders per the policy envelope; on a downgrade, narrows the cascade and preserves an audit trail of who was paged when.

Six Sub Agents, all of which the PR Lead and Account Directors have worked with one at a time in Phase 1 and Phase 2. Phase 3's addition is the orchestrator running them as a single tight loop under crisis time pressure.

---

**Brains This Orchestrator Queries**

Three dept Brains underneath, plus the client's brand-voice corpus, all accessed through MCP with the running user's identity propagated.

- **PR & Influencer Brain.** The substrate for everything outbound. Holds the client's prior crisis playbook, prior holding-statement patterns, journalist relationship map, hostile influencer watch list, prior regulator interactions, and message-testing data from past responses. Queried by every Sub Agent in the chain.
- **Strategy & Planning Brain.** Provides the underlying narrative architecture: what does the brand stand for, what are the proof points the response can lean on, what are the brand promises this crisis tests. Queried by the Holding Statement Drafter and the Channel Messaging Drafter so the response is brand-coherent, not just legally clean.
- **Account Management Brain.** Provides the live stakeholder map, the client's organisational context (who is on leave, who is the acting decision-maker, who has authority to approve a public statement), and the client's prior preferences on agency-side involvement during incidents. Queried by the Stakeholder Mapper and the Escalation Router.

Each Brain enforces its own access boundary. A junior account executive running the orchestrator on a watching brief cannot retrieve the client's board contact list or the General Counsel's direct line; those scopes flow only to the PR Lead, the Account Director, and the Managing Director. The Chinese walls between competitor accounts hold even under crisis pressure. The orchestrator does not bypass identity propagation for speed.

---

**The Orchestration Logic**

The orchestrator runs as a state machine with severity-conditional behaviour. The state is the workflow's truth; every Sub Agent and every human approver reads from it.

- **Severity-gated cascade.** P4 (low) routes the alert to the Account Director only. P3 (moderate) adds the PR Lead. P2 (high) adds the Managing Director and the client's Head of Comms. P1 (critical) adds the client's General Counsel and, by client policy, the CEO. Severity is set by the Crisis Detector's first read and re-evaluated by the Escalation Router after each new signal.
- **Parallel where time is the constraint.** The Stakeholder Mapper and the Holding Statement Drafter run in parallel from minute one, because the drafter does not need to know the cascade order to write the line. The Channel Messaging Drafter waits on the approved holding line, then fans out the channel drafts in parallel.
- **Sequential where the line itself depends on prior judgement.** The Holding Statement Drafter does not start until the situation assessment payload is filed; the channel drafts do not start until the holding line is approved; the monitoring re-baseline does not start until the holding line is live.
- **Bounded retries with hard escalation.** Sub Agents retry on transient failure within a 60-second envelope. After that, the orchestrator pages a human rather than spinning silently. Under crisis time pressure, silent failure is the worst failure mode.
- **The autonomy ratchet stays low.** This orchestrator does not graduate. L1 on every drafting step, every external send, every severity escalation, every cascade addition. The pressure to ratchet for speed will come from inside the agency and from the client; the answer is no.

The state machine is observable in one view that the PR Lead, the Account Director, the Managing Director, and the client-side approvers all see in real time. Every Sub Agent action, every Brain query, every approval, and every send is timestamped and identity-stamped.

---

**HITL Gates**

This orchestrator carries more mandatory gates per minute of runtime than any other in the marketing-agency Phase 3 footprint. The gates are why the orchestrator is shippable on a client-confidential, defamation-sensitive workflow at all.

- **Gate 1: Severity confirmation.** Triggers after the Crisis Detector files the initial alert. The PR Lead (or after-hours, the on-call duty consultant) confirms the severity score before the cascade widens. Approve here means "this is real, escalate to plan." The gate that protects against a false-positive cascade waking the client's CEO at 2am.
- **Gate 2: Holding statement approval.** Triggers when the Holding Statement Drafter files the draft. PR Lead reviews first, edits-then-approves; Account Director co-signs; the client-side approver (Head of Comms minimum, General Counsel on P1 or P2) signs the final. No external eye sees the line before all three signatures land in the audit log. Edit-then-approve is the common path; one-click approve is rare and only on P3 and P4.
- **Gate 3: Per-channel approval.** Each channel-specific draft (press, internal, social, board, investor, regulator) carries its own approval. Investor and regulator drafts on a listed-company crisis carry a mandatory General Counsel co-sign in addition to the PR Lead and Managing Director.
- **Gate 4: Escalation upgrade approval.** Any severity upgrade from P3 to P2 or P2 to P1 requires explicit PR Lead approval before the additional stakeholders are paged. The Escalation Router proposes; the PR Lead disposes. Auto-escalation is disabled by policy because waking the wrong people at the wrong severity destroys agency credibility on the next real P1.
- **Gate 5: Post-crisis closure.** Before the orchestrator closes the workflow and hands to the post-crisis review owner, the PR Lead, Account Director, and client-side lead each confirm the closure. The handover packet (full audit trail, holding line, every channel send, every stakeholder paged, every monitoring snapshot) is signed off as the post-mortem source of truth.

What "approve" looks like in practice. Gates 1 and 4 land in the PR Lead's Slack or pager. Gates 2 and 3 land in a structured review screen inside the agency's project tool and copy the client-side approvers in their preferred channel. Gate 5 is a structured handover document. None of the gates use a separate "AI approval queue" that the team does not check under pressure; every gate goes to the channel the team already lives in.

---

**Failure Modes + Circuit Breakers**

Four specific failure modes the orchestrator is engineered against, each with a circuit breaker that fails safe.

- **False-positive crisis trigger.** The Crisis Detector misreads a mention-volume spike (a celebrity brand-mention tweet, a benign trending topic that includes the client's name). Circuit breaker: severity-confirmation gate halts the cascade before any client-side stakeholder is paged. False positives that breach a per-quarter rate disable auto-paging until the Detector is recalibrated.
- **Defamation risk in the holding line.** The Holding Statement Drafter, working from incomplete facts, produces a line that names a third party in a way that could be actionable. Circuit breaker: the defamation overlay from the Operations & Compliance Brain runs as a mandatory check pre-draft (not post-draft), and the General Counsel co-sign on P1 and P2 cannot be bypassed. Any holding draft that fails the check returns to the PR Lead with the flagged span highlighted.
- **Brain freshness gap during a fast-moving cycle.** The PR & Influencer Brain has not refreshed recently; new facts contradict the holding posture; the Monitoring Agent has not yet surfaced the contradiction. Circuit breaker: on any active P1 or P2, the orchestrator forces a Brain refresh-on-demand every 10 minutes and pages the PR Lead if the refresh fails.
- **Stakeholder-cascade error.** The Stakeholder Mapper pages the wrong contact (out-of-date board member, employee on leave, a journalist who is no longer the right beat reporter). Circuit breaker: the cascade order is shown to the PR Lead at the severity-confirmation gate for one-click confirm or fast edit; the orchestrator does not page client-side contacts directly until the agency-side approvers have signed.

Pager rules. Severity-confirmation failures page the PR Lead and the on-call duty consultant. Defamation-check failures page the PR Lead and the client's General Counsel on P1. Brain freshness failures page the AI Champion. Stakeholder-cascade errors page the Account Director plus the PR Lead. The team always sees "halted at step X, here is why" in plain language; the orchestrator never fails silently in a live crisis.

---

**Compliance Overlay**

This orchestrator drafts public statements on behalf of clients under defamation, regulator, and (for listed clients) market-disclosure pressure. The compliance overlay is non-optional and audited per instance.

- **Defamation risk envelope.** Every draft holding line and every channel adaptation runs through a defamation overlay that flags named third parties, factual claims that exceed what the situation assessment confirmed, and language that implies fault before fact. The General Counsel co-sign on P1 and P2 is the legal backstop; the overlay is the engineering one.
- **Regulator-notification timing.** For clients in regulated industries (financial services, healthcare, listed companies, utilities) the orchestrator surfaces the applicable notification window (24 hours, 48 hours, "immediate") at the situation-assessment step and tracks the clock against the holding-line approval timeline.
- **Market-disclosure rules for listed clients.** Crises that may be price-sensitive trigger an automatic IR stakeholder add. The orchestrator surfaces the disclosure-rules envelope (ASX Listing Rule 3.1, SEC 8-K, equivalent UK and EU rules) and routes any investor-facing draft through the client's General Counsel and IR head before any release.
- **NDA and client-confidential boundaries.** Every Sub Agent retrieves under the running user's identity. Confidential client incidents do not leak across agency Chinese walls (a Toyota crisis is invisible to the Honda team's orchestrator instance), and freelancer-side access is automatically scoped out of the crisis cascade.
- **Full audit trail.** Every Brain query, every draft, every edit, every approval, every external send is logged with identity and timestamp. The handover packet at Gate 5 is the post-crisis evidence file the client's General Counsel keeps and the agency's professional-indemnity insurer reviews annually.

This is the section the client's General Counsel will ask about first when a crisis closes. The orchestrator produces the evidence; the agency's PR Lead and the client's Comms and Legal leads curate the policy.

---

**What This Means For You**

- **For the Managing Director.** A clean P1 response in 90 minutes versus a fumbled one over 8 hours is the difference between a client retained and a client lost, and between a defamation suit avoided and a defamation suit defended. Sequence it after the four routine orchestrators are stable so Phase 3 muscle is built before it gets tested in a live crisis. The first live P1 is the test the holdco will quietly mark you on.
- **For the PR Lead.** This is your orchestrator. The severity ladder is yours to define, the gates are yours to defend, the defamation overlay is yours to keep current with case law, the journalist and influencer maps are yours to keep fresh. Your job is no longer to draft the holding line under pressure at 1am; it is to judge whether the drafted line is right and to brief the cascade clearly. The skill compounds because every crisis the orchestrator runs feeds the PR & Influencer Brain.
- **For the Account Director.** The stakeholder map is yours to keep accurate. The day the orchestrator pages a board member who left six weeks ago is the day the agency's credibility on crisis work drops a tier. Schedule a quarterly refresh as a hard cadence; integrate it into the Account Health workflow.
- **For the Studio Operations Lead and the AI Champion.** Verify identity propagation, audit-trail completeness, and Chinese-wall enforcement on day one of go-live, then re-verify quarterly and after any Sub Agent or Brain change. The orchestrator runs cold most of the time, which makes the operational risk easy to under-invest in. The cost of a leak between competitor accounts during a real crisis is existential.
- **For the Senior Writer, Producer, or Account Manager.** Your role during a live crisis run is to brief the cascade clearly, judge the drafts sharply at the gates, and stay quiet about the case afterward. The orchestrator is the rails that keep the cascade defensible; you are the judgement on top of it. The hours saved on drafting and stakeholder coordination are the hours you spend on the human work the client remembers: the call to the journalist, the steady voice in the war room, the message to the client's nervous CMO.

---

**Apply It**

Run a tabletop exercise against this architecture using a realistic crisis scenario from your agency's last three years. Walk through the trigger, the severity classification, the cascade, the gates, the channel drafts, and the closure as the orchestrator would coordinate them. Mark the Sub Agents you have already shipped at L1, the Brains that are production-grade enough to query, the gates with named approvers, and the compliance overlays already documented. The gap is your build plan; the orchestrator is shippable when every gate has an approver, every Sub Agent runs reliably under time pressure, and the General Counsel sign-off path is rehearsed before the first live trigger.
