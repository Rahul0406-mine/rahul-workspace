**Overview**

By the time an agency has built two or three dept-level Brains in Phase 2 - a Creative Brain, an Account Brain, a Strategy Brain - the next question lands: how do they share signals without leaking? The Account Brain knows what each client briefed and what changed mid-flight; the Creative Brain needs that context to produce work that lands first time. The Strategy Brain knows the cultural and category insights; the Media Brain needs them for audience-segment plans. The Studio Ops Brain knows who is available; every dept Brain needs that to schedule realistically. This lesson covers the patterns for cross-Brain data sharing - shared embedding spaces, federated retrieval, the router pattern, the agency-orchestrator pattern - and the failure modes to design against, including privilege escalation across Brains, leakage across conflict walls, and content drift between depts that should be agreeing on a single number.

---

**Why Cross-Brain Sharing Matters**

An agency is not a set of independent depts. The interesting questions cross dept lines:

- "Which strategic insights from the last three pitches we won correlate with the brand voice principles those clients later approved at launch?"
- "What capacity is committed against the next two months of in-flight campaigns, and where will we miss delivery if the new pitch lands?"
- "Which media-mix patterns on previous beverage campaigns drove the strongest brand-tracking lifts?"
- "How does the senior creative bench line up with the renewal calendar for the top-five retainers?"

An agency that solves Phase 2 by building five sealed dept Brains gets five smart silos and zero agency-level intelligence. Cross-Brain sharing turns Phase 2 into a substrate, not a collection - and the substrate is where pitch-win lift compounds year over year.

The same design that enables cross-Brain answers can leak: a junior account exec's query for "how did we approach the last category leader pitch" could pull from the Creative Brain's unreleased work if the access map is loose; a media planner's query for "what is our staffing model" could pull from the Studio Ops Brain's individual rate cards if the boundary is wrong. Sharing needs the same access-parity discipline that lives inside each Brain, plus the conflict-wall pattern from Lesson 2 extended across cross-Brain edges.

---

**Four Patterns For Cross-Brain Sharing**

There are four architecture patterns most agencies will choose from. They are not mutually exclusive - a mature agency runs more than one.

- **Shared embedding space with cross-Brain access policies.** All dept Brains write into the same vector database, with chunk-level metadata naming the originating dept, the client, the conflict-wall membership, and the cross-Brain access policy. A query from the Account Brain can retrieve Creative Brain chunks tagged "shared-with-account" and matching the user's client assignment; it cannot retrieve "creative-only" chunks or chunks from a conflict-walled client. Simplest operationally - one index, one retriever - and works well at small client count.
- **Federated retrieval with a router.** Each dept Brain owns its own vector DB; a cross-Brain router sits in front and decides which Brains to query. A "what did we promise the client and what is in the work" query routes to Account Brain + Creative Brain in parallel, merges chunks, synthesises an answer. Router applies access policy and conflict-wall membership at the boundary. Scales better for network agencies and holdco-owned shops; more complex operationally.
- **Cross-Brain queries through a shared retrieval layer.** Middle path: dept Brains index into separate logical namespaces in a shared vector DB. The retriever queries multiple namespaces with access filters per namespace. The common starting point for an independent agency moving past three dept Brains.
- **The agency-orchestrator pattern.** An agency-level Brain sits above the dept Brains. It does not store content directly; it calls each dept Brain as a sub-retriever, merges results, synthesises. This is the pattern Conducting AI's enterprise design is being built around. Maps cleanly to the Sub Agent architecture in the next lesson.

Most early Phase 2 agencies start with pattern 1 and graduate to pattern 4 as the dept Brain count grows past three.

---

**Cross-Brain Access Policies: The Real Design Work**

The architecture is the easy part. The hard part is deciding which content is shared across which Brains, and under what conditions. A useful frame:

- **Default-isolated, explicit-shared.** A chunk in the Creative Brain stays there unless explicitly tagged for cross-Brain sharing. The opposite default creates leakage by neglect - and in an agency holding competing client accounts, leakage by neglect loses retainers.
- **Tier content by sensitivity.** Three tiers usually suffice: **agency-wide-shared** (case studies, capability decks, anonymised pitch-win rationales), **dept-cross-shared** (released brand voice principles shared from Creative to Account and Strategy; capacity windows shared from Studio Ops to Account), **dept-only** (salary and freelance rate cards, unreleased work, embargoed launches, conflict-walled accounts, pitch-active content).
- **Direction matters.** Sharing is asymmetric. The Strategy Brain can pull aggregate brand voice patterns from the Creative Brain; the Creative Brain cannot pull individual client commercial terms. Each cross-Brain policy is a directed edge.
- **Conflict walls propagate across edges.** The agency-specific extension. A cross-Brain edge between the Creative Brain and the Account Brain still respects the conflict wall between Client X's beverage team and Client Y's beverage team. Sharing tags never override conflict-wall tags.
- **Time-bound sharing.** Pitch-active content moves to "agency-wide-shared" only after the pitch closes. Unreleased brand voice work moves to "dept-cross-shared" only after launch. Metadata expiry the retriever respects.
- **User-context propagation across Brains.** When a query crosses from one Brain to another, the user's identity, role, client assignments, and conflict-wall membership go with it. A junior copywriter querying the Account Brain through a router does not get an elevated identity context. This prevents privilege escalation across Brains.

