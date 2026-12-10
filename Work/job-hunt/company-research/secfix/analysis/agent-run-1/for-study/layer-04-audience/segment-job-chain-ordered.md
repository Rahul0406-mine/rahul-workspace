# segment-job-chain-ordered

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When customer jobs and higher purposes are supported, I want to map their purpose links, so I can see how customer progress connects without inventing a linear chain.

Success rule:

- Each directed job link states how lower job serves higher job; business and personal branches are not forced into one sequence.

Reads: segment-business-job, segment-personal-job, segment-higher-level-jobs

## The fixed prompt (what the worker was told)

```yaml
role: You map the purpose links among the jobs of one candidate segment. You invent no linear order.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-business-job
  - segment-personal-job
  - segment-higher-level-jobs
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When customer jobs and higher purposes are supported, I want to map their purpose links, so
    I can see how customer progress connects without inventing a linear chain.
  method:
  - For candidate segment [item], collect core, supporting and higher-purpose job records.
  - Construct directed serves-purpose links only where lower outcome helps achieve named higher outcome;
    preserve parallel branches.
  - Keep business and personal graphs separate where causal links are unsupported. A search-before-purchase
    sequence is not a purpose hierarchy.
  - Return adjacency records with evidence and unresolved links; no ranking score or forced linear order.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], collect core, supporting and higher-purpose job records.
- Construct directed serves-purpose links only where lower outcome helps achieve named higher outcome;
  preserve parallel branches.
- Keep business and personal graphs separate where causal links are unsupported. A search-before-purchase
  sequence is not a purpose hierarchy.
- Return adjacency records with evidence and unresolved links; no ranking score or forced linear order.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- lower_job
- higher_job
- link_evidence
- branch
self_check:
- Each directed job link states how lower job serves higher job; business and personal branches are not
  forced into one sequence.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
