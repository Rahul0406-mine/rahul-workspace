**Overview**

A Phase 2 Brain that ignores permissions is the agency credibility incident waiting to happen and, just as practically, a client-NDA breach that ends a retainer inside a week. The Brain layer needs the same access discipline the rest of the agency runs on - and tighter, because agencies hold material under more confidentiality walls than almost any other industry. A junior copywriter querying the Creative Brain cannot retrieve another client's unreleased brand voice samples. A media planner on Client A cannot pull Client B's negotiated rate cards. A new senior designer cannot read the pitch deck for a competitor account she worked on at her last agency. A freelancer on a 6-week scope cannot keep Brain access on day 43. This lesson is the design pattern for role-based access control at the retriever layer, covering identity-provider integration, attribute-based access across client walls, time-bound grants for freelancers, and the audit posture the agency will need when a client procurement team sends an info-sec questionnaire.

---

**Access Parity As The Core Principle**

The principle: a user querying the Brain can only retrieve content they would already have access to in the underlying systems. If the source-of-truth (Asana, Monday, Wrike, Frame.io, Bynder, the brand voice corpus, the pitch drive) says this user cannot see this document, the Brain cannot return it either - not in the answer, not in citations, not in retrieved chunks the LLM was allowed to read.

This is access parity. It is broken in roughly every off-the-shelf RAG starter kit because the convenient default is "index everything, retrieve on similarity, hope nobody asks the wrong question." That convenience is an NDA time bomb at an agency carrying multi-client confidential creative, unreleased campaigns, and rate cards negotiated to the client.

Access parity at the retriever has three implications:

- Every indexed chunk carries access metadata - who, which roles, which clients, which scopes.
- Every Brain query carries the user's identity, role, current client assignments, and time-bound modifiers (freelancer status, conflict-walled status, NDA scope).
- The retriever filters on access metadata before similarity search. Inaccessible chunks never enter the LLM's context window.

This is the design Conducting AI's enterprise Brain is being built around, and the non-negotiable architecture for agencies running competing brands under one roof.

---

**The Identity Layer: Entra ID, Okta, And The SSO Spine**

The Brain's permissions live or die on its identity layer. The pattern most mid-size and large agencies converge on:

- **Identity provider as source-of-truth.** Entra ID or Okta sits at the centre. Every user, role, group, and client-team membership flows from there. The Brain integrates via SCIM so changes propagate in minutes, not in the next quarterly access review.
- **Group-based scoping.** Groups align with Brain access scopes: creative-team-a, account-client-x, media-planning, strategy-research, studio-ops, freelance-pool. When a senior designer is assigned to the new beverage account, IdP group membership is set at assignment and the Brain inherits the grant. When she is rotated off (or conflict-walled because her old beverage client is now pitching), the grant is revoked the same way.
- **Role attributes beyond groups.** Some access depends on attributes groups do not capture - employment type (FTE vs freelance vs holdco-shared), conflict walls, NDA scope, embargo status on unreleased work. Attribute-based access control layers on top of the group-based RBAC.
- **MFA enforcement.** The Brain inherits the IdP's MFA. No exceptions - particularly for freelancers on personal devices.

A Brain on its own identity layer starts drifting from the agency's actual access map within weeks, and "the Brain knows things it should not" becomes a Slack thread the MD has to step into.

---

**The Retriever-Layer Enforcement**

The technical pattern that makes access parity hold under load:

- **Pre-filter, then similarity-search.** The retriever filters the corpus to chunks the user is authorised to see, then runs similarity search across that filtered set. The LLM never receives an inaccessible chunk. Contrast with the lazy pattern (retrieve on similarity, then filter the answer): the model has already read inaccessible content, so the answer can leak shape and sentiment even when literal chunks are removed - and in brand voice that shape is the IP.
- **Source-system sharing rules propagate.** Asana / Monday / Wrike project memberships, Frame.io folder permissions, Bynder collection scopes, Google Drive client-folder ACLs flow into chunk-level metadata at ingest. When source permissions change (a senior creative rotated onto a competing account), the index picks it up within the chunk-refresh window.
- **Access tags as multi-dimensional.** A chunk carries role groups (creative-senior), clients (client-x), confidentiality tier (internal, client-confidential, embargoed-launch, pitch-active), and time windows (NDA-bound until launch date Y). The retriever combines all of these against the user's identity context.
- **Default-deny.** If a chunk's access metadata is missing or ambiguous, the retriever does not return it. False-positive retrieval (leaked client content) costs far more than false-negative. Default-deny is the only posture that survives a client info-sec questionnaire.

---

**The Conflict-Wall Pattern: An Agency-Specific Design**

Agencies routinely run two competing brands under one roof, separated by a Chinese wall. The Brain has to enforce that wall as rigorously as the human walls the agency already runs:

