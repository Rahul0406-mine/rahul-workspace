# customer-relationships-described

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When candidate customer interactions are documented, I want to inventory supported relationship types, so I can compare how each customer group is served.

Success rule:

- One relationship inventory per candidate segment; all supported types retained; no inferred cost or stickiness.

Reads: customer-segments-named

## The fixed prompt (what the worker was told)

```yaml
role: You inventory the relationship types supported for one candidate segment, using the types in the
  definitions sheet.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - customer-segments-named
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When candidate customer interactions are documented, I want to inventory supported relationship
    types, so I can compare how each customer group is served.
  method:
  - For candidate segment [item], inventory evidenced interactions before, during and after purchase.
  - Map each interaction to the six relationship types in the definition; several types may coexist at
    different stages.
  - Record stage, source and claimed or observed scope for each type. Do not choose a lower-cost type
    to break a tie.
  - Return the supported relationship inventory; neither actual servicing cost nor retention follows from
    a label alone.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], inventory evidenced interactions before, during and after purchase.
- Map each interaction to the six relationship types in the definition; several types may coexist at different
  stages.
- Record stage, source and claimed or observed scope for each type. Do not choose a lower-cost type to
  break a tie.
- Return the supported relationship inventory; neither actual servicing cost nor retention follows from
  a label alone.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- relationship_type
- stage
- candidate_segment
self_check:
- One relationship inventory per candidate segment; all supported types retained; no inferred cost or
  stickiness.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: label-mid-market

Status: **partial**

Reasoning:

The upstream segment record says label-mid-market is a source label only; the page text read does not say who counts as mid-market. Interactions were therefore inventoried from claims on the mid-market page (21 to 24) and from company-wide claims (1, 2, 10, 17), the latter kept but marked as not bound to the segment. Types were mapped to the six named types. Self-service is inferred from marketed platform operation; personal assistance and dedicated personal assistance rest on company-wide claims; the other three types have no evidence. No servicing cost or stickiness is inferred. Strongest limit - segment binding is missing.

Result:

```yaml
coverage: Six relationship types checked for candidate segment label-mid-market. The segment is a source
  label only; no claim ties an interaction to a mid-market customer. Company-wide statements are kept
  but marked as not bound to this segment. One type is inferred from mid-market page content, two are
  company-wide claims, three are not shown.
items:
- item_key: relationship-personal-assistance
  relationship_type: personal assistance
  stage: before purchase
  candidate_segment: label-mid-market
  text: Company-wide, not shown to apply to this segment. Secfix homepage exposes a book-demo route; presence
    of the words is observed, and whether a person responds was not tested. Whether mid-market visitors
    use it is not evidenced.
  answer_type: observed
  claim_numbers:
  - 2
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30
- item_key: relationship-dedicated-personal-assistance
  relationship_type: dedicated personal assistance
  stage: during and after purchase
  candidate_segment: label-mid-market
  text: Company-wide, not shown to apply to this segment. Secfix claims it pairs software with dedicated
    experts and a CISO team, and that experts guide customers from kickoff to certificate. These are Secfix
    assertions; delivery was not inspected, and no claim links them to the mid-market page.
  answer_type: claimed
  claim_numbers:
  - 1
  - 10
  - 17
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30
- item_key: relationship-self-service
  relationship_type: self-service
  stage: during purchase and use
  candidate_segment: label-mid-market
  text: Inferred. The mid-market page markets running every framework from one control set, separate programs
    per unit and recurring work that is scheduled, assigned and tracked, which describes customers operating
    the platform themselves. Premises are claims 21 to 23 as marketing wording; the rule is that product
    operation by customer staff counts as self-service. Whether tooling is used without staff help is
    not stated.
  answer_type: inferred
  claim_numbers:
  - 21
  - 22
  - 23
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30
- item_key: relationship-automated-services
  relationship_type: automated services
  stage: not determined
  candidate_segment: label-mid-market
  text: Not shown for this segment. The packet has no evidence of personalised automated interactions
    tied to the mid-market label. Feature names on the homepage are not segment evidence.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30
