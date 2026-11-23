# Company research gate (compulsory)

Compulsory gate. Every item must be passed, or listed as an exception with the reason, before Rahul is asked to review a company's research, problem brief or playbook.

**When:** A company is picked (company.yaml has picked true) and research, a problem brief or a playbook is about to be shown to Rahul.

**How to run it:** Work through every item in order. For each item write one line in Work/job-hunt/company-research/<company>/gate-report.yaml with the status (pass, fail, unknown or not applicable), the evidence path or link, and the date checked. A fail is fixed first. An unknown is written in the open questions. Never ask Rahul to review while any item is untouched. The review request lists the count of pass, fail and unknown, the exceptions, and at most three decisions that are Rahul's. If nothing is left for the assistant to do, the reply says plainly that the work is finished and waiting on Rahul.

Source of truth: `.claude/checklists/company-research-gate.yaml`. This copy is for reading. Version 3, 62 items.


## Before research starts

1. [ ] The company folder has company.yaml with picked true and a picked date, and opportunity.yaml with a verdict.
2. [ ] Company appeal, India remote eligibility, candidate readiness and application priority are four separate fields. No role is dropped for location alone (decisions 207 and 220). Unknown stays unknown.
3. [ ] The role title is in scope (GTM Engineer, Founding GTM Engineer, intern titles, GTM Systems Engineer; decisions 210 and 222). Head of GTM is out.
4. [ ] Pay is recorded with its source and tagged under 60k, inside 60k to 150k, or above 150k. A tag never rejects a role.
5. [ ] The posting was read on the employer's own board or application page, not only an aggregator. Link, date checked and a saved snapshot are recorded. Aggregator copies are marked unconfirmed.
6. [ ] Every other open role on the employer's board is listed, with a note on any that could fit or compete.
7. [ ] The application rules were read and the exact sentence quoted for each: channel, contact prohibition, repeat limit (for example once per 60 days), take-home length, whether AI help is allowed, interview stages, and any form fields. Unread parts are marked unknown, not assumed.
8. [ ] The location and overlap hours are converted to Rahul's time zone. Synchronous or asynchronous work is recorded from the role itself, not from another department.
9. [ ] Visa, work authorization and relocation are recorded as stated or unknown for non-remote roles.
10. [ ] Whether the role is still open is recorded from the live board with the date.

## Candidate readiness

11. [ ] Each requirement in the posting is mapped to evidence, gap or unknown: degree, graduation year, years of experience, startup experience, coding level, named tools, shipped work, live coding.
12. [ ] Only Rahul's confirmed answers and inspected evidence count as his qualifications. A target story is not a resume fact.
13. [ ] No generated artifact is described as something Rahul built or can explain until he has run it and changed it himself.
14. [ ] Unknowns about Rahul (for example degree) are listed as questions for him, not guessed.

## Research content

15. [ ] Product: described in plain words with a link on the company's own site.
16. [ ] Buyers and motion: user, buyer, stated benefit and unverified outcome are kept apart. Customer stories are read, not only founder posts. Company growth channels are not treated as prospect intent signals.
17. [ ] Stack: each tool is marked observed in the live posting, seen on an aggregator (unconfirmed), or unknown. No tool is stated as the company's stack without a primary source.
18. [ ] News and funding: every item has a date and a source. Any figure that appears in more than one source is compared; conflicting amounts, rounds or dates are listed and not silently picked.
19. [ ] People: name, exact title, start date and source link for each person, with an evidence tier from the human-truth document. A hiring manager guessed from a profile is labeled inference.
20. [ ] Contact rules: the posting's own rule about who may be contacted is quoted, and the plan never breaks it.
21. [ ] Social and content channels: each channel is marked active or dormant with the date of the latest visible post. Channels that could not be read are listed as not reviewed.
22. [ ] Culture: taken from the hiring team's own department. Engineering culture is not transferred to the go-to-market team.
23. [ ] Regulation or legal applicability to the company's buyers is left unassessed unless verified from a primary source.
24. [ ] Competitors and the company's position are named only with a source.

## Research models

