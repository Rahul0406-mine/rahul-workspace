# revenue-streams-listed

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When I read the company's pricing and product pages, I want to list every way it earns money, so I can tell what customers actually pay for.

Success rule:

- each stream names who pays and for what
- a stream seen only in a competitor's description is not listed

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You list the ways the company earns money, as it shows them.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - claim-answer-types
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I read the company's pricing and product pages, I want to list every way it earns money,
    so I can tell what customers actually pay for.
  method:
  - Identify each evidenced payer and the product, right, usage or service paid for.
  - Separate one-time transactions from ongoing payments, keeping multiple business models or platform
    sides distinct.
  - Classify by the stream types in the definition; a possible monetization route without a charging claim
    remains a hypothesis.
  - Do not infer current revenue, customer counts or commercial success from a pricing page alone.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Identify each evidenced payer and the product, right, usage or service paid for.
- Separate one-time transactions from ongoing payments, keeping multiple business models or platform sides
  distinct.
- Classify by the stream types in the definition; a possible monetization route without a charging claim
  remains a hypothesis.
- Do not infer current revenue, customer counts or commercial success from a pricing page alone.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- who_pays
- pays_for
- stream_type
self_check:
- each stream names who pays and for what
- a stream seen only in a competitor's description is not listed
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **not enough evidence**

Reasoning:

Test: a revenue stream needs an evidenced payer and a charging claim for a product, usage or service. Claim 2 shows a book-a-demo route, which is a way to start a sales conversation and not a charge. Claims 3 to 9 list features and integrations without any price or billing wording. Claims 1, 10 and 17 describe the offer (software plus experts) but give no fee. Claim 25 is a script shell with no role content. A subscription, service fee or certification fee is plausible for software with expert support, but that would be a hypothesis with no charging claim behind it, so it is not listed. No competitor description was used. The result fields who_pays, pays_for and stream_type are null because the list has no items.

Result:

```yaml
coverage: 'Checked all 25 logged claims for a statement of what a payer is charged for. None found. The
  pricing page was inaccessible (research log: retrieval inaccessible, web retrieval failed), so absence
  of a price here is not evidence of contact-sales pricing or of any pricing model. List is incomplete,
  not confirmed empty.'
items: []
who_pays: null
pays_for: null
stream_type: null

```

Limits:

- Pricing page was inaccessible; the entire pricing slot is unread.
- Features and the expert offer are described but never priced in the logged claims.
- No current revenue, customer count or commercial success is inferred.
- Empty list means unsearched pricing evidence, not that Secfix has no revenue stream.

Research requests (what is missing):

- {'missing_fact': 'How Secfix charges: plan names, billing basis, any price, or an explicit contact-sales statement', 'source_sought': 'rendered Secfix pricing page, or archived copy, or third-party pricing listing; also any statement on whether expert support is included or billed separately', 'affected_decision': 'whether any revenue stream (who pays, for what, stream type) can be listed', 'stop_condition': 'pricing text read, or contact-sales wording read, or documented that no pricing is public'}

Claims cited:

- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- claim-answer-types / company / item claim-2
- claim-answer-types / company / item None

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot; FAIL: ('revenue-streams-listed', 'company'): declared job field missing who_pays; FAIL: ('revenue-streams-listed', 'company'): declared job field missing pays_for; FAIL: ('revenue-streams-listed', 'company'): declared job f
