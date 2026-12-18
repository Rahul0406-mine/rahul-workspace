# Fit rules, version 2 (hypothetical diagnostic)

Status: hypothetical. Built from `../01-ideal-customer-profile.md` with Rahul's answers of 2026-12-12 (small company profile first, German speaking first, disqualifiers as drafted). Nothing here is Secfix's real rule. Thresholds marked GUESS have no source. Rule version 2.

## Criteria
Each criterion reads one field of the slice 3 research record and returns fit, partial, no fit, unverified claim (certificate only) or unknown. Unknown means the record does not say; it is never turned into no fit.

| Criterion | Record field | Fit | Partial | No fit | Unknown |
| --- | --- | --- | --- | --- | --- |
| Region | country | Germany, Austria, Switzerland | Another European country (list is a guess) | Outside Europe | Country missing |
| Size band | size_band | Under 50 people (GUESS, limit unpublished) | 50 to 500 people (GUESS): the mid-sized profile, which Rahul put later | Over 500 (GUESS) | No headcount, or only a lower bound such as "10 or more" |
| Sells to larger buyers | sells_to_larger | yes | partial | none: a missing statement is never negative | not stated |
| Certificate status | certificate_status | none: the profile has no case where holding it helps; a held claim with an unread source page is the separate result unverified claim | in progress (never met in the cohort, untested) | The company itself states it holds the certificate and the source page was read (provisional disqualifier) | Anything else, including no badge, no trust page, or a data centre only certificate |
| Segment | segment | Segment A, small company blocked by a missing certificate | Segment B or C (later or parked) | none | Not yet set |

## Class of a company (rule version 2)
Precedence, first match wins:
1. Any criterion no fit: class no fit. The certificate criterion gives no fit only when the company states it holds the certificate AND the source page was read (certificate search state found). No fit is always provisional: the claim is the company's own, renewal or a further framework is unknown. Kickscale and pretix are further marked "certificate document not opened".
2. Otherwise, a held certificate claim whose source page was not read (certificate search state not checked, for example Klarent): class unverified certificate claim, needs review. It is not a disqualifier, not automatic disqualification, and stays out of outreach until a person reads the page. The certificate criterion result is "unverified claim" and counts as unresolved.
3. Otherwise, if region is unknown, or both sells to larger buyers and certificate status are unknown: class cannot assess.
4. Otherwise, when every known criterion is fit: class no known objection. When any known criterion is partial: class partial.

Class order for display: no known objection, partial, cannot assess, unverified certificate claim, no fit. The unverified class sits between cannot assess and no fit because it is a real signal that is not yet checked: worse than silence, short of a confirmed objection.

The old class name "fit" is retired (ChatGPT review). No known objection means only "no known criterion against it", never "qualified". Every record carries `known_summary` ("N of 5 known; M unknown") and `critical_unknowns` (certificate status first, then larger buyers, then region). Every record also carries an `outreach` field: "not eligible" for no fit, unverified certificate claim and cannot assess; "needs human review first" for the others. A class alone never authorizes a draft.

## Order
Class (as above), then fewest unknown criteria (an unverified claim counts as unknown), then fewest criteria resting on weak evidence, then company id. The company id step is arbitrary and is declared so; it only keeps the order repeatable. No numeric score exists.

Weak evidence: a known result whose record field has evidence status other than supported, or confidence low. Region now reads the identity provenance of the country in the slice 3 record (identity.country evidence status and confidence). In this cohort the country evidence is incomplete at low confidence for all ten, so region is marked weak for every company with a known country; it is no longer automatically strong.

## Added after the ChatGPT review of slice 3
- A company claimed certificate is a provisional disqualifier: renewal or a further framework is unknown, so no fit here means "no fit under this draft profile", never "could never buy". Atmen follows the same rule as Atira (supported at medium confidence, not independently verified).
- Size unknown stays unknown. Sipfront and reebuild have no headcount; no known objection for Sipfront means only that, and the table shows 3 criteria still unknown, including size.
- Fit and timing stay separate; funding recency and hiring are not fit criteria (slice 5 handles them).
- The expected good and bad companies are test expectations from the same research, not independent validation.

## Added after the ChatGPT review of slices 4 to 6
- Class "fit" renamed "no known objection", shown with the known count and critical unknowns.
- New class unverified certificate claim, needs review (Klarent).
- Region reads identity provenance.
- The builder reads records from the sibling folder (or GTM_OS_BASE), no absolute live path.

## Marked guesses
Size limits 50 and 500; list of other European countries; treating "in progress" as partial; treating a company stated certificate (page read) as a disqualifier (the profile says "already certified and not renewing", and renewal is unknown, so this rule is stricter than the profile); the order inside no fit, which puts the best evidenced disqualifiers first by fewest unknowns.

## What this does not prove
It says whether public facts match a draft profile. It does not say whether a company will buy, whether a claimed certificate is valid (no document was opened), or anything about timing, which slice 5 handles separately.
