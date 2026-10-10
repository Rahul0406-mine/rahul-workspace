**Overview**

A real example walkthrough of the PR Crisis Response Orchestrator running a P2 incident for a listed consumer-brand client. This lesson takes the architecture from lesson 1 and shows what it looks like when the orchestrator fires for real on a Sunday evening, runs hot through the night, and hands off Monday morning with the client's reputation intact and the agency's audit trail clean. The scenario is fictional but realistic across mid-market integrated agencies serving listed consumer clients. Every step maps to a Sub Agent, a Brain, or a HITL gate covered in lesson 1.

---

**The Scenario**

The client is Northwind Beverages, an ASX-listed premium soft-drink company with around 1,200 staff and a beloved heritage brand. The agency holding the integrated retainer is a 140-person independent in Sydney; the PR practice inside it is 18 people led by Maya, who has run the Northwind account for four years. On a Sunday evening at 7:42pm, a popular consumer-affairs Instagram creator posts a 90-second reel claiming Northwind's flagship product contains a sweetener level above the label disclosure, based on a third-party lab test they commissioned. The reel hits 80,000 views in the first hour and 250,000 by 9pm. By 10pm two news.com.au journalists are asking for comment by 8am Monday for online publication.

The agency runs the PR Crisis Response Orchestrator at L1 throughout. The on-call duty consultant Sunday evening is Tom, a senior account manager. Maya is at a family dinner with her phone face-down. Northwind's Head of Comms, Sarah, is reachable; their General Counsel, David, is on duty per the company's listed-company incident-response policy. Major retailers want a position before stores open Monday at 6am.

---

**Step-by-Step Walkthrough**

**T+0 (Sunday 7:58pm).** The Crisis Detector Sub Agent triggers an alert. Mention volume on "Northwind" plus product name has crossed 4.2x the rolling 7-day baseline inside a 16-minute window; sentiment has dropped 38 points; the consumer-affairs creator's handle is on the agency's hostile-influencer watch list with a "high reach, fact-claim style" tag. The Detector files an initial severity score of P3 with a note flagging the sweetener-disclosure claim as potentially regulator-relevant (Food Standards Australia New Zealand) and potentially price-sensitive under ASX Listing Rule 3.1.

**T+2 minutes (Sunday 8:00pm). HITL Gate 1: Severity Confirmation.** Tom's pager fires. He opens the orchestrator's situation-assessment view from his phone. The initial summary is clean: the reel's central claim, the creator's handle and reach, the early mention-volume curve, the FSANZ relevance flag, the ASX Listing Rule 3.1 flag, and a stakeholder-map preview. Tom reads it, calls Maya, leaves a voicemail, calls again, gets her. They agree to upgrade severity to P2 based on the listed-company disclosure flag plus the retailer-deadline pressure. Maya confirms the upgrade in the orchestrator at 8:11pm.

**T+15 minutes (Sunday 8:13pm).** Severity-upgrade triggers the P2 cascade. The Stakeholder Mapper, Holding Statement Drafter, and Channel Messaging Drafter prep work begins in parallel.

- **Stakeholder Mapper Sub Agent** pulls Northwind's live stakeholder map. Cascade order: Sarah first, David immediately after, Northwind's CEO on the second wave (not paged at this severity), Northwind's IR Director on the third wave (held unless the IR overlay triggers a disclosure-rule moment). The map also surfaces the major-retailer relationship leads (Coles, Woolworths, 7-Eleven) for awareness paging once the holding line lands.
- **Holding Statement Drafter Sub Agent** queries the PR & Influencer Brain for Northwind's prior crisis-response patterns (one minor incident 18 months ago handled cleanly), the brand-voice corpus (warm, plain-spoken, no corporate hedge), and the defamation overlay (do not name the creator, do not contest the lab result before independent verification, do not concede the claim). Drafts three holding-line options ranging 38 to 72 words. Each foregrounds: taking the claim seriously, having begun internal investigation, verifying against independent testing, factual reassurance on the standard manufacturing process.

**T+25 minutes (Sunday 8:23pm).** Tom and Maya jump on a call. Tom shares his screen with the three holding-line drafts. Maya picks option 2 (52 words), edits two phrases for brand-voice tightness, and removes a sentence that implied the creator may have been mistaken. The edit-then-approve lands in the orchestrator at 8:31pm.

