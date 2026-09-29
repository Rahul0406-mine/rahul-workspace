**Overview**

A real example walkthrough of the Account Health → Save Orchestrator running on a wobbling retainer at a 90-person independent agency. This lesson takes the architecture from lesson 1 and shows what it looks like when it actually runs on the portfolio: which signals fire when, what each Sub Agent produces, where the HITL gates trigger, what lands on the Account Director's and Managing Director's desks, and what the client sees 11 days after the first signal. The scenario is fictional but realistic across mid-market independent agencies working on integrated retainers with mid-sized brand clients. Every step maps to a Sub Agent or HITL gate covered in lesson 1.

---

**The Scenario**

The agency is Northbank Studios, a 90-person independent brand and integrated agency based in London with a Sydney satellite. The retainer is with Halverson Beverages, a mid-sized challenger drinks brand with around 180 staff, on a 18-month integrated retainer worth roughly £840k a year (campaign, social, packaging refresh, occasional shopper). The Account Director on the client is Sam, 7 years at Northbank, last 14 months on Halverson. The Managing Director is Priya, founder. The retainer is six months from renewal.

Three things have happened in the last fortnight that, looked at individually, are unremarkable. Halverson's CMO (the agency's exec sponsor for two years) moved to a different company three weeks ago; the replacement Acting CMO is the existing Head of Brand, Daniel, who has worked with Northbank for a year but never as the senior client. Two of the last three creative briefs from Daniel's team have been re-briefed back to the agency after first concept review, where the prior cadence was one re-brief in the preceding six months. And Halverson's finance team flagged the last invoice for an extra review cycle, adding 21 days to payment.

The orchestrator is running in production on Sam's portfolio at L2 autonomy on internal monitoring steps and L1 (explicit HITL) on every client-facing artefact.

---

**Step-by-Step Walkthrough**

**T+0 (Monday morning, 7am, nightly sweep just completed).** The Account Health Monitor's nightly run flags Halverson Beverages as the only red-tier breach across Sam's 11-account portfolio. The composite health score moved from 72 (green) to 41 (red) over the preceding 14 days. Signal provenance: exec change (hard signal, fired immediately on detection), brief quality drop (3 of 4 last briefs scored below client baseline, fired 4 days ago at amber, escalated to red after the fourth), and payment cycle slowdown (21-day extra review window on the most recent invoice, fired 2 days ago at amber).

**T+0 hours 30 minutes (Monday 7:30am).** Sam's morning dashboard loads. Halverson is at the top, flagged red, with a 4-line summary of the three signals and the dates each fired. No action yet; the Save Play Drafter has not been fired because Sam's policy envelope on this client requires Account Director context-confirm before the play drafts (he flagged it as a sensitive transition when the exec change registered).

**T+1 hour (Monday 8am).** Sam reads the dashboard with his coffee, confirms the breach is real (he had been worried about Daniel as Acting CMO but had not yet pulled it into a structured view), and clicks "draft a save play" in the dashboard. The Save Play Drafter fires.

- **Save Play Drafter Sub Agent** queries the Account Brain for prior plays on similar accounts: independent agencies, mid-market clients, exec transition + brief-quality drop pattern. Pulls 4 prior precedents from Northbank's own history over the last 4 years. Queries the Finance & Operations Brain for Halverson's profitability trend (still healthy at 28% margin), the retainer terms (notification windows on any material scope change: 45 days), and the prior scope-variation history (one minor variation 9 months ago, smooth). Produces a recommended play.
- **Play structure.** Two-pronged: (1) exec sponsor outreach from Priya to Daniel within the next 7 days, framed as a "founder-to-Acting-CMO chemistry meeting, no agenda," to re-anchor the relationship; (2) account replan workshop with Daniel's team in the next 14 days, framed as a "now that you are leading brand, let us pressure-test the next 6 months together," producing a fresh integrated brief and a revised quarterly priorities map.

**T+1 hour 45 minutes (Monday 8:45am). HITL Gate 1: Save Play Approval.** A Slack DM lands in Sam's channel with the draft play, the three precedent accounts that grounded it (one anonymised because Sam's identity does not scope to that account's commercial detail, two visible because they were Sam's own accounts), and the projected outcome (78% save rate on prior similar plays at Northbank). Sam opens the draft at 9:10am, agrees with both prongs but wants to swap the order: the workshop ask should land first to give the exec meeting a concrete reason rather than a "we are worried" subtext. He edits the play, approves at 9:35am. The orchestrator captures the edit for the Save Play Drafter's calibration corpus.

