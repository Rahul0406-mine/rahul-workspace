# Failure log, slice 4

| What failed or was found | Effect | Handling |
| --- | --- | --- |
| Dry run design let class fit hold with three of five criteria unknown | Three companies read as fit on thin evidence | Fixed in rule version 2: class renamed no known objection, with the known count and the critical unknowns (certificate status first) in every record and table row |
| Order inside the no fit class by fewest unknowns puts Atmen first (position 7) although its disqualifier is not the strongest evidenced | A reader could take position 7 as the strongest disqualifier | Stated in the fit table; not tuned. A reviewer may prefer ordering no fit by evidence strength instead |
| Sipfront and Delta Labs tie on every ordering key; the company id breaks the tie | Position 1 versus 2 means nothing | Declared arbitrary in the rules and the table |
| Test validator reuses the same rule code as the builder | Passing tests cannot catch a flaw in the rules themselves, only drift between fit.jsonl and the rules | Known cases (Delta Labs, Valuemize, pretix, Atira) and edge cases use the record values directly, which gives some independence; stated in the run report |
| No test failed in the run | None | Reported honestly. Rule version 2 changes were made in response to the ChatGPT review, not to make a test pass; 37 of 37 pass |
| Size known for 2 of 10 (one of them only a lower bound) | Size criterion decides nothing for 9 companies | Left unknown; cannot be fixed without paid or non public data |
| Klarent's certificate claim was classed no fit although its trust page was never read (search state not checked); found by the ChatGPT review | An unchecked claim acted as a disqualifier | Fixed in rule version 2: new class unverified certificate claim, needs review, out of outreach and out of automatic disqualification; no fit now needs search state found; tests include the gate and a deliberate failure |
| Region was never weak although the country evidence is incomplete at low confidence (ChatGPT review) | Region looked stronger than it is | Fixed: region reads identity.country provenance; weak for all ten companies with a known country |
| Builder read slice 3 records from an absolute live path | The copy under test could read a different file | Fixed: sibling path, or GTM_OS_BASE |
| Stated certificate treated as disqualifier although the profile says "already certified and not renewing" | Companies renewing or adding a second framework could still be buyers | Listed as a guess in the rules; renewal status is not public |
