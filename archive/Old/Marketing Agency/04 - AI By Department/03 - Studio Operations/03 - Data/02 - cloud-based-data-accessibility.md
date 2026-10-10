**Overview**

AI agents act on whatever data they can reach. If the data lives across spreadsheets, on-prem servers, and three SaaS tools nobody has logged into in months, the agent operates with partial vision - and confident-but-wrong outputs follow. Cloud-based, API-accessible systems are the substrate that lets agents read in real time, write back atomically, and stay scoped to what each workflow actually needs. The shift isn't "move to the cloud" - most teams already have. The shift is treating each system as a programmatic surface, not a UI to log into.

---

**Why It Matters**

- **Real-time visibility.** Agents need fresh state. A 24-hour stale field means the agent acts on yesterday's reality - wrong stage, wrong owner, wrong context.
- **Cross-system context.** Most agent workflows span 2-5 systems (CRM + support + billing, or ATS + LinkedIn + payroll). If any one is fragmented, the agent operates blind on that dimension.
- **Scalability.** Cloud-native systems handle the read/write volume agents generate without rate-limiting your team. On-prem or single-tenant DBs often choke at the 10× agent-traffic point.
- **Auditability.** Every cloud system worth using logs reads + writes by service account. If you ever need to prove what an agent did and when, you'll need that trail.

---

**Best Practices**

1. **Single Source of Truth Per Data Type.**
2. - Pick one canonical system per data type: one CRM, one ATS, one billing system, one warehouse. Resolve conflicts upstream, not in the agent's prompt.
   - Sync everything else into that system (or its warehouse mirror) - the 12-spreadsheets pattern is the most common silent killer of agent reliability.
3. **API-First, Not UI-First.**
4. - Prefer systems with strong, documented APIs (REST or GraphQL) and webhook support. Closed systems that require browser automation will break - usually right before your biggest demo.
   - Audit your stack: any system the agent needs but lacks an API is a future blocker. Either find an iPaaS bridge (n8n, Workato, Tray) or budget a replacement.
5. **Scoped Service Accounts Per Agent.**
6. - Each agent gets its own service account, not a shared admin credential or a borrowed human user. Scope to the minimum read/write surface needed.
   - Use role-based access controls (RBAC): the Lead Routing agent reads leads but doesn't see closed-won revenue; the Compliance agent reads sanctions data but doesn't touch sales pipeline.
   - Audit access quarterly. Revoke credentials when an agent is decommissioned or retrained.
7. **Audit Logs and Data Residency.**
8. - Confirm your cloud systems log all agent reads and writes with timestamp + service-account ID. This is your only line of defence if an agent ever does something you didn't expect.
   - Know where your data lives. EU customer data in a US warehouse is a GDPR liability. Pin per-region routing if you operate across jurisdictions.

---

**Implementation**

- Map the **2-5 systems each agent touches** before deploying. List which is read-only, which the agent writes back to, and which it reconciles.
- Stand up an **ETL/ELT or reverse-ETL layer** (Fivetran, Airbyte, Census, Hightouch) if your systems can't talk directly. Don't build point-to-point integrations - they don't scale past 3-4 connections.
- Issue **scoped service accounts** per agent before granting any production access. Never share credentials across agents.

---

**Impact**

- Agents act on current state, not yesterday's stale data - fewer confident-but-wrong outputs.
- Cross-system context becomes available: agents can read a CRM lead, a support ticket history, and a billing record in one decision.
- Audit trail makes compliance and post-incident review actually possible.
- Onboarding new agents takes hours instead of weeks once the access pattern is templated.

---

**Conservative Development Route:** Confirm your existing systems are cloud-hosted with API access. Stand up scoped service accounts for the first 2-3 agents. Use existing integrations where they work; bridge gaps with iPaaS.

---

**Aggressive Development Route:** Move to a cloud-native, warehouse-anchored stack with real-time CDC pipelines (Fivetran, Estuary). Centralise identity + access through a single IAM layer (Okta, Auth0). Pre-issue per-agent service accounts as part of agent provisioning.
