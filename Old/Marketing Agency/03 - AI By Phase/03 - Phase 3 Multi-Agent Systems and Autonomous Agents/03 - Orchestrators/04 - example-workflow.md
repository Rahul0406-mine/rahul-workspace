**Overview**

A real example walkthrough of the Content Production Orchestrator running on a Q3 social-and-OLV campaign for a challenger spirits brand. This lesson takes the architecture from lesson 1 and shows what it looks like when it actually runs end-to-end through a studio: which Sub Agent fires when, what each one produces, where the HITL gates trigger, what lands in the Creative Director's queue, and what the client receives 11 working days after the approved brief. The scenario is fictional but realistic across mid-market independent agencies running multi-format content campaigns. Every step maps to a Sub Agent or HITL gate covered in lesson 1.

---

**The Scenario**

The client is Halden & Sons, a challenger Australian craft-gin brand with national distribution and a Q3 spring activation focused on the new "Coastal Botanicals" SKU. The agency holding the brief is a 60-person independent in Sydney with a dedicated Halden team: ECD Marcus, Creative Director Aanya, Account Director Priya, Senior Writer Tom, Senior Designer Lucia, Executive Producer Kai, and a rotating roster of three trusted freelancers (motion designer, retoucher, voiceover specialist). The brief is for one hero film (30 and 15 second cuts), 12 social statics across Instagram, TikTok, and Meta placements, 4 motion variants, and one digital OOH master. Brand-voice corpus has been built across 8 prior Halden campaigns over 2 years. The client review panel is Halden's CMO, brand lead, and trade marketing lead. From approved brief to final delivery: 11 working days for an agreed deliverable list that pre-orchestrator typically ran 4 to 5 weeks.

The orchestrator is running in production on the Halden account at L2 autonomy on internal coordination steps, L1 at the three hard gates and at every creative output, with the autonomy ratchet at L2 on social cutdown copy (calibrated over 14 prior Halden campaigns) and L1 on hero copy, key visual, and motion direction.

---

**Step-by-Step Walkthrough**

**Day 1, 9:30am.** The approved brief flips to "approved" in Asana with the signed SOW, the deliverable list, the brand-voice corpus reference, and the campaign window. The Brief Interpreter Sub Agent picks up.

- **Brief Interpreter Sub Agent** parses the brief into the structured production payload: 1 hero film (30s and 15s cuts), 12 social statics (4 IG feed, 4 IG story, 4 TikTok), 4 motion variants (15s social cuts), 1 DOOH master (1920x1080 and 1080x1920). Brand-voice constraints: warm, place-specific, ingredient-led, no celebrity references, no health claims. Mandatory inclusions: responsible-drinking line per ANZ regulatory baseline, brand mark and SKU shot per spec, age-gate flag for paid placements. Ambiguity score 0.12 (below the 0.25 threshold); orchestrator advances without consultant clarification.

**Day 1, 10:15am.** Orchestrator fires Asset Planner and Copy Drafter in parallel against the structured brief.

- **Asset Planner Sub Agent** queries the Production Brain for Halden's prior campaign spec patterns and current platform requirements. Produces the asset sequence: per-asset format spec, per-asset reference pull from prior approved Halden work, per-asset DAM staging location, per-asset estimated production hours by craft role.
- **Copy Drafter Sub Agent** queries the Creative Brain for the Halden brand-voice corpus version 14 (the latest calibrated version, signed off by Aanya 6 weeks ago). Produces first-pass copy: 1 hero film script, 3 hero headline options, 12 social statics copy lines, 4 motion-variant copy beats, 1 DOOH headline.

**Day 1, 1:45pm. HITL Gate 1: Creative Output Review (first instance).** Aanya's Asana queue shows the parallel outputs: the structured asset plan from Planner, the first-pass copy from Drafter. Each output has the brand-voice grounding evidence attached (which corpus version, which prior campaign reference). Aanya reviews at 2:30pm. She accepts the asset plan as-is. On the copy: she edits the hero film script (tightens the third act, swaps one botanical name for a more regionally accurate one), approves 2 of 3 hero headlines and rejects the third with rationale ("too close to the 2024 campaign opener"), accepts 10 of 12 social statics with light tone edits, edits the DOOH headline. The orchestrator captures all diffs for Creative Brain calibration; Drafter is re-fired on the 2 rejected social lines and the rejected hero headline with the rationale appended.

**Day 1, 4:30pm.** Re-fired Copy Drafter outputs lands; Aanya approves on the second pass. Net approved copy package locks at end of day 1.

