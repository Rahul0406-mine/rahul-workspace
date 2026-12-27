# Secfix run register

## FIXED (only Rahul changes this section)
- OR1 Analyse, do not list. OR5 Tag every claim as evidence (with its source) or assumption. OR6 Gate between steps; Rahul approves each phase gate. (Rahul, Dec 19)

Secfix run, pipeline v2.1. Hypothetical: public sources only, no Secfix data, nothing sent. Written 2026-12-21.

| Name | Purpose | Version | Location | Owner | Date | Inputs |
|---|---|---|---|---|---|---|
| market-icp | step 1 | 1 | 01-understand/market-icp.md | Claude | 2026-12-21 | desk-test.md, master document |
| alpha | step 2 | 1 | 01-understand/alpha.md | Claude | 2026-12-21 | market-icp |
| ledger | step 3 | 1 | 01-understand/ledger.md | Claude | 2026-12-21 | web search, claims.yaml |
| synthesis | step 4 | 1 | 01-understand/synthesis.md | Claude | 2026-12-21 | ledger |
| check | gate | 1 | 01-understand/check.md | Rahul | 2026-12-21 | all above |
