# Procedure: add one signal

1. Pick the company id from `records.jsonl` and the signal type: funding, hiring, security or compliance page change, technology change, leadership change, or other public event.
2. Read the public page or article. Save a short quote and say where the quote came from (page text, or a search result summary that was not read on the page).
3. Write the three dates separately: event date (only from a stated date, else `unknown`), publication date (article or page stamp, else `unknown`), observed date (today). If the event date is taken from the article date, say so in the basis field.
4. Set search state: found, not found after search (the page or search was done and showed nothing), or not checked (the page was not read). A not found or not checked signal is evidence status incomplete with event date `unknown`.
5. Set evidence status: supported, conflicting (two sources or one page disagree, list the conflict), incomplete, stale, or unverified (for example an unlabelled date or a vanished source). Set confidence.
6. Write the interpretation as a hypothetical assumption, ending with the two sentences "This is not evidence of purchase intent by itself. It is potential timing context only." (the builder adds them and the full stop before them) Never write intent, need, urgency or a negative for an unknown.
7. For a security page, set the change kind: baseline (first observation), substantive, cosmetic, or unknown. Cosmetic edits never carry hypothesized relevance.
8. Add it with `add(...)` in `build_signals.py`; the freshness result is computed by the rules and must not be typed by hand.
9. Run `python3 build_signals.py` then `python3 test_signals.py`. Fix every failure. Review status stays pending.
10. Check the signal joins a company in `records.jsonl`.