- item_key: relationship-communities
  relationship_type: communities
  stage: not determined
  candidate_segment: label-mid-market
  text: Not shown. No community, forum or user group is evidenced in the packet.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30
- item_key: relationship-co-creation
  relationship_type: co-creation
  stage: not determined
  candidate_segment: label-mid-market
  text: Not shown. No customer co-creation activity is evidenced in the packet.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30

```

Limits:

- The segment is a label from the page address; relationships cannot be tied to a defined customer group.
- Company-wide claims (1, 2, 10, 17) are not shown to apply to mid-market customers.
- All evidence is Secfix wording; no interaction was observed or tested.
- Servicing cost, retention and stickiness are not inferred.
- Not-shown types cite the upstream segment record as coverage, not as a positive claim.

Research requests (what is missing):

- {'missing_fact': 'Who Secfix defines as mid-market, and how mid-market customers are served before, during and after purchase', 'source_sought': 'Secfix mid-market page text beyond the saved passages, onboarding and support pages, customer story bodies', 'affected_decision': 'whether the company-wide assistance claims apply to this segment', 'stop_condition': 'definition and service description read, or documented absence on the pages checked'}
- {'missing_fact': 'Any community, co-creation or automated service offering', 'source_sought': 'Secfix site pages, community or events pages, product documentation', 'affected_decision': 'whether communities, co-creation or automated services belong in the inventory', 'stop_condition': 'one source per type, or documented absence on the pages checked'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item label-mid-market

## Outcome for: usecase-mid-market-one-control-set

Status: **partial**

Reasoning:

Test: map evidenced interactions to the six relationship types, with stage and source. Claims 1, 10 and 17 give the company wording for expert support (dedicated personal assistance, personal assistance); claims 1 and 4 give automated services; claim 2 gives a demo route (inferred only). All are company assertions at company level. The segment itself (claim 21, run the frameworks from one control set) is a capability wording and names no interaction, so nothing here is segment-specific. Self-service, communities and co-creation have no evidence, so they are not listed; absence of evidence is not proof they do not exist. Status is partial because segment-specific interaction evidence is missing.

Result:

```yaml
coverage: Checked all 25 claims in the packet. No claim describes an interaction specific to this candidate
  segment; claim 21 is a product capability wording, not an interaction. The items below are company-level
  claims that may apply to the segment, but the sources do not tie them to it. Servicing cost and stickiness
  are not inferred.
items:
- item_key: rel-dedicated-experts-company-level
  text: Secfix claims its automation is paired with dedicated experts, and describes itself as a platform
    and a CISO team in one. Mapped to dedicated personal assistance on the company wording "dedicated";
    whether experts are assigned to an individual customer, and whether this applies to this segment,
    is not stated.
  answer_type: claimed
  claim_numbers:
  - 1
  - 10
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30
  relationship_type: dedicated personal assistance
  stage: not stated
  candidate_segment: usecase-mid-market-one-control-set
- item_key: rel-guided-kickoff-to-certificate-company-level
  text: Secfix claims experts guide the customer from kickoff to certificate. Mapped to personal assistance.
    Company-level claim; the sources do not say it covers this segment.
  answer_type: claimed
  claim_numbers:
  - 17
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30
  relationship_type: personal assistance
  stage: during purchase and delivery (kickoff to certificate, as worded by the company)
  candidate_segment: usecase-mid-market-one-control-set
- item_key: rel-automated-platform-company-level
  text: Secfix claims it automates ISO 27001, NIS2, GDPR and more, and lists an automated checklist as
    a feature. Mapped to automated services. Company-level claim; whether it applies to this segment is
    not stated.
  answer_type: claimed
  claim_numbers:
  - 1
  - 4
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30
  relationship_type: automated services
  stage: not stated (during or after purchase)
  candidate_segment: usecase-mid-market-one-control-set
- item_key: rel-demo-route-company-level
  text: 'The homepage exposes a Book a demo route. Mapped to personal assistance as an inference only:
    the route exists, but the source does not say a person runs the demo.'
  answer_type: inferred
  claim_numbers:
  - 2
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30
  relationship_type: personal assistance
  stage: before purchase
  candidate_segment: usecase-mid-market-one-control-set

