**Overview**

This lesson is the concrete inventory of what the Studio Operations Brain reads. Every input is named: source, owner, cadence, sensitivity. The studio operations lead or IT partner should walk down this list and have a working ingest plan by week's end. For the architectural framing, scorecard reasoning, and the meeting-transcription playbook, see the Static Data and Dynamic Data lessons in the by-department view.

Sensitivity tags map to the access tiers the retriever enforces (general, studio-leadership, finance-and-leadership, HR-eligible) so a coordinator's query cannot return a senior editor's day rate.

---

**Static Inputs: Agency Information**

Slow-changing identity layer. Quarterly refresh unless an office, leadership, or facility change happens.

- **Office, facility, and discipline capability records.** Agency drive (Notion, Google Drive, SharePoint) plus studio playbook. Head of Studio or operations director. Quarterly. General; facility cost finance-and-leadership.
- **Leadership and Head of Studio bios.** Agency drive plus HR. Head of People with Head of Studio review. Quarterly. General; compensation HR-eligible.
- **Equipment, software estate, facility map (edit suites, sound stages, colour bays).** Studio asset register, Adobe Creative Cloud admin, Avid licence pool, Pendo (creative ops), DaVinci Resolve, Flame, Pro Tools licences, facility booking (Trello, Asana). Studio Manager. Monthly. General; cost finance-and-leadership.

---

**Static Inputs: Studio Team Profiles**

One record per staff team member. Access-scoped for rate fields, broader for capability.

- **Profile records.** Discipline (Producer, Coordinator, Editor, Motion, Colourist, Sound, Mix, VFX), category strengths (broadcast, social, content, experiential, audio, gaming), tooling fluency (Avid, Premiere, DaVinci Resolve, Flame, Pro Tools, After Effects, Cinema 4D, Unreal), seniority, day rate equivalent, project history, specialisation. Structured interviews into the agency drive. Studio operations lead with HR review. Annual refresh plus event-triggered on hire, role change, departure. Studio-leadership for rate-equivalent fields, general for capability and project history.

---

**Static Inputs: Studio Operations Playbook**

The dept's standard processes, consolidated out of producer-personal Notion docs.

- **Traffic meeting structure, capacity calculation, vendor evaluation rubric, producer debrief template.** Studio operations lead with Head of Studio review. Annual. General for templates, finance-and-leadership for populated reports.
- **Freelancer onboarding checklist (rate-card sign-off, contract issuance, IR35 / 1099 / Pty Ltd / PAYE classification, NDA, kit pickup).** Playbook plus Head of People contractor pack. Studio operations lead with Head of People review. Semi-annual. General for process, HR-eligible for classification logic.
- **Post pipeline runbook with delivery specs.** Playbook plus broadcaster spec docs (Clearcast, AdStream, Peach, IMD, Adstream EMEA, Sky, NBC, BBC) plus platform specs (TikTok, Reels, Shorts, Netflix, Disney+, Amazon Prime). Senior Producer with Head of Studio review. Quarterly plus event-triggered. General.
- **Job-cost reporting template.** Playbook plus finance partnership. Studio operations lead and Head of Studio with CFO or Finance Director review. Annual. General for template, finance-and-leadership for populated reports.

---

**Static Inputs: Studio KPIs**

One record per metric with target, current state, definition, source, frequency.

- **Utilisation by discipline, freelancer-to-staff ratio, capacity-forecast accuracy 4 weeks out.** Traffic system plus time tracking (Workamajig, Float, Forecast, Runn, Harvest, Toggl). Studio operations lead with CFO review. Weekly to monthly. Studio-leadership.
- **On-time delivery rate, in-house rework hours per job.** Traffic plus PM (Asana, Monday, Wrike, ClickUp) plus post-pipeline (Frame.io, Wipster). Senior Producer and studio operations lead. Weekly. General.
- **Post-vendor drift, quoted-versus-actual cost-to-deliver, freelancer payment cycle, vendor invoice cycle, billable utilization, blended day rate.** Finance job-cost rollup (NetSuite, Maconomy, Deltek, QuickBooks) plus scoped quote records. CFO or Finance Director with Head of Studio. Monthly. Finance-and-leadership.