**T+2 hours 30 minutes (Monday 9:35am).** The orchestrator fires the Exec Sponsor Sequencer in parallel with a workshop-coordination handoff to Sam directly.

- **Exec Sponsor Sequencer Sub Agent** drafts the outreach from Priya to Daniel. Reads the Account Brain for Priya's prior touchpoint cadence with Daniel (3 prior interactions, all warm, including a panel they did together at a brand conference 11 months ago), the chemistry context (Halverson's brand voice corpus, the work Northbank has shipped, the upcoming brand-anniversary moment Daniel mentioned in a status update 6 weeks ago), and the appropriate tone register. Drafts a 5-sentence outreach: warm reference to the panel, framing of the workshop as a chance to set Daniel up well in his new seat, no mention of the brief-quality drop or the invoice slowdown.
- **Workshop coordination handoff.** Sam gets a Slack ping with a draft workshop ask for him to send to Daniel's deputy first thing Tuesday (the workshop should be Sam-to-deputy, not Priya-to-Daniel; Priya's lane is the chemistry meeting only).

**T+3 hours 15 minutes (Monday 10:20am). HITL Gate 2: Exec Sponsor Outreach Approval.** Priya gets the draft outreach in her inbox with a one-screen context summary: why this is being sent now, what the signals are, what the workshop ask is, the prior interaction history. She reads at 11:30am between meetings, edits one phrase (the orchestrator drafted "let us catch up on the work," she changes it to "I would love to hear how the first month has been"), approves at 11:42am. The outreach lands in her Drafts folder, ready for her to send personally; the orchestrator does not send from her inbox.

