**Overview**

Agents act on whatever state the system shows them at decision time. If the data is 24 hours stale, the agent acts on yesterday's reality - wrong stage, wrong context, wrong recommendation. The cadence at which data flows into your systems of record sets the upper bound on how good your agents can be. Match the cadence to the decision speed: high-velocity work needs near-real-time data; longer-cycle work can tolerate batch.

---

**Why It Matters**

- **Accuracy and relevance.** A lead-routing agent acting on a 12-hour-stale account state will route inbound to whoever owned it yesterday, not whoever owns it today.
- **Trust and adoption.** Users abandon agents that show outdated information. The first time the agent recommends following up on a deal that closed last week, trust collapses.
- **Feedback loops.** Agents improve from corrections. If overrides and outcomes don't flow back to your warehouse for a week, the retraining loop is a week behind.
- **Operational signal.** Broken pipelines are silent failures. By the time a forecast is wrong, the upstream sync has been failing for days.

---

**Best Practices**

1. **Match Frequency to Decision Speed.**
2. - High-velocity workflows (inbound triage, live support, real-time recommendations) need minute-or-better cadence via CDC streams or webhook-driven syncs.
   - Daily-cycle workflows (rep prep, weekly planning, content production) need hourly to twice-daily.
   - Longer-cycle workflows (board prep, quarterly forecasting, strategic review) can run on daily nightly batch.
   - Map each agent workflow to its required cadence before deploying - over-syncing wastes money; under-syncing breaks trust.
3. **Automate the Pipeline, Not the Repair.**
4. - Use ETL/ELT tools (Fivetran, Airbyte, n8n, Stitch) for the lifting. Don't write per-source bespoke scripts unless the source has no off-the-shelf connector.
   - Build for idempotency: every sync run should be safe to replay. Late-arriving data, out-of-order events, partial failures are normal.
5. **Track Data Latency as a Metric.**
6. - Measure end-to-end latency: from event occurring (call ended, ticket created, signature collected) to agent visibility. Set a target per workflow.
   - Dashboard it. When latency drifts up, you'll catch the broken pipeline before the bad forecast lands on a leadership desk.
7. **Validate at Ingest.**
8. - Run schema checks at ingest (Great Expectations, dbt tests, platform-native validation). Reject malformed records to a quarantine, not into production.
   - Alert on anomalies: negative values where positive is expected, missing required fields, sudden volume drops or spikes.
9. **Own the Alert.**
10. - Decide who responds when a 2am sync fails. It's not "the team" - it's a named person or a named rotation, with an escalation path.
    - For mission-critical workflows, pair primary alerts with a secondary channel (Slack + email + PagerDuty) so a single channel failure doesn't silence the warning.

---

**Implementation**

- Create a **data cadence map**: every agent workflow, its required latency, its source systems, its current latency.
- Stand up **automated sync pipelines** with idempotency and replay capability.
- Wire **latency dashboards + alerts** with a named owner per sync.
- Document the **runbook** for common failure modes: source API down, schema change broke the parser, downstream system rejected the batch.

---

**Impact**

- Agents act on current state. Recommendations and routing reflect today, not last week.
- Broken pipelines are caught early - usually before users notice.
- Forecasts and dashboards become trustable because they're tied to a known-good data freshness SLA.
- Feedback loops actually loop: overrides land in the retraining dataset within the latency window.

---

**Conservative Development Route:** Nightly batch syncs for foundational data, hourly for high-velocity workflows. Set latency targets and dashboard them. Expand frequency as agent reliance increases.

---

**Aggressive Development Route:** Real-time CDC (Fivetran HVR, Estuary Flow, Debezium) across all critical systems. Sub-minute end-to-end latency on high-velocity workflows. Streaming validation and anomaly detection.