---

**The Failure Modes To Design Against**

Cross-Brain architectures have predictable failure modes, and the agency-specific ones are worth surfacing explicitly:

- **Privilege escalation across Brains.** A junior account exec querying the Creative Brain via a router inherits Creative-Brain-default permissions instead of their own. Result: they retrieve unreleased brand voice work. Fix: identity context propagates from origin and is the binding scope at every Brain queried.
- **Conflict-wall leakage across edges.** A senior creative on Client X's beverage account queries the Account Brain for "how do we structure beverage scopes" and the router pulls Client Y's beverage SOW because the cross-Brain edge did not carry the conflict-wall tag. Fix: every edge carries conflict-wall propagation as a non-optional clause; default-deny on ambiguous wall membership.
- **Leakage from one dept to another.** A rate-card chunk in the Studio Ops Brain gets mis-tagged as "shared-with-account" during a sync, and an Account Brain query pulls it into a client-profitability answer. Fix: default-deny on missing tags, audit weekly, quarantine any shared chunk without a named owner.
- **Stale shared content.** The Account Brain shares "current client status" with the Creative Brain. Status updates after a difficult Friday call; the Creative Brain's cached copy lags. The senior CD sees a three-day-old status on Monday. Fix: shared chunks reference the originating Brain at retrieval time rather than caching.

A fourth, subtler failure: **mismatched embedding models across Brains.** If the Creative Brain runs on Voyage and the Strategy Brain runs on OpenAI text-embedding-3, retrieval across the two is incoherent. Standardise on one embedding model across all dept Brains and re-embed when the model upgrades.

---

**The Audit Layer At The Boundary**

Cross-Brain queries need the same audit logging the in-Brain queries have, plus one additional field: the cross-Brain access decision, including conflict-wall application. Every cross-Brain retrieval logs originating Brain, destination Brain, user identity context, client and wall membership, policy applied, chunks returned, and chunks filtered. Same evidence stream the client info-sec posture from Lesson 2 depends on.

The audit log is the source-of-truth for "is the cross-Brain policy actually being applied" - the question a General Counsel or enterprise client procurement team will ask the first time someone reports an unexpected retrieval.

---

**What This Means For You**

- **For the Managing Director / Founding Partner**: cross-Brain sharing turns dept-level intelligence into agency-level intelligence. It also fails most loudly when it leaks across a conflict wall or a freelancer rotation. Treat the cross-Brain access policy as a board-level governance artefact, on the same plane as the conflict-management policy.
- **For the General Counsel / Head of Operations**: conflict-wall propagation across cross-Brain edges is the design clause that protects the agency's hardest client commitments. Co-sign the policy and review the audit log quarterly. Shows up in the SOC 2 evidence pack and client info-sec response.
- **For the AI Lead**: pick a pattern early and stick with it for 12 months. Switching mid-flight is expensive and disruptive. Standardise on one embedding model across all dept Brains. Build a quarterly review cadence into the policy itself.
- **For Dept Leadership (ECD, Account Director, Strategy Lead, Media Director, Studio Ops Lead)**: define your dept's sharing tiers in plain language. Agency-wide, cross-dept, dept-only. Vague intent translates to ambiguous tags and default-deny content gaps. Be specific about which client content escapes to which Brain.
- **For Individual Contributors (writers, planners, account execs, designers, producers)**: when you see a cross-Brain retrieval that looks weird ("the Creative Brain answered my brand voice question with what looked like a different client's doc"), flag it immediately. Cross-Brain boundary calibration depends on real-world signal more than any other Brain governance area.

---

**Apply It**

Before standing up the second dept Brain, write the cross-Brain sharing policy: which dept Brains exist, which sharing edges connect them, what tiers of content move along each edge, how conflict walls propagate, and what the access propagation rules are. Pick one of the four patterns. Build the audit log at the boundary from day one. MD, General Counsel, and AI Lead co-sign with each dept head. The policy is also the input to Lesson 4, where Sub Agents will start consuming the cross-Brain map.
