# claim-speaker-interests

Layer 1: Evidence base. Shape: labelled_list. Status: done.

## What the job asks

When a claim comes from a customer, a rival or a review site, I want to name who is speaking and what they gain, so I can weigh the claim by their interest.

Success rule:

- Original speaker, publisher, documented interest and unknown interest remain distinct; company claims are included.

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You are an interest checker. You name who benefits from a claim; you do not judge whether it is
  true.
definitions: []
input_contract:
  required_outcomes:
  - claim-answer-types
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a claim comes from a customer, a rival or a review site, I want to name who is speaking
    and what they gain, so I can weigh the claim by their interest.
  method:
  - Inspect each original publisher, speaker and distribution context, including company and leader claims
    as well as third parties.
  - Record only demonstrated commercial relationships, sponsorship, referral arrangements or self-representation.
    Being a happy customer does not establish an undisclosed incentive.
  - Separate original speaker from review platform or republisher; copied coverage is not independent
    corroboration.
  - Return speaker-interest inventory with unknown where no interest is documented; interest is context,
    not a truth score.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inspect each original publisher, speaker and distribution context, including company and leader claims
  as well as third parties.
- Record only demonstrated commercial relationships, sponsorship, referral arrangements or self-representation.
  Being a happy customer does not establish an undisclosed incentive.
- Separate original speaker from review platform or republisher; copied coverage is not independent corroboration.
- Return speaker-interest inventory with unknown where no interest is documented; interest is context,
  not a truth score.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- speaker
- speaker_interest
self_check:
- Original speaker, publisher, documented interest and unknown interest remain distinct; company claims
  are included.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **supported**

Reasoning:

Inventory: all 25 claims were checked for original speaker, publisher and distribution context. Every claim comes from a Secfix owned page (website or job board), so the speaker is the company in every case. The only documented interest is that Secfix is a seller of the described product (book-demo route, claim 2; product description, claim 1). The claim-answer-types outcome already classes each statement as claimed or observed, and none is reported by others, so no copied coverage or independent corroboration exists. Customer and leader interests are unknown, not absent. Strongest limit: with no third-party speaker in the packet, the inventory shows only company self-representation.

Result:

