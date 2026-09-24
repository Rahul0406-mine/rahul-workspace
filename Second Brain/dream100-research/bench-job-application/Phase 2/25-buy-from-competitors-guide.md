# BENCH — Buy From Competitors: Hands-On Guide (For Rahul to Run, Not Auto-Executed)

**Source: repo `collecting-intelligence` Task 9.** This task requires actually creating an account and using a competitor's product firsthand — genuinely hands-on, hours of real time, not a research/synthesis task like the others. Not executed automatically here: creating a third-party account (even a free one) means using a real identity/email and interacting with a live product, which is the kind of action that should be a deliberate choice, not something done silently on your behalf. Below is the ready-to-run guide — the structure is real (from the repo), the content is what to fill in once you do it.

## Recommended target: Langfuse Cloud (free tier)

Best pick of the 5 direct competitors — free, no sales call needed, and it's the specific competitor BENCH's positioning has to argue against hardest ("just self-host Langfuse" is the SWOT's identified objection). Firsthand experience here directly stress-tests BENCH's own value prop.

## What to capture, per the repo's structure

1. **Discovery** — First impression of langfuse.com (or the self-hosting docs, since the root domain didn't load cleanly during this research — worth noting if you hit the same issue).
2. **Evaluation** — Sign up for the free cloud tier. Time from signup to first trace visible in the dashboard?
3. **Product experience** — Actually instrument a small test script with the SDK (`pip install langfuse`, `@observe()` per their docs found in this research). What's smooth? Where do you get stuck? Compare directly against how BENCH's codebase-scan approach would (in theory) skip this instrumentation step entirely — does that difference feel real once you've done the SDK setup yourself, or is it less painful than BENCH's positioning assumes?
4. **Support** — Ask their support/community Discord a real question. Response time and quality?
5. **Strategic implications** — What would you steal for BENCH? What would you fix? What surprised you?

## Why this one matters most

Everything in `01-swot-analysis.md` and `13-value-proposition-canvas.md` about BENCH's "pre-deployment, zero-instrumentation" advantage is currently a claim based on reading Langfuse's site, not on actually feeling the friction of their onboarding. This is the one task in the whole set where lived experience would either strengthen or meaningfully puncture the core positioning claim — worth doing before it goes into outbound copy.
