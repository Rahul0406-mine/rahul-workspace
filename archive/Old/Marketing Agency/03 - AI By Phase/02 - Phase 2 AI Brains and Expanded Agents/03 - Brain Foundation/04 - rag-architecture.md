**Overview**

RAG - retrieval-augmented generation - is the architecture that makes every dept's Brain work. Without RAG, an LLM only knows what was in its training data (generic) and what you put in the prompt (limited). With RAG, each Brain retrieves the relevant slice of your agency's actual data on every question - grounded in your Frame.io, your HubSpot, your Asana, your per-client brand-voice corpora, your pitch-decks library, your retainer history. This lesson explains the architecture, the components, and the design decisions an MD, COO, or AI Champion has to make for the shared substrate - and how access boundaries agencies live and die on get enforced inside it.

---

**The Problem RAG Solves**

A frontier LLM (Claude, GPT, Gemini) has a finite context window. The full agency corpus is far larger than any window.

RAG solves this with a retrieval step. When the ECD asks "what successful campaign approaches have we used for a CPG client launching a sustainability-led brand," the Brain does not pass every past creative deck to the LLM. Instead:

- A retrieval system searches the indexed corpus for the slice most relevant to the question.
- The retrieved slice (top N matches, often 5 - 30 chunks) is passed to the LLM with the question.
- The LLM synthesises an answer grounded in that data, with citations back to source.

The retrieval step is where Brain quality lives or dies. Good retrieval surfaces the right casebook entries, pitch decks, and brand-voice references. Bad retrieval surfaces a competitor's brand voice into a brief for another client - a confidentiality breach the agency cannot afford.

---

**The Five Components Of A RAG-Based Brain**

A working RAG system has five components, built once on the shared platform substrate and inherited by every dept's Brain:

- **Ingestion pipeline.** Takes raw data (Frame.io rounds, HubSpot CRM, Asana jobs, Bynder assets, Harvest time, Otter / Granola transcripts, ad-platform exports, Xero, per-client brand-voice docs) and prepares it for indexing. Splits documents into chunks (300 - 800 tokens), preserves metadata, applies access controls including client-NDA boundaries.
- **Embedding model.** Converts each chunk into a vector. The same model is used at retrieval time so "consumer-led sustainability campaign for premium FMCG" lands near relevant past work. Commodity (OpenAI text-embedding-3, Cohere, Voyage, Google, open-source BGE / E5). Pick one and stick.
- **Vector database.** Stores embeddings and supports fast similarity search. Pinecone (managed), Weaviate (open source, strong hybrid), Qdrant, pgvector, Milvus, Vespa. pgvector is usually the right starting point; Pinecone or Weaviate if scale demands.
- **Retriever.** Decides what to return. Hybrid search (vector + keyword) is the right default at an agency - exact recall on client names, campaign names, job codes, talent names matters.
- **Generation model.** The LLM that synthesises the answer from retrieved chunks. Same family as the Phase 1 Co-Pilot. Retrieval provides the facts; the model synthesises.

A sixth concept: **metadata filtering.** Every chunk carries metadata (dept, client, source, content type, time range, sensitivity, access tags including client-NDA partition). The retriever filters on metadata before similarity search - "creative work from the last 24 months for CPG clients tagged sustainability" is metadata-then-semantic. Foundation for cross-Brain queries and for keeping client A's work out of client B's brief.

---

**Shared Substrate vs Per-Dept Brains**

The big architecture decision at agency level is shared platform vs per-dept stacks. The answer for almost every agency is shared platform with per-client partitions:

- **One vector DB, one embedding model, one retriever, one access layer.** All Brains write into the same DB with dept-namespaced and client-namespaced indices. The retriever filters by dept, client, and access tags.
- **Each dept's Brain is a logical view.** The Creative Brain is "the substrate filtered to Creative-tagged content the user can see and the clients they work on."
- **Cross-dept queries become natural.** "Which retainer accounts have an under-performing media campaign where Creative shipped a major piece in the last 60 days and Account flagged a satisfaction dip" is a Media + Creative + Account query. Only works on a shared substrate.
- **Client partitions are first-class.** Client A's material lives in a partition retrieval can never cross when a user is working on client B. The architectural answer to the agency-specific confidentiality risk.
- **Identity flows through Google Workspace, Microsoft 365, or Okta.** Access decisions at the retriever, not the application layer.

Platform team owns the substrate; dept ops leads own the content; the COO owns the client-partition policy.

---

**The Three Design Decisions That Matter Most**

Building the substrate involves a lot of choices. Three dominate the quality outcome:

- **Chunking strategy.** Too-big chunks dilute relevance; too-small chunks lose context. Semantic chunking (creative-review thread by topic, pitch-deck section, contact-report paragraph, transcript topic-segments) usually beats fixed-token. Biggest lever on retrieval quality.
- **Metadata schema.** Minimum shared schema: source system, dept, client, content type, primary entity ID, time range, access tier (public / dept-only / leadership-only / restricted / client-NDA-partitioned), sensitivity tag (PII / talent / commercial-confidential / live-pitch / embargoed). Per-dept overlays add specifics.
- **Retrieval scoring.** Pure cosine similarity is the default; rerankers improve quality at modest cost. Cohere Rerank, Voyage Rerank, BGE rerankers. Add after initial substrate is proven.

The rest is commodity decisions where the answer is "pick one reasonable option and move on."

---

**Access Control In A Cross-Dept, Multi-Client RAG System**

