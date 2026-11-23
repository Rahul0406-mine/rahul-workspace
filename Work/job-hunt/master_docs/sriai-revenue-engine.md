# SriAI Revenue Engine: master document

First pass, researched 2026-11-19. No independent review. Supporting evidence: `Work/job-hunt/company-research/sriai-revenue-engine/` (draft copy under Building/batch-ten-research/sriai-revenue-engine/). Every claim is labelled observed, claimed or inferred.

## 1. Verdict and top three problems

Verdict: worth a cheap proof-of-work attempt, low confidence in the company. Entry level, on site in Bengaluru, a core title, no years asked. But the company is tiny, has no visible founders, funding, customers or pay, and the listing may be stale (31 applicants unchanged over 11 days, no role on its own careers page). Pay not shown, so band fit unknown (inferred likely low). India eligibility unknown; location does not reject.

Top three problems (ranked by size and impact only):
1. The 30 percent conversion and speed claims have no checkable evidence.
2. The product is easy to copy: scoring and WhatsApp replies exist in many tools.
3. Automated calls and WhatsApp in India need consent; the site itself warns about it.

## 2. Company at a glance

- Identity: SriAI, site getsriai.com, product Revenue Engine (Travel Revenue Engine). Headquarters Gurugram, on-site office Marathahalli, Bengaluru. Observed. The posting poster handle is getsriaidotcom and the posting text matches the site; no other company of this name was found. LinkedIn company slug sri-ai-consulting (page returned 403).
- Vertical: speed-to-lead for inbound sales, now travel agencies and Meta ad lead forms; real estate and hospitality on waitlist.
- Size 2 to 10, funding not found (saved posting record, unverified).
- Programme: SheInnovates Programme Cohort 4, Plaksha University (claimed).
- Stack named in privacy policy: Make.com, Bolna (voice), Meta and WhatsApp, Hostinger (observed); low-code architecture inferred.

## 3. What they are trying to achieve

Reply to every inbound enquiry in about 60 seconds, score intent hot, warm or cold, and hand sales a ranked call list so the best leads are called first (claimed). Roadmap, not live: send qualified-lead data back to Meta so ads optimise on quality. Mission: prepare sellers for every conversation (values page).

## 4. Customers and buying situations

- Travel agencies and luxury travel businesses that sell through enquiries; service businesses running Meta ads and closing by conversation (claimed).
- Three unnamed testimonials: travel business founder, boutique hotel owner, travel agency founder. No logos readable, no numbers.
- Buying trigger: slow follow-up of paid ad leads. Evidence is the cited response-time study (21 times, 100 times), no link.
- Price: one plan, Meta Qualification and Optimization, 99 US dollars a month festive (149 regular), 7 day refund; home page says price depends on volume, quote by walkthrough (observed).

## 5. Market and competitors

Long list in `vertical-research/competitors-long-list.yaml` (search excerpts only, no pricing). Closest overlaps: respond.io, SleekFlow, Adivaha (travel customer relationship management with AI scoring), Lead Peak (India), Cunnekt, BotPenguin, Tars, TripLeads.ai, Arahi AI, and general CRMs with built-in scoring. The real substitute is a Make.com flow built by the agency. Itinerary-as-first-reply was not seen in any competitor excerpt; untested.

## 6. The role and what the employer needs

- GTM Engineer, full time, on site, Bengaluru, entry level, pay not shown (observed).
- Duties: configure and integrate the engine with client systems, design and test lead-handling workflows, APIs and data flows, pilots and deployments, documentation, product feedback, pre-sales technical support.
- Asked: APIs, webhooks, CRM and ad platform integration; go-to-market or sales engineering background; automation workflows; analytics; documentation; bachelor degree or equivalent practical experience; startup ownership. Plus: sales technology, travel or hospitality.
- Classification: implementation and solutions work with some pre-sales, not growth or outbound (inferred).
- Open now: probably, not confirmed. No closed notice 2026-11-19; 31 applicants; listed 2 weeks ago (earlier read said 6 days). Apply page: LinkedIn job 4485800208, sign in needed, button not seen. getsriai.com/careers lists no roles.