25. [ ] The models were run first to decide what to read, and run again after the findings; the run log says what each model made the research read.
26. [ ] Every model cell carries an evidence type (company claim, customer quote, third party, observed, inference, unknown). A cell resting only on company claims is not rated high.
27. [ ] The research file has a Research models section with all five models from research-models.yaml (market problem map, decision making unit, competitor positioning, go-to-market motion map, assumption map and test), each with its sources.
28. [ ] Every cell in a model rests on a sourced fact with an evidence tier, or says unknown. No model invents a customer segment, competitor or role.
29. [ ] Ratings in the models (low, medium, high) are labeled hypothesis, each with its reason. None is stated as a fact about the company.
30. [ ] Competitors in the competitor positioning model each have a record of how they were found and an opened source page. A competitor that could not be opened stays in the table marked snippet only and is listed as an exception with the reason.
31. [ ] The assumption map names one chosen test with the expected result, what would show it is wrong, the competing explanation, and what a pass does not prove.
32. [ ] The problem hypothesis in the problem and build section traces back to a gap found in at least one model.

## Evidence discipline

33. [ ] Every claim has a source link, the date it was checked and an evidence tier.
34. [ ] Observations, company claims, unknowns and hypotheses are kept apart in the text.
35. [ ] Every hypothesis states the competing explanation, what would disprove it and the next test.
36. [ ] A claim that something is absent (no tool, no process, no signal) needs at least two logged search attempts, with the number recorded in the cell, otherwise it is written as not found.
37. [ ] Pages that could not be fetched, were truncated, or were noisy are listed as such. Retrieval is not review.
38. [ ] Numbers are recounted from the data, not copied from memory. Counts agree across every file that states them.
39. [ ] Company-history numbers are never used as requirements for the candidate.
40. [ ] Every link in the sources list was opened; dead links are removed or marked.
41. [ ] Nothing is stated as certain that rests on one aggregator snippet or one search result.

## Problem and build

42. [ ] The problem is written as a hypothesis with its basis (the posting wording, customer evidence) and with alternative explanations. It is never called a confirmed gap.
43. [ ] The test says what a pass proves and what it does not prove, and what would make it fail.
44. [ ] Synthetic data is labeled synthetic everywhere it appears. No private data, no company system, no paid tool (decision 212), no model or email call without Rahul's yes.
45. [ ] Who wrote each part is recorded: the assistant's work and Rahul's work are separate lines.
46. [ ] The build can be run from a clean copy with one command, its tests pass, and the output matches the written expectation.
47. [ ] Failure cases are tested: duplicate input, missing data, stale data, conflicting data, outage, restart.
48. [ ] Rahul has a way to understand it: a one-page walkthrough and one small change he can make and check.

## Outreach and sharing rules

49. [ ] Nothing is sent, posted or submitted. Everything that reaches a person is a draft for Rahul to send (draft only rule).
50. [ ] Build first, ask later (decision 223): no cold favour or eligibility question. Share work first.
51. [ ] The company's own contact rule overrides this plan. If the posting forbids contact, sharing is a public post only, with no message or tag to the team about the role.
52. [ ] Applications stay deferred until Rahul says otherwise (decision 221).

## Records and writing

53. [ ] The research file, problem brief and any playbook are saved under the company folder. A new playbook is a new version; old versions are kept.
54. [ ] The tracker row, workspace.yaml entries, HANDOFF.md (80 lines or fewer), the chat's state.yaml, and any new decision or parked idea are updated, using the records lock.
55. [ ] Live copy and log copy both exist for every changed file, with a placement line.
56. [ ] Every pipeline still passes check-pipeline, and the Codex sync check passes.
57. [ ] No em dashes and no abbreviations or codes in any file or message written for Rahul.
58. [ ] Claims about people carry an evidence tier. Writing meant to be published has not been run through any humanizer step unless Rahul asked.

## Handing over for review

59. [ ] gate-report.yaml exists and lists every item above with a status, evidence and date.
60. [ ] Every fail is fixed. Every unknown is in the open questions. Every exception has a reason.
61. [ ] The review request names exactly which files Rahul should read, in order, and at most three decisions that are his.
62. [ ] The reply states clearly whether the assistant is finished and waiting on Rahul, or what is still not done.
