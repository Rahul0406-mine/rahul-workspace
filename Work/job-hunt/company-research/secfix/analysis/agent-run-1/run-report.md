# Secfix agent run 1: what happened

Diagnostic run of the analysis map with real sub-agents (Sonnet), at most two at a time, on Secfix's 25 checked claims. Stopped by choice at 2.72M of the 5M token ceiling because the cost pattern was already clear. Nothing published; the manual pilot in `../pilot/` is untouched.

## Numbers
- Jobs closed: 41 of 166. Runs registered: 163 (more appear as jobs finish). Outcomes accepted by the gate: 62. Validation: structure passes, research fails (expected, library incomplete), diagnostic mode.
- Statuses: 2 supported, 35 partial, 25 not enough evidence.
- Tokens: 2.72M in total, about 44k per accepted outcome. About 0.9M of that was waste (re-runs after rejections, one discarded trial).
- Reached: tiers 1 to 3 of 32, plus the start of tier 4 (101 runs registered, none run).

## Blocks found (in blocks.yaml)
1. Workers may write only under `.machine/Building/`; the brief pointed at the run folder. Fixed by moving response files.
2. The claims file carried the manual pilot's answer (`classification_for_pilot`), which workers could read. Removed from the run copy. Needs removing at the source for any real run.
3. Any batch: the ledger stores a hash of `outcomes.yaml` at render time and rejects a response if the file changed. Accepting one response rejects all others of the batch. Same-tier jobs do not depend on each other, so this is a false alarm that cost about 380k tokens twice. The driver now restores each attempt's own captured snapshot before validating. The recorder script itself should do this.
4. Empty lists: a job with no items cannot carry its declared extra fields on items, so the response is invalid unless the fields sit in `result` as null. The prompt does not say this. Worker brief now does.
5. Worker format errors: an unquoted colon broke the YAML; four responses lacked top-level claim_numbers and outcome_references. Brief fixed. A response that is not valid YAML crashed the recorder and left the attempt unfinished, which blocked the retry; the driver now closes it as rejected.
6. My own error: I recorded round 1 before round 2 on stale snapshots (about 300k wasted). Fixed by block 3's driver change.

## Gaps workers reported repeatedly (the contract needs a decision)
- No answer type for "not stated", "inaccessible" or "not searched"; workers used `observed`, `inferred` or "not public from the sources checked", which can overstate.
- No rule for the status of an empty list that was fully checked (supported, partial or not enough evidence).
- Fields like `phases_covered`, `situation_claims`, `tied_to` have no stated home (item or result); workers wrote both.
- The job `claim-answer-types` is cited inside upstream outcomes but not given to downstream packets, so workers cannot cite it.
- `unknowns-listed` needs the 42 slot list, which is not in its packet.
- Packet rule "claim or outcome reference required" forces citing coverage for items that are absences.
- Role instructions say "use only observed claims" while nearly every claim about the offer is typed `claimed`.

## What the thin evidence did
25 claims from five company pages. Pricing page and the job posting did not render (script shell). So revenue, pay, location, workplace, roles, buyer roles, leader backgrounds all came back "not enough evidence". That is the correct result, and it is the research gap, not an analysis failure. Layers 9 and 10 will mostly return "not enough evidence" until research fetches the role text and customer stories.

## Cost outlook
At about 44k tokens per outcome, a full map is at least 163 runs so far and keeps growing as segments and problems multiply. Estimate 7M to 13M tokens for Secfix alone. Not affordable per company as built.

## Suggested next fixes (for Rahul to choose)
1. Make the recorder validate against each attempt's captured snapshot (removes block 3).
2. Add the missing answer types and empty-list status rule to the contract (the gaps above).
3. Cut worker overhead: the packet repeats about 14 KB shared contract and each worker re-reads the brief, so about 35k tokens are fixed cost per worker. Fewer, larger workers per tier and a shorter contract would cut about a third.
4. Skip or batch low-priority jobs (the 20 jobs nothing reads) unless a chain needs them.
5. Fix research first: fetch the rendered role posting and customer story text, then rerun; most "not enough evidence" results trace to those.
