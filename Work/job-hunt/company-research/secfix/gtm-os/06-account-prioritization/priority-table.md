# Priority table, rule version 2 (hypothetical test cohort)

Status: hypothetical. Not Secfix prospects. Built by `build_priority.py` from `fit.jsonl`, `signals.jsonl` and `records.jsonl`; nothing here was typed by hand and no numeric score exists. Review status is pending on every row.

This is a triage view of a ten company test cohort, not evidence of prospect quality. Only the 5 companies in the opportunity group carry a triage rank. Companies with an unverified certificate claim are shown for review before any outreach, and companies classed no fit are shown as a disposition with recheck flags and no rank. Fit and timing are separate columns on purpose: neither is turned into the other, and timing is potential context only.

Reading key. Class no known objection is not a confirmed fit; read the known count beside it. Weak is the number of known fit results resting on weak evidence. Timing counts only signals that carry a freshness rule and a relevance mark that counts; windows are guesses. Listed means a role was listed on the day the page was read. Conflicting, not checked and not found are parts of the other counts, so the columns do not add up. Gaps are listed in full below the tables.

## Opportunity triage (5 companies)

| Triage rank | Company | Class | Known | Weak | Timing level | Fresh | Listed | Stale | No rule | Conflicting | Not checked | Not found | Recheck |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Sipfront (C-005) | no known objection | 2 of 5 | 1 | fresh public signal with hypothesized relevance | 1 | 0 | 0 | 2 | 0 | 0 | 2 | no |
| 2 | Delta Labs (C-008) | no known objection | 2 of 5 | 1 | fresh public signal with hypothesized relevance | 1 | 0 | 0 | 1 | 0 | 0 | 0 | no |
| 3 | Valuemize (C-009) | no known objection | 2 of 5 | 2 | fresh public signal with hypothesized relevance | 1 | 0 | 0 | 1 | 0 | 1 | 0 | no |
| 4 | clarait (C-003) | partial | 2 of 5 | 2 | fresh or listed public signal with a caveat | 0 | 1 | 0 | 2 | 2 | 0 | 1 | no |
| 5 | reebuild (C-006) | cannot assess | 1 of 5 | 1 | fresh public signal with hypothesized relevance | 1 | 0 | 0 | 2 | 0 | 1 | 1 | no |

## Review before any outreach (1 company)

An unverified certificate claim is not a fit and not a confirmed disqualification. A person opens the source page first. No draft is made.

| Company | Class | Known | Weak | Timing level | Fresh | Listed | Stale | No rule | Conflicting | Not checked | Not found | Recheck |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Klarent (C-007) | unverified certificate claim, needs review | 2 of 5 | 1 | fresh public signal with hypothesized relevance | 1 | 1 | 0 | 0 | 0 | 0 | 0 | no |

## Disposition: no fit under this draft profile (4 companies, no rank)

Each disqualifier rests on the company's own claim and is provisional. Recheck flags say what a person should look at; they never move a company.

| Company | Class | Known | Weak | Timing level | Fresh | Listed | Stale | No rule | Conflicting | Not checked | Not found | Recheck |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Atmen (C-002) | no fit | 4 of 5 | 2 | no fresh public signal known | 0 | 0 | 0 | 2 | 0 | 1 | 0 | yes |
| Atira (C-001) | no fit | 3 of 5 | 1 | fresh public signal with hypothesized relevance | 1 | 0 | 0 | 2 | 1 | 0 | 1 | yes |
| pretix (C-010) | no fit | 3 of 5 | 2 | no fresh public signal known | 0 | 0 | 0 | 3 | 0 | 1 | 1 | yes |
| Kickscale (C-004) | no fit | 2 of 5 | 1 | fresh or listed public signal with a caveat | 1 | 1 | 1 | 0 | 0 | 0 | 0 | yes |

## Reason and gaps per row

### Sipfront (C-005), triage rank 1
Triage rank 1 of 5 in the opportunity group (a triage view of this test cohort, not a measure of prospect quality). Class no known objection, with 2 of 5 criteria known; known results on weak evidence: 1. This is not a confirmed fit. Timing, potential context only: fresh public signal with hypothesized relevance (1 fresh, 0 currently listed at observation, 0 stale, 2 with no rule; also 2 searched with nothing found). Flagged as not a timing indicator and not counted: 1. Tied with Delta Labs on every ordering key; the company id breaks the tie, which carries no meaning.
- Next step: Read the evidence gaps first. A draft is possible later only for claims that have a saved source.
- Review status: fit pending; 4 of 4 signals pending; this view pending.
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (No headcount found in public sources)
  - fit: certificate unknown (No public statement found; a missing badge is unknown, never a disqualifier)
  - fit: segment unknown (Segment not yet set from research)
  - timing: hiring searched, nothing found
  - timing: security compliance page change searched, nothing found

