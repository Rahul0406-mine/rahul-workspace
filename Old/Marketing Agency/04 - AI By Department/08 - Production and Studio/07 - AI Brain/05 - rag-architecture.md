**Overview**

RAG - retrieval-augmented generation - is the architecture pattern that makes a Production Brain work. Without RAG, an LLM only knows what was in its training data (which is generic) and what you put in the prompt (which is limited). With RAG, the Brain retrieves the relevant slice of the studio's actual data on every question and feeds it to the model as context - so the answers are grounded in your reconciled budgets, your vendor scorecards, your wrap-meeting transcripts, your PPM reasoning, not in generic production-industry knowledge. This lesson explains the architecture in plain English, the components that matter, and the design decisions a studio building a Brain has to make.

---

**The Problem RAG Solves**

A frontier LLM (Claude, GPT, Gemini) has a finite context window. For a Production Brain, this is a problem: the dept's corpus (bids, reconciled budgets, vendor scorecards, call sheets, shoot reports, transcripts, finished work) is far larger than any context window, and a meaningful chunk is binary (rushes, edits, reference reels, contact sheets) rather than text. You cannot stuff everything into the prompt and ask a question.

RAG solves this by adding a retrieval step. When a line producer asks "which production companies have come in on schedule and on budget for $400K - $800K TVC work over 24 months, ranked by EP qualitative review," the Brain does not pass the entire job archive to the LLM. Instead:

- A retrieval system searches the indexed corpus for the slice most relevant to the question.
- The retrieved slice (top N matches, often 5 - 20 items) is passed to the LLM with the question.
- The LLM synthesises an answer grounded in that retrieved data.

The retrieval step is where Brain quality lives or dies. Good retrieval surfaces the right past bids, vendor scorecards, and reconciliation notes; bad retrieval surfaces bids from the wrong budget band or misses the obvious overage rationale in last quarter's wrap meeting.

---

**The Five Components Of A RAG-Based Brain**

A working RAG system has five components:

- **Ingestion pipeline.** Takes raw data (bid PDFs, reconciled budgets, call sheets, vendor scorecards, transcripts, edits, finishing masters) and prepares it for indexing. Splits long documents into chunks (typically 300 - 800 tokens each), extracts text and metadata from PDFs and budget exports, transcribes any audio not already transcribed, applies access controls. For Production & Studio the pipeline also handles multimodal content - rushes thumbnails, edit thumbnails, photography contact sheets, reference reel frames. Covered in lessons 2 - 4.
- **Embedding model.** Converts each chunk (text, or with multimodal models each image / video frame) into a vector - a numerical fingerprint that captures meaning. The same model is used for queries, so "tabletop product hero shooter, calm-confident voice" lands near the embeddings of relevant past bids and DOP reels. The choice matters less than getting one and sticking with it. For Production & Studio, multimodal-capable embeddings are worth the slightly higher cost because so much of the corpus is visual (reels, edits, contact sheets).
- **Vector database.** Stores the embeddings and supports fast similarity search. Common choices: Pinecone, Weaviate, Qdrant, pgvector. Choice depends on scale, hosting preference, and whether the agency already runs Postgres. Production studios with heavy multimodal corpora often lean toward Weaviate or Qdrant for multimodal support.
- **Retriever.** Sits in front of the vector DB and decides what to return. Pure vector search retrieves on semantic similarity; hybrid search adds keyword matching for client codes, job numbers, vendor names, director names, post-house names that need exact recall. Hybrid is almost always the right default for a Production Brain because "find me everything Smuggler / Sam Brown directed for us" is not a fuzzy similarity question.
- **Generation model.** The LLM that synthesises the final answer from retrieved chunks plus the question. Same model family as the Phase 1 Co-Pilot. The model's role is synthesis, not memory - retrieval provides the facts. For Production & Studio the generation model should be vision-capable so it can reason over retrieved reel and edit imagery, not just text descriptions.

A sixth concept worth knowing: **metadata filtering.** Every chunk carries metadata (client, job number, year, discipline, budget band, vendors of record, status, outcome). The retriever can filter on metadata before doing similarity search - "find me reconciled TVC jobs from the last 24 months, in the $400K - $800K band, that came in on budget, with on-time post delivery" is metadata-then-semantic. This is what makes high-precision retrieval possible.

---

**The Three Design Decisions That Matter Most**

Building the Brain involves a lot of choices. Three of them dominate the quality outcome:

- **Chunking strategy.** How source documents are split into retrievable units. Too-big chunks dilute relevance; too-small chunks lose context. For a Production Brain, semantic chunking (split on natural boundaries like bid section, budget category, call-sheet section, transcript speaker turn, reconciliation line group) beats fixed-token chunking. The single biggest lever on retrieval quality. Bids and reconciled budgets especially need section-aware chunking because a fixed-token split slices line-items off their category headers and the meaning collapses.
- **Metadata schema.** What gets tagged on every chunk. Minimum useful schema: client, job number, year, discipline (live action / stills / animation / VFX / audio / in-house studio), budget band (under $100K / $100 - 400K / $400 - 800K / $800K - $2M / over $2M), channel (TVC / OLV / social / OOH / audio / experiential), stage (bid / shot / delivered / reconciled), outcome (on-budget / overage with magnitude / underage), production company, director, DOP, post house, music supervisor, EP of record, line producer of record, access level (general / leadership-only / union-sensitive / talent-confidential). Richer metadata enables precise filtering and dramatically reduces cross-account leakage and union-sensitive content exposure.
- **Retrieval scoring.** How the retriever ranks results. Pure cosine similarity is the default; rerankers (a second model re-scoring the top N) noticeably improve quality at modest cost. Plan to add a reranker after the initial build - the difference between "kind of similar shoot" and "exactly the right comparable job" is enormous for production decisions.

The rest of the architecture is mostly commodity decisions where the answer is "pick one reasonable option and move on."

---

**Access Control In A RAG System**

Access parity (the principle covered in the Phase 1 Co-Pilot Permissions lesson) carries forward into the Brain: a user's queries can only retrieve content they would already have access to in the underlying systems. In a RAG architecture this is implemented at the retriever layer:

- Every chunk's metadata includes an access tag (per client, per agency role, per project staffing, per union-sensitivity flag).
- When a query comes in, the retriever filters out chunks the querying user is not authorised to see, before similarity search runs.
- The LLM only ever receives chunks the user is allowed to see. There is no leakage of inaccessible content into the answer.

For Production & Studio this is especially important because the agency typically holds competitive accounts in the same category, and because talent contracts and union agreements make some content (talent rates, minor-talent records, on-set incident reports) access-scoped to senior EPs and HR. A producer working on Coca-Cola should not be able to retrieve Pepsi vendor cost data. A junior coordinator should not be able to surface a talent's negotiated SAG-AFTRA rate. The retriever's access filter is what enforces this at scale - per-client and per-sensitivity tags on every chunk, never trust the prompt, always filter before retrieval.

This is the design the Conducting AI Brain is being built around. For studios building their own implementation today, this filter-at-retrieval pattern is the right default - many off-the-shelf RAG starter kits skip it and the result is a Brain that leaks across competitive accounts within weeks or surfaces union-confidential content to a junior coordinator's query.

---

**Common Failure Modes To Avoid**

Brain projects fail in a small number of predictable ways:

- **Stale data.** Indexed once and never refreshed. Lesson 6 is dedicated to this.
- **Bad chunking.** Source documents (especially bids and reconciliations) split arbitrarily, breaking line-item-to-category connection. Semantic chunking pays back here.
- **No reranker.** Pure similarity search returns "kind of similar" past jobs when "exactly the right comparable" is what the line producer needed. A reranker fixes this at low cost.
- **Skipped access control.** RAG-without-permissions is a confidentiality time bomb when the same agency holds competitive accounts, and a union-grievance risk when talent rate data leaks to anyone with a Co-Pilot prompt. Build access filtering into the retriever from day one. One cross-account leak or one talent-rate exposure can end an account or trigger union action.

---

**What This Means For You**

- **For the Head of Production / Executive Producer**: the architecture decisions in this lesson are technical but consequential. Get them right and the Brain is a competitive asset. Get them wrong and you spend $60K on something the team does not trust - or worse, something that quietly leaks Pepsi vendor cost data into a Coca-Cola bid, or exposes a talent's SAG-AFTRA negotiated rate to a junior coordinator's prompt.
- **For the Head of Studio Operations / IT**: this is your build. Insist on hybrid retrieval, semantic chunking, rich metadata schema (with per-client and union-sensitivity access tags as non-negotiable), multimodal-capable embeddings, vision-capable generation model.
- **For Senior Line Producers and Post Supervisors**: the design decisions show up in answer quality. If the Brain feels generic, the chunking or metadata is thin. If it feels accurate but slow, the retriever needs a reranker. If it ever returns work or vendor cost data from the wrong client, that is a critical access-control bug - flag immediately.
- **For the AI Champion**: validate these design choices against your vendor or in-house implementer. Ask specifically about chunking, metadata schema, reranking, multimodal handling, per-client and union-sensitivity access filtering. If they cannot answer crisply, you have not yet picked the right partner.

---

**Apply It**

Before commissioning the build (or signing with a vendor), get a one-page architecture document that names the choices on each of the five components and the three high-leverage design decisions, plus a clear answer on per-client access tagging, union-sensitivity scoping, and multimodal handling. The document is what the Head of Production signs off on. Lesson 6 (Brain Refresh & Maintenance) covers what happens after the Brain is live.
