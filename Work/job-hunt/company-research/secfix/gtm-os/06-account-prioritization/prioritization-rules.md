# Prioritization rules, version 2 (hypothetical diagnostic, after the review of slices 4 to 6)

Status: hypothetical. Built for the ten company test cohort. Nothing here is Secfix's real rule, and no Secfix or other company system was accessed. Everything marked GUESS has no source. Rule version 2. Inputs are the saved files of slices 3, 4 and 5; this slice writes its own files and never edits them.

## What the ranking is
A triage view, not evidence of prospect quality. It has three separate groups: the opportunity group (no known objection, partial, cannot assess) with a triage rank; the review group (unverified certificate claim, needs review) with no rank and no outreach until a person opens the source; and the disposition group (no fit) with recheck flags and no rank. With the ten, five companies have a triage rank, 1 to 5. The lists are built from two separate assessments that stay visible side by side:
- Fit: the class, how many of the five criteria are known, how many known results rest on weak evidence (slice 4).
- Timing: counts of fresh, stale, no rule, conflicting, not checked and not found signals, plus a plain timing level (slice 5).

No numeric score exists, because nothing here has an outcome to calibrate a number against. A position is a statement about the order of the keys below, nothing more.

## Order of the keys (GUESS)
0. Group (fixed, not a guess): opportunity, then review, then disposition. No key order can lift a company out of a later group.
1. Fit class: no known objection, then partial, then cannot assess (then unverified certificate claim, then no fit, which are shown in their own groups).
2. Fewest unknown fit criteria.
3. Fewest known fit results on weak evidence.
4. Timing level, as potential context only: fresh public signal with hypothesized relevance, then fresh or listed public signal with a caveat, then no fresh public signal known. A role listed at observation counts as listed, never as fresh.
5. Company id, only to make the order repeatable. Ties are named in the reason of each affected row, and this step carries no meaning.

Timing is deliberately last before the id: it can only separate companies that are already equal on fit class and on evidence. The reason is that slice 5 has one observation date, several guessed windows and four hiring signals not checked, so it is the weakest of the inputs. How much weight timing should have is open to Rahul.

## What timing may do
- Inside the opportunity classes, timing may break a tie, as key 4 above. A synthetic unit test shows it doing so: two identical fit assessments reorder when only one has a fresh signal. Among the real ten it breaks no tie.
- It may never change a fit class, and it never changes how many criteria are known or weak.
- Timing counts only signals whose relevance is hypothesized relevance or unclear. Signals marked not a timing indicator and synthetic fixtures are shown as flagged and never counted.
- Stale is counted only where a freshness rule applied. No rule, not found and not checked are not zero timing and not stale. The timing level "no fresh signal known" covers stale, no rule, not found and not checked alike, so unknown never ranks below known old.
- A signal gives the top timing level only when its freshness group is fresh, its evidence status is supported and its relevance is hypothesized relevance. Listed signals and fresh signals with conflicting, unverified or unclear evidence get the caveat level. The wording never implies purchase intent.

## What timing may never do: the override rule
There is no written rule that lets timing lift a company with class no fit. Therefore:
- No fit and unverified certificate claim companies sit in their own groups below the opportunity group whatever their timing, and receive no triage rank.
- Inside those groups, timing is not used at all; the order uses keys 2, 3 and 5 only.
- The builder refuses to run a rule set that applies timing to no fit companies, and a ranking with a no fit company above another class fails validation.
- Recheck flags on a no fit company come from three cases: every no fit is provisional (the company's own claim, renewal or a further framework unknown, and for Kickscale and pretix the certificate document was not opened); the disqualifier rests on weak evidence; or a security or compliance page shows an update stamp inside the window, which is not a verified content change and asks for a comparison with an earlier copy. A flag asks a human to look at the disqualifier source. It does not move the position and it does not reclassify.

To allow any lift, Rahul would have to write a new rule with a named reason and a new rule version; none exists.

## Missing evidence is always shown
Every row carries the list of evidence gaps: unknown criteria with the reason, known criteria on weak evidence, and signals not checked, searched with nothing found, conflicting, unverified, or found without a usable freshness rule. The class is always shown with the known count (for example 2 of 5) so that "no known objection" is never read as "confirmed fit". The saved class is now named no known objection (slice 4 rule version 2); no class is called fit.

## Review status is always shown
Each row shows the fit review status, how many of its signals are still pending, and the status of the ranking itself. Everything is pending: no human has reviewed any of it. A pending row is a draft, not a decision.

## Next step wording
A next step per class says what a human may do: read the gaps first for fit and partial, research first for cannot assess, no drafting for no fit unless a recheck flag exists. Slice 7 may use only no known objection and partial rows, never the review group or the disposition group, and never a certificate claim as a hook.

## Rule changes
Rules live in `DEFAULT_RULES` in `build_priority.py` (key order, relevance counted, window overrides per signal type, the refused no fit switch). A changed rule changes the output visibly: `test_priority.py` runs an alternate rule set (timing before evidence, funding window 200 days) and shows Valuemize moving to the first position, and shows the default tie-break on two synthetic assessments. A shorter window alone does not change the order under version 1, because timing is only a tie-break; that is a declared property, not a bug.

## What this does not prove
That a higher position means a better prospect, that the key order is right, that any freshness window is right, that no fit companies could never buy (a claimed certificate may be renewed or joined by a second framework), or anything about Secfix's real accounts. It shows that two assessments can be joined traceably, shown with their gaps, and kept from overriding a disqualifier.