```

Limits:

- Every item is a Secfix assertion read from its own website; none is observed or reported by others.
- Company-level claims are listed because the packet has no segment-specific interaction claim; the sources do not confirm they apply to this segment.
- Self-service use of the platform, communities and co-creation are not evidenced either way.
- Pricing page was inaccessible, so how the relationship is paid for is unknown; no servicing cost or stickiness is inferred.
- The mid-market label is not defined by the page text read, so the segment boundary is unresolved.

Research requests (what is missing):

- {'missing_fact': 'Which interactions (expert assignment, onboarding, support, self-service, community) Secfix offers to this use case before, during and after purchase', 'source_sought': 'Secfix mid-market page text beyond the saved passages, help or documentation pages, customer-side accounts', 'affected_decision': 'whether the company-level relationship types apply to this segment, and whether other types exist', 'stop_condition': 'segment-specific interaction wording read, or documented absence on the pages checked'}
- {'missing_fact': 'Whether the demo is run by a person and who the dedicated experts are assigned to', 'source_sought': 'demo booking flow and expert team descriptions', 'affected_decision': 'whether the personal assistance and dedicated personal assistance mappings hold', 'stop_condition': 'wording read, or documented absence'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-one-control-set

## Outcome for: usecase-mid-market-group-programs

Status: **partial**

Reasoning:

Test: map evidenced interactions to the six relationship types, with stage and source. Claims 1, 10 and 17 give the company wording for expert support (dedicated personal assistance, personal assistance); claims 1 and 4 give automated services; claim 2 gives a demo route (inferred only). All are company assertions at company level. The segment itself (claim 22, a distinct compliance program per subsidiary, product or business unit) is a capability wording and names no interaction, so nothing here is segment-specific. Self-service, communities and co-creation have no evidence, so they are not listed; absence of evidence is not proof they do not exist. Status is partial because segment-specific interaction evidence is missing.

Result:

```yaml
coverage: Checked all 25 claims in the packet. No claim describes an interaction specific to this candidate
  segment; claim 22 is a product capability wording, not an interaction. The items below are company-level
  claims that may apply to the segment, but the sources do not tie them to it. Servicing cost and stickiness
  are not inferred.
items:
- item_key: rel-dedicated-experts-company-level
  text: Secfix claims its automation is paired with dedicated experts, and describes itself as a platform
    and a CISO team in one. Mapped to dedicated personal assistance on the company wording "dedicated";
    whether experts are assigned to an individual customer, and whether this applies to this segment,
    is not stated.
  answer_type: claimed
  claim_numbers:
  - 1
  - 10
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30
  relationship_type: dedicated personal assistance
  stage: not stated
  candidate_segment: usecase-mid-market-group-programs
- item_key: rel-guided-kickoff-to-certificate-company-level
  text: Secfix claims experts guide the customer from kickoff to certificate. Mapped to personal assistance.
    Company-level claim; the sources do not say it covers this segment.
  answer_type: claimed
  claim_numbers:
  - 17
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30
  relationship_type: personal assistance
  stage: during purchase and delivery (kickoff to certificate, as worded by the company)
  candidate_segment: usecase-mid-market-group-programs
- item_key: rel-automated-platform-company-level
  text: Secfix claims it automates ISO 27001, NIS2, GDPR and more, and lists an automated checklist as
    a feature. Mapped to automated services. Company-level claim; whether it applies to this segment is
    not stated.
  answer_type: claimed
  claim_numbers:
  - 1
  - 4
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30
  relationship_type: automated services
  stage: not stated (during or after purchase)
  candidate_segment: usecase-mid-market-group-programs
- item_key: rel-demo-route-company-level
  text: 'The homepage exposes a Book a demo route. Mapped to personal assistance as an inference only:
    the route exists, but the source does not say a person runs the demo.'
  answer_type: inferred
  claim_numbers:
  - 2
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30
  relationship_type: personal assistance
  stage: before purchase
  candidate_segment: usecase-mid-market-group-programs