**T+35 minutes (Sunday 8:33pm).** Sarah is paged through the orchestrator's client-side approval flow. She is on the call within 4 minutes. She reads the holding line, asks one clarifying question about the timeline for independent re-testing (Tom checks Northwind's QA SOP via a Brain query and gets the answer: 18 to 24 hours), suggests one small word change. Maya accepts the change, re-approves, and the line moves to David for the General Counsel co-sign.

**T+50 minutes (Sunday 8:48pm). HITL Gate 2: Holding Statement Approval (final sign).** David is paged. He reads the line on his iPad over Sunday-evening dinner with his wife. The defamation overlay has flagged green (no third-party naming, no contested fact assertion). The Listing Rule 3.1 overlay has flagged amber (price-sensitive potential confirmed; IR head must be notified before any externally-broadcast statement). David approves the line for media use, conditional on the IR Director being briefed before any press send. He times-stamps approval at 8:53pm.

**T+1 hour (Sunday 8:58pm).** The Escalation Router fires a P2-conditional add: Northwind's IR Director, Priya, is paged for awareness and approval-of-IR-line. She comes online at 9:06pm, reviews the planned media line, and approves the IR-facing holding line that the orchestrator surfaces as a parallel draft. She also authorises a "no disclosure announcement at this stage, will reassess at 7am Monday" decision, logged in the orchestrator's audit trail.

**T+1 hour 15 minutes (Sunday 9:13pm).** Channel Messaging Drafter fans out per-channel drafts:

- **Press line** for the two news.com.au journalists plus AAP: the approved holding line, plus a one-line offer of a follow-up update by 4pm Monday.
- **Owned social line** for Northwind's Instagram and Twitter: a shorter, more direct version ready for the social manager to schedule.
- **Internal line** for Northwind staff: a longer version with internal context, reassurance that QA leads the investigation, and a request not to post personal opinions on social.
- **Retailer-partner line** for the three major retailers: a quiet pre-warn one-pager confirming Northwind is investigating, expects an update within 24 hours, and is keeping retailers in the loop ahead of public press.
- **Board memo** for Northwind's chair and audit-committee chair: a structured one-pager covering what is known, what is being investigated, the disclosure-rules assessment, and the next-step timeline.

**T+1 hour 30 minutes (Sunday 9:28pm). HITL Gate 3: Per-Channel Approval.** Tom batches the five channel drafts in a single review screen for Maya. Maya reads, edits the internal line for warmth, and approves the other four as drafted. Sarah co-signs the press line, the social line, and the retailer line. David co-signs the press line and the board memo. Priya co-signs the IR-relevant elements. All approvals are logged with identity and timestamp.

**T+1 hour 50 minutes (Sunday 9:48pm).** External sends fire. Press line goes to both news.com.au journalists and to AAP. Northwind's social manager (paged via the cascade) schedules the owned social line for 9:55pm. Internal line goes to Northwind staff Slack at 9:55pm. Retailer one-pagers go to the three relationship leads. Board memo lands with the chair and audit-committee chair at 9:55pm.

**T+2 hours (Sunday 10:00pm).** Monitoring Agent Sub Agent re-baselines and runs continuous tracking. Through the night it surfaces: Sydney Morning Herald requesting comment at 10:38pm (Tom routes the approved press line), a competitor brand's social manager liking the hostile reel (logged, no action), the creator posting a follow-up reel at 11:14pm acknowledging the response but pressing for the independent-test results (logged, escalation-router proposes no upgrade, Maya confirms), and a small uptick in retailer-side enquiries at Coles head office handled with the pre-briefed one-pager.

**T+9 hours (Monday 5:00am).** Monitoring Agent files an overnight summary: total mentions doubled, sentiment recovered 14 points after the holding line landed, no new factual revelations, no regulator handle has engaged. The two morning journalists publish at 6:15am citing Northwind's holding statement; both are factual rather than damning.

**T+11 hours (Monday 7:00am).** Maya and Tom run a 30-minute war-room call with Sarah, David, and Priya. The independent re-test result has come in overnight (negative for the claimed sweetener level). The team agrees the next-stage response: a longer factual update at 11am Monday with the test result, the QA process explanation, and a customer-care line. The orchestrator moves to next-stage drafting; the holding posture is replaced.

