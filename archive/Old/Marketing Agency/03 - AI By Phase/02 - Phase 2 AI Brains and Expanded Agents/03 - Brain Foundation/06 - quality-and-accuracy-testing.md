**Overview**

A Brain that nobody tests is a Brain nobody can trust. Inside one dept a bad answer is an annoyance; at agency level, where a Phase 2 Creative Brain, Account Brain, Strategy Brain, Studio Ops Brain, and Media Brain are all serving hundreds of queries a day across pitches and in-flight campaigns, untested quality silently compounds into a credibility crash - the kind that lands in a CD's lap five minutes before a client call. This lesson covers the test rituals an agency should put in place before any dept Brain goes broadly live: golden-set evaluations, citation spot-checks, regression testing across embedding-model upgrades, user-flag review loops, and the monthly "is the Brain better than asking a senior" calibration. The goal is a measurable answer to "how good is the Brain right now, and is it getting better or worse."

---

**The Four Things You Are Actually Testing**

A Brain has multiple failure modes, and each needs a different test. Conflating them is what makes most early Brain QA programs underpowered. The four:

- **Retrieval quality.** Did the retriever surface the right chunks for the question? Independent of what the LLM did with them. Tested by inspecting the top N retrieved chunks for a query and asking "is the relevant content in here." Bad retrieval is the most common silent failure - if the right pitch decks, brand voice samples, or campaign post-mortems were not retrieved, no model on earth can answer correctly.
- **Answer accuracy.** Given retrieved content, did the model synthesise a correct answer? Tested by comparing the Brain's answer against a known-correct answer for a fixed query. Failure modes here are hallucination (claims not supported by retrieved chunks), omission (retrieved facts ignored), and over-confidence (caveats stripped out - dangerous in a category like media planning or brand voice where nuance is the work).
- **Citation faithfulness.** Does every claim in the answer trace back to a real retrieved chunk? Tested by spot-checking citations - clicking through, confirming the cited source actually says what the Brain claims. A Brain that cites but invents is more dangerous than a Brain that does not cite at all, because senior reviewers trust citations and an invented one slipped into a client deck is the agency credibility incident.
- **Access correctness.** Did the retriever respect the user's permissions? Tested by querying as a junior copywriter and confirming a confidential client NDA-bound chunk did not appear in either the retrieved set or the answer. Covered in detail in the next lesson, but it shows up in the QA program too because mis-served content across client walls is the single biggest agency-specific risk.

These four tests get conflated in most early Brain projects. Separating them is what lets you fix the right thing when a query goes sideways.

---

**The Golden Set: Your Permanent Test Battery**

Every dept Brain needs a golden set - a fixed list of 30 to 80 queries with known-correct answers that you re-run on a schedule. It is the closest thing a Brain has to unit tests. A workable golden-set construction for an agency:

- **Sourced from real user history.** Pull the top 50 to 100 queries from the first 6 to 8 weeks of dept-level Brain usage. Curate down to a representative set that covers the dept's main use cases - pitch research in the Account Brain, brand voice retrieval in the Creative Brain, audience-segment build queries in the Media Brain. Synthetic queries miss the texture of how the team actually asks.
- **Mixed difficulty.** A third easy (single-document retrieval: "what is our standard SOW boilerplate for retainer accounts"), a third medium (multi-document synthesis: "summarise the three most successful pitches we won against this competitor"), a third hard (cross-system reasoning: "which brand voice principles have shown up as winning lines in the Account Brain's pitch-win rationales"). Easy-only golden sets give false confidence.
- **Known-correct answers documented.** Each query has a written reference answer with cited source chunks. The reference is built by the dept's senior practitioner (ECD, Account Director, Strategy Lead, Executive Producer, Media Director) over a couple of hours. This is the most valuable hour of the whole QA program because it forces a definition of "good" from someone whose taste is the agency's taste.
- **Versioned.** The golden set lives in git or Notion with version history. This becomes the audit trail when someone asks "has the Brain gotten better or worse since launch" - or when an acquiring holdco wants to see how the agency's AI substrate is governed.
- **Automated execution.** Run the golden set weekly (daily during major changes). A 5% regression on retrieval recall or answer accuracy gets the AI Lead's attention before it becomes a credibility incident with a live client.

Most agencies under-invest in the golden set and then over-invest in dashboards trying to summarise quality they never measured. Build the golden set first.

---

