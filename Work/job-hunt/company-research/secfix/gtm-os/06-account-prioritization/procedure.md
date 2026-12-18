# Procedure: rank the accounts

1. Make sure slices 3, 4 and 5 are saved: `records.jsonl`, `fit.jsonl`, `signals.jsonl`. If a company lacks a fit record or a signal record, run that slice first; this slice stops on an orphan signal.
2. Run `python3 build_priority.py` from this folder. It reads the three files by relative path, joins them by company id, and rewrites `priority.jsonl` and `priority-table.md`. It refuses to write if a row has no reason, uses negative or intent wording, gives a triage rank outside the opportunity group, or puts a review or disposition company above the opportunity group.
3. Do not edit the output by hand and do not type a rank. To change the order, change `DEFAULT_RULES` in `build_priority.py` and `prioritization-rules.md` together and raise the rule version.
4. To see what a rule change does, pass an alternate rule set to `build(...)`; `test_priority.py` shows an example. Never save an alternate run as the real ranking.
5. Run `python3 test_priority.py` and fix failures at the source. Do not tune a rule to pass a test.
6. Read each row reason and gap list, not only the position. Review status stays pending until a person reviews.
7. To check overfitting again, run `python3 build_priority.py --ablation` and read `overfit-check.md`; the blind classification it designs has not been run.
8. Fit and timing stay separate files. If either input changes, rerun this slice from step 2.