**T+14 hours (Monday 10:00am).** The next-stage statement lands across all channels at 11am as planned. Mention volume normalises by Tuesday evening. The creator posts a third reel acknowledging the test result and apologising for the implied claim.

**T+72 hours (Wednesday 7:00pm). HITL Gate 5: Post-Crisis Closure.** Maya, Tom, Sarah, David, and Priya sign the closure packet. The full audit trail (every Brain query, draft, edit, approval, external send, monitoring snapshot, cascade order at each severity level, disclosure-rule decision) is signed off as the post-mortem source of truth. The orchestrator hands the file to the post-crisis review owner; Northwind's General Counsel takes a copy for the incident file; the agency's PI insurer copy is filed for the annual review.

---

**What the PR Lead Sees**

Maya's view across the 72 hours is mostly Slack pages, structured approval screens on her phone or iPad, and three calls with the war-room team.

- **One severity-confirmation pager** Sunday evening, with the situation-assessment summary on one screen.
- **One holding-line approval screen** Sunday evening with three drafts to choose from, edit, and approve, then a co-sign loop with the client-side approvers.
- **One per-channel batch approval** Sunday evening with five channel drafts in a single review.
- **Continuous monitoring summaries** through the night that page her only if the severity-router proposes a change.
- **One war-room call** Monday morning with the next-stage decision and the next-stage draft cycle.
- **One closure sign-off** Wednesday evening with the full audit trail attached.

What she does not see (or has to manage by hand): the parallel Brain queries, the defamation overlay running pre-draft, the stakeholder-map cascade order being computed, the disclosure-rule check against the IR overlay, the audit log being written. The orchestrator does the coordination; Maya does the judgement at the gates that matter.

---

**Outcome**

For Northwind: a holding line in the hands of the two key journalists 110 minutes after the trigger, an independent re-test result available within 18 hours, a next-stage statement clearing the air at 11am Monday, no regulator action, no ASX disclosure required, no retailer disruption. Pre-orchestrator, the agency's average time-to-defensible-holding-line on a Sunday-evening trigger was 4 to 6 hours; this run delivered it in under 2.

For the agency: an audit trail the client's General Counsel kept and an incident handled cleanly enough that Northwind extended the retainer at the next renewal by 14% and added a crisis-readiness retainer line. The same Sub Agents, Brains, and orchestrator now run on every PR practice account.

For Maya: a Sunday evening spent on Zoom and approval screens rather than typing under pressure. The hours saved on the holding-line draft, the stakeholder map, the channel adaptations, and the overnight monitoring went into the human work the client paid for: the steady voice with Sarah, the right judgement at the gates, and the strategic call at the Monday war-room.

---

**What This Means For You**

- **For the Managing Director.** A clean P2 run is the case study the holdco notices and the prospective client asks for. Invest in readiness (severity ladder rehearsed, stakeholder maps fresh, defamation overlay current, war-room muscle built) before the first live trigger, not after.
- **For the PR Lead.** The orchestrator changes how you run on-call. Your weekend hours shift from typing under pressure to judging at the gates. The skill that compounds is judgement on which holding line is right, which severity classification is right, and which stakeholders to page when. The Brain remembers; the orchestrator coordinates; you decide.
- **For the Account Director.** Your stakeholder maps are now a live operational asset, not a sales-deck slide. Schedule the quarterly refresh, walk it with the client, and verify it on every retainer renewal.
- **For the Studio Operations Lead and AI Champion.** Run a P3 tabletop quarterly and a P1 tabletop annually. Reliability is a function of how often the team has rehearsed; the worst time to find a gap is in a live P1 at 2am. Verify Chinese walls between competitor accounts on every change.
- **For the Senior Account Manager or Duty Consultant.** Your on-call shift is now a judgement shift, not a typing shift. The orchestrator gives you the situation summary, stakeholder map, three holding-line drafts, and the cascade rules on one screen. Your job is to read fast, judge well, escalate cleanly, and protect the client and the agency at the gates.

---

**Apply It**

Pick a real PR incident your agency handled in the last three years and walk it against the scenario above step by step. Mark the steps where a Sub Agent already runs in your Phase 2 setup, the steps still manual on the night, the gates with named approvers and the gates without, and the audit trail captured versus the trail that was not. The gap is your build plan; the bigger the gap, the more value the orchestrator delivers the next time the pager fires on a Sunday evening.
