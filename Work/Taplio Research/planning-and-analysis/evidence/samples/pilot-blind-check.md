# Pilot blind check: 20 posts coded twice

Date: 2026-12-06. Codebook version 1. First pass by worker 1 (who had read the posts and the surrounding material); second pass by a separate subagent that saw only the 20 post texts and the codebook, with the first labels hidden. Labels per post: `evidence/coded/codebook-v2/pilot-codes.jsonl`. No passing percentage is set; this check decides what the codebook must change.

## Agreement per category (posts out of 20 where both passes gave the same label)

| Category | Agree | Disagree | Where it split |
| --- | --- | --- | --- |
| Author type | 14 | 6 | posts 2, 6, 7, 8, 11, 14 |
| Audience addressed | 16 | 4 | posts 3, 6, 8, 16 |
| Territory (list) | 12 | 8 | posts 2, 3, 6, 7, 8, 9, 11, 18 |
| Format | 19 | 1 | post 4 |
| Hook | 19 | 1 | post 9 |
| Proof type | 18 | 2 | posts 7, 12 |
| Copyable asset | 20 | 0 | none |
| Call to action | 19 | 1 | post 5 |
| Flags | 19 | 1 | post 7 |
| Observable writing features | 4 | 16 | most posts differ by one feature |
| Follower band | 20 | 0 | none |

Both passes also left the same gaps (call to action had no value for "DM me" in posts 5, 9 and 14; the author role of vendor employees fit nothing; format was nearly always unknown), which agreement does not reveal.

## Disagreements, the reason, and the resolution

Provenance problem means one pass used information that is not in the post text or the author fields of that same row.

| Post | Category | First pass | Blind pass | Reason and resolution | Provenance problem |
| --- | --- | --- | --- | --- | --- |
| 2 (Nil Rasmussen, hiring ad) | Author type | agency | unknown | The post names Arrel.ai but not the author role. The agency reading came from a different post by the same author. Resolved to unknown, other post kept as cross reference. | Yes: first pass used another post |
| 11 (Nil Rasmussen, LinkedIn systems) | Author type | agency | unknown | Same as post 2. Resolved to unknown. | Yes: first pass used another post |
| 6 (Dan Rosenthal) | Author type | agency | practitioner | Text says "We run a 20 person GTM engineering org"; it does not say agency. Resolved to practitioner. | Yes: agency came from outside the post |
| 7 (Michel Lieben) | Author type | agency | vendor_or_company_page | Post launches a marketplace tied to the author company. Resolved to vendor_or_company_page. | Probably: agency came from outside knowledge |
| 8 (Emilia Moller) | Author type | educator_or_newsletter | vendor_or_company_page | The author headline field says she leads marketing at Searchable and the post promotes it. Resolved to employee_of_vendor (new value). | No, but the role came from the headline field, not the post text |
| 14 (Ellen McCormack) | Author type | other | vendor_or_company_page | Announces joining Clay. Resolved to employee_of_vendor. | No |
| 3 (Sentrion report) | Audience | none_clear | builders | The post addresses agencies, freelancers and in-house GTM engineers in turn. Resolved to builders. | No |
| 6 | Audience | hiring | heads_of_gtm_or_founders | Hiring side post about what to look for. The definition was unclear. Resolved to hiring and the definition is sharpened. | No |
| 8 | Audience | none_clear | heads_of_gtm_or_founders | Text says "If you're a CEO". Resolved to heads_of_gtm_or_founders. | No |
| 16 (3D tool for games) | Audience | none_clear | builders | Closing lines speak to game developers who build their own tools. Resolved to builders; the post is off topic. | No |
| 2 | Territory | automation_plumbing, career_entry | automation_plumbing | A job ad is not career entry. A role and hiring territory was missing from version 1. Resolved to role_and_hiring, automation_plumbing. | No |
| 3 | Territory | market_commentary, data_stack | market_commentary, outbound_prospecting | Report plus enriched contact list; kept the first pass. | No |
| 6 | Territory | three values | four values | Rule added: at most three, the first is the main subject. | No |
| 7 | Territory | outbound_prospecting, data_stack | market_commentary, data_stack, career_entry | Hiring marketplace; resolved to role_and_hiring, data_stack. | No |
| 8 | Territory | growth_web, other | market_commentary | Advice on learning AI; resolved to other. | No |
| 9 | Territory | outbound_prospecting | outbound_prospecting, data_stack | Tool list covers databases, email finders and signal tools; kept both. | No |
| 11 | Territory | growth_web, automation_plumbing | adds outbound_prospecting | The five systems include outreach; kept the blind list. | No |
| 18 | Territory | other | market_commentary, ai_agents_engineering | A list of Google AI tools with no GTM work area; resolved to other. | No |
| 4 | Format | carousel | unknown | Only the cue "Swipe through" exists in the text. Format stays unknown, cue recorded in a new format_cue field. | Yes: first pass inferred a format the text does not state |
| 9 | Hook | list | question | The first line is a question; hook is the opening device, the list is recorded as a writing feature. Resolved to question. | No |
| 7 | Proof type | numbers | none | "We ramped up 100+" is a count claim, not a measured result shown. Resolved to none. | No |
| 12 | Proof type | none | story_only | The author tells how their own company built pricing around named tools. Resolved to story_only. | No |
| 5 | Call to action | none | comment_for_file | Neither is right: the text says DM the word "hiring". New value dm_keyword. | No |
| 7 | Flags | promotion | promotion, hiring_ad | A marketplace launch is promotion, not a job ad by an employer. Resolved to promotion. | No |
| 16 posts of 20 | Observable writing features | various | various | Passes differ by one feature in nearly every post. Resolved by keeping only features with an exact span. Features stay descriptive only. | No |

## What the check shows

- Agreement is high where the post text states the thing (copyable asset, format, hook, call to action, band) and low where the coder must infer something (author type, territory, writing features).
- The four provenance problems (posts 2, 4, 6, 11) all came from the first pass using knowledge from outside the post. The new rule: author type comes from the post text and the author headline field of the same row only; anything from another post is written as a cross reference, never as the label.
- Author headline text sits in the separate field `author.headline` of each stored row, not inside the post content. Worker 1 saw it shown above the post. It must never be quoted as the post claim.
- The same post can appear in two calls (posts 2 and 13 here); followers were equal in both calls for the 20 pilot posts. Worker 1 saw one author at 6017 and 2302 followers in different calls (Nil Rasmussen, posts 2 and 11 are different posts, so both values belong to the row of that call). Band comes from the call that surfaced the post.
- Territory needs a rule (at most three values, the first is the main subject) and a new value, role_and_hiring.
- Writing features are not reliable enough to carry a conclusion; they are kept descriptive, with spans.
