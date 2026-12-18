# Employer proof requests: corrected retained-evidence analysis

This replaces the earlier twelve-of-eighty-two finding for current use. The old version is preserved in `earlier-versions/before-employer-evidence-repair/`. No live hiring or application form was checked.

## Scope and method

The canonical source contains 137 core-labelled roles, of which 116 contain retained description text. Whole texts were searched with broad application, proof, experience and interview patterns; candidate passages and relevant context were manually adjudicated by Codex. This is a source-passage review, not an independent full second human reading of every line. Every positive category has exact text and character offsets in [role-evidence.jsonl](../evidence/employer-proof/role-evidence.jsonl). The rebuild script is [here](../../analysis-tools/rebuild-employer-evidence.py).

Twenty-one core roles have no description and remain unknown. The current source contains 54 related-labelled roles with no description text; some accepted title families may sit there. They are not counted as negative and this cohort is not the whole eligible labor market. Retained core labels also include close roles and known employment exclusions; this analysis does not certify target eligibility.

Three retained roles explicitly describe excluded employment: Carbonfact freelance, United World Telecom contractor, and GTM Base fixed-term contract. These remain in the raw core-cohort view. The comparison excluding them has 113 descriptions across 109 retained employer keys, or 108 provisional employer groups after one explicitly noted IMAGO alias merge. This is not a fully eligibility-verified full-time cohort.

## Separate counts, not one proof score

Categories overlap. Each numerator counts distinct role identities or employer groups in this retained sample. Do not add the rows. Counts indicate wording identified by this coding definition; no request identified does not mean proof is not valued.

| Requirement type | All described core roles, denominator 116 | Excluding known contract or freelance, denominator 113 | Employer groups excluding those roles, denominator 108 |
| --- | ---: | ---: | ---: |
| Application work material | 10 | 9 | 9 |
| Show or explain prior work | 22 | 22 | 21 |
| Encouraged work material | 4 | 4 | 4 |
| Public work or publishing | 5 | 5 | 5 |
| Deployed or used prior work | 30 | 30 | 29 |
| Hiring exercise | 8 | 7 | 7 |

Across application material, showing/explaining work, encouraged material and public-work wording together: 37 of 116 roles, or 36 of 113 after known employment exclusions. Those 36 roles represent 35 provisional employer groups out of 108. This broad union includes optional routes and is not a count of mandatory portfolios.

There are ten application-material requests in the raw cohort, nine after excluding GTM Base. Public-work wording appears in five roles, but several offer alternatives or place it under preferred qualifications. Only lemlist has a clearly required existing public-sharing/audience clause under this coding. This is not evidence that every candidate must post publicly.

## Why the original result changes

The older table has 85 rows, 82 nonempty descriptions and 78 companies with text. It is not the current canonical cohort. Thirty-seven of the 55 newer core roles already contain saved descriptions, so fetching those descriptions again was unnecessary.

The original twelve positives also mixed different concepts: optional public track record at Tickpop, encouraged material at Crexi, prior production experience at Nectar, and required application material at GoodSpace. Current retained text also has explicit requests missed by the earlier list, including BetterContact, 360factors, Secfix, Nash and FirstOps. The old nine-false-positive claim is not repeated as newly verified: 360factors current text explicitly requests a project note, despite previously being cited as a company-portfolio false positive.

The old one-in-five threshold does not receive a new pass/fail verdict. Source scope and definitions changed after seeing data, so claiming this is an unchanged preregistered test would be false. Future hypotheses should name the category and denominator before another analysis.

## Auditable positive evidence

Application material means a request in retained application wording; it does not mean an uploaded file field was verified. Show/explain wording describes an inspectable demonstration or explanation, not automatically a required submission. Deployed/used-work wording is an experience qualification, not a portfolio instruction. Hiring exercises are kept apart from prior-work samples; a case discussion may not require a new build.

