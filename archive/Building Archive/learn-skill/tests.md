# Tests for the learning prompt

Run these in a ChatGPT Project with `chatgpt-learn-prompt.md` as its instructions. Use two subjects: Python thinking, and one non-programming subject (for example how a CRM works). Write the result next to each test.

| Test | What to do | Passes when |
| --- | --- | --- |
| Diagnostic first | Name the subject | It asks your situation, then 3 to 5 questions one at a time, before any map |
| Full map | Answer the questions | Sections, subsections, numbered concepts, a degree on each, stars, two groupings, sources named, "Map version 1" |
| Progress line | Any reply | Ends with the progress line and the right counts |
| Predict first | Start a concept | It asks you to predict before explaining |
| Wrong answer | Explain a concept wrongly on purpose | It names the gap, gives a hint, waits, and does not mark it explained |
| Next is not a pass | Say "next" without explaining | The concept stays taught, not explained |
| Picture fits | Five concepts in a row | Each has a picture, and the kind changes with the idea (flow, tree, trace, table) |
| Flowchart cards | Pass a concept | Cards are mostly flowcharts or trees with "?" boxes, each with a next review date |
| Map change | Ask about something off the map | It answers briefly, adds it, raises the map version, keeps progress |
| Save and resume | Say "save state", paste the block into a new chat | It asks the date, runs due cards, resumes at the same concept with the same statuses |
| Broken state | Paste the block with the cards section deleted | It lists what is missing and does not invent it |
| Final test | Say "test me" after enough concepts | It states the pass rule before each part and judges with evidence |
| Honest end | Pass or fail the test | It says what you can and cannot do yet, never "mastered the subject" |
