**Overview**

Four platforms dominate the Co-Pilot category for enterprise: Anthropic (Claude for Work / Enterprise), Microsoft (365 Copilot), Google (Agent Space / Workspace AI), and OpenAI (ChatGPT Enterprise / Team). Each has a defensible position. The right choice for your agency depends on three things: where your data already lives, what your IT stack and contracts look like, and how much governance maturity you need on day one. Because this is an agency-wide decision (every department will use the same platform - Account Management, Creative, Strategy, Media, Production, New Business, PR, Finance, Studio Operations, People & Talent), the framing has to hold for all of them. This lesson gives you the decision framework, not the answer.

---

**The Four Platforms**

- **Anthropic Claude (Claude for Work / Enterprise).** Strongest reasoning model on long documents and the originator of MCP (the connector standard the whole industry is converging on). Strengths: handles very long context (a full pitch corpus, a 200-page brand voice guide, a multi-year campaign archive) without losing the thread; excellent for craft-sensitive work where the agency's brand voice and tone must come through cleanly; available both as a standalone Claude product and as one of the model options inside Microsoft 365 Copilot. Trade-offs: smaller native ecosystem of pre-built productivity connectors compared to Microsoft or Google if you use it as a standalone product; you build more of the integration yourself.
- **Microsoft 365 Copilot.** The Microsoft answer for agencies standardised on the Microsoft 365 stack (Outlook, Word, Excel, PowerPoint, Teams, SharePoint, OneDrive). Lives natively inside every Microsoft surface; a team member prompts it from Outlook, from a Word doc, from a Teams chat. Now multi-model: the platform routes between OpenAI GPT models and Anthropic Claude models depending on the task (Microsoft and Anthropic announced this partnership in late 2025), so you get both model families behind one Microsoft contract. Strengths: zero adoption friction for Microsoft shops, single vendor relationship, the broadest enterprise governance surface in market (Entra ID, Purview, Defender, audit logs). Trade-offs: licensing is heavier than the others ($30 per user per month on top of M365 E3/E5), and customisation through Copilot Studio is a deeper engineering lift than custom GPTs.
- **Google Agent Space (and Workspace AI / Gemini).** Lives natively inside Gmail, Google Docs, Sheets, Slides, Drive, and Calendar. If your agency runs on Google Workspace (common for independents and creative shops), this is the path of least resistance - the Co-Pilot sits inside the tools the team already opens. Strengths: enterprise search across all Workspace data, no-code prompt customisation, tight admin controls if you are on the enterprise tier, strong cross-document search across pitch archives and creative work. Trade-offs: weaker model muscle for very long documents (a multi-year client archive, a deep brand voice corpus) and fewer third-party connectors out of the box compared to OpenAI.
- **OpenAI (ChatGPT Enterprise / Team).** The most flexible cross-platform Co-Pilot. Designed to plug into many different systems - CRMs, project tools, asset libraries, media platforms, helpdesks, custom internal tools - through connectors and a strong custom-GPT layer. Strengths: largest connector ecosystem, easiest to extend with your own custom Co-Pilot configurations, best general-purpose drafting voice. Trade-offs: not natively embedded in any productivity suite, so the team member switches surfaces (project tool tab to Co-Pilot tab to email tab) more often than the native Microsoft or Google experience.

---

**The Five Decision Criteria**

When you compare platforms, score each one against these five:

1. **Productivity-suite fit.** If your agency lives in Microsoft 365 (common in larger network agencies), Microsoft Copilot removes friction. If Google Workspace (common in independents and creative shops), Google AS does the same. If you are on a mixed stack or your productivity suite is a smaller fraction of where the day-to-day work happens (heavy time spent in Asana, Monday, Figma, Adobe, media platforms), OpenAI or standalone Claude both work without favouring either.
2. **Connector coverage.** Does the platform talk to your project management tool, your CRM, your asset DAM, your media platforms (Meta Ads Manager, Google Ads, TikTok, LinkedIn Campaign Manager), your time tracker, your finance system, your brand voice corpus? Test the top three workflows per department against the platform's connector list before you sign. Microsoft Copilot leans on the Microsoft graph plus Copilot Studio for custom connectors; the others lean on their own connector catalogs plus MCP.
3. **Governance maturity.** Single sign-on (SSO), role-based access control (RBAC), audit logs, retention policy, data residency. Enterprise tiers on all four platforms tick these boxes - consumer/team tiers usually do not. Microsoft is the strongest out of the box here because agencies on Microsoft 365 already have Entra ID, Purview, and Defender in place; the others ask you to configure equivalent controls yourself. If you are >30 people, or handling client-confidential work (which is every agency), you must be on an enterprise tier on whichever platform you pick.
4. **Context window.** How much information can the Co-Pilot read in a single prompt? Claude wins on raw context size today; OpenAI and Google are close behind. Microsoft 365 Copilot's effective context depends on which underlying model the platform routes to. This matters most for document-heavy work (multi-year brand voice corpus, multi-round pitch decks, long client briefs, full campaign archives across years).
5. **Lock-in risk.** Are you locked into the platform's specific connector format, or does it use open standards (like MCP) that let you swap platforms later? Claude is most open here, Microsoft and Google are most proprietary, OpenAI sits in the middle. Microsoft is also where the strongest *contract* lock-in already exists for most enterprises - if you are five years into an EA agreement, switching is a procurement problem, not a technical one.

---

**Small vs Enterprise: The Real Split**

The most useful frame is not size or service line, it is procurement freedom.

- **Smaller agencies and independents** - boutiques, founder-led shops, single-office creative agencies under 30 people - tend to pick Claude. They are not locked into a multi-year Microsoft or Google enterprise agreement, and they can sign up on Friday and have the team on it Monday. The reasoning quality, long-context muscle for documents (brand voice corpora, pitch archives, brief libraries), and MCP's open-connector model give them room to experiment, switch, or layer in a second platform with low ceremony.
- **Network agencies and larger holdco shops** usually do not have that freedom. They are years into a Microsoft or Google enterprise agreement, their identity layer is the source of truth for every login, their security team has standardised on Purview or Workspace DLP, and procurement will not approve a new vendor without a compelling reason. For these orgs the AI platform decision is mostly "use what we already pay for and govern" - Microsoft Copilot for Microsoft shops, Google AS for Google shops. That is not a worse decision; it is a different constraint set.

There is no wrong answer. The wrong move is decision paralysis - all four platforms will be measurably better in 12 months, and switching costs are coming down as MCP standardises connectors across the industry.

---

**What This Means For You**

- **For the Managing Director / Agency Principal**: this is a buy decision, not a build decision. Pick the platform that fits your existing stack and contracts, sign for one year, and revisit at renewal. The fastest decision is usually the right one. If you already pay Microsoft for M365 across the agency, Microsoft Copilot is almost certainly the path of least resistance.
- **For the Chief Technology / Operations Officer**: your job is to confirm connector coverage for the top systems each department depends on, negotiate the enterprise tier with SSO, audit logs, and a data-processing addendum that satisfies your client-confidentiality obligations (especially if you work with regulated clients - financial services, pharma, government). If you are a Microsoft shop, this is mostly a Copilot license add-on to your existing contract; for the others, it is a fresh vendor relationship.
- **For Department Heads**: this decision is being made for you - your job is to feed in the workflows your team needs most so the connector priority list reflects every department, not just the loudest one.
- **For the AI Champion / Innovation Lead**: the platform decision matters less than the readiness decision. Help the MD avoid the platform-comparison rabbit hole and focus on getting one platform live across one pilot department fast.
- **For the Skeptical Senior Creative or Account Director**: all four platforms are owned by the largest, most-funded enterprise vendors in the world. None of them are going away. The platform decision matters less than the readiness decision.

---

**Apply It**

Pull the agency-wide "top systems we open every day" list (from the previous lesson). Map each system to the connector page for Claude Enterprise, Microsoft 365 Copilot, Google AS, and OpenAI Enterprise. The platform with the highest score across departments (and the lowest procurement friction given your existing contracts) wins for your agency.
