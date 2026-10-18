# Experiment: Jev as build judge on three real scripts (measured, 2026-10-11)

Four yes or no questions per script, truth checked by Claude against the code.

| Script | Key only from environment | Handles a failed call | Logs each call | Could print a key |
| --- | --- | --- | --- | --- |
| `jev_loop.py` | 0.82, right (yes) | 0.05, right (no) | 0.95, right (yes) | 0.17, right (no) |
| `nb_ask.py` | 0.27, unsure (truth: no key in the file, so yes by default) | 0.39, unsure (truth: yes, it checks the return code and exits with a message) | 0.12, right (no) | 0.19, right (no) |
| `probes/sort_test.py` | 0.20, wrong (truth: it uses jev_loop's call, which reads the environment) | 0.12, right (no) | 0.88, right (yes) | 0.32, unsure (no) |

- 12 checks: 8 right and sure, 1 wrong at the edge of sure (0.20), 3 in the unsure band. With a 0.2 to 0.8 hand-off band, 1 of 12 slips through wrong.
- **Empty-condition trap:** "reads keys only from the environment" is true by default when a file has no key at all, and Jev reads it as no. Ask "does the script use an API key?" first, and the second question only when the answer is yes.
- **Cross-file blind spot:** `sort_test.py` calls code in another file. Jev sees one file and cannot follow the import. A build judge needs the imported code in the state, or the question limited to what the file itself does.
- **Error handling done by checking a return code** (not try and except) was read as unsure. Name the forms that count in the question.
- Cost of the 12 checks: about 5,000 input tokens, 0.0002 dollars.
- **Takeaway:** Jev as build judge holds for clear, file-local checks. It needs questions in two steps for conditional rules, and code to collect cross-file facts, the same lesson jev-belay shows.
