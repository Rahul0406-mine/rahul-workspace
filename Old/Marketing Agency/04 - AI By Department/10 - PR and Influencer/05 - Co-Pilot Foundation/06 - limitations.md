**Overview**

A Co-Pilot is a powerful tool, not a magic wand. Knowing the four real limitations - connector gaps, hallucinations, the human-in-the-loop ceiling, and platform dependency - lets your PR & Influencer team adopt the Co-Pilot with calibrated expectations and avoid the early-adopter mistakes that other agencies have already made (and that journalists are already calling out in industry chatter). This lesson is the honest brief on what Co-Pilots cannot do in Phase 1, with the journalist-relationship and embargo-protection angles that matter specifically for PR work.

---

**Limitation 1: Connector Gaps**

The Co-Pilot can only act on the systems it is connected to. In a PR agency this matters because:

- **PR-native tools rarely have first-class Co-Pilot connectors.** Muck Rack, Cision, Meltwater, Roxhill, Traackr, CreatorIQ, Aspire, Tagger, and Notified all have APIs, but native Co-Pilot connectors on Claude / Microsoft / Google / OpenAI for these tools are inconsistent or missing entirely. The practical Phase 1 workaround is drive-folder mirroring of exported media lists, journalist profiles, coverage reports, and influencer audits - which works, but adds friction and requires a discipline of "re-export weekly" so the Co-Pilot is reading current data.
- **Coverage trackers and clippings systems vary widely.** Some agencies use the coverage module inside their media database; others use a standalone tool; others use a shared spreadsheet. The Co-Pilot can read documents from the connected drive, but if your coverage data is spread across three tools, the Co-Pilot will only see what is in the connected one.
- **Brand book repositories often live as documents, not as structured systems.** This is usually fine - the Co-Pilot can read documents from the connected drive - but it means the brand book has to be well-organised and current. A scattered, version-conflicting brand book produces a confused Co-Pilot that drafts pitches in last year's brand voice.
- **Bespoke agency tools** (an in-house pitch tracker, a proprietary creator-vetting database, a legacy crisis playbook system) will need bespoke integration work, usually through middleware or via MCP if the system supports it.

The practical move: in the pilot phase, only connect systems that have native, supported connectors plus the drive folders that hold exported PR-tool data. Defer the deeper PR-tool integrations to Phase 2 when the team's Co-Pilot fluency is higher and the connector ecosystem has matured (and several of the major PR tools have announced 2026 connector roadmaps).

---

**Limitation 2: Hallucinations**

Frontier models are confident-by-default. They will produce a fluent, well-structured answer even when they should say "I don't know." This shows up in PR work in five specific ways - and the consequences hit journalist relationships and client trust directly:

- **Fabricated journalist beats, publications, or bylines.** A Co-Pilot asked for "five journalists covering AI ethics at top-tier business outlets" will sometimes invent journalists whose names sound plausible, list bylines they never wrote, or place real journalists at publications they have never worked at. The mitigation: ground the Co-Pilot in your real media database via the connected source; never let it generate journalist lists from training memory alone. Every name on a media list is verified by the human publicist before the list is used.
- **Misattributed quotes and statistics in pitches and press releases.** In a pitch or press release, the Co-Pilot may attribute a quote to an executive who never said the words, or cite an industry statistic that does not exist in the report claimed. The mitigation: any factual claim that goes into a journalist-facing or public-facing document must be checked against the source by the human before send. Press releases get the same fact-check discipline regardless of whether AI was in the draft loop.
- **Fabricated past coverage or relationship history.** A Co-Pilot asked to "summarise our prior coverage relationship with this writer" may invent past pitches that were never sent, claim coverage that never ran, or misremember the journalist's stated preferences. The mitigation: only let the Co-Pilot summarise from documents and database entries it has actually read; never let it generate relationship history from training memory alone. The media database is the source of truth.
- **Off-trend or culturally dated angles.** Frontier models have a training cutoff. A news-hook angle the Co-Pilot suggests that was sharp 18 months ago may be stale, already-pitched-to-death, or even problematic today (a meme that turned, a frame that backfired, a controversy the client should now avoid). The mitigation: cultural and trend judgement stays human-led; the Co-Pilot drafts the structure of the pitch, not the cultural read.
- **Fabricated influencer or creator data.** Asked to research a creator, the Co-Pilot may invent follower counts, brand-deal history, audience demographics, or even past controversies that did not happen. The mitigation: creator vetting is done from the connected influencer relationship system (Traackr, CreatorIQ, Aspire) and from current direct sources, never from the Co-Pilot's training memory. The disclosure and brand-safety stakes are too high to trust generated answers.

