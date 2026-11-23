# Planhat: master document

Written November 19, 2026 in the eleven section format. Sources are listed in [the supporting records](../company-research/planhat/) (s-01 to s-08; claims ph-c01 to ph-c13). Evidence labels: **observed** (read on a page or board record), **claimed** (a company or third party statement), **inferred** (our reasoning), **unknown**.

Ranking rule: problems ranked by size and impact only (decision 237).

Limits, stated first: first pass, no independent review; the study checker and research gate were not run. Read through the fetch tool as summaries: planhat.com, the Pi page, a Gartner press article, the Gainsight comparison page. Read as search excerpts only: funding, headcount, help center and editorial pages, third party comparisons. Read fully: the hiring board data and saved posting. Not reached: the application form (script rendered), the blog index (404), pricing, review sites, LinkedIn and X, any primary funding statement after 2022.

## 1. Verdict and top problems

Planhat (planhat.com) sells Planhat OS, a customer platform for business-to-business software companies: customer success, renewals, professional services and sales on one record, branded a "next generation CRM", with an AI agent called Pi (observed on its own site, ph-c02). Vertical: customer success and commercial platforms.

**Is the role open now: yes.** Listed on its public board on 2026-11-19, published 2026-11-11 (observed, ph-c01).
**Location:** London, on site, no remote or secondary location, no pay shown. India eligibility unknown. Location does not reject the role.

**Verdict: research case, worth reading further.** Core title, and the duties (agentic workflows, Clay and n8n, MCP integrations, build versus buy, run Planhat on Planhat) match the GTM engineer craft; the posting states no years and says it cares more about what was shipped than where you studied. Large gaps to check honestly: Salesforce code depth and shipped systems used daily by sales teams. Pay unknown, relocation and work authorisation unknown. Applications stay deferred; no outreach drafted.

**Largest conditional problems (size and impact; conditional risks, not proven failures):**
1. Selling a full CRM and a new agent to buyers who keep Salesforce as system of record, while hiring sales fast. Size 5, impact 5; evidence weak (inferred).
2. Using its own usage and conversation signals to route work for its own reps and customer success staff, as the "Planhat on Planhat" duty implies. Size 4, impact 5.
3. Pi on waitlist and limited rollout; proving it to the base while AI tools multiply. Size 4, impact 4.

## 2. Company at a glance

| Item | What is known | Label, source |
| --- | --- | --- |
| What it is | Planhat OS: CRM plus customer success, renewals, professional services; Pi agent | claimed, s-02 |
| Customers named | Intelerad, Firstup, Fluxx, DrFirst, Wiz, Nasdaq, Dropbox, Nutanix, S&P Global; count not given | claimed, s-02, s-05 |
| Recognition | Gartner customer success leader 2024, 2025, 2026 | claimed, s-05 |
| Funding | 50 million dollar Series A, April 2022; nothing later found; valuation conflicting | claimed, s-03 |
| Headcount | 171 to 500 depending on source | claimed, conflicting, s-03 |
| Headquarters | Stockholm or Los Angeles (conflicting); hubs Stockholm, London, New York | claimed, conflicting, s-03 |
| Open roles | 42, all on site, mostly sales and deployment | observed, s-01 |

## 3. The role

London, on site, full time, department Ops, team GTM Operations and Strategy. Pay not shown. Apply page: https://jobs.ashbyhq.com/planhat/659d1071-3218-4137-ad1a-fbcd5fe968ce/application (form not read). Details in opportunity.yaml and posting-snapshot.md.

## 4. What the posting asks (observed)

Shipped AI systems used daily by go-to-market teams; JavaScript or TypeScript integrations; Salesforce declarative and code; LLM APIs; RevOps or GTM systems background; SQL, deduplication, enrichment waterfalls; Clay, n8n, Make, warehouse and reverse extract-transform-load. Nice to have: Planhat, Gainsight or ChurnZero, certifications, public GitHub, founder or agency experience. No years stated.

## 5. What the work is (observed from the posting)

