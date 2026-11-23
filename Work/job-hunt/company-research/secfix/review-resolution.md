# Secfix: review resolution on test design

This addendum completes research-corrections.md. These are proposed tests, not executed experiments or verified facts about Secfix.

## Commercial need

Question: does repeated account identity or ownership work create a meaningful operating burden?

Evidence needed: an authorized operator's permitted workflow example, frequency of the issue, work required and consequence. Public posting establishes relevance, not burden. Neither software success nor agreement with one routing decision establishes commercial need. No such operating evidence has been collected. The recorded contact restriction remains controlling; no contact is authorized.

## Policy usefulness

Question: given eligible accounts and an explicit review objective, is prioritizing a security request a useful rule?

Before any future test, define eligibility, review capacity, account ownership and the objective with an authorized operator. Have the operator rank permitted anonymized examples without seeing the demonstration ranking. Compare disagreements, especially explicit requests from unsuitable accounts and strong-fit accounts with indirect evidence. Agreement is a diagnostic, not proof of impact. A serious eligibility or ownership violation rejects the policy; unexplained ranking disagreements require revision before deployment. A policy that agrees with the operator still needs outcome evidence before any claim of benefit.

The existing fixture's explicit-request-first rule remains a demonstration convention. No claim is made that it is the correct Secfix policy.

## Technical correctness

Question: does the implementation follow the frozen demonstration policy and recover safely?

Existing synthetic tests address duplicate events, stale or conflicting evidence and retry behavior. If a programmed rule is followed but judged commercially unhelpful, that is a policy failure, not necessarily a software failure. Changing the policy requires new expected decisions; it does not retroactively validate old rankings.

No new tests were run in this interpretation pass. See existing problem-brief.md and demonstration/README.md for previously recorded test scope.
