# Procedure: add one company record

1. Find the company's own domain (try the news article, then likely domains). Domain is the matching key; assign the next company id.
2. Read the homepage, security or trust page, about and careers pages. Save short quotes with URLs and the page date if visible.
3. Fill each field from a quote; otherwise `unknown`, evidence status incomplete.
4. Certificate: `held` only if the company states it, with the quote; hosting or data centre certificates do not count; a missing badge is `unknown`.
5. Write the "why it matches or not" line from the profile criteria (workflow 1).
6. Set review status pending; run `python3 test_records.py`; fix failures before saving.
