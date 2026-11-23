# BetterContact: analysis

Verdict: **bounded research case.** Two problems are worth working on, but every test of need needs private company data, so no build is recommended. Sources: `claims-2.yaml` (current row count recorded in claims-2.yaml), with problem details in `problem-inventory.yaml` and solutions in `solutions.yaml`.

## How the business works (current state, with confidence)
1. People arrive through Clay, founder LinkedIn posts, a ten city event tour, affiliates and comparison pages (observed that these exist; which one brings paying users is unknown).
2. They sign up, get 50 free credits and run a list by upload, interface call or a Clay column (time to first useful result is not established).
3. Someone should decide which signups deserve a human touch. The founder describes routing pressure; exact current ownership and handling remain unknown.
4. Buyers pick a plan ($15, $49, from $799) or ask for an agency rate; agencies are 42 percent of users (company claim).
5. The product returns only valid results and charges only for them.
6. Retention and expansion exist as offers (credit rollover, agency tiers, Connect Intelligence on Pro), but existing win-back design and churn are unknown.

No repeating growth loop is evidenced. Events, affiliates and content are assets, not proven loops.

## All problems found (seven)
| Problem | Status |
| --- | --- |
| Hypothesis: trial users stop before useful results; existing follow-up unknown | **Selected** |
| Inbound and signals arrive faster than they are routed | **Selected** |
| Hypothesis: nurture could help; existing design unknown | Deferred: needs retention data |
| Ten city tour has no public link to signups | Deferred: no data |
| Clay is both a channel and a competing waterfall | Not selected: strategic, untestable from outside |
| Provider and data counts differ across company pages | Not selected: copy fix, small effect |
| One dashboard for the whole business | Not selected: needs the two selected problems defined first |

## Why these two
**Trial activation.** The company's own posting says nobody owns it and it has "the clearest line to revenue". Company facts make it specific: 50 free credits buy only 5 mobile numbers (10 credits each); billing counts only valid results, so a user whose list finds little keeps credits unspent and looks inactive; the newest feature (Connect Intelligence) is listed on Pro and above. A rival explanation matters: users may drop because mobiles are costly or batches take minutes, not because follow-up is missing.

**Inbound routing.** The founder says inbound now arrives faster than the team can route it, and the first backlog project is a signal capture that "fires everything at everyone". Rival explanation, now stronger: the profiles show a GTM Partnership Lead (Shahin Eyvazzadeh, start date disputed) and a Founding GTM Lead (Ben Yosfan, start date disputed), and the founder also reposted a Founding Account Executive opening. What each owns is not stated, so the load may already be easing, or the posted role may overlap with the Founding GTM Lead. The founder's post of 2026-11-10 still says inbound outruns routing, which is why the problem stays selected, with lower confidence than before.

## Conditional solutions (nothing built)
- **Activation ladder:** score each signup by events (requests sent versus valid returned, mobile requested, second list, zero-valid run, credit limit) and route to a human, the agency offer or a Pro message. Specificity check: the same events would transfer almost unchanged to FullEnrich (same valid-only billing and 10 credit mobiles), so only the Clay-column entry, agency tiers and Connect Intelligence gating are truly BetterContact. Verdict: partial pass, narrow scope.
- **Route instead of broadcast:** send each signal to self-serve nurture, a human reply, the agency offer or a Clay partner route, with the reason recorded. Specificity is not established: common buyer types and tiers do not prove these routes differ from rivals.

## Three separate tests (each must be run on real data later)
| Test | Asks | Can run today? |
| --- | --- | --- |
| Commercial need | Do silent drop-offs and slow routing cost enough to matter? | No: needs company funnel and reply times |
| Policy usefulness | Does the rule beat a simple rule such as touching every company-domain signup? | No: needs past signups with outcomes |
| Technical correctness | Does software follow the written rules? | Possible on synthetic events, not run for BetterContact; would prove neither need nor value |

## What this means for you (Rahul)
- The role asks for a production system you built and a two paragraph take on one of five projects. You have no production system (decision 221), so this is not an application candidate now. Nothing was drafted or sent.
- Open questions for you: do you have any Clay table you built yourself, and would you consider Berlin on-site? The posting text says on-site; aggregators say remote.
- If something is shared first, reuse the Secfix account-evidence idea (events and routing rules over synthetic data) rather than a new build (decisions 221 and 223).

## What would change the verdict
What the Founding GTM Lead and the GTM Partnership Lead each own (the profiles do not say), and whether the Founding Account Executive opening changes the buying path.
Funnel counts showing silent drop-off is large; inbound volume and reply times; whether the free trial includes Connect Intelligence and mobile enrichment.
