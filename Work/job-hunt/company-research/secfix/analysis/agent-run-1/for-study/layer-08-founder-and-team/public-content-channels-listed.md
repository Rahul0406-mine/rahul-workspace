# public-content-channels-listed

Layer 8: Founder and team. Shape: labelled_list. Status: done.

## What the job asks

When I look for where the company and its leaders speak in public, I want to list each channel with address and last post, so I can know where to read what they say.

Success rule:

- each channel has address, owner and last post date

Reads: leaders-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list where the company and its leaders speak in public.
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
  question: When I look for where the company and its leaders speak in public, I want to list each channel
    with address and last post, so I can know where to read what they say.
  method:
  - Inventory company or named leader channels with exact address and ownership evidence.
  - Record most recent post actually checked and coverage period; no posts seen is not inactive forever.
  - Separate official ownership, personal commentary and third-party coverage.
  - Return channel inventory without inventing audience size or distribution effectiveness.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory company or named leader channels with exact address and ownership evidence.
- Record most recent post actually checked and coverage period; no posts seen is not inactive forever.
- Separate official ownership, personal commentary and third-party coverage.
- Return channel inventory without inventing audience size or distribution effectiveness.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- address
- owner
- last_post_date
self_check:
- each channel has address, owner and last post date
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **not enough evidence**

Reasoning:

Evidence: the leaders outcome names three co-founders with no profile addresses; the claims cover homepage, about, customers and mid-market pages and the role page, and none states a channel address. Test: each channel needs address, owner and last post date. No candidate channel exists in the inputs, so the list is empty. This is not a finding that no channels exist; the research log says this was a direct-source pilot, not a completed research run, so channel discovery was never attempted. The empty list means not found in the inputs, not none after search. The extra fields address, owner and last_post_date are therefore null.

Result:

```yaml
coverage: Incomplete. No public content channel address (social profile, blog, newsletter, podcast, video
  channel) appears in the 25 logged claims or in the leaders outcome. Four company pages were read in
  the direct-source pilot but none produced a channel claim. No channel search was run.
items: []
address: null
owner: null
last_post_date: null

```

Limits:

- Empty because the inputs hold no channel evidence, not because channels were checked and found absent.
- No company or founder channel was opened; last post dates are unknown for all.
- The research log shows no channel search; it is a diagnostic pilot of five direct page reads plus one failed pricing read.
- No audience size or distribution effectiveness is assessed.

Research requests (what is missing):

- {'missing_fact': "Official company channels and each named co-founder's public channels, with address, owner and most recent post date", 'source_sought': 'footer and social links on the Secfix website, company and founder profile pages on professional networks and social sites, company blog, newsletter, video channel, third-party coverage', 'affected_decision': 'whether any channel can be listed for reading what the company and its leaders say publicly', 'stop_condition': 'address, owner and latest post date recorded per channel, or documented absence after the company site footer and a search for each of the three named leaders'}
