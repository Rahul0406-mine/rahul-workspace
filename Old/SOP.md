# SOP — Agency AI Company (working name TBD)
_v1.0 · 2026-07-14 · Owner: Rahul · Stage: pre-first-dollar, two offers in live evaluation_

**What the company does:** helps US marketing agencies (10–100 staff) get value from AI. Two SKUs in test:
- **SKU-T (Training):** measured AI adoption programs — role-specific workshops + prompt libraries + 30-day usage measurement (+ enablement retainer).
- **SKU-R (Reporting):** operated client-reporting ops — n8n pipelines → white-labeled dashboards + AI narratives + anomaly alerts, with SLA.

This SOP covers how the company runs THIS quarter. Delivery runbooks are v0 — they get rewritten from Stage-5 spike logs after first real delivery. Strategy lives in [HANDOFF.md](HANDOFF.md); evidence lives in the vault (`E:\Obsidian\Polsia Research\Pipeline\Evaluations\`).

---

## 0. Operating principles (non-negotiable)

1. **Artifact before claim.** Never outreach with credentials we don't have; lead with a made thing (teardown / spec build).
2. **Evidence discipline.** Market claims need verbatim + URL + date. NOT FOUND is an answer. Sell-side numbers get flagged.
3. **Max 2 offers.** No third SKU, no pivots, until both reach written COMMIT/PARK/KILL. Killed offers stay killed unless NEW evidence.
4. **Positioning language is fixed:** SKU-T = "measured adoption of your existing AI spend" (never "AI training"). SKU-R = "we own your reporting ops with SLA" (never "we build dashboards").
5. **Five numbers rule every review:** outreaches · reply % · conversations · closes+$ · MRR+attach %. Feelings don't override them.
6. **Every deliverable produces content.** One probe = one post. Build-in-public is a byproduct of work, never a substitute for it.

---

## 1. Weekly operating rhythm

| Day | Block | Procedure |
|---|---|---|
| Mon | Signal scan (1h) | Run SOP-2 signal checks; flag new high-score prospects; 30-min community mining ritual |
| Tue | List + scoring (2h) | SOP-2: add/refresh 25–50 prospects, score, queue 65+ |
| Wed | Probe production (3h) | SOP-3: build 10 teardowns + send 10 spec-demo offers; human-review every message |
| Thu | Outreach fires (2h) | SOP-4: send batch; log in reply tables; follow-ups per cadence |
| Fri | Replies + review (2h) | SOP-5 reply handling; update 5 numbers; 15-min written weekly review in HANDOFF.md |
| Daily | 30 min | Build-in-public post from the day's work (SOP-8) |

---

## 2. SOP-2 — List building & lead scoring

**Source:** own data first (Lead Vault / Apollo DS2 exports) — filter: US/UK/CA/AU, marketing & advertising services, 11–200 staff. Tag sub-type: paid-media / SEO-content / creative / PR / GHL-user.

**Score each prospect 0–100** (adapted from harvested scoring IP, tuned to our SKUs):

| Dimension | Max | Key signals |
|---|---|---|
| Firmographic fit | 25 | dept-structured 10–100 staff +8 · B2B clients +6 · founded 2–8 yrs +4 · solo operator −5 |
| Budget signal | 20 | retainer model +8 · est. revenue $1M–$10M (headcount × $120–150K) +10 · project-only −3 |
| Intent signals | 30 | **hiring BDR/sales/ops/AI role +15** · founder posts about AI/capacity/margins +8 · bought AI seats (mentions tools) +7 |
| Receptivity | 15 | founder active weekly on LinkedIn +8 · public direct email +4 · engaged w/ AI content +3 |
| Strategic value | 10 | case-study potential +5 · active in agency communities +5 |

**Cut:** 65+ enters outreach queue. SKU routing: seats-bought/team-size signals → SKU-T probe; GHL-user/reporting-tool signals → SKU-R probe. One probe per prospect, never both.

**The hiring signal is priority #1:** an agency posting a sales/ops/AI role is budgeting $60–80K/yr for a problem we solve for $1–5K/mo. Check LinkedIn Jobs saved searches every Monday.

---

## 3. SOP-3 — Probe production

### Probe A — Seat-Waste Teardown (SKU-T)
1. Find team size (LinkedIn) + AI tools they use (posts, job ads, site).
2. Fill template: `seats × published non-usage rates (35.8% conversion / 20–30% weekly use) × est. salary time = $X/yr stranded`. Cite sources (in 06 Stage 1-C note).
3. One page, their logo/name, 3 specific observations about THEIR departments, zero pitch.
4. Time-box: 30 min after template exists. Human-review before send.

### Probe B — 3-Day Spec Dashboard offer (SKU-R)
1. Identify their reporting stack from site/posts (AgencyAnalytics? manual decks? GHL?).
2. Offer message: read-only access to ONE client account → live white-labeled dashboard + AI narrative in 3 days, free, keep it either way.
3. If accepted: scope to 1 data source + 1 dashboard + 1 narrative. Deliver in 72h max. Log hours honestly (feeds Stage 5).

**Measurement (both probes):** batch = 20. ≥20% reply = signal · <10% across 2 iterated batches = that SKU's kill input. Iterate message once between batches, never twice.

---

## 4. SOP-4 — Outreach cadence

**Channel priority:** LinkedIn DM founder-to-founder (primary) · cold email (parallel, infra rules below) · Instagram/phone: skip.

**3-touch cadence per prospect:**
- T1 (Day 1): the probe/artifact + one specific observation + low-friction question. Under 75 words. No pitch.
- T2 (Day 5): one useful data point relevant to their sub-type. Under 40 words.
- T3 (Day 12): honest easy-out. Then stop — no touch 4.

**Cold email infra rules (non-negotiable):** separate sending domains (never main) · SPF/DKIM/DMARC · 30-day warmup · ≤50–80 sends/day/domain · plain text.

**Volume:** 40–50 total outreaches/week. Signal-to-outreach lag target: <48h.

---

## 5. SOP-5 — Reply handling & discovery

1. Log every reply same day in the eval reply tables (`04/06 Stage 4-D` notes): pain? spend/alternative? price anchor? objection? their exact words.
2. Discovery sequence = the 4-D scripts (4 messages, each answerable in one phone-typed sentence). Never pitch unless asked.
3. Positive reply → 20-min call within 48h. Call = discovery first, offer second. Record price anchors verbatim.
4. Vocabulary bank: every buyer phrase goes into the 4-B classifier notes — it becomes next batch's copy.
5. "Not now" → polite close + add to 90-day re-check list. No chasing.

---

## 6. SOP-6 — Delivery: SKU-T engagement (Runbook v0 — rewrite after first delivery)

1. **Pre-work (2–3h):** intake form — dept structure, seats owned, 3 real workflows per role; adoption baseline survey (usage self-report + seat admin data if shared).
2. **Build (8–12h first time):** pull the matching department curriculum from `Marketing Agency\` playbook; customize exercises to THEIR workflows; produce per-role prompt library doc.
3. **Deliver:** live remote workshop (2–4h, recorded); hands-on exercises on their real tasks — attendees must DO, not watch. IST↔US timezone: schedule 6:30–10:30pm IST.
4. **Measure (30 days):** week-1 check-in, week-4 re-survey; before/after report = the case-study artifact.
5. **Attach:** at report delivery (not before), offer enablement retainer ($1–2.5K/mo: monthly session + library updates + new-tool briefs). Track attach % — it's the business model.
6. Log actual hours per step — feeds pricing and Stage 5 evidence.

## 7. SOP-7 — Delivery: SKU-R engagement (Runbook v0 — rewrite after first delivery)

1. **Access:** read-only API keys/viewer roles only; client creates credentials; document every access granted in the client Notion page; revocable day 1. One-page data-handling note sent proactively (trust wall mitigation).
2. **Build (15–40h first time):** n8n pipeline per data source → warehouse/sheet → Looker Studio (or GHL-native) white-labeled template → AI narrative prompt tuned to client context → anomaly thresholds set with client.
3. **Operate (monthly):** pipeline health check weekly; narrative draft by 1st of month, human QC pass, deliver by 3rd; anomaly alerts within 24h of trigger.
4. **SLA:** broken connector fixed <48h. Maintenance hours logged per client — if >8h/mo/client, raise price or fix architecture; review monthly.
5. **Template everything:** 3rd build should take ≤30% of 1st. Clone library in n8n.

---

## 8. SOP-8 — Build-in-public content

1. Source: the day's real work only (probe built, reply learned, number moved). No content days — work days that produce content.
2. Per week: 3 LinkedIn posts + 2 IG carousels (carousel-pipeline project renders). Narrative spine: "unemployed since 4 July 2026, IIT-KGP grad, building an AI business for agencies in public."
3. Never reveal client names without written OK; anonymize numbers ("a 25-person paid-media agency").
4. Every post ends with one honest number (reply rate, hours, $). The numbers ARE the differentiation.
5. Full series strategy planned only after a COMMIT verdict.

---

## 9. SOP-9 — Metrics & weekly review (Friday, 15 min, written)

Update in HANDOFF.md:
1. Outreaches sent (target 40–50)
2. Reply % (floor 10 / target 20+)
3. Discovery conversations held
4. Closes + $ invoiced
5. MRR + retainer-attach %

Plus one sentence: "What did a buyer teach me this week?" If the answer is "nothing," next week's plan is wrong.

---

## 10. SOP-10 — Decision gates

1. **Probe kill:** <10% reply across 2 iterated batches of 20 → run that SKU's Verdict Gate with existing evidence. One survivor is a good outcome.
2. **Trust-wall kill (SKU-R):** ≥8/10 conversations refuse read-only access → Verdict Gate.
3. **Month-2 gate:** no first dollar on either SKU → gate BOTH; re-read kill paragraphs; forced-pick rule applies — the round may not end with zero commitments. Do not invent a new offer.
4. **Quarterly:** SKU-R commoditization re-check (do reporting tools now ship good-enough AI narratives?).
5. Any synthesis KILL in the vault → stop, write the verdict, log in DR ledger. Verdicts are written so future-us stops re-arguing.

---

## 11. Client admin

- **Paper:** 1-page service agreement before any paid work; scope + SLA + data-handling clause. Pilot terms allowed; free work is time-boxed probes only.
- **Money:** invoice via Stripe/Wise; 50% upfront on setups; retainers billed 1st of month; net-15. No work past 15 days unpaid.
- **Security:** client credentials in a password manager, never in chat/docs; least-privilege access; access list per client reviewed monthly.
- **Records:** one Notion page per client — scope, access granted, hours logged, deliverables, dates.

---

_Change log: v1.0 initial (2026-07-14). Rewrite SOP-6/7 from spike logs after first deliveries. Review whole doc at each verdict gate._
