**Overview**

RAG - retrieval-augmented generation - is the architecture pattern that makes a PR & Influencer Brain work. Without RAG, an LLM only knows what was in its training data (which is generic) and what you put in the prompt (which is limited). With RAG, the Brain retrieves the relevant slice of your agency's actual data on every question and feeds it to the model as context - so the answers are grounded in your client messaging houses, your past pitches and coverage, your influencer-roster history, your war-room transcripts, not in generic PR-industry knowledge. This lesson explains the architecture in plain English, the components that matter, and the design decisions an agency building a Brain has to make.

---

**The Problem RAG Solves**

A frontier LLM (Claude, GPT, Gemini) has a finite context window. For a PR & Influencer Brain, this is a problem: the dept's corpus (pitches, coverage, transcripts, contracts, social listening) is far larger than any context window, and a meaningful chunk is binary (influencer video, broadcast clips, podcast audio) rather than text. You cannot stuff everything into the prompt and ask a question.

RAG solves this by adding a retrieval step. When a senior publicist asks "what fintech-launch pitch angles have we sent to consumer-tech reporters in 24 months, and what was the pickup pattern," the Brain does not pass the whole pitch archive to the LLM. Instead:

- A retrieval system searches the indexed corpus for the slice most relevant to the question.
- The retrieved slice (top N matches, often 5 - 20 items) is passed to the LLM with the question.
- The LLM synthesises an answer grounded in that retrieved data.

The retrieval step is where Brain quality lives or dies. Good retrieval surfaces the right past pitches, coverage, and transcripts; bad retrieval surfaces material from the wrong client or misses the obvious crisis precedent buried in last year's after-action review.

---

**The Five Components Of A RAG-Based Brain**

A working RAG system has five components:

- **Ingestion pipeline.** Takes raw data (pitches, coverage clips, influencer-platform records, social feeds, transcripts, contracts) and prepares it for indexing. Splits long documents into chunks (300 - 800 tokens), extracts text from PDFs and decks, transcribes any audio not already transcribed, applies access controls. For PR & Influencer the pipeline also handles multimodal content - coverage screenshots, influencer-content frames, podcast audio. Covered in lessons 2 - 4.
- **Embedding model.** Converts each chunk into a vector that captures meaning. The same model is used for queries, so "consumer-tech launch pitches to lifestyle outlets" lands near relevant past pitches. Multimodal-capable embeddings are worth the slightly higher cost because so much recent dept work is video-led influencer content and broadcast clips.
- **Vector database.** Stores the embeddings and supports fast similarity search. Common choices: Pinecone, Weaviate, Qdrant, pgvector. PR & Influencer departments with heavy influencer-video corpora often lean toward Weaviate or Qdrant for multimodal support.
- **Retriever.** Sits in front of the vector DB and decides what to return. Pure vector search retrieves on semantic similarity; hybrid search adds keyword matching for client codes, campaign names, journalist names, creator handles, outlet names. Hybrid is the right default because "find me everything we have ever pitched to Casey Newton" is not a fuzzy similarity question.
- **Generation model.** The LLM that synthesises the answer from retrieved chunks. Same model family as the Phase 1 Co-Pilot. Should be vision-capable so it can reason over retrieved coverage screenshots and influencer-content frames, not just captions.

A sixth concept worth knowing: **metadata filtering.** Every chunk carries metadata (client, campaign, year, outlet, journalist, creator handle, channel, status, outcome). The retriever can filter on metadata before doing similarity search - "find me embargoed launch pitches from the last 18 months for this client's category that broke embargo" is metadata-then-semantic. This is what makes high-precision retrieval possible.

---

**The Three Design Decisions That Matter Most**

Building the Brain involves a lot of choices. Three of them dominate the quality outcome:

- **Chunking strategy.** Semantic chunking (split on natural boundaries: pitch section, coverage paragraph, transcript speaker turn, contract clause) beats fixed-token chunking. The single biggest lever on retrieval quality. Crisis after-action reviews and messaging houses especially need section-aware chunking.
- **Metadata schema.** Minimum useful schema: client, campaign, year, discipline (PR, influencer, talent, crisis), channel (earned, owned, paid amplification, influencer organic, influencer paid), outlet or platform, journalist or creator handle, stage, outcome (covered, partial pickup, no pickup, broke embargo), relationship owner, sentiment, embargo end date, legal-hold flag, access level. Richer metadata dramatically reduces cross-account leakage.
- **Retrieval scoring.** Rerankers (a second model re-scoring the top N) noticeably improve quality at modest cost. Plan to add one after the initial build - the difference between "kind of relevant" and "exactly the right past pitch or crisis precedent" is enormous under deadline pressure.

