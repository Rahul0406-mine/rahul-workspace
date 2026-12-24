# Files of the writing step

## FIXED (only Rahul changes this section)
None yet.

## `4a-openings.md`
```
---
step: 4 write-long
piece: <folder name>
made-from: 3-plan.md, 2b-sources.md
status: waiting for Rahul        (then: approved, and a line approved: "<his pick>" (<date>))
---
## Opening 1: <the moment it uses>
text
<!-- R1, F2 -->
## Opening 2 ...
## Notes
Which one I'd take, and why.
```

## `4b-draft-<N>.md`
```
---
step: 4 write-long
piece: <folder name>
made-from: 4a-openings.md, 3-plan.md, 2b-sources.md
status: waiting for Rahul
---
# <title>
## Opening
## <section heading>
text of one paragraph
<!-- R4, F3 -->
## Ending
[Rahul: what the ending has to do. Lines of yours that could close it: R9, R12]
<!-- slot: R9, R12 -->
## Notes
- Sentences that are mine and say more than a link:
- Lines I wasn't sure he would say:
- From draft 2 on: what he said, and what changed.
```
Everything under `## Notes` stays out of the clean text.

## `final.md`
The approved draft with this header. Source notes stay, `## Notes` goes. What he records from or publishes is `check_piece.py --clean final.md`, which also drops the working headings "Opening" and "Ending".
```
---
step: 4 write-long
piece: <folder name>
made-from: 4b-draft-<N>.md
status: approved
approved: "<his final yes>" (<date>)
---
```

## `6-card.md`, videos only
```
---
step: 4 write-long
piece: <folder name>
made-from: final.md, 3-plan.md
status: draft
---
| Beat | The point | On screen | His line to hit | Turn into the next |
|---|---|---|---|---|
```
