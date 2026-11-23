# Harness flow

Gate definitions: `gates.yaml`. Records: `runs/<id>/contract.json` and `output.json`. Enforcement: `validate_run.py`.

```plain
┌──────────────────────────────┐
│ RAHUL SENDS MESSAGE          │
└──────────────────────────────┘
               │
               ▼
┌──────────────────────────────┐
│ TASK OR QUICK QUESTION?      │
│ task = writes, deletes,      │
│ ships, or changes state      │
└──────────────────────────────┘
       │ QUESTION       │ TASK
       ▼                ▼
┌──────────────┐ ┌──────────────────────────────┐   G0 CONTEXT GATE
│ ANSWER       │ │ LOAD CONTEXT                 │   pass: .machine/HANDOFF.md + CLAUDE.md read,
│ no gates     │ │ HANDOFF, CLAUDE.md, read map │   memory checked
└──────────────┘ └──────────────────────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐   G1 UNDERSTANDING GATE
                 │ DO I KNOW WHAT IS ASKED?     │   restate in 1 line:
                 │ - goal                       │   "You want X, output Y, done when Z"
                 │ - output format + location   │
                 │ - done criteria              │
                 └──────────────────────────────┘
                     │ NO               │ YES
                     ▼                  │
             ┌───────────────┐          │
             │ ASK ONE BRIEF │          │
             │ up front      │──────────┤
             └───────────────┘          ▼
                 ┌──────────────────────────────┐   G2 GOAL FIT GATE
                 │ DOES IT SERVE THE GOAL?      │   pass: names the engine step,
                 │ study / playbook / post /    │   or Rahul asked for the tool task
                 │ tool task Rahul asked for    │
                 └──────────────────────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │ WRITE contract.json          │
                 └──────────────────────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐   G3 HUMAN TRUTH GATE
                 │ EXECUTE                      │   claims about people carry a tier
                 │ no mid-task check-ins        │   G4 HARD RULES GATE
                 │                              │   no git, no deletes, no sends,
                 │                              │   no em dashes
                 └──────────────────────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐   G5 CLOSE GATE
                 │ WRITE output.json            │   every PASS cites evidence,
                 │ score G0 to G5, files, opens │   .machine/HANDOFF.md updated
                 └──────────────────────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │ validate_run.py              │
                 └──────────────────────────────┘
                     │ BLOCKED          │ PASS
                     ▼                  ▼
             ┌───────────────┐  ┌───────────────────────┐
             │ FIX, re-run   │  │ RAHUL SEES SUMMARY    │
             │ (twice same   │  │ only                  │
             │ fail = stop)  │  └───────────────────────┘
             └───────────────┘
```