Access parity carries into every Brain: a user's queries only retrieve content they would already have access to - and only for clients they work on. A junior creative cannot retrieve another team's live pitch. A producer cannot retrieve talent fees outside their job. An AD cannot retrieve another client's commercial terms. Implemented at the retriever layer:

- Every chunk's metadata includes access tags (dept, client partition, role tier, named exception list, live-pitch / embargo flag).
- Identity flows from Google Workspace, Microsoft 365, or Okta into the Brain's context on authentication.
- The retriever filters out chunks the user is not authorised to see before similarity search runs.
- The LLM only receives chunks the user is allowed to see. No leakage - critically, no leakage of client A's brand voice or work into client B's brief.
- Every retrieval is logged with user, query, returned chunks, access decision. The audit log is the evidence package for client-confidentiality audits.

This is the design the Conducting AI Brain is being built around. For agencies building their own implementation, this filter-at-retrieval pattern is the right default - off-the-shelf RAG starter kits often skip it, and the result is a Brain that leaks across access boundaries, which is an MSA breach waiting to happen.

---

**The Conflict-Of-Interest Boundary**

Agencies often have clients in adjacent categories with non-compete clauses in their MSAs. RAG architecture has to honour this:

- **Conflict tags on client partitions.** Each client partition carries the list of competitor clients it cannot share data with.
- **Pitch-in-flight tags.** Active pitch material is partitioned harder - only the pitch team can retrieve it, with automatic expiry on conclusion.
- **Casebook-clearance flags.** Past work moves into the agency-general casebook only when the client has approved it for case-study use.

This is a configuration responsibility. The COO or General Counsel maintains the conflict matrix; the platform team applies it through metadata tags; the retriever enforces it.

---

**MCP And The Tool-Use Angle**

The Model Context Protocol (MCP) is the emerging standard for how LLMs call external tools and data. For Phase 2, MCP shows up in two places:

- **MCP servers exposing source systems.** An Asana MCP server, HubSpot MCP server, Frame.io MCP server, Bynder MCP server. The Brain (or a Sub Agent) calls them to fetch live data when queries need real-time freshness.
- **MCP servers exposing the Brain itself.** Other agents query the Brain via MCP rather than a bespoke API - the creative-response Sub Agent calls the Creative Brain through MCP to fetch brand-voice context.

MCP is in early-but-real adoption in 2026. Design the substrate so Brains can expose and consume MCP without re-architecting later.

---

**Common Failure Modes To Avoid**

Brain projects fail in a small number of predictable ways:

- **Stale data.** Indexed once, never refreshed. Lesson 5 covers this.
- **Bad chunking.** Pitch decks split mid-section, contact reports split mid-thread, creative-review threads split mid-comment. Semantic chunking pays back.
- **No reranker.** Pure similarity returns "kind of similar" results when "exactly the same pattern" is what the user needed.
- **Skipped access control.** RAG-without-permissions is a confidentiality time bomb. A junior creative retrieving a live pitch they are not on, or a competitor's voice leaking into the wrong brief, is the MSA breach waiting to happen.
- **No client partitions.** The biggest agency-specific failure. A shared-everything Brain will cross-pollinate work, voice, and commercial terms across clients - which every MSA explicitly forbids.
- **Per-dept stacks.** Eight Brains, no shared substrate, no cross-dept queries, eight times the maintenance load.

---

**What This Means For You**

- **For the MD / Founding Partner**: these decisions are technical but consequential. Get them right and Phase 2 is a competitive asset. Get them wrong and you spend $250K - $600K on something the agency does not trust - or worse, breaches a client MSA. Push your COO and AI Champion to be specific about the five components, the shared-substrate choice, the client-partition policy, and the conflict matrix before the build starts.
- **For the COO**: the shared substrate is your build. Hybrid retrieval, semantic chunking, rich metadata with access tags and client partitions, access filter at the retriever, audit logging on every retrieval, single embedding model. Non-negotiables.
- **For dept leadership**: the design decisions show up in answer quality. If the Brain feels generic, chunking is wrong or metadata is thin. If accurate but slow, the retriever needs a reranker. If it surfaces work from a client a user is not authorised on, stop and call the COO.
- **For the AI Champion**: the architecture document is your most important Phase 2 artefact. COO, General Counsel, CFO, and ECD co-sign it.
- **For Confidentiality and Legal**: the access-parity filter, client-partition boundary, audit log, and cross-client boundary test are your evidence package. Validate the filter actually runs and access tags propagate from source-of-truth.
- **For Senior Writers, AEs, Strategists, Designers, and Freelance Contractors**: when the Brain produces a brand-voice answer that feels off (wrong tone for the client, mixed messaging from a different account, a fact that does not match the brief), the cause is almost always one of three things from this lesson: chunking that split a brand-voice document across boundaries, weak retrieval that surfaced an irrelevant near-match, or thin metadata that let cross-client content slip into the result set. When you see it, flag it in the AI Champion channel with the query, the answer, and what looked wrong. Your flags are what train the system over time, and they are the difference between a Brain that nails brand voice in month three and one that drifts for a year before anyone notices.

---

**Apply It**

Before commissioning the build, produce a one-page architecture document naming choices on the five components, the three design decisions, the access-control mechanism (including client partitions and conflict tags), embedding model, and vector DB. The COO, General Counsel, AI Champion, and ECD co-sign it. Lesson 5 covers what happens after the substrate is live.
