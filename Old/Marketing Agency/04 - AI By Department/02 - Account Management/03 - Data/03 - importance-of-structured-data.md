**Overview**

Agents make decisions on structured data - fields, tags, statuses, scores - and use unstructured data (notes, calls, emails) for context. A pipeline stage, a risk score, a routing destination: these have to be unambiguous values, not free text. The teams that scale AI past the pilot stage are the ones who treated their schema as a contract before deploying agents, not as a thing they'd clean up later.

---

**Why It Matters**

- **Deterministic agent behaviour.** A score field that's a number behaves predictably. A "priority" field that's free text reads as "high", "High", "HIGH", "urgent", and "P1" - and the agent fragments into branches that all need to be tested.
- **Cross-team interoperability.** When marketing's "MQL" doesn't match sales' "MQL" doesn't match the agent's "MQL", the routing logic silently misfires. Schema agreement is the prerequisite for handoffs.
- **Versioning and change management.** When a field changes meaning (an SLA tier added, a stage renamed), downstream agents need to know. Without versioning, you ship surprises.
- **Audit and explainability.** Structured fields let you trace why an agent did what it did. Free text doesn't.

---

**Best Practices**

1. **Define the Critical-Field Set Per Workflow.**
2. - For each agent workflow, list the 10-20 fields the agent reads from or writes to. These are your critical fields; treat them as a contract.
   - Document each field: name, type, allowed values, required-at-creation rules, what happens if it's missing. One page per workflow.
3. **Standardise Definitions Across Teams.**
4. - Agree on what each shared concept means. What's a "customer" - an account, a contact, a billing entity? Same definition in every system that touches it.
   - Catch the silent mismatches: marketing's "lead" vs sales' "lead", finance's "revenue" vs CRM's "ARR". Pick one. Document it. Update systems to match.
5. **Validate at the Point of Entry.**
6. - Use platform-native validation (CRM required fields, ATS workflow rules, schema checks at API ingest) to catch malformed records before they reach the agent.
   - Add automated tests (Great Expectations, dbt tests, or built-in platform rules) for the critical-field set. Run them on every batch.
7. **Version Your Schema.**
8. - When a field's meaning, type, or allowed values change, give it a version number and a changelog entry. Notify the agents (and humans) that depend on it.
   - For high-impact changes (renaming a stage, splitting a field), run a transition period where both old and new values are supported.
9. **Enrich Strategically, Not Exhaustively.**
10. - Use enrichment tools (Clearbit, ZoomInfo, LinkedIn Sales Navigator, or industry-specific equivalents) to auto-populate the fields agents actually need - not every available field.
    - More enrichment ≠ better. Each enriched field is a maintenance commitment.

---

**Implementation**

- Run a **critical-field health audit** before each agent goes live: completeness, format consistency, conflict rate. Require ≥95% completeness on the top 5 fields.
- Document the **one-page schema** per workflow. Store with the agent's prompt or in a shared schema registry.
- Wire **automated validation** into your data pipeline so agents never read malformed records.
- Establish a **schema-change protocol**: who proposes, who reviews, who notifies downstream consumers, how long the transition lasts.

---

**Impact**

- Agents make consistent decisions across the same input - no more "why did it route this one differently?"
- Cross-team workflows actually compose. Marketing's output is sales' input is the agent's input.
- Schema changes stop breaking production silently.
- The org graduates from "let's clean up the CRM" to "our schema is a maintained asset".

---

**Conservative Development Route:** Lock the schema for one workflow. Audit its critical fields, document the contract, validate at entry. Expand to the next workflow only after the first is stable.

---

**Aggressive Development Route:** Stand up a central schema registry (e.g. dbt + Confluent Schema Registry, or a custom catalog). Continuous validation pipelines on every system of record. Treat schema PRs like code PRs - reviewed, versioned, deployed deliberately.
