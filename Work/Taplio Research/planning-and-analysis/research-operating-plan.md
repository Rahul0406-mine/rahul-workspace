# Research operating plan: what to pull, whom to study, how to analyze

Written 2026-12-06 from the Value Proposition Design book (full text read: profile, ranking, hypotheses, test card, learning card, data traps, experiment library) and the workspace decisions. It answers the three open questions: which posts, which creators, how to analyze. The Taplio gate (decision 256) lifts only when Rahul says the foundation is laid; this plan and its files are that foundation.

## 1. What the book tells us to do (and how it maps here)

| Book rule | What we do with it |
| --- | --- |
| Profile has three parts: jobs (functional, social, emotional), pains (bad outcomes, obstacles, risks), gains (required, expected, desired, unexpected). One profile per customer segment. | One profile for employers first. Builders, heads of GTM and entrants stay separate profiles, built only when evidence changes a decision. |
| Rank jobs by importance, pains by severity, gains by relevance, then keep testing the ranking. | Our ranking uses stated consequence and number of independent authors or companies, never raw post count. |
| Be concrete. Ask "why" until the real job appears. | Codebook stores the exact words and a concrete measure when given (minutes, money, deals). |
| Start from hypotheses: what must be true. Test the business killers first. | Section 3: four hypotheses, ranked by what would kill the plan. |
| Test card: we believe, to verify we will, metric, we are right if. Learning card after. | Section 3 gives a test card per hypothesis; the learning card goes in `research/`. |
| Cheap and quick evidence is weaker; what people do beats what they say. | Postings and hiring behaviour (do) outrank opinion posts (say). Posts are weak evidence and labelled so. |
| Five data traps: false negative, false positive, local maximum, exhausted maximum, wrong data. | Section 6 turns each into a rule for our data. |
| Techniques: data detective (desk research), journalist (interviews), anthropologist (observe). | Today is data detective and anthropologist only. Interviews wait (applications and outreach are deferred, decision 223). |

## 2. Customer profile for employers, version zero (hypotheses, not facts)

Every line is inference from the 235 postings, the October demand map and Secfix evidence until a source in `evidence/` backs it. Evidence tier: inference.

- **Jobs.** Functional: get lead data, enrichment and outbound systems built and kept running; hire someone who ships without long hand-holding. Social: look competent to leadership after the hire; avoid a visible bad hire. Emotional: stop worrying that automation silently breaks.
- **Pains (to confirm and rank).** A hire who talks but cannot show a working build. Unreliable data in the customer system. Tool sprawl nobody owns. Time lost onboarding a junior. Risk: a mistake sends wrong emails or corrupts records.
- **Gains (to confirm and rank).** A candidate with a public, inspectable build. Fast first result. Clear explanation of what was built and what broke. Low cost of trying someone.

## 3. Four hypotheses to test, business killers first

Thresholds are provisional guesses, as the book allows for a first test; they are written before looking, so we cannot move them afterwards.

| Order | We believe | To verify we will | Metric | We are right if | Source and cost |
| --- | --- | --- | --- | --- | --- |
| 1 | Employers ask for shown work, not only a resume | Read the proof asks in the 235 postings (portfolio, repository, sample, case study, "show a build") | Share of core postings with saved descriptions that ask | At least one in five ask | Local files, no Taplio, do first. **Result (2026-12-06): not met, about one in seven (12 of 82).** See `research/learning-card-employers-ask-for-shown-work.md` |
| 2 | Hiring-side people publicly say they notice or hire people by their builds | Taplio employer cells (section 4, cells one and two) | Independent authors whose original post says it, wording verified | At least three independent authors | Two to three API calls |
| 3 | Small accounts get real comments when a post shows a build with a copyable file | Taplio proof cells at small account sizes | Comments per post and proof type among returned posts, descriptive only | Posts with a proof type show comments, with at least five independent authors | About eight calls |
| 4 | The pains our first artifact addresses (unreliable account data, silent failures) are stated by builders and heads of GTM with a consequence | Taplio pain cells across three account sizes | Independent authors stating the pain with a stated consequence | At least five independent authors in at least two cells | About twelve calls |

Hypothesis one came back below its bar (about one in seven, not one in five), but the asks are explicit and concentrated in small and AI-native teams, so the route stays with a resume path beside it and the Taplio cells proceed to test hypotheses two to four. If two fails, content may still help through other readers, but employer attention is not shown. Entrants (parked question) are not tested today.

## 4. Which posts to pull: the query matrix

Full machine copy: `queries.yaml`. Taplio search matches by meaning, so queries are plain phrases. Budget: 25 planned calls, 20 held in reserve of the 45 cap. Each result is stored in `taplio-research/raw/` and reused, never re-bought (the script now checks the cache).

