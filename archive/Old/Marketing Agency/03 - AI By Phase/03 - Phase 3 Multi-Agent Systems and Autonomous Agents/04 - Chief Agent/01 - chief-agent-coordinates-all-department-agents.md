**Overview**

By the end of Phase 3, every department has its own Multi-Agent System: an orchestrator per workflow, a Sub Agent set per dept, all reading from a dept Brain under explicit policy and HITL gates. Creative has Brief to Concept and Concept to Final Asset orchestrators. Account Management has Client Save and Retainer Renewal. Production has Shoot Planning to Delivery. Strategy has Pitch Response. Internal People has Freelancer Roster and Producer Coaching. Each is excellent inside its dept and blind outside it. The Chief Agent sits above all of them. One per agency. It routes work and escalations across dept orchestrators, queries every dept Brain, and synthesises the agency-level picture no single dept can produce alone. This lesson explains what the Chief Agent does, how it coordinates with the dept layer underneath, and why it is the Phase 3 endgame for an agency rather than the start.

---

**Why You Need an Agent Above the Dept Layer**

Dept orchestrators solve dept problems. They do not solve the cross-dept problems that define how a marketing or creative agency actually runs:

- **The same client lives in three depts.** Creative is mid-concepts on the spring campaign, Account Management is reading a 60-day silence on the retainer, Strategy is mid-pitch on a sister-brand RFP. No single dept orchestrator sees the full account. The Chief Agent reads all three and surfaces the conflict before the weekly client lead is needed.
- **The same brand voice corpus touches multiple workflows.** A tone of voice trained against three years of approved work sits behind every Creative Sub Agent, every social copy generator in Media, and every PR pitch draft. The Chief Agent enforces "one source of truth for the voice corpus" and flags when a dept is about to fork it locally.
- **Cross-dept policy decisions.** Should Internal People's Freelancer Roster orchestrator know that Pitch Response just won a brand in a competing category to one of the freelancer's other clients? Should Finance's job-cost calc respect the Client Save orchestrator's retainer rebate? These sit above any single dept.
- **Strategic synthesis.** "How is the agency doing this quarter, and what should we change?" needs every Brain, every orchestrator's recent decisions, and the judgement to weight them. That is the Chief Agent's job.

The Chief Agent is what turns a federation of dept Multi-Agent Systems into an agency-level operating system.

---

**What the Chief Agent Actually Coordinates**

The Chief Agent does five concrete things on top of the dept orchestrators:

- **Routes cross-dept work.** A Client Save flag that needs Creative, Production, and Finance input gets staged into a single workflow that pulls artefacts from each dept orchestrator, presents them together to the Group Account Director, and tracks the response.
- **Handles cross-dept escalations.** When a dept orchestrator hits a policy boundary it cannot resolve alone (a Pitch Response flagging a competing-brand conflict that needs MD sign-off; a Shoot Planning escalation that needs Finance approval on an over-budget location), the Chief Agent receives it and routes accordingly.
- **Enforces cross-dept policy.** The rules that span depts (competing-brand conflict enforcement across the roster, NDA confidentiality walls between client teams, brand voice corpus integrity, EU AI Act disclosure consistency on generative creative output) live in the Chief Agent layer because no single dept orchestrator can enforce them.
- **Surfaces conflicts before humans see them.** Two orchestrators about to staff the same freelancer on conflicting client work, two depts about to book the same studio day, two Account Directors paged for the same approval. The Chief Agent catches these at staging and routes one path forward.
- **Synthesises agency-level intelligence.** The board pack question, the strategic what-if, the pitch decision brief. The Chief Agent reaches into every dept Brain and every recent orchestrator decision and produces the agency-level view (covered in lesson 3).

What the Chief Agent does NOT do: it does not bypass dept orchestrators, it does not own dept policy, and it does not act on client work or talent directly. Every action still flows through a dept orchestrator, which still applies its HITL gates. The Chief Agent coordinates; the dept layer executes.

---

**How the Routing Actually Works**

A worked example. Monday morning, the Chief Agent assembles the cross-dept picture for the Managing Director's weekly review:

- **Trigger.** Scheduled run, plus any escalations the dept orchestrators have queued since Friday.
- **Brain queries.** The Chief Agent queries the Creative Brain (concept-win rate, ECD review velocity, voice-drift signal), the Account Management Brain (retainer health, sentiment trend, scope-creep flags), the Production Brain (job margin, freelancer utilisation, studio conflicts), the Strategy Brain (pitch pipeline, win/loss by category), the Finance Brain (revenue per account, gross margin, WIP aging), and the Internal People Brain (team utilisation, roster health, attrition signals).
- **Orchestrator state.** The Chief Agent reads each dept orchestrator's recent decision log: which Client Save flows ran, which Producer Coaching interventions are mid-flight, which Pitch Responses are pending.
- **Conflict scan.** The Chief Agent runs the cross-dept policy checks. Two freelancers appear on conflicting brand briefs. One Senior Writer is on the Producer Coaching path and also owns two of the Account Management orchestrator's at-risk retainers. The Chief Agent flags both for staging.
- **Synthesis.** The Chief Agent assembles the picture: revenue tracking, top three at-risk retainers, top three creatives who need leadership attention, three cross-dept decisions waiting for the MD, and the recommended actions per dept.
- **Routing.** Each item lands with the right owner in the right tool: at-risk retainers to the Group Account Director in Asana, creatives to the Head of Talent in Slack, decisions to the MD in the inbox.