The pattern: hallucinations cluster where the Co-Pilot has been asked to generate from memory rather than synthesise from a grounded source. Keep it grounded - and in PR, verify every journalist name, every quote, every past-interaction claim, and every creator stat against the live source before it reaches a journalist, a creator, or the public.

---

**Limitation 3: The Human-in-the-Loop Ceiling**

In Phase 1, the Co-Pilot is review-then-send for everything that touches a journalist, a creator, or the public. This is by design - the trust has not been earned yet and the team is still calibrating where the Co-Pilot is reliable and where it is not. The practical implications:

- Every pitch is reviewed and sent by the human publicist. The Co-Pilot does not have send authority to journalist inboxes.
- Every creator outreach message is reviewed and sent by the human publicist. The Co-Pilot does not approach creators directly.
- Every press release, fact sheet, briefing document, and crisis statement is reviewed by a senior publicist before it goes out, with every factual claim sourced.
- Every media list is checked for fabricated names and miscategorised beats before it is used.
- Every coverage roundup is verified against the actual clippings before it goes to a client.
- Every influencer or creator vetting summary is checked against the connected source before brand-safety decisions are made on it.

The PR-specific addition: even when the Co-Pilot has expanded write access in Phase 2 (months from now), pitch send authority to journalists, outreach send authority to creators, and crisis statement send authority always remain with the human publicist. The relationship is the asset; the Co-Pilot speeds up the production work; the act of reaching out does not move.

This ceiling is intentional. The autonomy graduation - where the Co-Pilot becomes the Sub Agent that acts on its own under bounded conditions - is what Phase 2 and Phase 3 are about. In PR & Influencer, that graduation respects the journalist-relationship and creator-relationship lines throughout. Some Sub Agents in Phase 2 may auto-compile coverage reports or auto-score media lists, but no Sub Agent in any phase sends a pitch.

---

**Limitation 4: Platform Dependency**

You are renting capability from a third party (Anthropic, Microsoft, Google, OpenAI). Three risks come with that:

- **Model deprecation.** The model the Co-Pilot is built on today will be retired in 12 - 24 months and replaced with a newer one. Behaviour will shift slightly - prompts that worked perfectly for a particular journalist's voice or a particular client's tone may need re-tuning. Build in a quarterly review of "is anything broken or behaving differently?", with special attention to pitch voice quality.
- **Pricing changes.** Enterprise platform pricing has been falling, but contract structure (per-seat vs per-message vs per-token) can shift on renewal. Read your contract before sign and again before renewal. For agencies inside holding-company contracts, watch the parent-level renewal cycle.
- **Vendor lock-in.** A Co-Pilot you have configured deeply on one platform (custom GPTs for specific clients, custom connectors, custom Co-Pilot configurations, audit-log archives) is not trivially portable to another. The mitigation is to use open standards (MCP for connectors) where possible and to keep custom configuration documented separately from the platform.

The strategic answer is not to avoid the dependency - all four platforms are owned by the most-funded enterprise vendors in the world and they are not going away. The answer is to keep eyes open and plan as you would for any other strategic vendor.

---

**What This Means For You**

- **For the Managing Director / Head of PR**: limitations are not weaknesses, they are the boundaries of what you should trust the Co-Pilot to do in Phase 1. Operating inside those boundaries protects the agency's journalist relationships, client trust, and embargo discipline; pushing past them is what creates the obviously-AI pitch that lands on Press Gazette or the embargo leak that ends a client relationship.
- **For the Senior Publicists / Account Directors**: the hallucination risk and the pitch-voice drift risk are the ones with relationship implications. Every journalist name on a media list is verified. Every quote is sourced. Every past-interaction claim is checked against the database. The Co-Pilot is a production tool; the relationship judgement and the pitch voice stay with you.
- **For Human Publicists**: review every Co-Pilot output before sending or saving. The trust is built one accurate pitch draft and one verified media list at a time. Three months from now you will know exactly where it is reliable and where it is not.
- **For Operations / IT**: the platform-dependency risk is your watch. Quarterly review of platform changes, annual review of contract terms, and a documentation discipline so the agency's Co-Pilot configuration (especially the per-client custom configurations and the embargo / crisis folder rules) is portable in principle.

---

**Apply It**

Add the four limitations and their mitigations to your agency's AI use policy as a short appendix - and include the PR-specific rules explicitly ("Co-Pilot does not send pitches, does not contact journalists, does not contact creators, and every journalist name, quote, and past-interaction claim is verified by the human publicist before send"). Walk through them in the cohort-1 training so the first batch of publicists arrives calibrated. A team that knows the limitations on day one trusts the Co-Pilot more, not less.
