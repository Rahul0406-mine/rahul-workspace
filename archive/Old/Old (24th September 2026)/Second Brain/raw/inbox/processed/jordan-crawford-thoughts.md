# Jordan Crawford — GTM Engineering Thoughts

Source: Rahul's own notes/synthesis of Jordan Crawford's teaching, captured 2026-08-27. Not scraped from a URL — this is a direct knowledge dump to preserve before it's lost.

## Core framework: work backward from the message

If you don't want to compete in an attention-seeking race, work backward from the message, not the tool.

1. Find valuable **asymmetric information** — something you know that generic competitors don't.
2. Find the **message that only you can send** — not one any competitor could paste into the same template.

Two questions define everything else:
- What do I know?
- What does my customer care about?

The single best framework question: **"What is the one best thing I can tell my customer that is independently valuable to them?"** — valuable on its own, whether or not they buy anything.

Claude (and AI generally) tends to make things more data-backed by default, but data isn't the point. The model has to understand: what does a human actually care about in all this information, what can they do with it, how will it be absorbed, and will they actually find it useful. Data-richness without that filter is noise dressed as insight.

## The GTM engineer's real job (qualification + quantification)

A GTM engineer needs a complete, honest answer to: **if this prospect is on my list, will my service actually benefit them?**

Break it into two gates:

- **Qualification gate** — who to disqualify, who not to. This is list hygiene / fit.
- **Quantification gate** — the harder one. If I had unlimited time and perfect information about this specific prospect, how certain could I be that this customer would **10x** from my service? Not "would benefit somewhat" — 10x.

The hardest problem underneath both: **how do I communicate everything I know in a way that feels authentic to the person receiving it** — not salesy, not generic, not performative research. Real.

Practically, this means the language used should:
- Make the prospect feel seen (not processed)
- Carry real insight, not surface-level personalization
- Read as "I am trying to help you," not "I am trying to close you" — power dynamics matter here

## Definition of a GTM engineer

The framing question: **if you only had to work for one customer every single day, and your entire team's engineering + product resources were dedicated to giving them all your structured knowledge of the web — what would you give them? What would make their experience 10x better?**

The person who operationalizes the answer to that question, at scale, across many prospects — that's a GTM engineer.

Always come back to **"so what."** Every piece of research, every data point, every personalization — if it doesn't pass "so what does this mean for them," cut it.

### GTM engineer vs. RevOps

- **RevOps** = CRM maintenance. They are not business drivers, they are **business strategy consumers** — they execute and maintain systems that strategy already decided on.
- **GTM engineer** = the connection between data and strategy. They generate the "so what," not just implement it.
- RevOps operates **inside** the business walls (systems, pipeline hygiene, internal process). GTM engineering operates **outside** the business walls (the market, the prospect, the buyer's actual world).

You need to know the customer's journey and experience — what steps have to happen to meet the buyer where they actually are, not where your funnel assumes they are.

## The three jobs, in order

1. **Find** the right buyers.
2. **Sell** to the right buyer.
3. **Deliver** value to the right buyer.

Most GTM failure is doing step 2 or 3 well while getting step 1 wrong.

## Jordan's operating framework

1. **Account selection** — TAM.
2. **Write persona-level messages** — e.g., "a VP of Sales would care about this specific thing," not a generic pitch.
3. **Find contacts.**
4. **Personalize.**
5. **Scale.**

### The Champion Moment signal

A specific signal type Jordan references — used heavily by Moat, but now **commoditized**. Worth noting as a live example of the general pattern: any signal that works gets copied fast, and asymmetric information has a shelf life. What's differentiated today is table stakes in 6-12 months.

## Customer-backward methodology (the actual process)

This is the concrete, ordered version of "work backward from the message":

1. **Identify a segment** — what is your best-performing segment, and *why*. Not "who bought" — who bought disproportionately well, and what explains it.
2. **Find the data that defines that segment** — generally **2 to 5 heuristics that imply tension** (not just demographic filters). Example: ratio of sales engineers to total employees. A ratio like that implies something structural is true about how the company operates — it's a tension signal, not just a firmographic bucket.
3. **Write the message** — built directly from the tension the heuristic implies, not from a generic value-prop template.
4. **Justify every name on the list** — if a person is on the list, you must be able to say *why* they're on it. If you can't articulate the reason in one sentence, they shouldn't be on the list.
5. **Scale segment by segment** — don't spray across many segments at once. Nail one segment's tension + message, prove it, then move to the next segment. Depth before breadth.

## PVP Framework — Permissionless Value Proposition

Referenced but not fully unpacked in the notes — flagged here as a term to research further. Ties back to the "independently valuable" idea: a value proposition that delivers value *without requiring permission* (a call, a meeting, a reply) to land. The information/insight itself is the value, deliverable in the first message, no gate.

## Where this cuts against `cold-email-ai-skills` (Eric's repo)

Captured for the comparison discussion, not exhaustive:

- The repo's `campaign-strategy` skill is breadth-first (generate 15-25 campaign ideas across broad→niche) where Jordan's method is depth-first (find ONE best segment, prove the tension heuristic, then scale segment by segment).
- The repo has no explicit **quantification gate** — no step that forces "how confident are we this specific segment would 10x, and why" before a campaign gets greenlit.
- The repo has no explicit **asymmetric-information check** — nothing flags which "AI strategy" signals (LinkedIn engagement, funding, hiring signals) are now commoditized vs. still genuinely differentiated, even though the repo's own Track 6 notes acknowledge signals like Champion Moment become commoditized over time.
- The repo's QA/scoring rubric (in `campaign-copywriting`) grades **craft** (word count, banned phrases, CTA effort, structure) — not **substance** (is this actually independently valuable information to the recipient, regardless of whether they buy).
- `icp-onboarding`'s hard/soft filter split is the closest thing in the repo to Jordan's per-contact justification test, but it operates at the filter level, not the individual-contact "why is this specific person on this specific list" level.
