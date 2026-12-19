# GTM runs

One run per company in `runs/<company>/`. Four phases, in order. No deadline; applications come after the first run.

| Phase | Contract | Output folder |
| --- | --- | --- |
| 1. Understand | `01_understand/CONTEXT.md` | `runs/<company>/01-understand/` |
| 2. Segment | `02_segment/CONTEXT.md` | `runs/<company>/02-segment/` |
| 3. Prepare | `03_prepare/CONTEXT.md` | `runs/<company>/03-prepare/` |
| 4. Deliver | `04_deliver/CONTEXT.md` | `runs/<company>/04-deliver/` |

## Where is a run?
Read the first line of each `check.md` in order. The first that is not `pass` is the current phase. Do not start the next one.

## Rules
- Each `check.md` starts with `pass` or `fail: <why>`. Only Rahul's approval turns it to `pass`.
- Every finding is marked **evidence** (with source) or **assumption**.
- Point to existing research in `Work/job-hunt/`; do not copy or move it.
- Runs are hypothetical unless the company says otherwise. Nothing is sent without Rahul.

Method: `_shared/method.md`. Blank files: `_templates/`.