| Employer | Evidence category | Status in wording | Exact retained evidence |
| --- | --- | --- | --- |
| [lemlist](https://jobs.ashbyhq.com/lemlist/4780f8ba-41be-42c7-9981-35938d12cc76) | show or explain prior work | required | you can show campaigns that booked meetings or drove signups, and explain why they worked |
| [lemlist](https://jobs.ashbyhq.com/lemlist/4780f8ba-41be-42c7-9981-35938d12cc76) | public work or publishing | required | You already share your work publicly and have an audience that follows it |
| [Crexi](https://job-boards.greenhouse.io/crexi/jobs/4751623005) | encouraged work material | encouraged | candidates are encouraged to share a repo, portfolio, or short demo. |
| [BetterContact](https://www.linkedin.com/jobs/view/4487736855) | application work material | required | One system you built, with enough detail that we can tell it was yours |
| [360factors (Pvt.) Ltd.](https://www.360factors.com/careers/gtm-engineer/) | application work material | required | Send your CV and a short note describing a HubSpot automation or LinkedIn campaign you built |
| [FirstOps](https://www.linkedin.com/jobs/view/4487517239) | encouraged work material | encouraged | If you've built cool things with Claude, or other AI tools, we'd love to see them. |
| [GoodSpace AI](https://www.linkedin.com/jobs/view/4485061487) | application work material | required | Please provide your resume and a campaign case study |
| [Tickpop](https://www.linkedin.com/jobs/view/4486389509) | public work or publishing | preferred | A public track record: a newsletter, a built-in-public account, or a growth project you can show us. |
| [Anchor Sprint](https://www.anchorsprint.com/careers/gtm-engineer/) | show or explain prior work | required | You've built and shipped real automations: scripts, agents, n8n/Make/Power Automate workflows. Show us |
| [IMAGO](https://join.com/companies/imago-images/16909256-gtm-engineer-ai-agents-and-automation-f-m-d?pid=e65242534431eadcb0c9) | show or explain prior work | required | you can show us examples |
| [Secfix](https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf) | show or explain prior work | required | You’ve built and shipped real things (an automation, scraper, data pipeline or internal tool) and can show them. |
| [Secfix](https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf) | hiring exercise | required | Technical take-home challenge (~8–10h, 7 days to submit) |
| [Nash](https://jobs.ashbyhq.com/Nash/9d8d5ebb-f2f4-483c-b1a6-0ffe0e3e9805) | application work material | required | Send us your resume, links to things you have built and kept running |
| [Nash](https://jobs.ashbyhq.com/Nash/9d8d5ebb-f2f4-483c-b1a6-0ffe0e3e9805) | show or explain prior work | required | with something we can look at |
| [Ciridae](https://jobs.ashbyhq.com/ciridae/7d44aeaa-f41d-4060-8769-7622c3fdc1e8) | show or explain prior work | required | demonstrate an automation or AI agent you built that is still running in production. |
| [PERGOLUX](https://jobs.ashbyhq.com/pergolux/1ce72725-c069-43c5-9736-18dde7fdb8f5) | application work material | required | Send your CV and a short note on a CRM or integration project you are proud of |
| [Productboard](https://jobs.gem.com/productboard/am9icG9zdDrFg9_6wgyO86zOcY8VFSvy) | show or explain prior work | required | You have vibe coded something interesting. Show us what you’ve made! |
| [imago stock & people GmbH](https://gtmjobs.xyz/jobs/gtm-engineer-ai-agents-automation-fmd-imago-stock-people-gmbh-recgmjqred2jnvxb1) | show or explain prior work | required | you can show us examples |
| [MotherDuck](https://jobs.ashbyhq.com/MotherDuck/20df87d4-bcb0-42d3-b302-7266fe0830da) | show or explain prior work | required | a walkthrough of a workflow or agent you've built |
| [Roboflow](https://jobs.ashbyhq.com/roboflow/687549b2-b4b3-49ee-9e05-f0393e669db4) | public work or publishing | encouraged | The best way to stand out is to write about something you’ve built with Roboflow or contribute to one of our open source projects |
| [Roboflow](https://jobs.ashbyhq.com/roboflow/687549b2-b4b3-49ee-9e05-f0393e669db4) | hiring exercise | required | Technical Assessment |
| [Nectar Social](https://jobs.ashbyhq.com/nectar-social/e1f14da6-3db4-40fe-b518-b7da26049d16) | show or explain prior work | required | You've run outbound or growth experiments and can show what moved the number |
| [Chatbase](https://jobs.ashbyhq.com/chatbase/85b3cce4-a14a-4c97-8d29-66e34a67f37a) | hiring exercise | required | A short take-home based on real work |
| [Runware](https://apply.workable.com/j/EA6FC77511) | show or explain prior work | required | can explain the commercial problem, what you built, and the results achieved. |
| [CaptivateIQ](https://jobs.lever.co/captivateiq/7eeba044-5350-427e-bfc4-af60d5679645) | show or explain prior work | required | You’ve vibe-coded something interesting. Show us what you’ve made! |
| [Versapay](https://jobs.lever.co/versapay/3a09e6e5-743d-41f9-9a2d-6f0973aebaa5/apply?lever-source=LinkedIn) | show or explain prior work | required | with numbers to show it. |
| [Rapidworks](https://www.linkedin.com/jobs/view/4484470891) | show or explain prior work | required | with examples of systems you’ve shipped. |
| [gigarev](https://gigarev.com/careers/gtm-engineer/india) | application work material | required | Send your CV and the role-specific examples listed here. |
| [Planhat](https://jobs.ashbyhq.com/planhat/659d1071-3218-4137-ad1a-fbcd5fe968ce) | show or explain prior work | required | If you have built something real, show us. |
| [Planhat](https://jobs.ashbyhq.com/planhat/659d1071-3218-4137-ad1a-fbcd5fe968ce) | public work or publishing | preferred | Side projects, open-source tools, public write-ups or a GitHub that shows you build for fun. |
| [SPREAD AI](https://spread-gmbh.jobs.personio.de/job/2884561) | public work or publishing | preferred | A side project, newsletter, or LinkedIn presence that shows you can create demand |
| [SPREAD AI](https://spread-gmbh.jobs.personio.de/job/2884561) | hiring exercise | required | a 3-hour work sample you do on your own time |
| [Securin Inc](https://www.linkedin.com/jobs/view/4490005485) | application work material | required | send us your CV with a short note on one system you built and how you knew it was working. |
| [Securin Inc](https://www.linkedin.com/jobs/view/4490005485) | hiring exercise | required | The practical assignment with a review call |
| [Justworks](https://boards.greenhouse.io/justworks/jobs/8383270?gh_jid=8383270) | show or explain prior work | required | Show us; a GitHub link or demo beats a certification. |
| [Genius AI](https://jobs.ashbyhq.com/geniusai/c730cbe4-b8d1-4f51-b5fc-cee684075ca5) | show or explain prior work | required | you can walk us through the code and why you built rather than bought |
| [Sainapse](https://jobs.ashbyhq.com/sainapse/a2359ef0-9eff-4cfa-baf5-acaa8c524980) | show or explain prior work | required | Evidence that your work created pipeline or revenue: show the baseline, timeframe, result, and your personal contribution. |
| [Vega](https://jobs.ashbyhq.com/vegatech/9cf6e4fd-5063-4744-adac-d7d837c45b45) | show or explain prior work | required | You've shipped automations you can walk us through. |
| [Fonio.Ai](https://jobs.ashbyhq.com/fonio/f1b58a35-d9c9-43bb-958a-c1496329b991) | hiring exercise | required | 45 min case study discussion |
| [sun.store](https://www.linkedin.com/jobs/view/4490746176) | application work material | required | Send us your CV or LinkedIn profile and, most importantly, examples of something you've built |
| [sun.store](https://www.linkedin.com/jobs/view/4490746176) | hiring exercise | required | Practical task (up to 4 hours) |
| [MVP1 Ventures](https://www.linkedin.com/jobs/view/4489552640) | show or explain prior work | required | You should be comfortable demonstrating actual workflows, integrations and AI agents you have built |
| [Nylon](https://jobs.ashbyhq.com/nylon/680fc0f6-d81b-4f39-b62e-117583def599) | application work material | required | Alongside your CV, include a short note about one data or automation problem you've solved for a sales team and how you did it. |
| [Nylon](https://jobs.ashbyhq.com/nylon/680fc0f6-d81b-4f39-b62e-117583def599) | encouraged work material | encouraged | Links to anything you've built (repos, Clay tables, dashboards, write-ups) are welcome. |
| [Sellent](https://www.linkedin.com/jobs/view/4490736496) | encouraged work material | encouraged | Feel free to include a campaign or workflow you’re proud of. |
| [Crunchr](https://crunchr.jobs.personio.com/job/2889663) | show or explain prior work | required | you can show what you built and what it changed. |
| [GTM Base](https://join.com/companies/gtmbaseio/jobs/16902792-senior-gtm-engineer) | application work material | required | As part of your application, share your Clay tables: |
| [GTM Base](https://join.com/companies/gtmbaseio/jobs/16902792-senior-gtm-engineer) | hiring exercise | required | For shortlisted candidates, we'll do a paid build challenge |
| [Tutor Intelligence](https://jobs.lever.co/tutorintelligence/3f819be3-461c-4081-a2f1-52f21adaae47) | show or explain prior work | required | You've architected and shipped a real system end to end, whether product, internal tooling, or infrastructure, and can explain the design choices behind it. |

## Interpretation for Rahul

Keep proof and honest explanation in the strategy. Retained employers ask for different forms of evidence, and some explicitly request a resume alongside that evidence. Read the actual instructions when applications resume. A synthetic assistant-written demonstration does not satisfy requests for adopted production systems or measured commercial results.

Do not prioritize companies automatically because they request a portfolio. Company problem importance, location eligibility, experience requirements, candidate readiness, compensation and genuine hiring intent remain separate decisions. Secfix stays the active demonstration under the existing sequence. No application or contact is authorized by these counts.

## Identity and verification limits

Role identities are canonical posting identities, not deduplicated by company name. Employer counts are shown both with original keys and with the provisional IMAGO alias group. The two IMAGO roles stay two posting records; the shared employer grouping is an explicit sensitivity assumption, not a live legal-entity verification. Other possible aliases and parent-company relationships were not merged automatically.

Source completeness remains unverified, particularly in noisy extracts with related listings and site navigation. Positive evidence must belong to the actual role, not a footer or company description. This check has no independent full second coding pass. All source spans are mechanically verified against the retained descriptions; that checks transcription, not semantic correctness.