**Day 2, 9:00am.** Orchestrator fires Design Coordinator against the approved asset plan and copy package.

- **Design Coordinator Sub Agent** generates design briefs per asset: hero film treatment for the freelance motion designer (NDA-scoped to Halden), 12 social statics briefs for Lucia (in-house), 4 motion variants briefs for the freelance motion designer, DOOH master brief for Lucia. Each brief has the approved copy, the asset spec, the reference pulls from Frame.io and the studio DAM, the brand-voice corpus reference, and the production deadline. Routes through Monday with the right assignments.
- **Freelancer NDA check.** Coordinator verifies the freelance motion designer's NDA scope covers Halden and the access window is open through the campaign end date. Pass. Routes briefs.

**Day 3 to Day 6.** Lucia builds the 12 social statics and the DOOH master. The freelance motion designer builds the hero film and the 4 motion variants. Each version saves to Frame.io and Bynder; the Version Tracker Sub Agent logs each save with attribution and version-on-version provenance.

**Day 6, 4:00pm. HITL Gate 1: Creative Output Review (per-asset instances).** Round 1 finished assets surface to Aanya in batches as they complete. She reviews the hero film first cut Friday afternoon, the social statics Saturday morning (the studio's standing Saturday-AM craft review), the DOOH master Saturday morning, the motion variants Monday. She edits the freelance motion designer's first cut on tone (softer voiceover landing, shorter intro), accepts 9 of 12 social statics, sends 3 back for one round of design refinement (one is off-grid, two need a stronger SKU shot), accepts the DOOH master, accepts 3 of 4 motion variants and rejects 1 (the 15s structure does not survive the cutdown).

**Day 8, 12:30pm.** Round 2 finished assets land. Proofing Round Manager routes: Tom on copy across all assets, Lucia on design QA, Aanya on craft final. Tom adjusts 2 social caption lines for cadence; Lucia QA-passes all design; Aanya signs off across the board. The Version Tracker now shows v3 across the package.

**Day 8, 3:00pm.** Account Director Priya assembles the consolidated client review package: 1 hero film (30s and 15s), 12 social statics, 4 motion variants, 1 DOOH master, with sequence, framing, and response routing. Posts to Frame.io with the client review window opening at end of day 8.

**Day 9, all day, into Day 10 morning.** Halden's CMO, brand lead, and trade marketing lead leave feedback through Frame.io comments, one Slack thread, and two emailed PDFs.

**Day 10, 11:30am. HITL Gate 2: Client Review Consolidation.** Review Consolidator Sub Agent pulls feedback from all 3 channels, deduplicates 4 comments that the CMO and brand lead both made, surfaces 1 conflict (the CMO wants the hero film opening 2 seconds longer, the brand lead wants it shorter), and produces the structured response set with proposed routing. Priya reviews at 11:45am. On the conflict, she pulls the CMO direct rather than auto-routing either direction; the CMO clarifies they meant the second act, not the opener, and the conflict resolves. Priya approves the routing at 12:30pm; the resolved response set goes back into the studio.

**Day 10, 2:00pm.** Studio runs the response set: hero film second-act recut by the freelance motion designer, 3 social statics retouched, 1 DOOH master colour-graded for a brand lead note on saturation. Version Tracker logs every change.

**Day 11, 9:30am.** Round 3 finished assets land. Aanya reviews and signs craft on all assets by 10:30am.

**Day 11, 11:00am. HITL Gate 3: Final Delivery Sign-Off.** Aanya and Kai co-sign the final delivery package. The orchestrator stages: the delivery manifest (1 hero film 30s, 1 hero film 15s, 12 social statics with platform-spec exports, 4 motion variants with platform-spec exports, 1 DOOH master in both orientations), the rights chain (work-for-hire confirmed per asset, freelance motion designer attributed and rights signed over, no third-party music or stock requiring license), the brand-voice corpus version used, and the DAM archive seal. Both sign at 11:20am.

**Day 11, 11:25am.** Final assets ship through the client's preferred delivery channel (Halden uses a Bynder portal). Orchestrator logs delivery-confirmed, files the full production record back into Asana and the Halden account history, closes the workflow, and stages the audit trail (every Brain query, every Sub Agent output, every HITL approval with timestamp and operator identity, every freelancer attribution) for the Studio Operations Lead's monthly audit pull.

---

**What the Senior Writer Sees**

Tom's view across the 11 days is mostly Asana queue items and a few Frame.io threads, not a separate "AI console."

- **Round 2 copy QA across all assets** Day 8 morning: caption cadence on 12 social statics, voiceover script tightness check on the hero film, DOOH headline punch check.
- **No first-draft work.** The Copy Drafter Sub Agent produced first-pass copy on Day 1; Tom's role moves to QA and craft sharpening rather than first-draft production.
- **The hero film script collaboration** with Aanya on Day 1 afternoon, sharpening the third act after Aanya's first-pass edit.
- **One direct call to Priya** Day 10 morning when he sees the CMO-vs-brand-lead conflict surface, to make sure the studio is not running on contradictory direction.
- **Award-quality time freed up.** Tom uses Days 3 to 5 (which would have been first-draft week pre-orchestrator) on a separate Halden long-form brand-story piece for the awards-shortlist push. That piece is what the agency enters into the AWARD Awards in Q4.

What he does not see: the parallel Brain queries, the NDA checks on the freelance motion designer, the Version Tracker writing provenance per save, the audit trail being stitched. The orchestrator does the coordination; Tom does the craft.

---

**Outcome**

For Halden & Sons: a full 18-asset campaign package in the brand's Bynder portal by Day 11, 11:25am. The agency's average for this kind of multi-format spring activation pre-orchestrator was 4 to 5 weeks; the orchestrator compressed it to 11 working days.

For Aanya, Tom, Lucia, Kai, and Priya: roughly 60 percent of their week reclaimed from coordination and first-draft work into craft, judgement, and client-relationship time. The awards-shortlist long-form piece Tom drafted during the freed week is what the agency's Q4 awards push depends on. The chemistry meeting Priya ran with Halden's CMO on Day 4 (impossible in the pre-orchestrator world where Day 4 was "first cut review hell") set up the Q4 retainer expansion conversation.

For the agency: studio cycle time compressed 50 to 65 percent on the highest-frequency deliverable workflow. The same Sub Agent set, Brain set, and orchestrator code now run on every multi-format content campaign across the Halden, Sundara, and Northbound Hotels accounts. The marginal cost of the next orchestrator run on a new account is the Sub Agent calibration for that client's brand-voice corpus, which lands in 2 weeks rather than 12.

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** Studio cycle time compressed from 4 to 5 weeks to 2 weeks is the unlock for a 40 to 60 percent throughput increase on content production without adding studio headcount. The compounding effect on margin per retained account is the metric the partner meeting cares about, and this orchestrator is where it shows up first. The brand-voice corpus per client becomes the acquisition-grade asset; the orchestrator is what makes it worth building.
- **For the Executive Creative Director.** The orchestrator changes how you measure studio craft. Round count per campaign, brand-voice grounding score per asset, gate-1 approval rate per Sub Agent become your weekly dashboard. The autonomy ratchet is your lever for trusted client-and-format combinations; trust earned shows up as faster turnaround on the next campaign without quality drift. Resist any pressure to ratchet hero copy past L1 on any client; that is the line.
- **For the Executive Producer / Studio Operations Lead.** Every orchestrator run produces an audit trail with Brain queries, Sub Agent outputs, HITL approvals, freelancer attributions, and rights chains stamped with identity and timestamp. The client-procurement evidence and the holdco-style audit pack assemble themselves; your job is to spot-check, sample for quality, and produce the quarterly compliance pack the parent company or the largest 3 clients expect.
- **For the Account Director.** The orchestrator changes your week most on consolidated client review. You stop pasting raw stakeholder contradictions into the studio. You start brokering conflicts with the client before the studio touches the response set. The 1-conflict resolution Priya ran on Day 10 is the pattern; the rounds saved compound across every campaign and every retained account.
- **For the Senior Writer, Designer, or Producer.** Your role compresses on the mechanical work (first-draft copy, brief routing, version logging, NDA checks) and expands on the judgement work (craft sharpening, voice calibration, the awards-grade piece, the chemistry meeting). The skill you sharpen in Phase 3 is the move the Sub Agent cannot make: the unexpected creative leap, the difficult tone call, the third-act recut that wins the room.

---

**Apply It**

Pick a recent campaign your studio shipped end-to-end and walk it against this scenario. Mark the steps where a Sub Agent already runs in your Phase 2 setup, the steps that are still manual today, the three HITL gates as you would place them, and the brand-voice corpus version that would have grounded the copy if the orchestrator had been live. The gap between your walkthrough and Aanya's studio is the build plan for your first Content Production Orchestrator instance; the bigger the gap, the more leverage the orchestrator unlocks when it ships.
