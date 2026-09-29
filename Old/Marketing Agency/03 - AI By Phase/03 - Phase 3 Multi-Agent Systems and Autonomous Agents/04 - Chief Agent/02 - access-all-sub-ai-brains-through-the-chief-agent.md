**Overview**

A marketing or creative agency at the end of Phase 2 has eight to ten dept Brains: Creative, Strategy, Account Management, Production, Media, PR, Studio Operations, Internal People, Finance, plus the brand voice corpus library that sits under several of them. Each is excellent at answering its own department's questions and walled off from the others under explicit access policy. That is the right design at dept scope. It also means no Account Director, Group Head, or MD can hold the full agency picture in their head, because no single Brain holds it. The Chief Agent is the one entity in the architecture that can read across every dept Brain under controlled cross-Brain access policy and synthesise the agency-level answer. This lesson explains how the Chief Agent queries the full Brain portfolio, how identity and access propagation work, and why this architecture (not "one giant Brain") is what gives an AI-native agency its real intelligence layer.

---

**Why Not Just Merge the Brains**

The intuitive answer for an agency-level picture is "build one Brain that has everything." It is the wrong answer at any agency past 30 staff:

- **Confidentiality boundaries collapse.** A confidential pitch for Client A leaks into the team servicing Client B in the same category; pre-release product info from a tech client reaches the team pitching a competitor; NDA-shared financials surface in an unrelated brand audit. NDAs and your E\&O insurer both have opinions.
- **Access control becomes one rule per row.** A single agency-wide Brain is a permission engine, not a knowledge layer. Every retrieval has to evaluate client scope, brand scope, NDA windows, competing-brand flags, and account-team walls per query. The audit overhead is brutal and most teams get it subtly wrong.
- **The blast radius is the agency.** One bad retrieval policy on a merged Brain leaks across every account. On a dept Brain it leaks only within that dept.
- **No clear owner.** Dept Brains have a department head accountable. A merged agency Brain has nobody accountable, which is how Brains rot.

The Chief Agent solves agency-level synthesis without merging the Brains. It is the single reader with policy to query across them under controlled rules.

---

**How the Chief Agent Queries Across Brains**

The mechanism is the same MCP pattern Phase 2 established for Brain-to-Agent integration, scaled up:

- **Each dept Brain is an MCP server.** Creative, Strategy, Account Management, Production, Media, PR, Studio Operations, Internal People, Finance, plus the brand voice corpus library. Each exposes resources (retrievable chunks scoped by access policy) and tools (search, citation, asset / brief / brand lookups).
- **The Chief Agent is an MCP client to all of them.** One connection per Brain, scoped by explicit cross-Brain access policy.
- **Cross-Brain policy is the gate.** The Chief Agent does NOT have "read everything everywhere." It has a written policy: which Brains, which fields, which identities propagate, which retrievals require explicit human-in-the-loop approval. Pitch Response access may be restricted to "won-and-archived pitches only," with live confidential pitch content surfaced only at the Strategy Lead's explicit request.
- **Identity propagation at agency scope.** When the MD invokes the Chief Agent for a board pack, the MD's identity flows into every Brain query. A Group Account Director invoking the same query gets a narrower view. The Chief Agent never holds an elevated service identity that bypasses Brain ACLs.
- **Audit at every cross-Brain call.** Every retrieval is logged: which Chief Agent run, on behalf of which user, from which Brain, for which purpose, returning what.

The Chief Agent is the only entity in the agency with this level of cross-Brain access. Sub Agents stay scoped to one or two Brains. Account Directors and creatives stay scoped to their dept Brain. Only the Chief Agent, under explicit policy, queries the full portfolio.

---

**A Worked Example: The Cross-Dept Account Question**

The Managing Director asks: "Client X's retainer is up for renewal in 60 days. Give me the full picture, every dept's view, and what we should walk into the renewal with."

The Chief Agent fans out:

- **Account Management Brain.** Retainer history with Client X, every WIP and status report in the last 18 months, scope-change log, sentiment trend from emails and call notes, stakeholder map.
- **Creative Brain.** Every concept presented, hit-rate and bury-rate, ECD review notes, brand voice corpus version active on this account, recent award entries and wins.
- **Production Brain.** Active and recent jobs, on-time and on-budget rate, freelancer roster used, studio days consumed, post-production margin trend.
- **Strategy Brain.** Original positioning, any strategic refresh in the period, share-of-voice signals, competitor-brand activity observed.
- **Media Brain.** Media plan performance against KPI, channel-mix shifts, vendor and platform commitments, projected paid-media revenue tail.
- **PR Brain.** Earned coverage volume and sentiment, spokesperson preparation log, crisis-comms incidents handled, executive-profiling outputs.
- **Finance Brain.** Revenue trend, WIP aging, contribution margin by job and by retainer, concentration risk if the account is lost.
- **Internal People Brain.** Which creatives and ADs are most embedded with this client, who is at flight risk, who is the named backup if we lose a key person mid-renewal.