### Delta Labs (C-008), triage rank 2
Triage rank 2 of 5 in the opportunity group (a triage view of this test cohort, not a measure of prospect quality). Class no known objection, with 2 of 5 criteria known; known results on weak evidence: 1. This is not a confirmed fit. Timing, potential context only: fresh public signal with hypothesized relevance (1 fresh, 0 currently listed at observation, 0 stale, 1 with no rule). Flagged as not a timing indicator and not counted: 1. Tied with Sipfront on every ordering key; the company id breaks the tie, which carries no meaning.
- Next step: Read the evidence gaps first. A draft is possible later only for claims that have a saved source.
- Review status: fit pending; 3 of 3 signals pending; this view pending.
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (No headcount found in public sources)
  - fit: certificate unknown (No public statement found; a missing badge is unknown, never a disqualifier)
  - fit: segment unknown (Segment not yet set from research)
  - timing: security compliance page change found but no freshness rule applies (date unknown or no rule)

### Valuemize (C-009), triage rank 3
Triage rank 3 of 5 in the opportunity group (a triage view of this test cohort, not a measure of prospect quality). Class no known objection, with 2 of 5 criteria known; known results on weak evidence: 2. This is not a confirmed fit. Timing, potential context only: fresh public signal with hypothesized relevance (1 fresh, 0 currently listed at observation, 0 stale, 1 with no rule; also 1 not checked). Flagged as not a timing indicator and not counted: 2.
- Next step: Read the evidence gaps first. A draft is possible later only for claims that have a saved source.
- Review status: fit pending; 4 of 4 signals pending; this view pending.
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (Only a lower bound is stated (10 or more), so the band cannot be placed)
  - fit: larger buyers known but on weak evidence
  - fit: certificate unknown (No public statement found; a missing badge is unknown, never a disqualifier)
  - fit: segment unknown (Segment not yet set from research)
  - timing: hiring not checked

### clarait (C-003), triage rank 4
Triage rank 4 of 5 in the opportunity group (a triage view of this test cohort, not a measure of prospect quality). Class partial: one known criterion is only partly met; 2 of 5 criteria known; known results on weak evidence: 2. Timing, potential context only: fresh or listed public signal with a caveat (0 fresh, 1 currently listed at observation, 0 stale, 2 with no rule; also 2 conflicting, 1 searched with nothing found).
- Next step: Read the evidence gaps first. The partial criterion decides whether this is worth a draft.
- Review status: fit pending; 3 of 3 signals pending; this view pending.
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (No headcount found in public sources)
  - fit: larger buyers known but on weak evidence
  - fit: certificate unknown (No public statement found; a missing badge is unknown, never a disqualifier)
  - fit: segment unknown (Segment not yet set from research)
  - timing: funding evidence conflicting
  - timing: hiring evidence conflicting
  - timing: security compliance page change searched, nothing found

### reebuild (C-006), triage rank 5
Triage rank 5 of 5 in the opportunity group (a triage view of this test cohort, not a measure of prospect quality). Class cannot assess: the record says too little (1 of 5 criteria known). This is not a mismatch, so it stays in the opportunity group. Timing, potential context only: fresh public signal with hypothesized relevance (1 fresh, 0 currently listed at observation, 0 stale, 2 with no rule; also 1 not checked, 1 searched with nothing found).
- Next step: Research the unknown criteria before this position means anything. Do not draft.
- Review status: fit pending; 3 of 3 signals pending; this view pending.
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (No headcount found in public sources)
  - fit: larger buyers unknown (Public pages do not state who the customers are)
  - fit: certificate unknown (No public statement found; a missing badge is unknown, never a disqualifier)
  - fit: segment unknown (Segment not yet set from research)
  - timing: hiring not checked
  - timing: security compliance page change searched, nothing found

### Klarent (C-007), review before any outreach
Group: review before any outreach. No triage rank. Class unverified certificate claim, needs review (2 of 5 criteria known). The company states a held certificate but the source page was not read, so it is neither a fit nor a confirmed disqualified account. A person must open the source before anything else. No draft is made for it. Timing, potential context only: fresh public signal with hypothesized relevance (1 fresh, 1 currently listed at observation, 0 stale, 0 with no rule). Flagged as not a timing indicator and not counted: 1. Fresh or listed signals are shown but have no effect on the position.
- Next step: A person opens the source page and checks the certificate claim before anything else. Do not draft, and do not use the claim as a hook.
- Review status: fit pending; 3 of 3 signals pending; this view pending.
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (No headcount found in public sources)
  - fit: certificate claimed by the company but the source page was not read
  - fit: segment unknown (Segment not yet set from research)

