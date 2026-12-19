# Short-form component merge, 2026-12-20

What this is: the files behind the Creator studio update of 2026-12-20 (version 1797716016-aa3f).

- parts-new/: extraction for the 4 shorts never done on vicky (w28 DirGcMXm4zw, w29 yJK5GueSHmU JSON for the lost w16b, w30 zmVtWmWrfFY, w31 XubpWLQbqZg). Same schema as .machine/Building/shorts-library/parts/.
- ref_frames_new/: reference frames for those 4 videos (540 px).
- merged/<key>.json, <key>.js: all shorts parts per creator after dedupe (w18b.js left out: it duplicates w28 for DirGcMXm4zw). refData values point to the artifact's r/ files.
- scripts/: merge.py (parts to merged), build_page2.py (inserts into the live page), gen.py and manual.py (text tabs), insert.py, jsdom tests.

Not done: the vicky repo sources (Work/diagrams/creator-library/src/*.js, creator-analysis/*/graphics.json) were not updated, and nothing was committed (repo rule: git only when Rahul asks).