- **Conflict-wall tagging at the chunk level.** Every client folder, pitch deck, brand voice sample, and rate card is tagged with the client identifier and any conflict-wall group (beverage-cola-wall, telco-wall, banking-wall). The retriever never returns content from inside a wall to a user outside it.
- **Bi-directional walls.** If Creative Team A is on Client X and Creative Team B is on Client X's direct competitor, neither team can retrieve the other's content. The retriever enforces both directions.
- **Wall-breaking requires MD or General Counsel sign-off.** Logged, auditable, time-bound. Default is wall-closed.
- **Wall membership flows from the IdP.** Same RBAC machinery, stricter defaults.

This is one of the reasons off-the-shelf Brain solutions tend to fail their first agency client info-sec review.

---

**Time-Bound Grants For Freelancers And Project Hires**

Agencies run on freelance turnover - a six-week senior copywriter, a three-month motion designer for a campaign, a fractional ECD bridging a hire. Each gets Brain access for the duration of the engagement and not a day longer:

- **Time-bound grants by default.** Every freelance grant carries an expiry date set at contract start. The IdP de-provisions automatically; the Brain inherits via SCIM. Renewal is an explicit action by the hiring producer or account director.
- **Scope-bounded grants.** A freelance copywriter on Client X gets creative-client-x scope, not all-creative. A freelance motion designer on Campaign Z gets campaign-z scope. Minimum Brain scope to do the job. Particularly important because freelancers often work for multiple competing agencies.
- **Audit log of every freelance query.** Freelancers, fractional execs, and holdco-shared talent get every query and citation logged, reviewed monthly by the Studio Ops Lead or General Counsel.
- **Off-boarding playbook.** Day one of off-boarding: revoke IdP group memberships, trigger Brain de-provisioning, archive (do not delete) the query history per legal-hold needs. Brain off-boarding is part of the IT off-boarding workflow, not a separate "AI thing."

---

**Audit, Logging, And The Client Info-Sec Posture**

Every Brain query and every retrieval should be logged with enough metadata to reconstruct the access decision later: querying user, identity context at query time, client / conflict-wall membership at query time, chunks retrieved, chunks filtered out by access rules, citations returned in the answer, timestamp. This serves three purposes:

- **Client info-sec evidence.** Procurement teams at large clients increasingly ask "how do you enforce that your team cannot see content beyond their assignment, and how does that hold for the AI tools you use." The audit log is the evidence.
- **Incident response.** When a leak is suspected ("did the senior creative who just left for our competitor see the unreleased campaign before they resigned"), the audit log answers it in minutes.
- **Trend monitoring.** Patterns - users repeatedly querying outside their scope, broad-scope queries from accounts that should be narrow - surface misconfiguration issues the access map itself does not catch.

For EU clients, the audit log is also a GDPR control. For agencies pursuing SOC 2 Type II, it is core evidence.

---

**What This Means For You**

- **For the Managing Director / Founding Partner**: this is one of the few Brain decisions with client-credibility downside. A leak of unreleased work, brand voice IP exposure, or rate-card disclosure through the Brain loses a retainer and gets talked about at every other client procurement meeting for a year. Get the IdP integration and retriever-layer filtering signed off before broad rollout.
- **For the General Counsel / Head of Operations**: own the conflict-wall design and the freelancer access pattern. The IdP groups, the time-bound grants, the audit-log retention, the wall-break sign-off workflow are your domain and your evidence pack.
- **For Dept Leadership (ECD, Account Director, Strategy Lead, Media Director, Studio Ops Lead)**: define your dept's access scopes in language the IdP can carry (creative-client-x, account-retainer-team, media-planning-banking). Vague scopes ("the senior team") translate badly to access tags and become the source of permission drift, particularly across the freelance pool.
- **For the AI Lead**: the access-control posture is a trust artefact with clients and internal team. Communicate it in plain English ("the Brain can only see what you can already see, and never what your conflict wall says you cannot see"), and team anxiety drops materially.
- **For Individual Contributors (writers, designers, planners, account execs, producers, freelancers)**: if the Brain returns content out-of-scope for your role or client assignment, flag it immediately. Without those reports, mis-tagged chunks stay mis-tagged.

---

**Apply It**

Before any dept Brain rollout, General Counsel and AI Lead publish a one-page Brain access-control posture: IdP integration (Entra ID or Okta, SCIM flow), access scopes per dept Brain, conflict-wall pattern, time-bound grant pattern for freelancers, default-deny retriever behaviour, audit-log retention. MD and Head of Studio Ops co-sign. This document is also the evidence pack when a client info-sec questionnaire lands - having it written before the Brain ships saves weeks of reverse-engineering and lands the next enterprise pitch faster.
