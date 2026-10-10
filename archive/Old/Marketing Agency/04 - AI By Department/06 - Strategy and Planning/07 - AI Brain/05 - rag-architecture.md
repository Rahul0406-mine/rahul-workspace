**Overview**

RAG - retrieval-augmented generation - is the architecture pattern that makes a Strategy Brain work. Without RAG, an LLM only knows what was in its training data (which is generic) and what you put in the prompt (which is limited). With RAG, the Brain retrieves the relevant slice of your agency's actual data on every question and feeds it to the model as context - so the answers are grounded in your client brand audits, your past positioning work, your audit-interview transcripts, your pretest reads, not in generic ad-industry knowledge. This lesson explains the architecture in plain English, the components that matter, and the design decisions an agency building a Strategy Brain has to make.

---

**The Problem RAG Solves**

A frontier LLM (Claude, GPT, Gemini) has a finite context window. For a Strategy Brain, this is a problem: the dept's corpus (audits, positioning decks, segmentation studies, transcripts, pretest reads, category reports) is far larger than any context window. You cannot stuff everything into the prompt and ask a question.

RAG solves this by adding a retrieval step. When a planner asks "what positioning frames have we shown this client's category in 24 months, and what was killed and why," the Brain does not pass the whole project archive to the LLM. Instead:

- A retrieval system searches the indexed corpus for the slice most relevant to the question.
- The retrieved slice (top N matches, often 5 - 20 items) is passed to the LLM with the question.
- The LLM synthesises an answer grounded in that retrieved data.

The retrieval step is where Brain quality lives or dies. Good retrieval surfaces the right past audits, positioning work, and transcripts; bad retrieval surfaces decks from the wrong client or misses the obvious kill rationale in last month's pretest debrief.

---

**The Five Components Of A RAG-Based Brain**

A working RAG system has five components:

- **Ingestion pipeline.** Takes raw data (project files, brand audits, transcripts, pretest reads, panel reports) and prepares it for indexing. Splits long documents into chunks (typically 300 - 800 tokens each), extracts text and metadata from PDFs and decks, transcribes any audio not already transcribed, strips respondent PII, applies access controls. Covered in lessons 2 - 4.
- **Embedding model.** Converts each chunk into a vector - a numerical fingerprint that captures meaning. The same model is used for queries, so "category-entry positioning frames for challenger fintech" lands near the embeddings of relevant past audits and positioning work. The choice matters less than getting one and sticking with it. For Strategy & Planning, text-first embeddings are sufficient because the corpus is text-heavy; chart-heavy decks benefit from layout-aware extraction but rarely need vision-capable embeddings.
- **Vector database.** Stores the embeddings and supports fast similarity search. Common choices: Pinecone, Weaviate, Qdrant, pgvector. Strategy depts with text-heavy corpora often find pgvector or Qdrant cost-efficient.
- **Retriever.** Sits in front of the vector DB and decides what to return. Pure vector search retrieves on semantic similarity; hybrid search adds keyword matching for client codes, project names, segmentation names that need exact recall. Hybrid is almost always the right default for a Strategy Brain.
- **Generation model.** The LLM that synthesises the final answer from retrieved chunks plus the question. Same model family as the Phase 1 Co-Pilot. The model's role is synthesis, not memory. For Strategy & Planning, reasoning-capable models (Claude Sonnet / Opus, GPT reasoning tier, Gemini Pro reasoning) noticeably improve synthesis quality on cross-corpus pattern queries.

A sixth concept worth knowing: **metadata filtering.** Every chunk carries metadata (client, project, year, deliverable type, audience, methodology, planner lead, status). The retriever can filter on metadata before doing similarity search - "find me audit-stage interviews from the last 18 months, for this client's category, that surfaced affordability anxiety" is metadata-then-semantic. This is what makes high-precision retrieval possible.

---

**The Three Design Decisions That Matter Most**

Building the Brain involves a lot of choices. Three of them dominate the quality outcome:

