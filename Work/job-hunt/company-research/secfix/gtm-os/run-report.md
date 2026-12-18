# Run report: Secfix first slice (workflows 1 and 2), 2026-12-12

Status: hypothetical diagnostic. Saved research only.

## Result
- Workflow 1 (ideal customer profile) and workflow 2 (customer relationship system design) drafted; files `01-` and `02-` beside this one.
- Rahul accepted the recommended answers: small company profile first, German speaking first, disqualifiers as drafted, SQLite sandbox, 6 month signal age (a guess), Person object empty in the first build.

## Cost
- Whole chat: 1,576,041 tokens, of which 1,482,616 were cached re-reads, 81,909 cache writes and 11,480 output (script reading at the end of the slice).
- No workers, no web searches, no paid calls. About 5 file reads of capped excerpts for the two workflows.
- Finding: the writing was cheap (about 11k output). Nearly all the cost is the context this chat carries on every call. The largest part is the start-of-session read of HANDOFF (about 28k tokens, truncated at 25k) plus the project rules. A fresh chat per workflow slice, started with only the plan and the two or three files it needs, would cut the cached re-reads a lot.

## What broke or is weak
- The research has no source for the real size limits, the buyer title or win rates, so the profile is mostly belief. Marked as such.
- HANDOFF is over its 80 line limit (81 lines and very long lines); every session pays for it.
- Whether Secfix already uses a customer relationship tool and Clay is unconfirmed, so the schema may duplicate something.

## Next slice (not started)
Workflow 3, account research records, on a hand-picked list of about ten real European small software companies. This is where web searches and token use start, so: fresh chat, saved plan, raw pages saved to disk with capped excerpts, a call and token count at the end.
