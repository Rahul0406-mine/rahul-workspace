**Overview**

A Co-Pilot is a powerful tool, not a magic wand. Knowing the four real limitations - connector gaps, hallucinations, the human-in-the-loop ceiling, and platform dependency - lets your New Business & Pitching team adopt the Co-Pilot with calibrated expectations and avoid the early-adopter mistakes that other agencies have already made and that have already cost pitches. This lesson is the honest brief on what Co-Pilots cannot do in Phase 1, with the pitch-credibility and NDA-protection angles that matter specifically for New Business work.

---

**Limitation 1: Connector Gaps**

The Co-Pilot can only act on the systems it is connected to. In a New Business team this matters because:

- **CRMs vary widely in connector depth.** HubSpot, Salesforce, and Microsoft Dynamics usually have a Co-Pilot connector available. Pipedrive and smaller pitch-specific CRMs may not. Always confirm against the platform's connector catalog before signing.
- **Pitch libraries and case study archives often live as drive folders, not as structured systems.** This is usually fine - the Co-Pilot can read documents from the connected drive - but it means the archive has to be well-organised. A scattered, version-conflicting case study archive with five copies of the "best" version of the same case study produces a confused Co-Pilot that picks the wrong one. The cleanup of the case study archive is often the most valuable side-effect of the rollout.
- **Sales-intelligence tools have inconsistent native connector coverage.** LinkedIn Sales Navigator, ZoomInfo, Apollo, Crunchbase - some have native Co-Pilot connectors, some require MCP wrappers, some are still browser-only. This shapes how rich the Co-Pilot's prospect-research output can be in Phase 1.
- **RFP intake forms and procurement portals.** Many large prospects submit RFPs through procurement portals (SAP Ariba, Coupa) rather than email. The Co-Pilot cannot reach into these portals natively in Phase 1 - the workaround is downloading the RFP and uploading it into the Co-Pilot context manually.
- **Bespoke pitch tracking tools** (custom pitch dashboards, holding-company pitch-pipeline tools) will need bespoke integration work, usually through middleware or via MCP if the system supports it.

The practical move: in the pilot and cohort 1 phases, only connect systems that have native, supported connectors. Defer the awkward ones (the bespoke pitch tracker, the procurement portals) to Phase 2 when the team's Co-Pilot fluency is higher and you have a clearer picture of which integrations are worth the build.

---

**Limitation 2: Hallucinations**

Frontier models are confident-by-default. They will produce a fluent, well-structured answer even when they should say "I don't know." This shows up in New Business work in five specific ways - and the consequences are higher here than in most other depts because pitch content is read by sophisticated buyers who will fact-check:

- **Fabricated case studies.** A Co-Pilot asked for "three case studies that match this brief" will sometimes invent case studies that look plausible but never existed at the agency - made-up clients, made-up results, made-up timelines. The mitigation: only let the Co-Pilot retrieve case studies from the connected case study archive; never let it generate case study content from training memory alone. Spot-check every retrieved case study against the actual case study document before it goes into a pitch deck.
- **Misattributed results and inflated outcomes.** A Co-Pilot summarising a case study may misstate the headline result (saying "+200% revenue" when the actual outcome was "+20% revenue" or "+200% engagement"). The mitigation: every quantified result that goes into a pitch deck is checked against the source case study by the human Pitch Lead before send.
- **Hallucinated prospect facts.** A Co-Pilot asked for a prospect brief may invent leadership-team members who do not exist, agency-of-record relationships that never happened, or recent campaigns that the prospect never ran. The mitigation: any factual claim about the prospect that goes into a credentials response or chemistry-meeting brief is verified against a real source (LinkedIn, the prospect's own website, trade press) by the Researcher or Pitch Lead.
- **Misattributed industry awards and rankings.** Cannes Lions wins, Effies, AdAge rankings, agency-of-the-year lists - a Co-Pilot may attribute the wrong year, the wrong category, or the wrong agency entity. The mitigation: any awards claim in a pitch deck is checked against the actual awards database (Lions Database, Effies registry) by the human before send. Award-fabrication is the single most embarrassing failure mode in New Business work.
- **Off-trend or culturally dated cultural references.** Frontier models have a training cutoff. A cultural insight or trend reference that was sharp 18 months ago may be stale or even cringe today - which is fatal in a pitch where the prospect is judging the agency's cultural fluency. The mitigation: cultural and trend insight stays human-led; the Co-Pilot drafts the structure, not the cultural pulse.

The pattern: hallucinations cluster where the Co-Pilot has been asked to generate from memory rather than synthesise from a grounded source. Keep it grounded - and in New Business, fact-check every case study, every result, every prospect fact, and every awards claim before it lands in a pitch deck. The cost of getting caught is a lost pitch and a damaged agency reputation.

---

**Limitation 3: The Human-in-the-Loop Ceiling**

In Phase 1, the Co-Pilot is review-then-send for everything. This is by design - the trust has not been earned yet and the team is still calibrating where the Co-Pilot is reliable and where it is not. The practical implications:

- Every email drafted to a prospect is reviewed and sent by the Pitch Lead. The Co-Pilot does not have send authority.
- Every CRM note logged is reviewed before save.
- Every credentials slide assembled is reviewed by the Pitch Lead before it enters the deck.
- Every prospect brief or chemistry-meeting prep document is reviewed by the Pitch Lead before the meeting.
- Every case study retrieved is checked against the source before it enters a pitch deck.
- Every pricing, scope, or commercial-terms response is authored by the human Pitch Lead and reviewed by the agency's commercial/legal lead.

The New-Business-specific addition: even when the Co-Pilot has expanded write access in Phase 2 (months from now), pitch content that crosses an NDA boundary, commits the agency commercially, or carries an awards/results claim always goes through the same human judgement and verification process as if no AI were involved. The Co-Pilot speeds up the production layer; the pitch craft and the commercial accountability do not move.

This ceiling is intentional and it protects the agency's win rate and reputation. The autonomy graduation - where the Co-Pilot becomes the Sub Agent that acts on its own under bounded conditions - is what Phase 2 and Phase 3 are about. In New Business, that graduation respects the NDA boundaries and the pitch-credibility bar throughout.

---

**Limitation 4: Platform Dependency**

You are renting capability from a third party (Anthropic, Microsoft, Google, OpenAI). Three risks come with that:

- **Model deprecation.** The model the Co-Pilot is built on today will be retired in 12 - 24 months and replaced with a newer one. Behaviour will shift slightly - prompts that worked perfectly may need re-tuning. Build in a quarterly review of "is anything broken or behaving differently?", with particular attention to RFP-triage prompts (the workflow most sensitive to model changes).
- **Pricing changes.** Enterprise platform pricing has been falling, but contract structure (per-seat vs per-message vs per-token) can shift on renewal. For agencies inside holding-company contracts, watch the parent-level renewal cycle and time your usage forecasting accordingly.
- **Vendor lock-in.** A Co-Pilot you have configured deeply on one platform (custom GPTs, custom connectors, custom Co-Pilot configurations, prompt libraries built up by Pitch Leads over months) is not trivially portable to another. The mitigation is to use open standards (MCP for connectors) where possible and to keep custom configuration documented separately from the platform - the agency's prompt library is IP worth treating as such.

The strategic answer is not to avoid the dependency - all four platforms are owned by the most-funded enterprise vendors in the world and they are not going away. The answer is to keep eyes open, plan as you would for any other strategic vendor, and make sure the agency's pitch IP and prompt library are portable in principle in case a platform switch becomes necessary.

---

**What This Means For You**

- **For the Managing Director / New Business Lead**: limitations are not weaknesses, they are the boundaries of what you should trust the Co-Pilot to do in Phase 1. Operating inside those boundaries protects the agency's pitch credibility, win rate, and NDA hygiene. Pushing past them is what creates the lost pitch or the embarrassing fact-check moment that ends up shared between buyers.
- **For the Pitch Leads**: the hallucination risk and the fabricated-case-study risk are the ones with pitch-credibility implications. Every case study is grounded in the archive. Every result claim is checked. Every awards claim is verified. The Co-Pilot is a starting point, never the authority.
- **For the Researcher**: hallucinated prospect facts are the failure mode you will catch first. Use the Co-Pilot to draft the structure of the prospect brief, then verify every named person, every named campaign, and every agency-of-record claim against a real source. The Co-Pilot is your researcher's assistant, not your replacement.
- **For Operations / IT / Legal**: the platform-dependency risk is your watch. Quarterly review of platform changes, annual review of contract terms, retention discipline documented, and a portability plan in case a platform switch becomes necessary. None of this is theoretical for New Business; it is the standard the agency's NDA obligations expect.

---

**Apply It**

Add the four limitations and their mitigations to your agency's AI use policy as a short appendix - and include the New-Business-specific rules explicitly ("Co-Pilot does not author strategic angle, creative platform, or chemistry-meeting performance" and "every case study, result claim, prospect fact, and awards claim is verified by the human Pitch Lead before send"). Walk through them in the cohort-1 training so the first batch of Pitch Leads arrives calibrated. A team that knows the limitations on day one trusts the Co-Pilot more, not less - and the agency's win rate is what proves the discipline worked.
