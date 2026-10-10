**Overview**

RAG - retrieval-augmented generation - is the architecture pattern that makes a New Business Brain work. Without RAG, an LLM only knows what was in its training data (which is generic) and what you put in the prompt (which is limited). With RAG, the Brain retrieves the relevant slice of your agency's actual data on every question and feeds it to the model as context - so the answers are grounded in your CRM history, your past pitch decks, your debriefs, and your chemistry transcripts, not in generic ad-industry knowledge. This lesson explains the architecture in plain English, the components that matter, and the design decisions an agency building a New Business Brain has to make.

---

**The Problem RAG Solves**

A frontier LLM (Claude, GPT, Gemini) has a finite context window. For a New Business Brain, this is a problem: the dept's corpus (years of CRM records, hundreds of pitch decks, thousands of pages of RFP responses, debriefs, chemistry transcripts, search-consultant intel) is far larger than any context window, and a meaningful chunk is binary (presentation imagery, case-study reels, recorded chemistry videos) rather than text. You cannot stuff everything into the prompt and ask a question.

RAG solves this by adding a retrieval step. When a senior partner asks "what messaging routes did we use in our last three fintech pitches, what did the procurement Q\&A focus on, and which routes correlated with making the final round," the Brain does not pass the whole pitch archive to the LLM. Instead:

- A retrieval system searches the indexed corpus for the slice most relevant to the question.
- The retrieved slice (top N matches, often 5 - 20 items) is passed to the LLM with the question.
- The LLM synthesises an answer grounded in that retrieved data.

The retrieval step is where Brain quality lives or dies. Good retrieval surfaces the right past pitches and debriefs; bad retrieval surfaces decks from the wrong category, the wrong year, or misses the obvious kill rationale in last month's debrief.

---

**The Five Components Of A RAG-Based Brain**

A working RAG system has five components:

- **Ingestion pipeline.** Takes raw data (CRM records, pitch decks, RFP responses, chemistry transcripts, debriefs) and prepares it for indexing. Splits long documents into chunks (typically 300 - 800 tokens each), extracts text and metadata from PDFs and decks, transcribes any audio not already transcribed, applies access controls. For New Business & Pitching the pipeline also handles deck imagery and case-study video frames - the credentials reel speaks visually as much as in copy. Covered in lessons 2 - 4.
- **Embedding model.** Converts each chunk (text, or with multimodal models each image / video frame) into a vector - a numerical fingerprint that captures meaning. The same model is used for queries, so "data-led fintech credentials in healthcare-adjacent categories" lands near the embeddings of relevant past pitches. The choice matters less than getting one and sticking with it. For New Business & Pitching, multimodal-capable embeddings help because so much of the visual pitch corpus (reels, deck imagery, leave-behinds) carries meaning beyond text.
- **Vector database.** Stores the embeddings and supports fast similarity search. Common choices: Pinecone, Weaviate, Qdrant, pgvector. Choice depends on scale, hosting preference, and whether the agency already runs Postgres. For most new-business functions, the corpus is small enough that any of these works well; pick the option closest to your existing stack.
- **Retriever.** Sits in front of the vector DB and decides what to return. Pure vector search retrieves on semantic similarity; hybrid search adds keyword matching for prospect names, pitch codes, RFP reference numbers, and intermediary names that need exact recall. Hybrid is almost always the right default for a New Business Brain because "find me everything from the Project Atlas pitch" or "find me what we wrote for the Acme Bank RFP" is not a fuzzy similarity question.
- **Generation model.** The LLM that synthesises the final answer from retrieved chunks plus the question. Same model family as the Phase 1 Co-Pilot. The model's role is synthesis, not memory - retrieval provides the facts. For New Business & Pitching the generation model benefits from being vision-capable so it can reason over retrieved pitch imagery and reel stills, not just slide captions.

A sixth concept worth knowing: **metadata filtering.** Every chunk carries metadata (prospect, category, year, pitch stage, outcome, lead partner, billings band, access level). The retriever can filter on metadata before doing similarity search - "find me chemistry-stage decks from the last 18 months, in fintech, that won, and where Maya was the lead partner" is metadata-then-semantic. This is what makes high-precision retrieval possible for the kind of cross-cutting pattern questions that justify the Brain.

---

**The Three Design Decisions That Matter Most**

Building the Brain involves a lot of choices. Three of them dominate the quality outcome:

- **Chunking strategy.** How source documents are split into retrievable units. Too-big chunks dilute relevance; too-small chunks lose context. For a New Business Brain, semantic chunking (split on natural boundaries like RFP-response section, deck section, transcript speaker turn, debrief topic) beats fixed-token chunking. The single biggest lever on retrieval quality. RFP responses especially need section-aware chunking because a procurement question and its answer need to stay together; splitting them ruins retrieval.
- **Metadata schema.** What gets tagged on every chunk. Minimum useful schema for New Business & Pitching: prospect, category (fintech, retail, healthcare, etc), pitch type (procurement-led RFP, marketer-direct, chemistry-led, bake-off), year, pitch stage (qualified, RFP, chemistry, final, decision), outcome (won, lost - chemistry, lost - price, lost - capability, declined, withdrawn), lead partner, strategy lead, creative lead, billings band, intermediary involved, access level. Richer metadata enables precise filtering and dramatically reduces cross-pitch leakage during live pursuits.
- **Retrieval scoring.** How the retriever ranks results. Pure cosine similarity is the default; rerankers (a second model re-scoring the top N) noticeably improve quality at modest cost. Plan to add a reranker after the initial build - the difference between "kind of similar pitches" and "exactly the right precedent" is enormous when a senior partner is prepping for a pitch in 36 hours.

The rest of the architecture is mostly commodity decisions where the answer is "pick one reasonable option and move on."

---

**Access Control In A RAG System**

Access parity (the principle covered in the Phase 1 Co-Pilot Permissions lesson) carries forward into the Brain: a user's queries can only retrieve content they would already have access to in the underlying systems. In a RAG architecture this is implemented at the retriever layer:

- Every chunk's metadata includes an access tag (per pitch, per prospect, per agency role, per pitch-team staffing).
- When a query comes in, the retriever filters out chunks the querying user is not authorised to see, before similarity search runs.
- The LLM only ever receives chunks the user is allowed to see. There is no leakage of inaccessible content into the answer.

For New Business & Pitching this is especially critical because the agency typically holds multiple live pursuits in the same category at once - sometimes against the same incumbent, sometimes with directly competitive prospects. A junior team member staffed on the Acme Bank pursuit should not be able to retrieve content from the simultaneous Beta Bank pursuit. The retriever's access filter is what enforces this at scale - per-pitch tags on every chunk, never trust the prompt, always filter before retrieval. Procurement-confidential material (pricing benchmarks, evaluation criteria weightings shared under additional NDA) needs even stricter access tagging.

This is the design the Conducting AI Brain is being built around. For agencies building their own implementation today, this filter-at-retrieval pattern is the right default - many off-the-shelf RAG starter kits skip it and the result is a Brain that leaks across live pursuits within weeks. One leak across competitive pitches can end a relationship and trigger a procurement complaint.

---

**Common Failure Modes To Avoid**

Brain projects fail in a small number of predictable ways:

- **Stale data.** Indexed once and never refreshed. The Brain answers a pitch question with last quarter's pipeline data and a senior partner walks into chemistry with the wrong read. Lesson 6 is dedicated to this.
- **Bad chunking.** Source documents (especially RFP responses and final pitch decks) split arbitrarily, breaking the question-answer continuity in procurement Q\&A or the narrative thread of a deck. Semantic chunking pays back here.
- **No reranker.** Pure similarity search returns "kind of similar past pitches" when "exactly the right precedent" is what the senior partner needed at 9 pm before a 9 am chemistry. A reranker fixes this at low cost.
- **Skipped access control.** RAG-without-permissions is a confidentiality time bomb when the same agency holds simultaneous live pursuits in the same category. Build access filtering into the retriever from day one. The cost of one cross-pitch leak (lost prospect, procurement complaint, reputation damage with the intermediary) dwarfs the entire Brain build cost.

---

**What This Means For You**

- **For the Chief Growth Officer / Head of New Business**: the architecture decisions in this lesson are technical but consequential. Get them right and the Brain is a competitive asset that compounds with every pitch run. Get them wrong and you spend $60K on something the team does not trust - or worse, something that quietly leaks Acme Bank intelligence into the Beta Bank pitch.
- **For the New Business Operations Lead / IT**: this is your build. Insist on hybrid retrieval, semantic chunking, rich metadata schema (with per-pitch and per-prospect access tags as non-negotiable), multimodal-capable embeddings, vision-capable generation model.
- **For Pitch Partners and Senior Strategists**: the design decisions show up in answer quality. If the Brain feels generic, the chunking or metadata is thin. If it feels accurate but slow, the retriever needs a reranker. If it ever returns content from a live competitive pitch you are not staffed on, that is a critical access-control bug - flag immediately.
- **For the AI Champion**: validate these design choices against your vendor or in-house implementer. Ask specifically about chunking, metadata schema, reranking, multimodal handling, per-pitch access filtering, and procurement-confidential access tiering. If they cannot answer crisply, you have not yet picked the right partner.

---

**Apply It**

Before commissioning the build (or signing with a vendor), get a one-page architecture document that names the choices on each of the five components and the three high-leverage design decisions, plus a clear answer on per-pitch and per-prospect access tagging and multimodal handling. The document is what the CGO signs off on. Lesson 6 (Brain Refresh & Maintenance) covers what happens after the Brain is live.