- **Chunking strategy.** How source documents are split into retrievable units. Too-big chunks dilute relevance; too-small chunks lose context. For a Strategy Brain, semantic chunking (split on natural boundaries like deck section, audit theme, transcript speaker turn, brand-book section, pretest question) beats fixed-token chunking. The single biggest lever on retrieval quality. Audits especially need section-aware chunking because they are long-form and a fixed-token cut loses the linkage between data, insight, and implication.
- **Metadata schema.** What gets tagged on every chunk. Minimum useful schema: client, project, year, deliverable type (audit / brief / positioning / segmentation / comms architecture / pretest read / post-mortem), audience tag, methodology (qual / quant / mixed / behavioural / semiotic / segmentation type), stage (audit / strategy / brief / pretest / post-launch), status (live / superseded / killed), planner lead, access level. Richer metadata enables precise filtering and dramatically reduces cross-account leakage.
- **Retrieval scoring.** How the retriever ranks results. Pure cosine similarity is the default; rerankers (a second model re-scoring the top N) noticeably improve quality at modest cost. Plan to add a reranker after the initial build - the difference between "kind of similar" and "exactly the right past audit" is enormous for strategic pattern-spotting.

The rest of the architecture is mostly commodity decisions where the answer is "pick one reasonable option and move on."

---

**Access Control In A RAG System**

Access parity (the principle covered in the Phase 1 Co-Pilot Permissions lesson) carries forward into the Brain: a user's queries can only retrieve content they would already have access to in the underlying systems. In a RAG architecture this is implemented at the retriever layer:

- Every chunk's metadata includes an access tag (per client, per agency role, per project staffing, per panel-licence scope).
- When a query comes in, the retriever filters out chunks the querying user is not authorised to see, before similarity search runs.
- The LLM only ever receives chunks the user is allowed to see. There is no leakage of inaccessible content into the answer.

For Strategy & Planning this is especially important because the agency typically holds competitive accounts in the same category - and because audit work, segmentation, and brand-tracking baselines are some of the most commercially sensitive material a client trusts the agency with. A planner working on Coca-Cola should not be able to retrieve Pepsi audits or segmentations. The retriever's access filter is what enforces this at scale - per-client tags on every chunk, never trust the prompt, always filter before retrieval. Panel-licensing access tags add a second layer: ingestion from a panel that allows internal-analysis-only retrieval should not leak into client-deliverable workflows.

This is the design the Conducting AI Brain is being built around. For agencies building their own implementation today, this filter-at-retrieval pattern is the right default - many off-the-shelf RAG starter kits skip it and the result is a Brain that leaks across competitive accounts within weeks.

---

**Common Failure Modes To Avoid**

Brain projects fail in a small number of predictable ways:

- **Stale data.** Indexed once and never refreshed. Pretest data and brand-tracking waves age fastest. Lesson 6 is dedicated to this.
- **Bad chunking.** Source documents (especially audits and segmentation reports) split arbitrarily, breaking the linkage between data, insight, and implication. Semantic chunking pays back here.
- **No reranker.** Pure similarity search returns "kind of similar" past audits when "exactly the right past frame" is what the planner needed. A reranker fixes this at low cost.
- **Skipped access control.** RAG-without-permissions is a confidentiality time bomb when the same agency holds competitive accounts. Build access filtering into the retriever from day one. One cross-account leak can end an account - and respondent-PII leakage can void research-vendor licences and trigger GDPR / CCPA exposure.

---

**What This Means For You**

- **For the Chief Strategy Officer / Head of Planning**: the architecture decisions in this lesson are technical but consequential. Get them right and the Brain is a competitive asset. Get them wrong and you spend $55K - $120K on something the team does not trust - or worse, something that quietly leaks Coca-Cola audit work into a Pepsi pitch deck.
- **For the Head of Strategy Operations / IT**: this is your build. Insist on hybrid retrieval, semantic chunking, rich metadata schema (with per-client access tags and panel-licence tags as non-negotiable), reasoning-capable generation model, PII stripping at ingest.
- **For Planning Directors and Senior Planners**: the design decisions show up in answer quality. If the Brain feels generic, the chunking or metadata is thin. If it feels accurate but slow, the retriever needs a reranker. If it ever returns work from the wrong client, that is a critical access-control bug - flag immediately.
- **For the AI Champion**: validate these design choices against your vendor or in-house implementer. Ask specifically about chunking, metadata schema, reranking, per-client access filtering, and PII handling on research transcripts. If they cannot answer crisply, you have not yet picked the right partner.

---

**Apply It**

Before commissioning the build (or signing with a vendor), get a one-page architecture document that names the choices on each of the five components and the three high-leverage design decisions, plus a clear answer on per-client access tagging, panel-licence handling, and respondent-PII stripping. The document is what the CSO signs off on. Lesson 6 (Brain Refresh & Maintenance) covers what happens after the Brain is live.
