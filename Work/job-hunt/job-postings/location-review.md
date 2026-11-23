# Location review of the 82 core roles (2026-11-11)

Earlier work set every core role to "India eligibility unknown" without reading the location text. This review read the posting text of each role and sorted it. Source: `current-postings.jsonl`, fields `location_status`, `location_evidence`, `location_next`. Nothing here rejects a role (DEC-207, DEC-220); it sets what to check next.

| Status | Count | Meaning |
| --- | --- | --- |
| india_remote_confirmed | 1 | Secfix, the active case |
| india_located | 4 | Role is in India: FirstOps (intern, Bengaluru, INR 20K a month), GoodSpace AI (senior, Noida), SriAI (Bengaluru), Techdome (link is dead, 404) |
| sponsor_stated | 3 | Hone and FlowGen Labs say they sponsor visas (San Francisco, on site) |
| no_sponsorship_stated | 4 | Parameter, True Talent, Kernel say no sponsorship; Kameleoon needs Canadian work rights |
| region_restricted_remote | 13 | Remote but tied to a region (US, UK, Canada, Poland, EU): not India-eligible unless an exception exists |
| remote_region_unstated | 4 | Remote with no country rule found: Mudita Studios, Fleetio, FastForward and Amplified |
| onsite_abroad_unknown_visa | 53 | On site or hybrid abroad, sponsorship not stated in the text |

## What to do with each group

1. **Build first, ask later** (DEC-223): Mudita Studios, Runware, Blackwall, Fleetio. No location question until a company responds to shared work. Plan in `outreach-questions-draft.md`.
2. **Lowest priority**: FastForward (asks 3 to 5 years, agency, client facing). Region-restricted remote roles with no exception.
3. **Sponsorship leads**: Hone and FlowGen. Next check is the experience ask and the salary against the visa floor. Not started because applications are deferred (DEC-221).
4. **India-located**: FirstOps is an internship and remains in title scope; the November 14 retained LinkedIn read says no longer accepting applications. It is a watch-only company until a new role is found. Techdome is dead unless a live link turns up.
5. **Grepsr** (Kathmandu): asks a bachelor degree or equivalent practical experience and the scope is automation work. Needs a work-permit and remote-exception check.
6. **Titles**: GTM Systems Engineer (Fleetio, Roboflow) and intern titles are in scope (DEC-222).

## Limits

- Region labels come from posting text; a posting that is silent may still allow India. "Unknown" stays unknown.
- Kubermatic and Techdome pages could not be fetched on November 11. A November 14 read found Kubermatic expired; its retained mirror restricts remote work to within four hours of Central European Time.
- Amplified and Mudita text is LinkedIn copy with similar-job noise, so their descriptions are weak.

## Blackwall location correction

The November 13 employer-board read places Blackwall in Remote - Europe, fully remote. The summary counts above follow the current posting records. Blackwall is region restricted; India eligibility needs an exception and is not established. The historical build-first list is an outreach sequence, not evidence of eligibility. Source: https://careers.blackwall.com/jobs/8688067-gtm-engineer. No contact is authorized.

## November 15 record correction

Counts above now follow corrected canonical records. Omnissa is remote within the United States, not an Atlanta onsite role. Kubermatic has a time-zone constraint and an expired employer page in retained November 14 evidence. Fleetio still states remote without a country rule for this role. No exception or hiring intent is inferred.