---

**Static Inputs: Freelancer Rate Cards And Vendor MSAs**

The highest-value-per-record slice. Curated, finance-reviewed, access-tagged at ingest.

- **Freelancer records.** Discipline, rate band, kill fee, contract type (1099 / Pty Ltd / IR35 / PAYE / direct invoice), conflicts, past projects, on-time and rework history, producer scorecard notes, NDA, payment terms, certification. Structured senior producer interviews plus contractor pack plus historical job-cost data. Curated drive folder, one markdown record per freelancer. Studio operations lead with Finance Director review. Annual plus event-triggered on contract renewal, rate change, post-job debrief, or roster change. Finance-and-leadership for rate, studio-leadership for scorecard.
- **Vendor MSA and scorecard records.** Discipline, capability tags (colour, online, audio, mix, VFX, motion finishing), rate card, on-time and rework history, technical-spec capability (Clearcast, broadcaster ingest, HDR, IMF), geography, finance terms, payment cycle. Vendor MSA PDFs plus quarterly scorecard reviews plus job-cost reconciliation. Curated drive folder. Studio operations lead with Finance Director review. MSA on renewal (1 to 3 years), scorecard quarterly. Finance-and-leadership for pricing, studio-leadership for scorecard.

---

**Dynamic Inputs: Software Integrations**

- **Traffic and resource management.** Workamajig, FunctionFox, Float, Resource Guru, Forecast, Runn. API or webhook. Studio operations lead with IT. Hourly business hours. Studio-leadership for individual utilisation, general for project booking.
- **Project management and post-pipeline activity.** Asana, Monday, Wrike, ClickUp; Frame.io, Wipster, Vimeo Pro, Aspera, MASV. API plus webhook on version upload and approval. Senior Producer with studio operations lead. Hourly business hours. General except for client-confidential tags.
- **Time tracking and job-cost activity.** Harvest, Tempo, Toggl, Replicon. API. Studio operations lead with Finance Director. Nightly. Finance-and-leadership for rollups, studio-leadership for individual utilisation.
- **Freelancer roster updates and vendor invoice arrivals.** Roster system (Notion or Pitchly) plus contracts repo plus finance AP (NetSuite, Maconomy, Deltek, QuickBooks). Studio operations lead with Finance Director. Weekly to daily. Studio-leadership for roster rate fields, finance-and-leadership for invoices.
- **Slack and Teams channels, calendar.** Scoped studio, producer, traffic channels via Slack Enterprise Grid or Teams compliance export. Google Calendar or Outlook on traffic meetings, capacity reviews, kickoffs, post-mortems. Studio operations lead with IT and Head of People. Daily. Scoped per channel; rate or compensation channels tagged finance-and-leadership.
- **Social, PR, and media signals.** Brandwatch, Sprinklr, Sprout Social, Hootsuite, Cision, Muck Rack, Mediaocean, Google Ads, Meta Ads Manager, LinkedIn Campaign Manager, TikTok Ads. API or scheduled export. Studio operations lead with Media Director and PR Director liaison. Weekly. General for asset cadence, finance-and-leadership for budget.

---

**Dynamic Inputs: Meeting Records**

One transcription tool the agency standardises on (Otter, Granola, Read, Fireflies, or the Zoom and Teams native AI summary).

- **Traffic meetings (weekly), capacity reviews (monthly), project kickoffs (per project).** Traffic Manager, Head of Studio, Senior Producer. Drive folder tagged with job code. Studio-leadership for traffic and capacity, general for kickoffs except client-confidential.
- **Post-mortems and producer debriefs.** Transcription plus written debrief from the playbook template. Drive folder tagged with job code. Senior Producer with Head of Studio sign-off. Per delivered job. General for delivery context, studio-leadership for scorecard notes.
- **Vendor scorecard reviews, freelancer onboarding and offboarding calls.** Transcription (with explicit freelancer consent for freelancer calls) plus scorecard or onboarding form. Drive folder. Studio operations lead with Senior Producer or Head of People. Quarterly or per call. Finance-and-leadership for pricing or rate context, studio-leadership for scorecard.
- **Loom walkthroughs from Senior Producers on process or vendor selection rationale.** Drive folder. Studio operations lead. As captured. Studio-leadership.