| Cell | Who and why | Query | Account size | Calls |
| --- | --- | --- | --- | --- |
| one | Hiring side: what they look for | hiring a GTM engineer, what I look for, show me what you built | any | 2 (two pages) |
| two | Hiring side: hired by work | got hired as a GTM engineer because of a project I built | any | 1 |
| three | Builder pain: data | clay enrichment data quality problems, waterfall | under 5k, 20k, 50k | 3 |
| four | Builder pain: email | cold email deliverability mistakes I made | under 5k, 20k, 50k | 3 |
| five | Builder pain: plumbing | n8n or Zapier workflow broke CRM sync | under 5k, 20k, 50k | 3 |
| six | Builder pain: agents | AI agent outbound prospecting signals what worked | under 5k, 20k, 50k | 3 |
| seven | Head of GTM or founder pain | outbound stopped working, what we changed | any | 1 |
| eight | Role scope | what a GTM engineer actually does day to day | any | 1 |
| nine | Small-account proof format | I built this workflow, here is the file | under 5k | 2 |
| ten | Small-account proof format | free template you can copy, Clay table | under 5k | 2 |
| eleven | Entrants (low priority) | how to become a GTM engineer from scratch | under 20k | 1 |
| twelve | Neutral and disconfirming | GTM engineer is overhyped, does not work | any | 2 |

Order of running: pilot first (cells one, three at under 5k, nine; 20 posts coded), freeze the codebook, then the rest. Overlapping size bands are separated after pulling: a post is placed in one band by its author's followers at fetch time.

## 5. Which creators to study

No per-creator leads or comments calls (decision 255). The pool comes only from authors who appear in returned posts.

1. List every author in the stored results, one row each, with followers at fetch time, headline and number of distinct cells they appear in.
2. Shortlist: an author who appears in two or more cells, or who shows a proof type with comments out of proportion to their followers. Drop job ads, company pages and repeated sellers. Founders of tool companies count only if they publish GTM content (decision 72).
3. Two groups, four each, eight in total today: benchmarks (over 20k followers, to learn the ceiling) and small-account peers (under 5k, the realistic comparison for Rahul).
4. For each: read five posts already stored (decision 71), write a plain description of what they do and two verdicts in words, study or not and follow or not, each with a reason. No scores. Benchmark creators also face the four tests of decision 70 before anyone calls them top.
5. Rahul's named people (spellings unconfirmed): checked by name in the stored results only. If absent, they stay on the list for later.

## 6. How to analyze, and the data traps

Per post: normalise, then code with `codebook/codebook-v1.yaml` (author type, audience, territory, format with unknown allowed, hook, proof type, copyable asset, promotion flags, observable writing features, pain with cause and consequence). Per creator: the description and verdicts above. Per hypothesis: one learning card (what we believed, what we saw, what we learned, what we do next).

| Trap (book) | Rule for us |
| --- | --- |
| False negative: test fails to see what is there | Search returns a selected, popular slice (about 40 likes and up). A missing pain means "not seen in this slice", not "does not exist". |
| False positive: seeing what is not there | A pain counts only when an author states it in their own words with a consequence. Our reading of tone is inference. |
| Local maximum | Run neutral and disconfirming queries (cell twelve) beside the favourable ones. |
| Exhausted maximum | Selected posts are not the market. Never state a market size or rate. |
| Wrong data | Job ads, vendors and repeated authors count once or are dropped; every drop is logged with the reason. |

Say versus do: a post saying "portfolios matter" is weak. A hiring post naming a person hired through a project is stronger. A posting that requires a repository is behaviour and stronger still.

## 7. What content can come out of today

Content waits on Rahul's own rough wording (draft gates, drafts only). What today can honestly produce:

1. **A method post spine** (can be written before any Taplio call): how Rahul decided what to research using the book's profile, hypothesis and test card, with the four hypotheses shown. This is real work already done.
2. **A findings post spine** (after the calls): which proof types small accounts used when posts got comments, shown as selected examples with links. Never claimed as a market rate.
3. **A one-page creator note** per studied creator, kept for Rahul's reading, not for posting.

Each spine states which parts the assistant did. Rahul supplies angle, platform and rough draft; nothing is published by us.

## 8. Gate before the first Taplio call

Done now: this plan; storage folders; cache check in the script (tested: a repeated query returns a hit and spends nothing); codebook version one; query matrix; source note with the terms reading; hypotheses and test cards written before data.

Terms read (2026-12-06, public terms of service): the free trial turns into a paid plan automatically unless cancelled before it ends; users may not copy or resell the service or build a competing product; no clause on storing or quoting returned posts was found in a keyword read (not a full legal read). Plan: keep results for private research, quote short excerpts with author and link, never resell.

Still Rahul's: confirm the trial end date and charge date in Settings, Billing; confirm the two creator name spellings; say "go" to lift the gate. Credits question (infinity or limited) does not block API calls.
