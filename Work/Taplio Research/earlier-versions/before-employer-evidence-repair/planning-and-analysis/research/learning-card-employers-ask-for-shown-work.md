# Learning card: do employers ask for shown work?

Date 2026-12-06. Hypothesis one of `../research-operating-plan.md`. Test written before the look: right if at least one in five core postings with saved descriptions ask for shown work.

**What we believed.** Employers ask for a portfolio, repository, case study or "show us what you built", not only a resume.

**What we did.** Read the 82 core postings with saved descriptions in `Work/job-hunt/job-postings/2026-11-01-to-2026-11-11/core-jobs-descriptions.csv`. First tried the stored `proof_of_work_asked` column (21 marked yes). Spot check against the text showed 9 of those 21 had no ask at all (examples: Monto, 360factors, Aspire Software, Valsoft, where "portfolio" means the company's own portfolio). So the column is unreliable and was not used. Then searched the text for ask wording, dropped company-portfolio hits and read each remaining line.

**What we saw.** 12 postings ask for shown work in the posting's own words: lemlist (share your work publicly), Crexi (share a repo, portfolio or short demo), GoodSpace AI (a campaign case study to apply), Tickpop (a public track record), Anchor Sprint (show us), IMAGO and imago stock & people (show us examples; possibly one employer posted twice, to be checked), Ciridae (demonstrate an automation still running), PERGOLUX (a short note on a project), Productboard (show us what you vibe coded), Nectar (proof of work), CaptivateIQ (seeing what you built). That is 12 of 82, about 15 percent (11 of 82, about 13 percent, if the two IMAGO entries are one employer).

**What we learned.** The test is not met at the one-in-five bar: about one in seven. But the asks are real, explicit and recent in wording ("show us what you built"), and the strongest ones sit with small or AI-native teams. The 55 postings added on 2026-11-19 have no descriptions, so the count covers only the first 82 core roles. Keyword reading can miss asks phrased another way.

**Decision.** Do not drop the proof-of-work route: employers who ask are a visible minority, not a majority, so a resume path must stay in the plan beside public builds. Target the roles that ask (list above) first. Re-count after the 55 newer descriptions are saved. The earlier `proof_of_work_asked` column should not be quoted.

Evidence tier: observed (posting text), one reader (Claude), not independently re-coded.