### Atmen (C-002), disposition
Group: disposition. No rank. Class no fit under this draft profile (4 of 5 criteria known). Shown as a disposition, not prioritized. Timing cannot lift it. Timing, potential context only: no fresh public signal known (0 fresh, 0 currently listed at observation, 0 stale, 2 with no rule; also 1 not checked). Flagged as not a timing indicator and not counted: 1. Recheck: provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown.
- Next step: Do not draft under this profile. Recheck the disqualifier only through the recheck flags shown.
- Review status: fit pending; 3 of 3 signals pending; this view pending.
- Recheck flags:
  - provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size known but on weak evidence
  - fit: certificate result is provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown
  - fit: segment unknown (Segment not yet set from research)
  - timing: funding found but no freshness rule applies (date unknown or no rule)
  - timing: hiring not checked

### Atira (C-001), disposition
Group: disposition. No rank. Class no fit under this draft profile (3 of 5 criteria known). Shown as a disposition, not prioritized. Timing cannot lift it. Timing, potential context only: fresh public signal with hypothesized relevance (1 fresh, 0 currently listed at observation, 0 stale, 2 with no rule; also 1 conflicting, 1 searched with nothing found). Flagged as not a timing indicator and not counted: 1. Fresh or listed signals are shown but have no effect on the position. Recheck: provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown.
- Next step: Do not draft under this profile. Recheck the disqualifier only through the recheck flags shown.
- Review status: fit pending; 4 of 4 signals pending; this view pending.
- Recheck flags:
  - provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (No headcount found in public sources)
  - fit: certificate result is provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown
  - fit: segment unknown (Segment not yet set from research)
  - timing: hiring searched, nothing found
  - timing: hiring evidence conflicting

### pretix (C-010), disposition
Group: disposition. No rank. Class no fit under this draft profile (3 of 5 criteria known). Shown as a disposition, not prioritized. Timing cannot lift it. Timing, potential context only: no fresh public signal known (0 fresh, 0 currently listed at observation, 0 stale, 3 with no rule; also 1 not checked, 1 searched with nothing found, 1 unverified). Recheck: provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown; the certificate document was not opened.
- Next step: Do not draft under this profile. Recheck the disqualifier only through the recheck flags shown.
- Review status: fit pending; 3 of 3 signals pending; this view pending.
- Recheck flags:
  - provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown; the certificate document was not opened
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (No headcount found in public sources)
  - fit: larger buyers known but on weak evidence
  - fit: certificate result is provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown; the certificate document was not opened
  - fit: segment unknown (Segment not yet set from research)
  - timing: funding searched, nothing found
  - timing: hiring not checked
  - timing: security compliance page change evidence unverified

### Kickscale (C-004), disposition
Group: disposition. No rank. Class no fit under this draft profile (2 of 5 criteria known). Shown as a disposition, not prioritized. Timing cannot lift it. Timing, potential context only: fresh or listed public signal with a caveat (1 fresh, 1 currently listed at observation, 1 stale, 0 with no rule). Fresh or listed signals are shown but have no effect on the position. Recheck: provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown; the certificate document was not opened; page update stamp 2026-11-10 on a security or compliance page; the content change is not verified: compare with an earlier copy and check whether the certificate statement changed.
- Next step: Do not draft under this profile. Recheck the disqualifier only through the recheck flags shown.
- Review status: fit pending; 3 of 3 signals pending; this view pending.
- Recheck flags:
  - provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown; the certificate document was not opened
  - page update stamp 2026-11-10 on a security or compliance page; the content change is not verified: compare with an earlier copy and check whether the certificate statement changed
- Evidence gaps:
  - fit: region known but on weak evidence
  - fit: size unknown (No headcount found in public sources)
  - fit: larger buyers unknown (Public pages do not state who the customers are)
  - fit: certificate result is provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown; the certificate document was not opened
  - fit: segment unknown (Segment not yet set from research)
  - timing: security compliance page change update stamp seen, content change not verified

## Recheck of the ten against slice 4

No position changed against the slice 4 order. Slice 5 timing only breaks ties among companies equal on class, unknown count and weak evidence, and the two tied companies are equal on timing too. The default tie-break is shown working on synthetic records in the tests, not on this cohort.

Rule version 2 is written in `prioritization-rules.md`. Marked guesses: the order of the keys, timing as a tie-break only, what counts as a fresh public signal with hypothesized relevance, treating unknown timing as equal to stale.