**The Tests You Actually Run**

A workable monthly test cadence for an agency running multiple dept-level Brains:

- **Golden-set regression (weekly).** Automated run of the full golden set against each dept Brain. Output: retrieval recall\@10, answer-accuracy pass rate (judged by a second LLM with human spot-checks), citation-faithfulness rate. A regression more than 5% on any axis triggers an investigation - before a Monday account review, not after.
- **Citation spot-check (weekly, sampled).** Pull 20 random queries from the past week's traffic. Click through every citation and confirm the cited source actually supports the claim. Target: under 2% hallucinated-citation rate. Over 5% pauses broad usage until fixed - particularly for the Creative Brain where an invented brand voice citation can become a client-facing deck claim.
- **Cross-dept consistency check (monthly).** Ask the same factual question to multiple dept Brains and confirm they agree on shared facts ("how many active retainer clients," "last quarter's pitch win rate"). Divergence between the Account Brain and the Studio Ops Brain on a number both should know is a data-pipeline issue surfacing through retrieval.
- **Embedding-upgrade regression (event-triggered).** When the embedding model is upgraded (Voyage, OpenAI text-embedding, Cohere embed), re-run the full golden set on both the old and new index before cutting over. A new model can improve average quality while regressing the nuanced brand voice queries the senior creative team relies on most.
- **Reranker A/B (event-triggered).** When a reranker is added or changed, compare top-N retrieval with and without on the golden set. Decide whether the latency cost is worth the accuracy gain.
- **User-flag triage (weekly).** Every Brain answer ships with a one-click "flag this answer" button. The AI Lead reviews all flags weekly, categorises them (retrieval miss, hallucination, stale data, permission error, wrong client), and routes the fix.

The user-flag loop is the single highest-value test in the program. Real users surface failure modes the golden set will never catch, and the act of building the flag-review habit also builds the team's calibration that "the Brain is fallible, and it is our job to keep it honest."

---

**The "Better Than Asking A Senior" Calibration**

Monthly, the AI Lead and dept Brain owner run a sanity check: is the Brain actually better than the next-best alternative (digging through last year's pitch drive, asking in Slack, walking up to the ECD)? Pick 10 representative questions, blind-test the Brain answer against a senior practitioner's answer and a "Slack-asked-a-colleague" answer. Score on usefulness, accuracy, and time-to-answer. If the Brain is consistently worse than asking a senior, the team will route around it regardless of dashboards - quietly, in DMs, until the AI Lead finds out the Brain has been dead for two months.

This is the keep-honest mechanism. Dashboards can show retrieval recall trending up while lived experience is "the Brain is annoying." When the two diverge, lived experience is the truth.

---

**What This Means For You**

- **For the Managing Director / Founding Partner**: Brain quality is an executive-trust question. The first time the Brain is wrong about a client commitment or a brand voice principle in front of the agency, the team's faith collapses fast. Invest in the golden set and the user-flag loop before broad rollout, not after the first credibility hit.
- **For the ECD / Executive Producer / Studio Ops Lead**: own the taste calibration. The golden-set reference answers are written by your senior practitioners. The "better than asking a senior" test runs against your bench. Brain quality without senior creative and production sign-off is technical scaffolding without ground truth.
- **For the AI Lead**: this is the operating manual for the role. The golden-set construction, the weekly review, the flag-triage loop, and the monthly calibration are the recurring rituals. Tie outputs to the agency's quarterly business review.
- **For Dept Heads (Account Director, Strategy Lead, Media Director)**: your dept's senior practitioner is the source-of-truth for reference answers. Block two to three hours at golden-set construction and a recurring half-hour weekly for flag triage. Without dept-leader signal, the QA program has no business-facing calibration.
- **For Individual Contributors (junior writers, planners, account execs, freelance designers)**: click the flag button every time. Three seconds, biggest single input to Brain quality. Freelancers in particular catch failure modes FTEs miss because they bring outside calibration.

---

**Apply It**

Before any agency-wide dept Brain rollout, the AI Lead and dept Brain owner publish a one-page test plan covering the golden set (30 to 80 queries, known answers, version-controlled), the weekly automated regression run, the citation spot-check sampler, the user-flag review cadence, and the monthly "better than asking a senior" calibration. MD and dept head co-sign. Without this plan written down, the Brain ships with no measurable definition of quality and no way to defend its outputs to a client three months in - or to an acquiring holdco a year in.
