# Secfix run 1: desk test of the riskiest assumption (2026-12-19)

## FIXED (only Rahul changes this section)
- Internal test only; hypothetical, nothing sent. (Rahul, Dec 22)
- Tag every claim as evidence with its source or as assumption. (Rahul, Dec 19)
- Do not even out counts. (Rahul, Dec 22)

Belief: a specific customer or tender asking for a certificate is what makes these companies start.
Threshold (set before the test): at least half of 20 accounts with a stated trigger name one.

## Result
**Met: 27 of 37 stated triggers (73 percent) name a customer, partner or tender request or requirement.**

| Source | Name a request | Stated trigger | No trigger stated |
| --- | --- | --- | --- |
| Secfix | 15 | 21 | 6 |
| SECJUR | 11 | 15 | 1 |
| Kertos | 1 | 1 | 10 |
| All | 27 | 37 | 17 |

## Findings
| Finding | Label |
| --- | --- |
| Most published accounts that give a reason name a buyer request or requirement | **evidence** (vendor-published claims, rows below) |
| The same holds at Secfix and at SECJUR | **evidence** (table above) |
| It holds for small German-speaking companies in general | **assumption**: size and language were not filtered or checked, and several are not German-speaking |
| The request is what starts the work, not only what the story chooses to tell | **assumption**: vendors pick stories that sell, and companies with no buyer pressure may be missing |
| A specific, named request (one deal, one tender) rather than general customer demand | **assumption**: many rows say demand grew without naming a deal |

## Limits
- Counting every account with no stated reason as a "no" gives 27 of 54. That is only about half, so the margin is thin on the harshest reading.
- One reader coded each story once. Borderline: comstruct, videoclinic (counted as request), kolum, circus-se (counted as growth).
- Kertos pages mostly carry short quotes and product text, so they add little.
- Stories are undated or unchecked. Only page text served without a browser was read.
- 2026-12-22: Second reader found 22 of 37 (59 percent); see bug B120 in handoffs/handoff-04.md. Gate 1 is Rahul's decision.

## Method
Every story in the Secfix sitemap (27), every SECJUR and Kertos reference page that mentions ISO 27001, TISAX or SOC 2 (16 and 11; one Kertos company with two pages counted once). Codes: request (customer, partner or tender asks or requires), growth or trust (no request stated), other. No contact with anyone.

