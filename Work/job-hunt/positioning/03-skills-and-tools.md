# Skills and tools

STATUS: TARGET CAPABILITIES. Tool names below are options, not claims of proficiency or purchasing decisions.

## What the historical study supports

The local [skills ranking](../../../archive/Job Hunt Before Nov/Work/job-hunt/skills-ranking/skills-ranking.md) counted 302 distinct usable job descriptions at 245 companies, collected on 2026-10-25. It used automated matching and includes duties, requirements, preferences and mentions. Broad categories can overcount relevant demand. Some example matches in the source are visibly noisy. Treat the ranking as directional input for project choice, not a validated market census or proof of current demand.

Selected counts: workflow automation 271, integrations 258, enrichment 187, reporting 178, revenue operations knowledge 224 and cross-functional collaboration 202. These show why a tool-only curriculum would be incomplete.

The 177 generic customer relationship tool matches are a category of generic wording. They are not the union of all named customer relationship tools. Salesforce has 172 matches and HubSpot 119; do not add overlapping counts or call 58.6 percent total category coverage.

## Depth priorities

| Priority | Capability | What to prove |
| --- | --- | --- |
| First integrated build | Buyer and problem definition, clean account data, enrichment provenance, explicit qualification, routing, reliable writes, basic funnel measurement | A bounded workflow with explained decisions and failure tests |
| Next depth | Experiment design, automation operation, handover and adaptation | Another person can inspect the result; new requirements do not silently break it |
| Adjacent exploration | Activation, onboarding, retention, expansion and partner workflows | One bounded demonstration per selected question, reusing the same data foundation |
| Later specialization | Large-scale warehouses, complex attribution, advanced agents or multi-system administration | A real problem that needs the complexity, plus access and acceptance criteria |

Initial depth is a focus, not a claim that other capabilities are irrelevant. The [lifecycle guide](09-commercial-and-lifecycle-capabilities.md) defines what working depth means for each family.

## Choose a stack from the problem

Proposed local first stack: a file-backed database for account and event data, Python for deterministic transforms, and a local workflow runner or script for orchestration. Use a local customer-tool substitute until a real integration is justified and authorized. This is a proposed starting point, not a new rule replacing company requirements.

| Decision | Use when | Simpler alternative and tradeoff |
| --- | --- | --- |
| Python transform | Validation or matching needs explicit logic and reproducible tests | Spreadsheet for a small inspectable batch; harder to replay consistently |
| n8n workflow | Several systems and human-visible steps need orchestration | Script for one controlled pipeline; less visual but fewer moving parts |
| HubSpot or Salesforce | The target company's work requires that system and access exists | Local contract-compatible sink; proves logic, not vendor administration |
| Clay or Apollo | A specific enrichment task needs their fields and available access permits it | Small hand-labeled public or synthetic dataset; proves methodology, not tool proficiency |
| Language-model research step | Unstructured evidence needs extraction or summarization | Deterministic rules when inputs are structured; easier to verify and cheaper to operate |
| Warehouse | Volume, history or cross-system joins justify it | Local database for a small demonstration; limited operational scale |

Free tools first. A tool with a paid plan does not authorize spending, activating a trial or using credits. Tool access is a cycle decision recorded before execution.

## Competence levels

Use these labels per capability, never one global label for the person:

- Awareness: can explain the purpose and identify a suitable problem. No implementation claim.
- Demonstrated: built a reproducible local example and tested specified inputs. No production claim.
- Reliable demonstration: tested failures, recovery and a changed requirement, with limitations documented.
- Operated: used in a real permitted workflow, with monitoring and maintenance evidence.
- Outcome supported: observed a measured result with a defined baseline and appropriate uncertainty. A causal claim requires a design supporting causality.

Documentation use and assistance are allowed at every level. "Without help" is not the expert test. Explain the mechanism, review generated work, diagnose defects and defend choices. Tool-specific competence requires using that tool, not a substitute with similar behavior.

## Operational source boundaries

Official documentation supports vendor behavior and configuration. It does not prove that Rahul has implemented it. Product limits and available features can change. Recheck relevant official pages when executing a real integration; the checked references and their scope are in [sources and coverage](13-sources-and-coverage.md).