```

Limits:

- Every item is a Secfix assertion read from its own website; none is observed or reported by others.
- Company-level claims are listed because the packet has no segment-specific interaction claim; the sources do not confirm they apply to this segment.
- Self-service use of the platform, communities and co-creation are not evidenced either way.
- Pricing page was inaccessible, so how the relationship is paid for is unknown; no servicing cost or stickiness is inferred.
- The buyer role and the mid-market boundary for this use case are unresolved.

Research requests (what is missing):

- {'missing_fact': 'Which interactions (expert assignment, onboarding, support, self-service, community) Secfix offers to organisations running several group programs, before, during and after purchase', 'source_sought': 'Secfix mid-market page text beyond the saved passages, help or documentation pages, customer-side accounts', 'affected_decision': 'whether the company-level relationship types apply to this segment, and whether other types exist', 'stop_condition': 'segment-specific interaction wording read, or documented absence on the pages checked'}
- {'missing_fact': 'Whether the demo is run by a person and who the dedicated experts are assigned to', 'source_sought': 'demo booking flow and expert team descriptions', 'affected_decision': 'whether the personal assistance and dedicated personal assistance mappings hold', 'stop_condition': 'wording read, or documented absence'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-group-programs

## Outcome for: usecase-mid-market-recurring-work

Status: **partial**

Reasoning:

Test: map evidenced interactions to the six relationship types, with stage and source. Claim 23 (recurring work scheduled, assigned, tracked) is the only segment-specific wording; it is mapped to automated services by inference only, premise: it describes platform workflow; rule: workflow tooling falls under automated services when the wording does not name a person. Claims 1, 10 and 17 give company wording for expert support; claims 1 and 4 give automated services; claim 2 gives a demo route (inferred only). Self-service, communities and co-creation have no evidence, so they are not listed; absence of evidence is not proof they do not exist. Status is partial because only one segment-specific item exists and it is inferred.

Result:

```yaml
coverage: Checked all 25 claims in the packet. One claim (23) describes a segment-specific recurring workflow
  that can be mapped to a relationship type by inference. The other items are company-level claims that
  may apply to the segment, but the sources do not tie them to it. Servicing cost and stickiness are not
  inferred.
items:
- item_key: rel-recurring-work-tracking
  text: 'Secfix markets that recurring work is scheduled, assigned and tracked. Mapped to automated services
    as an inference: the wording describes platform workflow, but does not say whether it is automated,
    self-served by the customer or supported by staff.'
  answer_type: inferred
  claim_numbers:
  - 23
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
  relationship_type: automated services
  stage: after purchase (ongoing use, inferred from the word recurring)
  candidate_segment: usecase-mid-market-recurring-work
- item_key: rel-dedicated-experts-company-level
  text: Secfix claims its automation is paired with dedicated experts, and describes itself as a platform
    and a CISO team in one. Mapped to dedicated personal assistance on the company wording "dedicated";
    whether experts are assigned to an individual customer, and whether this applies to this segment,
    is not stated.
  answer_type: claimed
  claim_numbers:
  - 1
  - 10
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
  relationship_type: dedicated personal assistance
  stage: not stated
  candidate_segment: usecase-mid-market-recurring-work
- item_key: rel-guided-kickoff-to-certificate-company-level
  text: Secfix claims experts guide the customer from kickoff to certificate. Mapped to personal assistance.
    Company-level claim; the sources do not say it covers this segment or ongoing work after certificate.
  answer_type: claimed
  claim_numbers:
  - 17
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
  relationship_type: personal assistance
  stage: during purchase and delivery (kickoff to certificate, as worded by the company)
  candidate_segment: usecase-mid-market-recurring-work
- item_key: rel-automated-platform-company-level
  text: Secfix claims it automates ISO 27001, NIS2, GDPR and more, and lists an automated checklist as
    a feature. Mapped to automated services. Company-level claim; whether it applies to this segment is
    not stated.
  answer_type: claimed
  claim_numbers:
  - 1
  - 4
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
  relationship_type: automated services
  stage: not stated (during or after purchase)
  candidate_segment: usecase-mid-market-recurring-work