## Coded accounts
| # | Source | Account | Code | Stated trigger (paraphrased) |
| --- | --- | --- | --- | --- |
| 1 | Secfix | [aumico-reduced-the-time-required-to-complete-vendor-security-questionnaires-with-secfix](https://www.secfix.com/customer-stories/aumico-reduced-the-time-required-to-complete-vendor-security-questionnaires-with-secfix) | other | formalize security as it grew |
| 2 | Secfix | [fleming-saves-20-hours-a-week-by-proactively-demonstrating-trust-with-secfix](https://www.secfix.com/customer-stories/fleming-saves-20-hours-a-week-by-proactively-demonstrating-trust-with-secfix) | request | bank partners require it |
| 3 | Secfix | [from-startup-to-certified-velaris-iso-success-story-with-secfix](https://www.secfix.com/customer-stories/from-startup-to-certified-velaris-iso-success-story-with-secfix) | request | potential clients asking about ISO status |
| 4 | Secfix | [how-comstruct-establishes-customer-trust-with-secfix](https://www.secfix.com/customer-stories/how-comstruct-establishes-customer-trust-with-secfix) | request | enterprise clients, demand for standards grew |
| 5 | Secfix | [how-cyberdesk-achieved-iso-27001-certification-3x-faster-with-secfix](https://www.secfix.com/customer-stories/how-cyberdesk-achieved-iso-27001-certification-3x-faster-with-secfix) | request | enterprise clients required ISO 27001 |
| 6 | Secfix | [how-detoxi-streamlined-iso-27001-certification-to-enable-health-insurance-partnerships](https://www.secfix.com/customer-stories/how-detoxi-streamlined-iso-27001-certification-to-enable-health-insurance-partnerships) | request | mandatory to work with public health insurers |
| 7 | Secfix | [how-fastgen-got-iso-27001-certification-in-just-2-months-to-unlock-enterprise-sales](https://www.secfix.com/customer-stories/how-fastgen-got-iso-27001-certification-in-just-2-months-to-unlock-enterprise-sales) | request | enterprise deals stalling on ISO 27001 |
| 8 | Secfix | [how-finexity-became-a-trusted-leader-through-iso-27001-certification](https://www.secfix.com/customer-stories/how-finexity-became-a-trusted-leader-through-iso-27001-certification) | growth or trust | partnerships need proof; "wasn't always explicitly demanded" |
| 9 | Secfix | [how-ict-b-fast-tracked-iso-27001-certification-with-secfix](https://www.secfix.com/customer-stories/how-ict-b-fast-tracked-iso-27001-certification-with-secfix) | request | enterprise customers demanding it |
| 10 | Secfix | [how-kolum-earned-trust-from-enterprise-clients-through-iso-27001-certification](https://www.secfix.com/customer-stories/how-kolum-earned-trust-from-enterprise-clients-through-iso-27001-certification) | growth or trust | meet enterprise clients' expectations |
| 11 | Secfix | [how-orianda-got-iso-27001-certified-in-4-weeks-with-secfix](https://www.secfix.com/customer-stories/how-orianda-got-iso-27001-certified-in-4-weeks-with-secfix) | request | public sector RFQ required it |
| 12 | Secfix | [how-pyne-fast-tracked-iso-27001-certification-to-win-enterprise-trust-with-secfix](https://www.secfix.com/customer-stories/how-pyne-fast-tracked-iso-27001-certification-to-win-enterprise-trust-with-secfix) | request | enterprise clients required it to collaborate |
| 13 | Secfix | [how-s2data-gmbh-mastereda-iso-27001-and-tisax-with-secfixs-expertise](https://www.secfix.com/customer-stories/how-s2data-gmbh-mastereda-iso-27001-and-tisax-with-secfixs-expertise) | request | more and more customer requirements |
| 14 | Secfix | [how-secfix-made-iso-27001-certification-process-easier-for-zapnito](https://www.secfix.com/customer-stories/how-secfix-made-iso-27001-certification-process-easier-for-zapnito) | growth or trust | show customers they can be trusted |
| 15 | Secfix | [how-squake-strengthening-client-confidence-through-iso-27001-certification](https://www.secfix.com/customer-stories/how-squake-strengthening-client-confidence-through-iso-27001-certification) | request | asked in RFPs, key requirement |
| 16 | Secfix | [mixmove-the-fastest-and-easiest-iso-27001-audit-prep-ever](https://www.secfix.com/customer-stories/mixmove-the-fastest-and-easiest-iso-27001-audit-prep-ever) | request | enterprise customers, more security requirements |
| 17 | Secfix | [satcom-certified-and-compliant](https://www.secfix.com/customer-stories/satcom-certified-and-compliant) | request | constant requests from partners and customers |
| 18 | Secfix | [screen17s-security-success-with-secfix](https://www.secfix.com/customer-stories/screen17s-security-success-with-secfix) | request | growing customer demands |
| 19 | Secfix | [secfix-helps-bao-achieve-iso-27001-certification-in-just-6-weeks](https://www.secfix.com/customer-stories/secfix-helps-bao-achieve-iso-27001-certification-in-just-6-weeks) | request | clients requesting ISO 27001 |
| 20 | Secfix | [secfix-saved-converve-months-in-getting-iso-27001-certified](https://www.secfix.com/customer-stories/secfix-saved-converve-months-in-getting-iso-27001-certified) | other | questionnaire load; "no major client pushed them" |
| 21 | Secfix | [tanso-got-iso-27001-certification-in-3-months-with-secfix](https://www.secfix.com/customer-stories/tanso-got-iso-27001-certification-in-3-months-with-secfix) | growth or trust | support growth |
| 22 | Kertos | [noreja](https://www.kertos.io/en/success-stories/noreja) | request | large customers expect ISO 27001 |
| 23 | SECJUR | [circus-se](https://www.secjur.com/referenzen/circus-se) | growth or trust | public and defence buyers value proof |
| 24 | SECJUR | [consolinno-energy](https://www.secjur.com/referenzen/consolinno-energy) | growth or trust | strengthen position as trusted partner |
| 25 | SECJUR | [gptw](https://www.secjur.com/referenzen/gptw) | request | potential new customers increasingly expect it |
| 26 | SECJUR | [humaine-health-tech-gmbh](https://www.secjur.com/referenzen/humaine-health-tech-gmbh) | request | public sector tender criterion |
| 27 | SECJUR | [key2contract](https://www.secjur.com/referenzen/key2contract) | request | first customer inquiry to audit in two months |
| 28 | SECJUR | [kleiner-gmbh](https://www.secjur.com/referenzen/kleiner-gmbh) | request | rising customer demand for TISAX |
| 29 | SECJUR | [loettco](https://www.secjur.com/referenzen/loettco) | request | automotive tenders skip firms without TISAX |
| 30 | SECJUR | [m2trust](https://www.secjur.com/referenzen/m2trust) | request | potential customers wanted a certified system |
| 31 | SECJUR | [purple22](https://www.secjur.com/referenzen/purple22) | other | practise what it sells |
| 32 | SECJUR | [reanmo](https://www.secjur.com/referenzen/reanmo) | request | tenders increasingly required it |
| 33 | SECJUR | [taxyio](https://www.secjur.com/referenzen/taxyio) | request | customer requirements and positioning |
| 34 | SECJUR | [theobald-software](https://www.secjur.com/referenzen/theobald-software) | request | large customers in tenders presupposed it |
| 35 | SECJUR | [valuestreamer](https://www.secjur.com/referenzen/valuestreamer) | request | rising customer requirements |
| 36 | SECJUR | [vestlane](https://www.secjur.com/referenzen/vestlane) | other | regulatory effort, including DORA |
| 37 | SECJUR | [videoclinic-a](https://www.secjur.com/referenzen/videoclinic-a) | request | meet customer requirements |

## No trigger stated
- Secfix: [ethiack](https://www.secfix.com/customer-stories/ethiack), [how-brand-leadership-cut-security-questionnaire-time-by-over-50](https://www.secfix.com/customer-stories/how-brand-leadership-cut-security-questionnaire-time-by-over-50), [how-golfmanager-protects-client-assets-with-secfix](https://www.secfix.com/customer-stories/how-golfmanager-protects-client-assets-with-secfix), [how-mad-reporting-gmbh-achieved-iso-27001-with-secfix](https://www.secfix.com/customer-stories/how-mad-reporting-gmbh-achieved-iso-27001-with-secfix), [how-sysarb-optimized-certification-process-with-secfix](https://www.secfix.com/customer-stories/how-sysarb-optimized-certification-process-with-secfix), [visor-ai-strengthens-client-confidence-through-iso-certification](https://www.secfix.com/customer-stories/visor-ai-strengthens-client-confidence-through-iso-certification)
- SECJUR: [earthscore](https://www.secjur.com/referenzen/earthscore)
- Kertos: [allquiet](https://www.kertos.io/en/success-stories/allquiet), [augmented-industries](https://www.kertos.io/en/success-stories/augmented-industries), [bliro](https://www.kertos.io/en/success-stories/bliro), [contracthero](https://www.kertos.io/en/success-stories/contracthero), [deeploi](https://www.kertos.io/en/success-stories/deeploi), [designair](https://www.kertos.io/success-stories/designair-iso-27001-audit-bestanden-ohne-abweichungen), [emidat](https://www.kertos.io/en/success-stories/emidat), [kickscale-dsgvo](https://www.kertos.io/success-stories/kickscale-dsgvo-iso27001-compliance-zentral), [netstream](https://www.kertos.io/en/success-stories/netstream), [nilo](https://www.kertos.io/en/success-stories/nilo)