---

**Dynamic Inputs: Internet Research**

- **Freelancer rate benchmarks and post-house pricing intel.** The Loop, We Are Mighty, Working Not Working signal, Sortlist, IPA / Setka rate surveys, Glassdoor, LinkedIn pay-transparency, plus industry chatter and competitive RFP responses. RSS plus manual flagging. Studio operations lead. Monthly. Studio-leadership for benchmarks, finance-and-leadership for pricing.
- **Equipment, software, and technical-spec updates.** Avid, Adobe, Blackmagic, Autodesk Flame, Foundry Nuke, Runway, ElevenLabs blogs plus broadcaster and platform spec bulletins (Clearcast, AdStream, Peach, IMD, Adstream EMEA, Sky, NBC, BBC, TikTok, Reels, Shorts, Netflix, Disney+, Amazon Prime). RSS plus manual flagging. Studio Manager and Senior Producer. Weekly. General.
- **Contractor-classification, advertising disclosure, and sustainability updates.** IR35 (UK), AB5 (California), Australian PAYG, EU contractor frameworks, ASA (UK), FTC Endorsement Guides (US), CARU, BBB National Programs, COPPA, IAB, AdChoices, EU AI Act guidance on generative artefacts, AdGreen, Carbon Trust, BSI ISO 14064. Subscription digests plus manual flagging. Head of People with Finance Director and studio operations lead. Weekly to monthly. HR-eligible for contractor, general for the rest.
- **Industry compensation reports.** IPA, 4A's, MFA (Australia), Setka, Council of Public Relations Firms. Studio operations lead with Head of People. Annual. HR-eligible.

---

**The Sensitivity Tags In Practice**

Four tiers, applied at ingest, enforced by the retriever. General: capability, booking status, on-time history, technical-spec libraries (any logged-in studio team member). Studio-leadership: individual utilisation, freelancer scorecard, capacity-forecast detail, traffic-meeting transcripts (Head of Studio, studio operations lead, traffic manager, senior producers). Finance-and-leadership: rate fields, vendor pricing, job-cost rollups, quoted-versus-actual, vendor invoices (Head of Studio, CFO or Finance Director, studio operations lead). HR-eligible: contractor-classification logic, compensation context, 1099 / IR35 / PAYG status (Head of People, Finance Director, Head of Studio). A coordinator's query returning a senior editor's day rate is a trust-shattering incident. Tag at ingest, never at retrieval.

---

**What This Means For You**

- **For the Head of Studio.** Sign-off on the sensitivity scoping schema is this lesson's most consequential decision. Get finance and HR in the room first.
- **For the Studio Operations Lead.** This is your project plan. Walk the inventory, assign owners, stand up connectors in priority order: traffic and time, then post pipeline, then transcripts, then freelancer and vendor curation, then internet research.
- **For Senior Producers.** Freelancer and vendor curation plus debrief discipline. Block 8 to 12 hours over six weeks.
- **For Finance and HR.** Sign-off on access scoping makes the sensitive slices safe to ingest. Without you, the Brain runs on general-tier data only.
- **For IT.** Connector wiring across Workamajig, the PM stack, time, post pipeline, finance AP, Slack, calendar. Freshness monitoring. See the Example Studio Operations Brain Workflows lesson in the by-department view for which inputs each workflow needs.
- **For Studio Producers, Coordinators, and Freelancers.** Assume transcripts go into the Brain. Practise saying things on call you would be comfortable having captured. Freelancer-led work gets ingested only where contract terms permit.

---

**Apply It**

Walk this inventory with the studio operations lead, Finance Director, and Head of People in one 90-minute session. Assign owner, cadence, and sensitivity tag to every line. Identify the connector work IT picks up first (traffic, time, post pipeline, transcripts) and the curation senior producers pick up first (freelancer and vendor records). End with an ingest plan sequenced over six to ten weeks.