The rest of the architecture is mostly commodity decisions where the answer is "pick one reasonable option and move on."

---

**Access Control In A RAG System**

Access parity (the principle covered in the Phase 1 Co-Pilot Permissions lesson) carries forward into the Brain: a user's queries can only retrieve content they would already have access to in the underlying systems. In a RAG architecture this is implemented at the retriever layer:

- Every chunk's metadata includes an access tag (per client, per agency role, per project staffing, per crisis-team membership).
- When a query comes in, the retriever filters out chunks the querying user is not authorised to see, before similarity search runs.
- The LLM only ever receives chunks the user is allowed to see. There is no leakage of inaccessible content into the answer.

For PR & Influencer this is especially important because the agency typically holds competitive accounts in the same category (think Pfizer and Moderna, or Meta and TikTok). A publicist on Coca-Cola should not be able to retrieve Pepsi work. Two PR & Influencer-specific access patterns matter on top of competitive-account scoping:

- **Crisis-team scoping.** War-room transcripts, draft statements, legal-posture notes, and after-action reviews for sensitive incidents (pharma adverse events, financial restatements, executive misconduct) are partner-only or crisis-team-only via a separate access tag.
- **Embargo enforcement.** Embargoed material carries an embargo-end timestamp. The retriever suppresses any chunk with a future embargo-end from any user not on the embargo team, regardless of similarity score. Hard rule.

This is the design the Conducting AI Brain is being built around. For agencies building their own implementation today, this filter-at-retrieval pattern is the right default - many off-the-shelf RAG starter kits skip it and the result is a Brain that leaks across competitive accounts or surfaces embargoed material early within weeks.

---

**Common Failure Modes To Avoid**

Brain projects fail in a small number of predictable ways:

- **Stale data.** Indexed once and never refreshed. Lesson 6 is dedicated to this. Especially dangerous for PR because journalist beats shift, outlets close, and creator audiences change faster than most other depts' source data.
- **Bad chunking.** Source documents (especially crisis after-action reviews and messaging houses) split arbitrarily, breaking strategic continuity. Semantic chunking pays back here.
- **No reranker.** Pure similarity search returns "kind of similar" past pitches when "exactly the right past angle" is what the publicist needed under a same-day deadline. A reranker fixes this at low cost.
- **Skipped access control.** RAG-without-permissions is a confidentiality time bomb when the same agency holds competitive accounts or embargoed launches. Build access filtering and embargo enforcement into the retriever from day one. One cross-account leak or one embargo break can end an account.

---

**What This Means For You**

- **For the Head of PR / Head of Influencer**: the architecture decisions in this lesson are technical but consequential. Get them right and the Brain is a competitive asset. Get them wrong and you spend $60K on something the team does not trust - or worse, something that quietly surfaces a Pepsi pitch angle inside a Coca-Cola war room.
- **For the Head of PR Operations / IT**: this is your build. Insist on hybrid retrieval, semantic chunking, rich metadata schema (with per-client access tags, crisis-team tags, and embargo timestamps as non-negotiable), multimodal-capable embeddings, vision-capable generation model.
- **For Senior Publicists and Influencer Managers**: the design decisions show up in answer quality. If the Brain feels generic, the chunking or metadata is thin. If it feels accurate but slow, the retriever needs a reranker. If it ever returns work from the wrong client or surfaces embargoed material early, that is a critical access-control bug - flag immediately.
- **For the AI Champion**: validate these design choices against your vendor or in-house implementer. Ask specifically about chunking, metadata schema, reranking, multimodal handling, per-client access filtering, crisis-team scoping, and embargo enforcement. If they cannot answer crisply, you have not yet picked the right partner.

---

**Apply It**

Before commissioning the build (or signing with a vendor), get a one-page architecture document that names the choices on each of the five components and the three high-leverage design decisions, plus a clear answer on per-client access tagging, crisis-team scoping, embargo enforcement, and multimodal handling. The document is what the Head of PR signs off on. Lesson 6 (Brain Refresh & Maintenance) covers what happens after the Brain is live.
