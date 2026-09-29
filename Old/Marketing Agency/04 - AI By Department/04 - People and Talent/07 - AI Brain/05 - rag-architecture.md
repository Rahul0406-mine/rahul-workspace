**Overview**

RAG - retrieval-augmented generation - is the architecture pattern that makes a People & Talent Brain work. Without RAG, an LLM only knows what was in its training data (which is generic HR knowledge) and what you put in the prompt (which is limited). With RAG, the Brain retrieves the relevant slice of your agency's actual data on every question and feeds it to the model as context - so the answers are grounded in your actual role-family ladders, your past hires, your exit interviews, not in generic agency-industry knowledge. This lesson explains the architecture in plain English, the components that matter, and the design decisions an agency building a People & Talent Brain has to make.

---

**The Problem RAG Solves**

A frontier LLM (Claude, GPT, Gemini) has a finite context window. For a People & Talent Brain, this is a problem: the dept's corpus (candidates, hires, performance reviews, exit interviews, freelancer roster, engagement surveys) is far larger than any context window, and an agency's history compounds across 5 - 15 years. You cannot stuff everything into the prompt and ask a question.

RAG solves this by adding a retrieval step. When an HRBP asks "which source channel has produced the senior creatives who stayed past 24 months, and what made the difference," the Brain does not pass the entire ATS and HRIS archive to the LLM. Instead:

- A retrieval system searches the indexed corpus for the slice most relevant to the question.
- The retrieved slice (top N matches, often 5 - 20 items) is passed to the LLM with the question.
- The LLM synthesises an answer grounded in that retrieved data.

The retrieval step is where Brain quality lives or dies. Good retrieval surfaces the right past hires and exit themes; bad retrieval surfaces records from the wrong role family or misses the obvious manager-effectiveness pattern in last quarter's engagement data.

---

**The Five Components Of A RAG-Based Brain**

A working RAG system has five components:

- **Ingestion pipeline.** Takes raw data (ATS records, HRIS exports, performance docs, exit interview transcripts, freelancer roster) and prepares it for indexing. Splits long documents into chunks (typically 300 - 800 tokens each), extracts text and metadata from PDFs and structured exports, transcribes any audio not already transcribed, applies access controls and sensitivity tagging. Covered in lessons 2 - 4.
- **Embedding model.** Converts each chunk into a vector - a numerical fingerprint that captures meaning. The same model is used for queries, so "designers who stayed past two years" lands near the embeddings of relevant past hires. The choice matters less than getting one and sticking with it. For People & Talent the corpus is predominantly text, so a strong text-only embedding model is the right default.
- **Vector database.** Stores the embeddings and supports fast similarity search. Common choices: Pinecone, Weaviate, Qdrant, pgvector. Choice depends on scale, hosting preference, and whether the agency already runs Postgres. For People & Talent, vendor selection should weight data-residency support heavily because employee data is jurisdictionally regulated - confirm the vendor stores embeddings in the same region as the source HRIS.
- **Retriever.** Sits in front of the vector DB and decides what to return. Pure vector search retrieves on semantic similarity; hybrid search adds keyword matching for employee IDs, role codes, requisition numbers that need exact recall. Hybrid is almost always the right default for a People & Talent Brain because "pull the file for employee 4582" or "the Senior Designer requisition opened in Q2" is not a fuzzy similarity question.
- **Generation model.** The LLM that synthesises the final answer from retrieved chunks plus the question. Same model family as the Phase 1 Co-Pilot. The model's role is synthesis, not memory - retrieval provides the facts. For People & Talent a strong reasoning model is preferable because so many queries are pattern-recognition across heterogeneous data (correlation between source channel and retention, exit-theme synthesis).

A sixth concept worth knowing: **metadata filtering.** Every chunk carries metadata (role family, level, dept, manager, tenure band, employment type, sensitivity tier, location). The retriever can filter on metadata before doing similarity search - "find me exit interviews from senior creatives in the New York office over 24 months who left to in-house roles" is metadata-then-semantic. This is what makes high-precision retrieval possible and is the foundation of access control for this dept.

---

**The Three Design Decisions That Matter Most**

Building the Brain involves a lot of choices. Three of them dominate the quality outcome:

- **Chunking strategy.** How source documents are split into retrievable units. Too-big chunks dilute relevance; too-small chunks lose context. For a People & Talent Brain, semantic chunking (split on natural boundaries like interview-loop section, performance-review section, exit-interview theme, policy section) beats fixed-token chunking. The single biggest lever on retrieval quality. Performance reviews and exit interviews especially need section-aware chunking because the manager-rating section and the qualitative-feedback section are answering different questions.
- **Metadata schema.** What gets tagged on every chunk. Minimum useful schema: role family, level, dept, manager hierarchy, tenure band, employment type (FTE / contractor / freelancer), location, source channel (for candidates), regrettable / non-regrettable flag (for exits), sensitivity tier (manager-visible / HRBP-only / CPO-only / aggregated-only), legal-hold flag, retention window. Richer metadata enables precise filtering and dramatically reduces the risk of an employee seeing a record they should not.
- **Retrieval scoring.** How the retriever ranks results. Pure cosine similarity is the default; rerankers (a second model re-scoring the top N) noticeably improve quality at modest cost. Plan to add a reranker after the initial build - the difference between "kind of similar" and "the actual relevant past hire or exit theme" is enormous for People & Talent work.