The Chief Agent never wrote to Asana directly. It asked the Account Management orchestrator to file the at-risk retainer note, the Internal People orchestrator to schedule the coaching slot, the Finance orchestrator to flag the margin impact. Each dept orchestrator applied its own HITL gates. The Chief Agent staged the work; the depts executed.

---

**Why This is Phase 3 Endgame, Not Phase 3 Start**

The Chief Agent is the last layer you build, not the first. Three preconditions before it earns its keep:

- **Every dept needs a working orchestrator first.** A Chief Agent above one dept orchestrator is overhead. A Chief Agent above five or six is leverage. An agency's core orchestrators (Brief to Concept, Concept to Final Asset, Pitch Response, Client Save, Shoot Planning to Delivery, Freelancer Roster) are the floor.
- **Every dept Brain needs to be production-grade.** The Chief Agent's synthesis is only as good as the Brains it queries. A Creative Brain that lies about concept-win rate produces a board pack that lies about pitch hit-rate. Brain quality testing (covered in Phase 2) is the gate.
- **Cross-dept policy needs to be written down.** The competing-brand conflict rules, the NDA confidentiality walls, the brand voice corpus governance, the EU AI Act generative-content disclosure rule. The Chief Agent enforces what is written. Verbal partner-meeting consensus is not policy.

Agencies that skip these and ship a Chief Agent first end up with a confident-sounding agent that produces agency-level recommendations grounded in incomplete data. The output looks like strategy and reads like vibes. The Chief Agent on top of mature dept layers reads like the COO you wish you had.

---

**Where the Chief Agent Lives in the Stack**

Architecturally the Chief Agent is another orchestrator, one level up. It runs on a managed agent runtime (Claude managed agents, OpenAI responses, or self-hosted on Temporal), connects to every dept Brain and every dept orchestrator over MCP, and reads cross-dept policy from a policy store the AI Lead and Studio Operations Lead maintain. Its approval gates live where the Managing Director and Group Account Directors already work: Slack for fast decisions, email for board-cycle decisions, the project management tool of record for client-facing items. No separate console. One Chief Agent per agency; most independent agencies and holdco brands will never need a second.

---

**What This Means For You**

- **For the Managing Director / Founder.** The Chief Agent is the layer that turns the agency from a portfolio of AI-equipped depts into an AI-native business. It is also the layer where the Managing Director's job changes most: from chasing department heads for the picture to reviewing the picture the Chief Agent has already assembled. The bar for shipping it is higher than for any other layer. Get every dept orchestrator working first.
- **For the Executive Creative Director.** The Chief Agent does not replace your Creative orchestrators; it sits above them and routes work to them. Your job is to make sure your dept orchestrator's outputs are good enough that the Chief Agent can trust them in agency-level synthesis. Voice drift inside Creative becomes voice drift in the board pack.
- **For the Studio Operations Lead.** Cross-dept policy is yours to own. The competing-brand rules, the NDA walls, the EU AI Act disclosure for generative creative, the GDPR Article 22 boundaries on automated decisions affecting talent. Write them down clearly enough that the Chief Agent can enforce them. Verbal policy does not survive the Chief Agent layer.
- **For the AI Lead.** Resist the pressure to ship the Chief Agent early. Every dept that does not have a working orchestrator yet is an excuse for the Chief Agent to produce thin synthesis. Build the dept layer first, prove the value, then add the layer above.
- **For the Account Director or Producer.** Most of the time you will not see the Chief Agent. You will see its consequences: better-timed coaching, fewer freelancer double-bookings, the at-risk retainer flagged before you noticed it yourself. When you do see it directly, it will be in the form of a routed request, "the Client Save orchestrator and the Production Brain both think Account X is wobbling, here is what they each recommend, what do you want to do?"

---

**Apply It**

Before the Chief Agent build kicks off, the AI Lead and Studio Operations Lead publish a one-page coordination charter: which dept orchestrators are in scope, which cross-dept policies the Chief Agent enforces, which decisions stay with humans, and what the routing surfaces look like in Asana, Slack, and the inbox. If you cannot fit it on one page, the dept layer is not ready yet. If you can, you have the spec for the highest-leverage agent the agency will ever build.