## 7. Ranked problems and gaps

Ranked only by size and impact (decision 237); all conditional risks.
1. No checkable evidence for the 30 percent claim or the speed benefit (size 5, impact 5).
2. Commodity and copy risk (5, 4).
3. Consent, compliance and data location for calls and WhatsApp (4, 4).
4. No customer names, team or founder visible, thin trust (3, 4).
5. Positioning and pricing split between travel itinerary engine and Meta qualification (3, 3).
6. Meta feedback loop not live (3, 3).
7. Manual four-hour onboarding per customer does not scale (3, 3).

## 8. Conditional build proposals and the evidence decision

All hypothetical, synthetic or public data, no SriAI internals. Full list in `problems-and-builds.yaml`.
- Response-time and conversion calculator with sourced assumptions.
- Competitor grid for Indian travel agencies from public pages.
- Consent-gated outreach flow on synthetic leads.
- Mock qualified-lead to Meta conversions event mapper.
- Reusable onboarding checklist and webhook test harness.
Decision for Rahul: whether to spend proof-of-work time on a company with this little evidence; the first two builds are cheap and reusable for other speed-to-lead roles.

## 9. Content and channels

No blog, case studies, founder voice or social content found; LinkedIn page not read (403). Site hooks: live demo, 90 second video, 5-Minute Lead Journey, 1-Minute Call, countdown offer. Hiring is posted from a LinkedIn account named getsriaidotcom. See `content-analysis.yaml`.

## 10. Open questions, reclassified candidates and next actions

- Is the role still open? Check in a signed-in LinkedIn session (Rahul) or message the poster (draft only, Rahul sends).
- Pay, founders, funding, team size: ask or find via LinkedIn.
- Does the company interview candidates outside Bengaluru, and is relocation or remote possible? Unknown.
- Test the demo to see the itinerary-first reply (not done).
- Adversarial test result: the role being open stays unresolved; commodity claim weakened to a risk (see `adversarial-test.yaml`).

## 11. Source map and research record

Sources listed in `vertical-research/sources.yaml`: company site pages (home, pricing, about, product, values, careers), the LinkedIn posting page, the saved posting record, and search excerpts for competitors. Page text summaries saved in `raw/`.
Not reached: LinkedIn company page (403), apply flow, founders, funding, customers, product demo behaviour, any independent coverage, full competitor pages. Review status: first pass, no independent review.

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- The role is in Bengaluru, India; the open question is relocation, not India eligibility.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01  (home page, read in full via fetch summary): https://getsriai.com
- s-02  (full): https://getsriai.com/pricing/
- s-03  (full): https://getsriai.com/home/about/
- s-04  (full): https://getsriai.com/products/travel-revenue-engine/
- s-05  (full): https://getsriai.com/values/
- s-06  (loads home content, no roles): https://getsriai.com/careers
- s-07  (public page, no apply button without sign in): https://in.linkedin.com/jobs/view/gtm-engineer-at-sriai-revenue-engine-4485800208
- s-08  (not reached, HTTP 403): https://www.linkedin.com/company/sri-ai-consulting
- s-09  (search excerpt only): https://respond.io/faqs/ai-lead-qualification-travel-agencies-filter-irrelevant-inquiries
- s-10  (search excerpt only): https://www.adivaha.com/flights-lead-management-tool.html
- s-11  (search excerpt only): https://www.travelweekly.com/Travel-News/Travel-Agent-Issues/Lovu-Inc-launches-AI-sales-development-representative
- s-12  (search excerpt only): https://arahi.ai/ai-agent/travel/lead-qualification
- from opportunity.yaml: https://www.linkedin.com/jobs/view/4485800208