The rest of the architecture is mostly commodity decisions where the answer is "pick one reasonable option and move on."

---

**Access Control In A RAG System**

Access parity (the principle covered in the Phase 1 Co-Pilot Permissions lesson) carries forward into the Brain - and for People & Talent it is the single most important architectural property of the system. A user's queries can only retrieve content they would already have access to in the underlying systems. In a RAG architecture this is implemented at the retriever layer:

- Every chunk's metadata includes a sensitivity tier and access scope (manager hierarchy, dept, region, role-based role).
- When a query comes in, the retriever filters out chunks the querying user is not authorised to see, before similarity search runs.
- The LLM only ever receives chunks the user is allowed to see. There is no leakage of inaccessible content into the answer.

For People & Talent the access tiers a typical agency configures are:

- **Manager tier.** Sees own direct reports' performance reviews and engagement responses (where individual-flagged is allowed), own team's static data, public agency information. Cannot retrieve comp bands beyond their team, cannot retrieve other depts' performance data, cannot retrieve exit interviews.
- **HRBP tier.** Sees full HRIS, ATS, and performance data for their portfolio. Sees exit interviews. Sees comp bands. Cannot retrieve other HRBPs' portfolios unless explicitly granted.
- **CPO / Head of People tier.** Sees everything aggregated. Individual records still flagged for legal-hold or active-investigation are excluded by default and require named override.
- **Employee tier (if Brain is opened to all).** Sees public agency information, own employment record, own performance reviews, public policy library, comp bands at their level and below in their geo (where pay-transparency law requires it). Nothing else.

This is the design the Conducting AI Brain is being built around. For agencies building their own implementation today, this filter-at-retrieval pattern is the right default - many off-the-shelf RAG starter kits skip it and the result is a Brain that exposes employee data to people who should not see it within weeks. For People & Talent, one such incident is a GDPR-reportable breach and a workplace-trust incident in the same week.

---

**Common Failure Modes To Avoid**

People & Talent Brain projects fail in a small number of predictable ways:

- **Stale data.** Indexed once and never refreshed. The Brain confidently cites a comp band from before the last rebench or a manager from before a reorg. Lesson 6 is dedicated to this.
- **Bad chunking.** Source documents (especially performance reviews and exit interviews) split arbitrarily, breaking the manager-rating / qualitative-feedback distinction. Semantic chunking pays back here.
- **No reranker.** Pure similarity search returns "kind of similar" past hires when "the actual relevant past hire" is what the HRBP needed. A reranker fixes this at low cost.
- **Skipped access control.** RAG-without-permissions is a privacy time bomb for any dept and a regulator-grade breach for this one. Build access filtering and sensitivity tagging into the retriever from day one. One employee retrieving another's performance review is the kind of incident that becomes a regulatory matter under GDPR Art 32 and an internal-trust matter that the dept will be cleaning up for years.

---

**What This Means For You**

- **For the CPO / Head of People**: the architecture decisions in this lesson are technical but consequential. Get them right and the Brain is a confidential, regulator-ready intelligence asset. Get them wrong and you spend $60K on something that triggers a GDPR breach notification or quietly erodes employee trust by surfacing data to people who should not have it.
- **For the Head of HR Operations / IT**: this is your build. Insist on hybrid retrieval, semantic chunking, rich metadata schema (with sensitivity tier and access scope as non-negotiable), reranking after the initial build, full audit logging on every retrieval. Audit logs matter more here than any other dept - they are the regulator-defensible artifact.
- **For HRBPs and Senior Recruiters**: the design decisions show up in answer quality and in trust. If the Brain ever returns a record from outside your access scope, flag immediately - it is a critical access-control bug, not a feature request.
- **For the AI Champion**: validate these design choices against your vendor or in-house implementer. Ask specifically about chunking, metadata schema, reranking, access-control filter ordering (must be before retrieval, not after), audit logging, data residency. If they cannot answer crisply, you have not yet picked the right partner.

---

**Apply It**

Before commissioning the build (or signing with a vendor), get a one-page architecture document that names the choices on each of the five components and the three high-leverage design decisions, plus a clear answer on sensitivity-tier tagging, access-filter ordering, audit logging, and data residency by jurisdiction. The document is what the CPO and employment counsel sign off on. Lesson 6 (Brain Refresh & Maintenance) covers what happens after the Brain is live.
