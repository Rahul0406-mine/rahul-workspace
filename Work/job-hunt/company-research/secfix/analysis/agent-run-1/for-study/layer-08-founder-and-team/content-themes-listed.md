# content-themes-listed

Layer 8: Founder and team. Shape: labelled_list. Status: registered, not run.

## What the job asks

When I read the company's and leaders' posts, I want to list the themes they keep returning to, so I can know what they care about and how they talk.

Success rule:

- Recurring theme cites at least two independent posts in a stated sample and period; isolated subjects remain separate.

Reads: public-content-channels-listed, dated-statements-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You list themes that recur in public posts.
definitions: []
input_contract:
  required_outcomes:
  - public-content-channels-listed
  - dated-statements-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I read the company's and leaders' posts, I want to list the themes they keep returning
    to, so I can know what they care about and how they talk.
  method:
  - Inspect dated posts in the declared source sample and group concrete recurring subjects.
  - Cite supporting posts and sample period; mark a theme recurring within sample only.
  - Two or more distinct supporting posts can establish sample recurrence, but not company-wide strategic
    priority. One post remains an isolated subject.
  - Preserve counterthemes and limited sample coverage; do not manufacture three examples to meet a quota.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inspect dated posts in the declared source sample and group concrete recurring subjects.
- Cite supporting posts and sample period; mark a theme recurring within sample only.
- Two or more distinct supporting posts can establish sample recurrence, but not company-wide strategic
  priority. One post remains an isolated subject.
- Preserve counterthemes and limited sample coverage; do not manufacture three examples to meet a quota.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- dated_posts
self_check:
- Recurring theme cites at least two independent posts in a stated sample and period; isolated subjects
  remain separate.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