Agentic workflows for account research, signals, outreach, renewal and expansion; running Planhat's own go-to-market on Planhat and feeding Product; signals into routing; integrations and an MCP connection; build versus buy pilots; documentation and enablement. Success: productivity, pipeline acceleration, data quality, adoption.

## 6. Product and market

Planhat is moving from customer success tool to a whole CRM plus agent (claimed). Pi has role variants (customer success, professional services, renewals, sales, account management, support beta), launched late October 2026 with a waitlist (claimed, ph-c03). A public MCP server lets Claude connect to Planhat by OAuth, and MCP plugins let Pi reach Slack and Google Drive (claimed from excerpts, ph-c06).

## 7. Competitors

Gainsight (closest, vendor page read), Salesforce, HubSpot, Totango, ChurnZero, Vitally, Gong and Clari as adjacent, do-it-yourself agents on Claude or ChatGPT, Zendesk and Intercom for support. Only Gainsight material was read; others inferred. Detail in competitors-long-list.yaml.

## 8. Problems, ranked by size and impact

See section 1 and findings.yaml. Fourth: data quality across Salesforce, Planhat, enrichment and warehouse feeding agents (size 3, impact 4, inferred).

## 9. Content

Thin first pass: blog index unreachable. Public technical documentation on MCP and agents is detailed and usable for building demonstrations; customer stories lean on vendor numbers; no public go-to-market operations writing found (weak, absence). Detail in content-analysis.yaml.

## 10. Conditional build proposals

Hypothetical demonstrations on permitted public or synthetic data only. They do not establish company failures, access, adoption or results. Ranked by company impact; none is selected for execution.

1. Synthetic Salesforce and Planhat record sync with deduplication and conflict handling.
2. Synthetic signal scoring and renewal brief with evaluation and logging.
3. Mock server shaped like the published Model Context Protocol interface, with no access to Planhat accounts.

Additional problem questions retained for research, with no current build proposal:

- Data quality feeding agents.

These three proposals retain the first three items in the existing impact-ranked inventory. They are a bounded research shortlist, not a validated build choice. Proposal one addresses the highest-ranked question; proposals two and three address the next two. The ranking is provisional because internal impact has not been measured.

Only these three are current proposals. Other problems remain research questions; older proposal wording is retained in supporting records as historical. Applications remain deferred. Secfix stays the first active demonstration. Assistant-generated work does not establish Rahul’s own competence.

## 11. Uncertainties and next steps

Unknown: pay, work authorisation and India eligibility, interview process, true headcount, headquarters, chief executive name (two names in sources), whether the application form asks for extra proof. Next, if pursued: read the blog and editorial pages in full, check G2 reviews, find a Planhat employee posts on go-to-market operations, confirm board status again before any decision. Applications deferred. Adversarial test result: identity and open status solid; competitive and problem claims medium to low confidence (adversarial-test.yaml).

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01 Ashby public board for Planhat (42 jobs) and the role record (2026-11-19; fully, as structured data; saved in raw/): https://api.ashbyhq.com/posting-api/job-board/planhat?includeCompensation=true
- s-02 Planhat home page (2026-11-19; fetch summary only (not raw text)): https://planhat.com
- s-04 Planhat Pi page (2026-11-19; fetch summary; says no integrations named and a waitlist button): https://www.planhat.com/pi
- s-05 Trade press on Gartner 2026 and Pi announcement (2026-11-19; fetch summary): https://www.martechcube.com/?p=324496
- s-06 Search summaries of Planhat editorial, developer and help center pages (Pi story, MCP server, connect Claude by OAuth, MCP plugins, customer success editorial) (2026-11-19; search excerpts only): https://www.planhat.com/developers/ai/mcp-server/
- s-07 Planhat page comparing itself with Gainsight (2026-11-19; fetch summary; interested source (vendor)): https://www.planhat.com/request-a-demo/vs-gainsight
- from opportunity.yaml: https://jobs.ashbyhq.com/planhat/659d1071-3218-4137-ad1a-fbcd5fe968ce/application
