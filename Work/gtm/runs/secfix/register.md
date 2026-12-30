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
| grouping | step 5 | 1 | 01-understand/grouping.md | Claude | 2026-12-27 | synthesis, desk-test |
| units | step 6 | 1 | 01-understand/units.md | Claude | 2026-12-27 | ledger, desk-test |
| assumption-register | step 7 | 1 | 01-understand/assumption-register.md | Claude | 2026-12-27 | units |
| ranking | step 7 | 1 | 01-understand/ranking.md | Claude | 2026-12-27 | units |
| groups | step 8 | 1 | 01-understand/groups.md | Claude | 2026-12-27 | ranking, units |
| value-map-v2 | step 8 | 2 | 01-understand/value-map-v2.md | Claude | 2026-12-27 | groups, ledger, alpha |
| services | step 9 | 1 | 01-understand/services.md | Claude | 2026-12-27 | value-map-v2 |
| lead-magnets-v2 | step 10 | 2 | 01-understand/lead-magnets-v2.md | Claude | 2026-12-27 | services |
| magnet-A | step 10 | 1 | 01-understand/magnet-A.md | Claude | 2026-12-27 | lead-magnets-v2 |
| magnet-B | step 10 | 1 | 01-understand/magnet-B.md | Claude | 2026-12-27 | lead-magnets-v2 |
| magnet-audit-A | step 10 | 1 | 01-understand/magnet-audit-A.md | Claude | 2026-12-27 | lead-magnets-v2 |
| magnet-audit-B | step 10 | 1 | 01-understand/magnet-audit-B.md | Claude | 2026-12-27 | lead-magnets-v2 |
| magnet-walkthrough-A | step 10 | 1 | 01-understand/magnet-walkthrough-A.md | Claude | 2026-12-27 | lead-magnets-v2 |
| magnet-walkthrough-B | step 10 | 1 | 01-understand/magnet-walkthrough-B.md | Claude | 2026-12-27 | lead-magnets-v2 |
| test-cards | step 10 | 1 | 01-understand/test-cards.md | Claude | 2026-12-27 | lead-magnets-v2 |
| gate-pack | gate | 1 | 01-understand/gate-pack.md | Claude | 2026-12-27 | all above |