**T+5 hours (Monday 12:00pm).** Priya sends the outreach to Daniel from her own inbox over lunch. The orchestrator logs the send (via the email connector with Priya's consent), starts the response-tracking clock.

**T+24 hours (Tuesday morning).** Sam sends the workshop ask to Daniel's deputy (drafted by him, the orchestrator only suggested the framing). The deputy responds within the hour: enthusiastic, books in for the following week. The orchestrator logs the positive response into the Account Brain. Health score moves from 41 to 48 on the positive engagement signal.

**T+48 hours (Wednesday afternoon).** Daniel replies to Priya, warm, accepts the chemistry meeting for the following Tuesday. The orchestrator logs the positive response, the meeting goes on Priya's calendar. Health score moves from 48 to 55.

**T+7 days (the following Monday).** The orchestrator fires the Scope Renegotiation Drafter in proactive prep mode, because the workshop is likely to produce a revised brief and therefore a SOW variation, and the agency's retainer carries a 45-day notification window on any material scope change. Better to have the variation drafted on standby than to scramble after the workshop.

- **Scope Renegotiation Drafter Sub Agent** reads the current SOW, the actual delivery against it (the briefs that landed, the work shipped, the scope-creep log), and Halverson's prior negotiation patterns. Produces a draft variation that protects the headline retainer value while flexing the quarterly priorities to whatever the workshop produces. The variation is not sent anywhere; it sits in Sam's working folder ready to be activated post-workshop.

**T+8 days (Tuesday).** Priya has her chemistry meeting with Daniel. The meeting goes well; Daniel raises the brief-quality issue himself, with the framing "I have been finding my feet, the team has been over-correcting and re-briefing too much, that is on me." Priya frames the workshop the following day as the right forum to reset. She files a debrief into the Account Brain immediately after.

**T+9 days (Wednesday).** The workshop runs. Sam runs it; an ECD attends; Daniel and two of his team attend. The workshop produces a revised quarterly priorities map and the framing for a fresh integrated brief. The brief drops to Northbank the following Monday.

**T+10 days (Thursday). HITL Gate 3: Scope Renegotiation Approval.** Sam reviews the standby SOW variation against the workshop output, edits it to match (the variation is now a "scope rebalance" rather than a "scope reduction," keeping headline retainer value flat), routes to Priya for approval. Priya reviews, approves. The Finance Lead co-signs (under Northbank's policy, any variation over £50k value moves a co-sign). The orchestrator checks against the 45-day contractual notification window: the variation timing complies (the change does not take effect until the next quarter, well past the 45-day mark). The variation reaches Halverson's procurement the following morning.

**T+11 days (Friday afternoon).** Health score recalculates: 71 (back in green). The orchestrator marks the save play as "executed, account saved (preliminary)" with a 90-day watch flag on the next health-score reading. The full save play, every approval, every signal, every Brain query, every outreach is logged for Priya's quarterly partner-meeting review pack.

---

**What the Account Manager Sees**

Sam's view across the 11 days is mostly dashboard glances and Slack DMs, not a separate "AI console."

- **A clear dashboard alert** Monday morning, with the three signals he could read in under a minute.
- **One structured save play draft** in Slack with a 1-click approve and an open-in-dashboard option, mid-morning Monday.
- **A drafted workshop ask** he can send himself Tuesday morning, in his own voice.
- **A scope variation draft** sitting in his working folder ready for the workshop, not pushed at him to deal with until the workshop output is in.
- **Real-time health score recalculation** as positive client responses land through the week.
- **One final approval** Thursday on the activated variation, ready to send Friday morning.

What he does not see: the cross-Brain retrieval that grounded the save play in prior precedents, the Chinese-wall filtering on the one anonymised precedent, the contractual notification window check, the audit trail being written. The orchestrator does the work; Sam does the judgement, and Priya holds the relationship.

---

**Outcome**

For Halverson: a wobbling moment that would have stayed silent for another two months (until the QBR or the renewal conversation) was caught and reset inside 11 days. The chemistry meeting and workshop did the actual work; the orchestrator surfaced the signal early enough for them to matter.

For Sam: an account he would have lost six months of sleep over became a 90-minute review session and one client conversation. The freed-up worry-cycle goes into the other 10 accounts on his portfolio, which is exactly where Account Director judgement should be spent.

For Northbank: an £840k-a-year retainer with a likely renewal trajectory, instead of a £840k-a-year retainer with a 50/50 churn risk and a competitive RFP forming silently in Daniel's head. Across the portfolio over the first year of the orchestrator running, Northbank's retainer save rate moved from 64% to 81%.

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** Halverson is one save. Across a 30-retainer portfolio, the early-warning compression and the play-quality compounding move the renewal rate by 10 to 20 percentage points on most agencies. At a 90-person agency on £20m revenue, that is £2m to £4m of annual revenue protected. The cost is one orchestrator build plus the disciplined HITL gates on every client-facing artefact, indefinitely.
- **For the Account Director / Head of Accounts.** Your dashboard becomes the start of every Monday. The save play drafts that land on your desk become the sharpest version of the judgement work you have always done, with the precedents and signal provenance laid out in front of you. The autonomy ratchet on the client-facing side stays low; that is the right design, not a limitation. Your edge is the relationship and the judgement, not the speed of the outreach send.
- **For the COO / Studio Operations Lead.** Every new retainer that lands needs its contractual notification map captured into the Operations Brain on day one. Every save play that touches a contractual window flows past you for the compliance check. Your quarterly review of the orchestrator's audit trail and Chinese-wall verification is the artefact that keeps a holdco audit or a client procurement review quiet.
- **For the AI Champion.** Watch the Save Play Drafter's calibration corpus carefully in the first quarter. The Account Director's edits to the recommended plays are the highest-signal training data the agency will ever have on what a good save play looks like at Northbank specifically. Feed them back; the second quarter of plays should be visibly sharper than the first.
- **For the Account Manager.** Your work moves from reactive (responding to whatever the client says in the QBR) to proactive (acting on a signal three weeks before the client themselves would have raised it). The skill you sharpen is reading the dashboard well, judging which plays to greenlight versus dismiss, and supporting the Account Director and Managing Director in the conversations the orchestrator hands them a strong draft for.

---

**Apply It**

Pick the three retainer accounts on your portfolio with the highest renewal risk and the highest revenue exposure. For each, write down the three to five signals you would want monitored daily, the two or three save plays you have run on similar accounts in the past (with the outcome), and the contractual notification window on the retainer. The shape of that note is the seed configuration for your Account Health → Save Orchestrator. The first account it saves pays for the build; the second compounds.