- item_key: rel-demo-route-company-level
  text: 'The homepage exposes a Book a demo route. Mapped to personal assistance as an inference only:
    the route exists, but the source does not say a person runs the demo.'
  answer_type: inferred
  claim_numbers:
  - 2
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
  relationship_type: personal assistance
  stage: before purchase
  candidate_segment: usecase-mid-market-recurring-work

```

Limits:

- Every item is a Secfix assertion read from its own website; none is observed or reported by others.
- The segment-specific mapping is an inference from marketing wording; it does not show who performs the scheduling or tracking.
- Company-level claims are listed because the sources do not tie them to this segment; applicability is unconfirmed, including for the time after certificate.
- Self-service use, communities and co-creation are not evidenced either way.
- Pricing page was inaccessible; no servicing cost or stickiness is inferred.

Research requests (what is missing):

- {'missing_fact': 'Which interactions (expert check-ins, support, reminders, self-service) Secfix offers for ongoing recurring work after certification', 'source_sought': 'Secfix mid-market page text beyond the saved passages, help or documentation pages, customer-side accounts', 'affected_decision': 'whether recurring work is served by automated services, personal assistance or both', 'stop_condition': 'segment-specific interaction wording read, or documented absence on the pages checked'}
- {'missing_fact': 'Whether the demo is run by a person and who the dedicated experts are assigned to', 'source_sought': 'demo booking flow and expert team descriptions', 'affected_decision': 'whether the personal assistance and dedicated personal assistance mappings hold', 'stop_condition': 'wording read, or documented absence'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-recurring-work

## Outcome for: usecase-fastgen-enterprise-sales

Status: **partial**

Reasoning:

Test: map evidenced interactions to the six relationship types, with stage and source. Claim 18 is a company-published headline that links Fastgen, certification in two months and enterprise sales; it names an outcome and no interaction, so it supports no relationship type by itself. Claims 1, 10 and 17 give company wording for expert support; claims 1 and 4 give automated services; claim 2 gives a demo route (inferred only). All are company assertions. Self-service, communities and co-creation have no evidence, so they are not listed; absence of evidence is not proof they do not exist. Status is partial because the story text was not read and no segment-specific interaction is documented.

Result:

```yaml
coverage: Checked all 25 claims in the packet. The only segment-specific source is a story headline (claim
  18); the story text was not read, so no interaction with this customer is documented. The items below
  are company-level claims that may apply to the segment, but the sources do not tie them to it. Servicing
  cost and stickiness are not inferred.
items:
- item_key: rel-dedicated-experts-company-level
  text: Secfix claims its automation is paired with dedicated experts, and describes itself as a platform
    and a CISO team in one. Mapped to dedicated personal assistance on the company wording "dedicated";
    whether experts are assigned to an individual customer, and whether this applies to this segment,
    is not stated.
  answer_type: claimed
  claim_numbers:
  - 1
  - 10
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30
  relationship_type: dedicated personal assistance
  stage: not stated
  candidate_segment: usecase-fastgen-enterprise-sales
- item_key: rel-guided-kickoff-to-certificate-company-level
  text: Secfix claims experts guide the customer from kickoff to certificate. Mapped to personal assistance.
    Company-level claim; the headline claim 18 (certification in two months) names an outcome, not the
    guidance given, so the link to this segment is not established.
  answer_type: claimed
  claim_numbers:
  - 17
  - 18
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30
  relationship_type: personal assistance
  stage: during purchase and delivery (kickoff to certificate, as worded by the company)
  candidate_segment: usecase-fastgen-enterprise-sales
- item_key: rel-automated-platform-company-level
  text: Secfix claims it automates ISO 27001, NIS2, GDPR and more, and lists an automated checklist as
    a feature. Mapped to automated services. Company-level claim; whether it applies to this segment is
    not stated.
  answer_type: claimed
  claim_numbers:
  - 1
  - 4
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30
  relationship_type: automated services
  stage: not stated (during or after purchase)
  candidate_segment: usecase-fastgen-enterprise-sales
