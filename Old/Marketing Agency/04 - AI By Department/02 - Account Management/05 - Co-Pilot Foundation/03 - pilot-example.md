**Overview**

The fastest way to feel the Co-Pilot value is to wire it to three systems, give it to one AE for two weeks, and measure what changes. For an Account Management team, the right three are Email, Calendar, and the system that holds your accounts and projects - which in agency-world is usually the CRM (Salesforce, HubSpot, Pipedrive) for client-relationship data, often paired with or routed through a project management tool (Asana, Monday, Wrike) for the day-to-day delivery state. The Circle lesson title says "CRM" for naming consistency across industries; for Account Management the CRM is genuinely the right system - it is where the relationship history, contact roster, opportunity pipeline, and renewal data live.

---

**The Three Connectors and What They Unlock**

A Co-Pilot is chat-driven, not proactive. It waits for the AE to ask, and then it reads or drafts. The value in connecting these three systems is that the human no longer has to switch tabs to get an answer or write a reply.

- **Email (inbox).** When the AE asks, the Co-Pilot can summarise a long thread ("what was the last back-and-forth with the client on the launch timeline?"), pull recent emails on a given account, or draft a reply the AE dictates the intent of ("reply to the client acknowledging the scope change, confirming the new SOW lands Thursday, and looping in the producer"). The AE reviews and sends; the Co-Pilot does not send on its own.
- **Calendar.** When the AE asks, the Co-Pilot can read the day's schedule, find available time for a client review ("book me a 45-minute QBR with the marketing director next week"), or pull recent account activity before a meeting. It does not push briefs unprompted - the AE asks for the meeting prep when they want it, usually 15 minutes before the call.
- **CRM (and project management).** When the AE asks, the Co-Pilot can pull a contact's full history, summarise recent activity on an account, draft a contact report from a meeting, or surface accounts that have gone quiet. Write access (saving the contact report back to the CRM, updating the project status field) is a permission you turn on when trust has built up; until then the Co-Pilot drafts and the AE pastes - and the AE remains the named owner on every record regardless of where the draft started.

Together these three are the systems the AE already opens all day. The Co-Pilot does not replace the workflow - it removes the tab-switching tax that turns a 45-minute meeting prep into a 15-minute one.

---

**The Two-Week Pilot Scope**

Keep this small and concrete.

- **One AE.** Volunteer, not draft. Pick a Senior AE or Account Director on a stable account portfolio (3 - 5 active accounts, no fire drills underway). Avoid the GAD (their adoption signal matters at rollout, not at pilot) and avoid juniors (they will not have enough account-history muscle to give you signal).
- **One Co-Pilot license.** Enterprise tier or equivalent so admin controls are in place from day one.
- **Three connectors.** Email, calendar, CRM (plus the project management system if that is where the project data lives). Nothing else for two weeks. Do NOT connect the agency's billing system, the time-tracking system, or the new-business pitch folder in the pilot - those add governance complexity that should wait.
- **One owner.** A named GAD or Studio Operations lead who runs the pilot end-to-end. Not "the team" - one person whose calendar this lives on.

---

**Day-by-Day Cadence**

**Week 0 - the week before**

- Day 1: 30-minute kickoff with the AE + GAD + IT. Walk through what the Co-Pilot can and cannot do, what is being measured, the kill-switch (the AE can override or pause at any time, no questions asked), and the account-only scoping rules (the Co-Pilot cannot see anything from accounts the AE is not staffed on).
- Day 2 - 3: Baseline measurement starts. Track for the AE: hours per day spent on inbox triage, hours per week spent on status reports, time to first draft on contact reports, completeness of CRM contact notes at end of week.
- Day 4 - 5: IT provisions the three connectors. Test that the Co-Pilot can read all three and that read scopes match the AE's existing system permissions. Confirm account-only scoping at the CRM level - the Co-Pilot should not be able to read account records for clients the AE is not staffed on (this matters most when the AE shares a CRM tenant with the new-business team).

**Week 1 - active pilot, observation mode**

- Daily: the AE uses the Co-Pilot for inbox summarisation, meeting prep, and account-history pull-ups. Co-Pilot has read-only access only.
- End of day 2 and end of day 4: 10-minute check-in with the GAD. What worked, what missed, where is the status draft actually saving time vs adding friction?
- End of week 1: 30-minute retrospective. Adjust prompts or workflows if a pattern is clear.

**Week 2 - active pilot, write mode**

- Day 6 onward: turn on Co-Pilot write access for two workflows only - drafting client follow-up emails (AE reviews before sending) and drafting contact reports / CRM activity notes from meetings (AE reviews and saves).
- Continue baseline measurement.
- End of week 2: 45-minute go/no-go decision with the GAD and the rollout owner. Did the metrics move? Does the AE want to keep using it?

---

**The Success Bar**

The pilot passes if all five are true at end of week 2:

- **Time on inbox triage drops by ≥30%.** The Co-Pilot summarisation should save 30 - 60 minutes per day on a busy client inbox.
- **Status report turn-around time drops by ≥50%.** The Friday status doc that used to eat 90 minutes drops to under 45 once the Co-Pilot is doing the pull-and-draft.
- **CRM contact-note completeness goes up.** The AE should be logging more contact notes per week, not fewer, because the friction is lower.
- **No cross-account leakage in the audit log.** The rollout owner reviews the Co-Pilot's audit log for the two weeks and confirms no inappropriate access to accounts the AE is not staffed on.
- **The AE voluntarily says they want to keep using it.** Yes / no question at the retrospective. If they hesitate, dig into why.

The pilot fails (and needs iteration before rollout) if:

- **The status reports the Co-Pilot drafts are wrong or off-tone** - the AE is rewriting more than half, which means net-zero time saving and a degraded artifact going to the client.
- **Cross-account information surfaces** - any case where the Co-Pilot referenced a different client's data in an account-management session. This is a hard stop; fix the scoping before any rollout.
- **The AE quietly stops using it** - usually a trust issue with the drafting quality or a connector that is not surfacing what they expect. Investigate before write-off.

---

**What This Means For You**

- **For the Managing Director / Head of Client Services**: this is a small, contained, measurable bet. Two weeks, one AE, three connectors. Worst case you learn that your CRM hygiene is worse than you thought - which is information you needed anyway. The client relationship line is held; the pilot is on production-layer workflows only.
- **For the Pilot AE**: you are the canary, not the AE on trial. Everything you flag becomes the rollout playbook for the rest of the dept. Your overrides teach the platform. If something feels off-tone for a specific client or pulls the wrong context, say so - that signal is the most valuable thing you can give the rollout owner.
- **For IT / Operations**: the connector setup is the most technical part. Get OAuth scopes right (read-only week 1, scoped-write week 2), account-only scoping confirmed at the CRM level, retention configured to your client-confidentiality policy, audit logs flowing somewhere a human reviews. Cross-account leakage prevention is the highest-stakes item.
- **For the Rest of the Account Management Team**: nothing changes for you in these two weeks. You are watching to see what comes out the other side, not adopting.

---

**Apply It**

Pick the pilot AE and the pilot account portfolio today. Send the calendar invite for the Day 1 kickoff. Schedule the baseline measurement window. The next lesson covers permissions in detail - it is what IT will need to set up before the pilot starts, and in Account Management the account-only scoping piece is the most important governance configuration of the whole rollout.
