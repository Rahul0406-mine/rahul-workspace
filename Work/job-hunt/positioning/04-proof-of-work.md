# Proof of work

STATUS: PORTFOLIO TARGET. No project, adoption or outcome is claimed by its presence in this plan.

## One integrated case before a large toolbox

Choose one company problem hypothesis early. Build one useful slice around it, then deepen the same case with data quality, routing, measurement and reliability. A generic synthetic case is acceptable while company choice or access remains unknown; label it honestly.

The earlier seven ideas are components to reuse, not seven prerequisites for a company application:

| Component | Place in an integrated case | What it can prove |
| --- | --- | --- |
| Enrichment and scoring | Create usable account records and explain qualification | Data provenance, targeting judgment and error handling |
| Lead-to-customer-tool workflow | Assign eligible records to a defined owner | Integration logic and recovery, if tested |
| Funnel report | Follow eligible records through agreed stages | Metric definitions and reproducible calculations |
| Research assistant | Extract evidence and draft a reviewed note | Extraction quality and review design, not autonomous truth |
| Cleaning pipeline | Validate, reconcile and deduplicate source records | Measured data quality on a declared test set |
| Experiment | Compare a proposed intervention against an alternative | Learning appropriate to the design and sample |
| Job market study | Explain the historical dataset and matching limits | Research process; not universal labor-market conclusions |

After one integrated case, explore an adjacent lifecycle question from [the capability guide](09-commercial-and-lifecycle-capabilities.md). Reuse foundations rather than rebuilding connectors to inflate project count.

## Evidence ladder and permitted claims

| Evidence | Permitted claim | Claim it does not support |
| --- | --- | --- |
| Design and source notes | Designed a proposed approach | Built or tested it |
| Runnable local build | Built a local demonstration | Production reliability or adoption |
| Documented fixtures and failure runs | Passed these tests under these conditions | Works for all real data or every failure |
| Real permitted operator use | Used by the named team or operator for the documented period | Increased revenue |
| Before-and-after measurement | Observed this change in this population | The build caused the change |
| Adequately designed controlled experiment | Estimated this effect with stated uncertainty | Guaranteed effect in other companies |

Private evidence counts when accessible to the intended reviewer and shareable with permission. Public repositories and posts help discovery but are separate from competence. A public link does not validate a result. Redact secrets and personal data from demonstrations; use synthetic fixtures when sharing permission is absent.

## Required case package

A case should let another person understand and inspect:

1. Problem, affected operator, source evidence and unresolved assumptions.
2. Decision the workflow supports and why this intervention was chosen over alternatives.
3. Inputs, data contract, transformation and expected output.
4. Reproduction steps, declared environment and small synthetic fixture.
5. Acceptance and failure tests, actual run results and unresolved defects.
6. Baseline, metric definitions, measurement result and limits.
7. Operating owner, cost estimate, monitoring and recovery procedure.
8. Short demonstration and a claim that matches the evidence level.

These are contents, not mandatory separate files or publishing formats. A repository, private package or recorded walkthrough can hold them. Choose the presentation when the real case exists.

## Illustrative case

Question: can a transparent qualification-and-routing workflow reduce manual decisions while preserving correct assignments?

Build: synthetic accounts enter a clean table, rules select eligible accounts, a local sink records an owner, and an event ledger tracks every state transition. Include duplicates, missing company size and a simulated sink failure. The [engineering fixture](10-reliable-engineering.md) defines exact rows and expected outcomes. The [measurement example](11-experiments-and-measurement.md) shows what a time comparison can and cannot establish.

No private signups, real customers or employer adoption are assumed. A passing local run supports a reliability demonstration, not a revenue result.

## Starting evidence to inspect

The existing funding radar, lead pipeline, workspace and job database are starting artifacts Rahul previously accepted as relevant. This rebuild has not freshly verified their current execution. Inspect a bounded artifact and record an actual run before using it as current operational proof. The evidence log remains free of invented results.