- item_key: rel-demo-route-company-level
  text: 'The homepage exposes a Book a demo route. Mapped to personal assistance as an inference only:
    the route exists, but the source does not say a person runs the demo.'
  answer_type: inferred
  claim_numbers:
  - 2
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30
  relationship_type: personal assistance
  stage: before purchase
  candidate_segment: usecase-fastgen-enterprise-sales

```

Limits:

- Every item is a Secfix assertion read from its own website; none is observed or reported by others.
- The Fastgen story rests on a headline only; the claimed two months is a company assertion and says nothing about how Fastgen was served.
- Company-level claims are listed because the sources do not tie them to this customer; applicability is unconfirmed.
- Self-service use, communities and co-creation are not evidenced either way.
- Pricing page was inaccessible; no servicing cost or stickiness is inferred.

Research requests (what is missing):

- {'missing_fact': 'Full Fastgen story text, showing which interactions (expert guidance, support, tooling) Fastgen received before, during and after purchase', 'source_sought': 'the Fastgen story page and any customer-side statement', 'affected_decision': 'which relationship types are documented for this use case', 'stop_condition': 'story text read, or documented absence'}
- {'missing_fact': 'Whether the demo is run by a person and who the dedicated experts are assigned to', 'source_sought': 'demo booking flow and expert team descriptions', 'affected_decision': 'whether the personal assistance and dedicated personal assistance mappings hold', 'stop_condition': 'wording read, or documented absence'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-fastgen-enterprise-sales

## Outcome for: usecase-detoxi-partnerships

Status: **partial**

Reasoning:

The selected candidate is the detoxi partnerships use case, bound by the customer-segments-named outcome (headline only, customer role unresolved). Claims 1, 10 and 17 describe expert support and claims 1 and 4 describe automation, all as Secfix assertions about the offer in general. Mapping to the definition sheet gives dedicated personal assistance and automated services. Claim 2 (book a demo) shows a route but not what kind of interaction follows, so no before-purchase relationship type is listed. No lower-cost type was chosen; no cost or stickiness is inferred.

Result:

```yaml
coverage: 'Two relationship types are supported, both only by company-wide Secfix wording. No claim documents
  an interaction with detoxi itself: claim 19 is a story headline and the story text was not read. Self-service,
  communities, co-creation and plain personal assistance are not evidenced.'
items:
- item_key: relationship-detoxi-dedicated-personal-assistance
  text: Dedicated personal assistance, claimed. Secfix says it pairs its automation with dedicated experts
    and guides customers from kickoff to certificate. This is company-wide wording, not shown for detoxi
    specifically. The detoxi headline (claim 19) only places detoxi as a customer who got certification.
  answer_type: claimed
  claim_numbers:
  - 1
  - 10
  - 17
  - 19
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-detoxi-partnerships
    study_version: secfix-pilot-2026-11-30
  relationship_type: dedicated personal assistance
  stage: after purchase, from kickoff to certificate
  candidate_segment: usecase-detoxi-partnerships
- item_key: relationship-detoxi-automated-services
  text: Automated services, claimed. Secfix says it automates ISO 27001, NIS2 and GDPR work and lists
    an automated checklist as a feature. This is company-wide wording, not shown for detoxi specifically.
  answer_type: claimed
  claim_numbers:
  - 1
  - 4
  - 19
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-detoxi-partnerships
    study_version: secfix-pilot-2026-11-30
  relationship_type: automated services
  stage: after purchase, during product use
  candidate_segment: usecase-detoxi-partnerships

