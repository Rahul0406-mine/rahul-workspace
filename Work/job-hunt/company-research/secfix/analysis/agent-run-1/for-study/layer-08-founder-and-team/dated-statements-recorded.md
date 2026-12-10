# dated-statements-recorded

Layer 8: Founder and team. Shape: labelled_list. Status: done.

## What the job asks

When leaders speak in public about priorities, problems or plans, I want to record each statement word for word with its date, so I can know what they say they want and when.

Success rule:

- Short exact excerpts or labelled paraphrases preserve speaker, date and context; full passages remain in evidence.

Reads: leaders-listed

## The fixed prompt (what the worker was told)

```yaml
role: You copy public statements by leaders word for word.
definitions: []
input_contract:
  required_outcomes:
  - leaders-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When leaders speak in public about priorities, problems or plans, I want to record each statement
    word for word with its date, so I can know what they say they want and when.
  method:
  - Collect relevant leader statements from logged passages with speaker, source, date and context.
  - Use short verbatim excerpts only where exact text exists; clearly label paraphrases and keep full
    passages in saved evidence.
  - Separate present priority, future plan and recollection. Preserve human evidence type.
  - No invented quotation, inferred motive or undated statement masquerading as recent strategy.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Collect relevant leader statements from logged passages with speaker, source, date and context.
- Use short verbatim excerpts only where exact text exists; clearly label paraphrases and keep full passages
  in saved evidence.
- Separate present priority, future plan and recollection. Preserve human evidence type.
- No invented quotation, inferred motive or undated statement masquerading as recent strategy.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- quote
- date
- speaker
- place
self_check:
- Short exact excerpts or labelled paraphrases preserve speaker, date and context; full passages remain
  in evidence.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **not enough evidence**

Reasoning:

Test: a recorded statement needs exact words, an identified leader as speaker, a date and a place. The leaders-listed outcome gives three leaders, each with a title only (claims 12, 13, 14). The website passages in the other claims are written by the company, speaker Secfix, with no named leader and a null publication date, so they are company copy and are not attributed to any leader. Attributing them to a founder would be an invented quotation. The list is empty because no qualifying statement exists in the logged evidence, not because none exists publicly.

Result:

```yaml
quote: null
date: null
speaker: null
place: null
coverage: 'Checked all 25 logged claims and the leaders-listed outcome. No claim records a statement spoken
  or written by a named leader. Claims 12 to 14 name the three co-founders and their titles only. Incomplete:
  no interview, post, talk or press source was read.'
items: []

```

Limits:

- The list is empty because the logged claims hold no leader attributed statement; this is a coverage gap, not evidence that leaders have said nothing in public.
- All website passages are company voice with null publication dates, so none can be dated or tied to a person.
- No interview, podcast, post, conference talk or press source was read.

Research requests (what is missing):

- {'missing_fact': 'Dated public statements by Fabiola Munguia, Grigory Emelianov or Branko Džakula about priorities, problems or plans', 'source_sought': 'interviews, podcasts, founder posts on professional profile sites, conference talks, funding announcements and press quotes', 'affected_decision': 'whether any statement can be recorded word for word with speaker, date and place', 'stop_condition': 'at least one dated, attributed excerpt per leader with saved passage, or documented absence after checking'}

Claims cited:

- claim 12: Secfix identifies Fabiola Munguia as co-founder and chief executive. (https://www.secfix.com/about-us)
- claim 13: Secfix identifies Grigory Emelianov as co-founder and technology leader. (https://www.secfix.com/about-us)
- claim 14: Secfix identifies Branko Džakula as co-founder and security leader. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- leaders-listed / company / item leader-fabiola-munguia
- leaders-listed / company / item leader-grigory-emelianov
- leaders-listed / company / item leader-branko-dzakula