The Chief Agent synthesises into a structured renewal brief: top three risks, top three expansion opportunities, the negotiation posture each dept recommends, the cross-dept conflicts (Production wants a fixed-scope quarterly statement of work for predictability; Strategy wants an open scope to upsell into the brand refresh they have been hinting at; the Chief Agent surfaces the trade-off explicitly), and the human decisions waiting for the MD and the Group Account Director. No single dept Brain could answer this. No dept orchestrator could either. The Chief Agent's cross-Brain reach is what makes the question answerable in one prompt.

---

**The Cross-Brain Access Policy**

The Chief Agent's cross-Brain policy is the most sensitive policy document in the agency's AI stack. It needs explicit decisions, written down:

- **Which Brains are in scope.** Most agencies put all dept Brains in scope. The brand voice corpus library is always in scope (read-only). Pitch Response Brain is often partially scoped (won and archived pitches yes, live confidential pitches no without explicit Strategy Lead approval).
- **Which fields propagate.** Client-confidential fields under NDA (pre-release product information, client financials, unannounced campaign launches, M\&A-sensitive content) usually do not propagate into cross-dept synthesis unless the requesting human is named on the NDA. The Chief Agent retrieves the patterns and references; it does not paste the NDA-protected content into a board pack.
- **Which identities propagate.** Always the requesting human's identity, never an elevated service identity. This is the single most important guard against accidental NDA breaches.
- **Which queries require explicit approval.** Cross-Brain queries that touch live confidential pitches, competing-brand intelligence, or active disciplinary records require department-head approval before the Chief Agent retrieves. The approval flow lives in the department head's tool of choice, not a separate console.
- **Which retrievals are logged for review.** Every cross-Brain query is logged; a subset (confidential pitches, anything aggregating across more than four Brains, out-of-hours triggers) is flagged for Studio Operations Lead weekly review.

This policy is written by the AI Lead and the Studio Operations Lead, approved by the partner meeting, and reviewed quarterly. It is not a code artefact; it is a governance document the AI Lead can hand to your E\&O insurer or a holdco-level procurement due-diligence questionnaire without flinching.

---

**Why This Architecture Compounds**

A federation of dept Brains plus a Chief Agent with cross-Brain access gives three properties:

- **The dept layer keeps its discipline.** Each Brain has a clear owner, a clean access scope, and a tight audit boundary. None of the dept-scope governance is sacrificed for agency-level intelligence.
- **The agency layer becomes possible without governance debt.** The Chief Agent is the one place cross-Brain policy lives. Updating it is one place; auditing it is one place; explaining it to procurement is one document.
- **New Brains plug in cleanly.** When the agency opens a new specialist practice (Experiential, Influencer, B2B content) and builds a Brain for it, the Chief Agent's cross-Brain policy gets one new line and the new Brain is part of agency-level synthesis from day one.

Agencies that try to deliver cross-dept intelligence by merging Brains end up with a system nobody trusts. Agencies that deliver it by Chief Agent over federated dept Brains end up with an intelligence layer the Managing Director uses every Monday.

---

**What This Means For You**

- **For the Managing Director / Founder.** The Chief Agent's cross-Brain reach is what the agency-level "AI is part of how we run the business" claim is built on. It is also where the confidentiality conversation lives. Sign off on the cross-Brain access policy yourself; it is a board-level document, not a side-meeting document.
- **For the Executive Creative Director.** Your Creative Brain's content (voice corpus, concept archive, award entries, ECD review notes) is now part of agency-level synthesis. The discipline that goes into your dept's data quality (review-note discipline, voice-corpus versioning, concept tagging) shows up in the MD's Monday morning. The voice IP hygiene you fought for in Phase 2 is what makes Phase 3 honest.
- **For the Studio Operations Lead.** The cross-Brain access policy is your most important governance document. Write it explicit. Client NDAs, EU AI Act generative-content disclosures, GDPR data-subject requests from talent, E\&O insurer questionnaires, and holdco-level procurement audits all land here.
- **For the AI Lead.** Resist the request to give the Chief Agent broader Brain access "just to make the query work." Every loosened policy is a confidentiality risk and an audit-debt accumulation. Tight policy plus the Chief Agent staging the cross-Brain query is the right answer almost every time.
- **For the Account Director or Producer.** You will rarely invoke the Chief Agent directly. You will see its outputs when your Group Head lands in your Monday with "the Chief Agent ran the cross-dept view on Client X, here is what it found." The questions you and your Group Head can now ask of the business in one prompt used to take a week.

---

**Apply It**

Before the Chief Agent goes live, the AI Lead and Studio Operations Lead publish the cross-Brain access policy as a one-page document: Brains in scope, fields excluded, identity propagation rules, approval-required queries, and the audit-review cadence. The partner meeting signs it off. Update quarterly. This document is what stands between a Chief Agent that compounds the agency's intelligence and a Chief Agent that becomes the NDA incident nobody wants to explain to the E\&O insurer.