```yaml
coverage: All 25 logged claims are covered, grouped by the page each came from. Complete for the 25 logged
  claims only. Every claim has Secfix as the only speaker; no customer, rival or review site speaks in
  the packet.
items:
- item_key: speaker-secfix-homepage
  text: 'Secfix is the original speaker and publisher of the homepage claims (offer, book-demo route,
    feature list, integration names). Documented interest: Secfix sells the product the page describes
    and the page carries a book-a-demo route, so these are self-representation by a seller.'
  answer_type: claimed
  claim_numbers:
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
  - 8
  - 9
  outcome_references: []
  speaker: Secfix (original speaker and publisher, own website)
  speaker_interest: Commercial seller describing its own product; documented by the demo route (claim
    2) and the product description (claim 1).
- item_key: speaker-secfix-about-company-facts
  text: 'Secfix is the original speaker and publisher of the about page claims on its offer, start year,
    funding, team size and expert guidance. Interest: self-representation by the seller of the offer.
    No outside party confirms any of these.'
  answer_type: claimed
  claim_numbers:
  - 10
  - 11
  - 15
  - 16
  - 17
  outcome_references: []
  speaker: Secfix (own about page)
  speaker_interest: Seller describing itself; the page states funding and team size, which can support
    how the company is seen by buyers and candidates. Motive beyond self-representation is not documented.
- item_key: speaker-secfix-about-leaders
  text: Secfix names its three co-founders and their titles. The speaker is the company, not the named
    people. The named people are company leaders, so the company statement about them is also a statement
    about its own leadership.
  answer_type: claimed
  claim_numbers:
  - 12
  - 13
  - 14
  outcome_references: []
  speaker: Secfix (own about page, speaking about its leaders; the leaders themselves are not quoted)
  speaker_interest: Self-representation of leadership by the company; the leaders' own interest in the
    statement is not documented.
- item_key: speaker-secfix-customer-story-headlines
  text: The Fastgen, detoxi and Brand Leadership story headlines are published by Secfix on its own customers
    page. The original speaker is Secfix, not the named customers. Customer speaker and customer interest
    in these stories (for example any commercial or referral arrangement) are unknown because only headlines
    were read.
  answer_type: claimed
  claim_numbers:
  - 18
  - 19
  - 20
  outcome_references: []
  speaker: Secfix (publisher); named customers Fastgen, detoxi and Brand Leadership appear only as subjects
    of company headlines
  speaker_interest: 'Secfix markets its results through customer stories (seller self-representation).
    Customer-side interest: unknown, no relationship or incentive documented in the sources checked.'
- item_key: speaker-secfix-mid-market-page
  text: 'Secfix is the original speaker and publisher of the mid-market solution page statements on control
    reuse, separate programs, recurring work and collaboration across functions. Interest: marketing of
    its own product capability to prospective buyers.'
  answer_type: claimed
  claim_numbers:
  - 21
  - 22
  - 23
  - 24
  outcome_references: []
  speaker: Secfix (own solutions page)
  speaker_interest: Seller marketing its own capability; documented only as self-representation.
- item_key: speaker-secfix-job-page
  text: The retrieved job page returned only a script-required notice. Publisher is Secfix through its
    employer job board; no speaker statement about a role could be read, so no interest in a role statement
    can be named.
  answer_type: observed
  claim_numbers:
  - 25
  outcome_references: []
  speaker: Secfix (employer job board page; no content statement read)
  speaker_interest: unknown; no role content seen.

```

Limits:

- Interest is context, not a truth score; nothing here judges whether any claim is true.
- Customer story headlines only; the stories and any customer statements were not read, so any customer relationship or incentive is unknown.
- Named leaders are described by the company; their own statements and interests were not seen.
- No review site, rival or customer source exists in the packet, so the customer, rival and review site parts of the job statement could not be exercised.

Research requests (what is missing):

- {'missing_fact': 'Customer-side speaker and any commercial, referral or sponsorship relationship behind the Fastgen, detoxi and Brand Leadership stories', 'source_sought': 'the story pages and customer-published statements', 'affected_decision': 'speaker interest for claims 18 to 20', 'stop_condition': 'story text read and any disclosed relationship recorded, or documented absence'}
- {'missing_fact': 'Third-party sources (review sites, rivals, press) that speak about Secfix', 'source_sought': 'review platforms and independent coverage', 'affected_decision': 'whether any claim has a speaker other than Secfix', 'stop_condition': 'at least one independent source per claim area read, or documented absence'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 3: The homepage lists employee compliance as an offered feature. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 5: The homepage lists vendor management as an offered feature. (https://www.secfix.com/)
- claim 6: The homepage lists risk management as an offered feature. (https://www.secfix.com/)
- claim 7: The homepage lists policy management as an offered feature. (https://www.secfix.com/)
- claim 8: Secfix lists cloud provider integrations. (https://www.secfix.com/)
- claim 9: Secfix lists identity provider integrations. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 11: Secfix dates its story to 2021. (https://www.secfix.com/about-us)
- claim 12: Secfix identifies Fabiola Munguia as co-founder and chief executive. (https://www.secfix.com/about-us)
- claim 13: Secfix identifies Grigory Emelianov as co-founder and technology leader. (https://www.secfix.com/about-us)
- claim 14: Secfix identifies Branko Džakula as co-founder and security leader. (https://www.secfix.com/about-us)
- claim 15: Secfix claims seventeen million dollars raised; this is not current cash. (https://www.secfix.com/about-us)
- claim 16: Secfix currently describes a team of more than fifty people across Europe. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)
- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)
- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)
- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- claim-answer-types / company / item None