```

Limits:

- Every item rests on Secfix wording about its offer in general; no claim ties these relationships to detoxi.
- The detoxi story text was not read, so no interaction with detoxi is documented before, during or after purchase.
- A relationship label does not show servicing cost or retention.
- Pricing page inaccessible, so purchase stage interactions beyond the demo route are unknown.

Research requests (what is missing):

- {'missing_fact': 'Interactions between Secfix and detoxi before, during and after purchase', 'source_sought': 'the detoxi story page and any detoxi-side statement', 'affected_decision': 'whether the two company-wide relationship types apply to this candidate and at which stages', 'stop_condition': 'story text read, or documented absence'}
- {'missing_fact': 'What happens after a book-a-demo request and whether a self-service route exists', 'source_sought': 'rendered pricing and demo pages', 'affected_decision': 'whether a before-purchase personal assistance or self-service type can be listed', 'stop_condition': 'page read, or documented failed retrieval'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-detoxi-partnerships

## Outcome for: usecase-brand-leadership-questionnaires

Status: **partial**

Reasoning:

The selected candidate is the Brand Leadership questionnaires use case, bound by the customer-segments-named outcome (headline only, customer role unresolved). Claims 1, 10 and 17 describe expert support and claims 1 and 4 describe automation, all as Secfix assertions about the offer in general. Mapping to the definition sheet gives dedicated personal assistance and automated services. Claim 2 (book a demo) shows a route but not what kind of interaction follows, so no before-purchase relationship type is listed. No lower-cost type was chosen; no cost or stickiness is inferred. The headline claim of over 50 percent less questionnaire time is a company assertion and is not used as evidence of a relationship.

Result:

```yaml
coverage: 'Two relationship types are supported, both only by company-wide Secfix wording. No claim documents
  an interaction with Brand Leadership itself: claim 20 is a story headline and the story text was not
  read. Self-service, communities, co-creation and plain personal assistance are not evidenced.'
items:
- item_key: relationship-brand-leadership-dedicated-personal-assistance
  text: Dedicated personal assistance, claimed. Secfix says it pairs its automation with dedicated experts
    and guides customers from kickoff to certificate. This is company-wide wording, not shown for Brand
    Leadership specifically. The Brand Leadership headline (claim 20) only places it as a customer with
    a claimed questionnaire time reduction.
  answer_type: claimed
  claim_numbers:
  - 1
  - 10
  - 17
  - 20
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-brand-leadership-questionnaires
    study_version: secfix-pilot-2026-11-30
  relationship_type: dedicated personal assistance
  stage: after purchase, from kickoff to certificate
  candidate_segment: usecase-brand-leadership-questionnaires
- item_key: relationship-brand-leadership-automated-services
  text: Automated services, claimed. Secfix says it automates ISO 27001, NIS2 and GDPR work and lists
    an automated checklist as a feature. This is company-wide wording, not shown for Brand Leadership
    specifically.
  answer_type: claimed
  claim_numbers:
  - 1
  - 4
  - 20
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-brand-leadership-questionnaires
    study_version: secfix-pilot-2026-11-30
  relationship_type: automated services
  stage: after purchase, during product use
  candidate_segment: usecase-brand-leadership-questionnaires

```

Limits:

- Every item rests on Secfix wording about its offer in general; no claim ties these relationships to Brand Leadership.
- The Brand Leadership story text was not read, so no interaction with Brand Leadership is documented before, during or after purchase.
- A relationship label does not show servicing cost or retention.
- Pricing page inaccessible, so purchase stage interactions beyond the demo route are unknown.

Research requests (what is missing):

- {'missing_fact': 'Interactions between Secfix and Brand Leadership before, during and after purchase', 'source_sought': 'the Brand Leadership story page and any customer-side statement', 'affected_decision': 'whether the two company-wide relationship types apply to this candidate and at which stages', 'stop_condition': 'story text read, or documented absence'}
- {'missing_fact': 'What happens after a book-a-demo request and whether a self-service route exists', 'source_sought': 'rendered pricing and demo pages', 'affected_decision': 'whether a before-purchase personal assistance or self-service type can be listed', 'stop_condition': 'page read, or documented failed retrieval'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-brand-leadership-questionnaires

## Rejected attempts

- usecase-detoxi-partnerships: FAIL: ('customer-relationships-described', 'usecase-detoxi-partnerships'): missing claim_numbers; FAIL: ('customer-relationships-described', 'usecase-detoxi-partnerships'): missing outcome_references
- usecase-brand-leadership-questionnaires: FAIL: ('customer-relationships-described', 'usecase-brand-leadership-questionnaires'): missing claim_numbers; FAIL: ('customer-relationships-described', 'usecase-brand-leadership-questionnaires'): missing outcome_references
