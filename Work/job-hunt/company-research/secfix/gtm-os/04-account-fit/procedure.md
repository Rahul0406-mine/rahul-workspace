# Procedure: assess fit for one company

1. Make sure the company has a slice 3 research record with a company id.
2. Run `python3 build_fit.py`. It reads the records from the sibling folder `../03-account-research-records/` (or GTM_OS_BASE) and rewrites `fit.jsonl`. Then run `python3 write_table.py` to rewrite `fit-table.md`.
3. Read the record for the company: each criterion shows the record field it came from, the result and a plain sentence.
4. Do not edit `fit.jsonl` by hand. To change a result, change the record (slice 3) or the rules (`fit-rules.md` and `build_fit.py`, then raise the rule version).
5. Run `python3 test_fit.py` and fix failures at the source before saving. Do not tune a rule to pass a test.
6. Fit stays separate from timing: the next slice writes its own file and never changes a fit result.
