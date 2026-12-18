# Timing rules, version 2 (hypothetical diagnostic, after the review of slices 4 to 6)

Status: hypothetical. Built for the ten company test cohort of slice 3. Nothing here is Secfix's rule, and no Secfix or other company system was accessed. Every number below is a GUESS with no source unless a source is named. Timing is separate from fit: these rules never feed the fit criteria of slice 4.

## Three dates, always kept apart
| Date | Meaning | Example |
| --- | --- | --- |
| Event date | When the thing happened (round announced, page changed, role posted) | Atira round announced 2026-09-03 |
| Publication date | When a source printed or published it | Munich article 2026-09-09 |
| Observed date | When this workspace read it | 2026-12-12 |

An event date is set only from a source that states it. When it is taken from the article date, the record says "assumed equal to the article date, not verified". An unlabelled date on a page is never used as an event date.

## What each freshness label means
| Label | Group | What it establishes | What it does not establish |
| --- | --- | --- | --- |
| fresh on a stated event date | fresh | A source states the event date and it is inside the window | That the event matters to any purchase |
| fresh on an assumed event date (article date proxy) | fresh | An article about the event was published inside the window; the event date is taken from it and was not verified | That the event itself happened on that date; it could be earlier |
| fresh on a page update stamp (content change not verified) | fresh | A page shows an update stamp inside the window | That anything on the page changed: no earlier copy was kept. The record says content change verified is false and keeps a recheck flag to compare the page with an earlier copy |
| currently listed at observation | listed | A role was listed on the page when it was read | That the hiring need is new or urgent; the posting date is unknown |
| stale on a stated event date, stale on an assumed event date (article date proxy) | stale | The event date is outside the window | That the signal means nothing |
| no rule | no rule | Nothing could be aged | Anything; it is unknown, never a negative |

Hiring is never called fresh. Each record also carries freshness group (fresh, listed, stale, no rule) and date kind (stated, assumed from article date, page update stamp, observation date, none), so a count can be split by how certain the date is.

## Words that are not used
"Fresh supported candidate signal" is replaced by "fresh public signal with hypothesized relevance" in slice 6. Relevance values are hypothesized relevance, not a timing indicator, or unclear. Every interpretation ends "This is not evidence of purchase intent by itself. It is potential timing context only." Purchase intent is named only when real evidence for it exists; none was found here.

## Freshness rule per signal type (all GUESS, no source)
| Signal type | Freshness rule | Measured from | Why this shape (a guess) |
| --- | --- | --- | --- |
| Funding | Fresh for 365 days | Event date | A round is a slow event; a year is a convenient window, not a finding |
| Hiring (listed open roles only) | Fresh if the listing page was observed within 30 days | Observed date, because posting dates are almost never shown | A role list changes quickly, so only a recent observation counts; how long a role has been open stays unknown |
| Security or compliance page change | Fresh for 90 days | Page change date, only for substantive or unknown kind changes | A page change is a short lived event; baselines and cosmetic edits are not aged |
| Technology change | Fresh for 120 days | Event date | Placeholder; no technology signal was gathered in this run |
| Leadership change | Fresh for 180 days | Event date | Placeholder; no leadership signal was gathered in this run |
| Other public event (webinar, trade show, office move) | No rule | none | Not a timing indicator for the hypothesis; kept so irrelevant events are visible |

There is no blanket six month cutoff. The numbers differ on purpose, and each can be changed on its own in `RULES` in `build_signals.py`. A stated hiring plan (not a listed role) also has no rule.

## When a rule is not applied
Freshness result is "no rule" when: no rule exists for the type; the event date is unknown or only a month; the change is a baseline or cosmetic; the evidence is unverified with no event date; or nothing was found or read. "No rule" signals are reported apart and never counted in the stale share (measurement definition, slice 3).

## Evidence and interpretation
- The evidence source, quote and dates are observations. The interpretation is a labelled hypothetical assumption written after, in its own field.
- A signal is never evidence of purchase intent by itself. Every interpretation carries that sentence, the field "purchase intent evidence" is always "none by itself", and phrases such as "ready to buy" or "buying signal" are rejected by the validation.
- A round, a role list or a page update can have many causes. None is tied here to a Secfix need.

## Unknown is not negative
Search state is found, not found after search, or not checked. A company with no signal found gets a record saying so, with incomplete evidence, no event date and no freshness rule. Words such as "does not need" or "unlikely" are rejected. Not checked (a page on an external site was not read) is different from not found (the page was read and showed nothing).

## Baseline against change
One observation of a certificate statement is a baseline. A change needs two dated observations or a dated update stamp. Slice 5 has only one observation date, so most security signals are baselines and say so.

## Relevance
Each signal is marked hypothesized relevance, not a timing indicator, or unclear. This is itself a guess (for example, engineering only roles are treated as outside the hypothesis). Irrelevant signals are kept and flagged, not deleted.

## What the rules do not prove
- That a fresh signal means anything about a purchase, or that a stale one means nothing.
- That any window (365, 30, 90, 120, 180 days) is right: none was tested against outcomes.
- That an event date taken from an article date is the real event date (six of the seven dated funding rounds use this proxy; only the Atira round has a stated date).
- That a listed role is a new or urgent hiring need.
- That a page without a change was stable; no earlier copy exists.
- Anything about Secfix's real buyers or systems.
