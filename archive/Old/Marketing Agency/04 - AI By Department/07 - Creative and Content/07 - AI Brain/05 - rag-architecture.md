**Overview**

RAG - retrieval-augmented generation - is the architecture pattern that makes a Creative Brain work. Without RAG, an LLM only knows what was in its training data (which is generic) and what you put in the prompt (which is limited). With RAG, the Brain retrieves the relevant slice of your agency's actual data on every question and feeds it to the model as context - so the answers are grounded in your client brand books, your past campaigns, your creative-review transcripts, not in generic ad-industry knowledge. This lesson explains the architecture in plain English, the components that matter, and the design decisions an agency building a Brain has to make.

---

**The Problem RAG Solves**

A frontier LLM (Claude, GPT, Gemini) has a finite context window. For a Creative Brain, this is a problem: the dept's corpus (decks, scripts, brand books, transcripts, finished work) is far larger than any context window, and a meaningful chunk is binary (images, video, audio) rather than text. You cannot stuff everything into the prompt and ask a question.

RAG solves this by adding a retrieval step. When a creative asks "what messaging routes have we shown this client's category in 24 months, and what was killed and why," the Brain does not pass the whole project archive to the LLM. Instead:

- A retrieval system searches the indexed corpus for the slice most relevant to the question.
- The retrieved slice (top N matches, often 5 - 20 items) is passed to the LLM with the question.
- The LLM synthesises an answer grounded in that retrieved data.

The retrieval step is where Brain quality lives or dies. Good retrieval surfaces the right past work and transcripts; bad retrieval surfaces decks from the wrong client or misses the obvious kill rationale in last month's review notes.

---

**The Five Components Of A RAG-Based Brain**

A working RAG system has five components:

- **Ingestion pipeline.** Takes raw data (project files, brand books, transcripts, finished campaigns) and prepares it for indexing. Splits long documents into chunks (typically 300 - 800 tokens each), extracts text and metadata from PDFs and decks, transcribes any audio not already transcribed, applies access controls. For Creative & Content the pipeline also handles multimodal content - image captions, scene descriptions, voice-over transcripts. Covered in lessons 2 - 4.
- **Embedding model.** Converts each chunk (text, or with multimodal models each image / video frame) into a vector - a numerical fingerprint that captures meaning. The same model is used for queries, so "warm, family-led routes for QSR" lands near the embeddings of relevant past concepts. The choice matters less than getting one and sticking with it. For Creative & Content, multimodal-capable embeddings are worth the slightly higher cost because so much of the corpus is visual.
- **Vector database.** Stores the embeddings and supports fast similarity search. Common choices: Pinecone, Weaviate, Qdrant, pgvector. Choice depends on scale, hosting preference, and whether the agency already runs Postgres. Creative agencies with heavy multimodal corpora often lean toward Weaviate or Qdrant for multimodal support.
- **Retriever.** Sits in front of the vector DB and decides what to return. Pure vector search retrieves on semantic similarity; hybrid search adds keyword matching for client codes, campaign names, project codes that need exact recall. Hybrid is almost always the right default for a Creative Brain because "find me everything we made for Project Aurora" is not a fuzzy similarity question.
- **Generation model.** The LLM that synthesises the final answer from retrieved chunks plus the question. Same model family as the Phase 1 Co-Pilot. The model's role is synthesis, not memory - retrieval provides the facts. For Creative & Content the generation model should be vision-capable so it can reason over retrieved imagery, not just captions.

A sixth concept worth knowing: **metadata filtering.** Every chunk carries metadata (client, campaign, year, discipline, channel, status). The retriever can filter on metadata before doing similarity search - "find me concept-stage decks from the last 18 months, for this client's category, that were killed in client review" is metadata-then-semantic. This is what makes high-precision retrieval possible.

---

**The Three Design Decisions That Matter Most**

Building the Brain involves a lot of choices. Three of them dominate the quality outcome:

- **Chunking strategy.** How source documents are split into retrievable units. Too-big chunks dilute relevance; too-small chunks lose context. For a Creative Brain, semantic chunking (split on natural boundaries like deck section, script scene, transcript speaker turn, brand-book section) beats fixed-token chunking. The single biggest lever on retrieval quality. Decks especially need section-aware chunking because slide-by-slide loses the narrative thread.
- **Metadata schema.** What gets tagged on every chunk. Minimum useful schema: client, campaign, year, discipline (copy, design, motion, strategy, production), channel (TVC, social, OOH, audio, experiential), stage (concept, production, delivered), status (won, killed in internal review, killed in client review, pitched but unawarded), craft owner (CD, writer, designer), access level. Richer metadata enables precise filtering and dramatically reduces cross-account leakage.
- **Retrieval scoring.** How the retriever ranks results. Pure cosine similarity is the default; rerankers (a second model re-scoring the top N) noticeably improve quality at modest cost. Plan to add a reranker after the initial build - the difference between "kind of similar" and "exactly the right past concept" is enormous for craft work.

The rest of the architecture is mostly commodity decisions where the answer is "pick one reasonable option and move on."

---

**Access Control In A RAG System**

Access parity (the principle covered in the Phase 1 Co-Pilot Permissions lesson) carries forward into the Brain: a user's queries can only retrieve content they would already have access to in the underlying systems. In a RAG architecture this is implemented at the retriever layer:

- Every chunk's metadata includes an access tag (per client, per agency role, per project staffing).
- When a query comes in, the retriever filters out chunks the querying user is not authorised to see, before similarity search runs.
- The LLM only ever receives chunks the user is allowed to see. There is no leakage of inaccessible content into the answer.

For Creative & Content this is especially important because the agency typically holds competitive accounts in the same category. A creative working on Coca-Cola should not be able to retrieve Pepsi work. The retriever's access filter is what enforces this at scale - per-client tags on every chunk, never trust the prompt, always filter before retrieval.

This is the design the Conducting AI Brain is being built around. For agencies building their own implementation today, this filter-at-retrieval pattern is the right default - many off-the-shelf RAG starter kits skip it and the result is a Brain that leaks across competitive accounts within weeks.

---

**Common Failure Modes To Avoid**

Brain projects fail in a small number of predictable ways:

- **Stale data.** Indexed once and never refreshed. Lesson 6 is dedicated to this.
- **Bad chunking.** Source documents (especially decks and scripts) split arbitrarily, breaking narrative continuity. Semantic chunking pays back here.
- **No reranker.** Pure similarity search returns "kind of similar" creative when "exactly the right past route" is what the creative needed. A reranker fixes this at low cost.
- **Skipped access control.** RAG-without-permissions is a confidentiality time bomb when the same agency holds competitive accounts. Build access filtering into the retriever from day one. One cross-account leak can end an account.

---

**What This Means For You**

- **For the ECD / Head of Creative**: the architecture decisions in this lesson are technical but consequential. Get them right and the Brain is a competitive asset. Get them wrong and you spend $60K on something the team does not trust - or worse, something that quietly leaks Coca-Cola insight into a Pepsi pitch deck.
- **For the Head of Creative Operations / IT**: this is your build. Insist on hybrid retrieval, semantic chunking, rich metadata schema (with per-client access tags as non-negotiable), multimodal-capable embeddings, vision-capable generation model.
- **For Creative Directors and Senior Writers**: the design decisions show up in answer quality. If the Brain feels generic, the chunking or metadata is thin. If it feels accurate but slow, the retriever needs a reranker. If it ever returns work from the wrong client, that is a critical access-control bug - flag immediately.
- **For the AI Champion**: validate these design choices against your vendor or in-house implementer. Ask specifically about chunking, metadata schema, reranking, multimodal handling, per-client access filtering. If they cannot answer crisply, you have not yet picked the right partner.

---

**Apply It**

Before commissioning the build (or signing with a vendor), get a one-page architecture document that names the choices on each of the five components and the three high-leverage design decisions, plus a clear answer on per-client access tagging and multimodal handling. The document is what the ECD signs off on. Lesson 6 (Brain Refresh & Maintenance) covers what happens after the Brain is live.
