**Overview**

Research tools earn their keep when they shave hours off the specific reading-and-synthesis work that different roles do every week. The vendor category is broad (Perplexity, ChatGPT with web search, Claude Projects, Gemini Deep Research, Elicit, Consensus, dedicated legal tools like Harvey or Vincent AI), and the "right" pick changes by role. This lesson walks four high-frequency use cases (Sales Prospecting, Strategy, Legal Research, M\&A Due Diligence) and gives a concrete prompt pattern for each. Use it as a starter kit your team can adapt the same day.

---

**Sales Prospecting**

The prospecting workflow has three stages: account research, intent-signal triage, and talking-point prep. Each stage rewards a different prompt pattern.

- **Account research prompt**: "Give me a 1-page brief on \[Company]. Cover: what they do in one sentence, recent funding or revenue signals from the last 12 months, named executives in \[department], any public hiring patterns, and 3 strategic priorities visible from their last earnings call, blog, or LinkedIn posts. Cite every source." Run this in a tool with live web access (Perplexity Pro or ChatGPT with browsing). Reject any output without citations.
- **Intent-signal triage prompt**: "Here are 5 inbound contacts this week (paste names + company + LinkedIn). For each, surface any recent job change, company news, or public posts in the last 30 days that suggests they are evaluating \[your category]. Rank them high / medium / low intent."
- **Talking-point prep prompt**: "I have a 30-min discovery call tomorrow with \[name, title] at \[company]. Based on the brief above, draft 5 open-ended discovery questions tied to their visible priorities, plus 2 likely objections and how I would address them." Pick Perplexity if you live in research, ChatGPT or Claude if you live in conversation flow. Both work; the difference is muscle memory, not capability.

---

**Strategy**

Strategy roles need market sizing and competitor teardowns that hold up to scrutiny. The trap is generating confident-sounding output with shaky sources.

- **Market sizing prompt**: "I need a defensible TAM/SAM/SOM estimate for \[product category] in \[geography]. Show me the calculation chain (top-down and bottom-up), name the sources for each input, flag any number older than 24 months, and tell me where my biggest uncertainty sits." Use Gemini Deep Research or ChatGPT Deep Research for this. Both spend 5-15 minutes assembling a report with traceable sources, which beats a fast wrong answer.
- **Competitor teardown prompt**: "Build a comparison of \[Competitor A, B, C] across: pricing, positioning, ICP, named customers, hiring signals, product velocity (release cadence in last 6 months), and Glassdoor culture signal. Output as prose, not a table. Cite every claim." Run this once per quarter per competitor set and store the output in your team wiki so you have a moving baseline.

The honest read here: deep research tools are genuinely strong for synthesis, but they will confidently miss private companies with thin web presence. Pair the output with a 15-minute human gut-check before circulating.

---

**Legal Research**

Legal research splits cleanly between consumer tools (ChatGPT, Claude, Perplexity) and purpose-built legal AI (Harvey, Vincent AI, Lexis+ AI, Westlaw Precision AI). Pick by stakes.

- **Case law and statute analysis (low-stakes, internal context)**: Perplexity Pro or Claude with web access works for first-pass research on public statutes and well-cited case law. Prompt: "Summarize the current state of \[legal question] in \[jurisdiction]. Cite the controlling cases and statutes. Flag any circuit splits or pending legislation." Always verify cited cases exist - hallucinated citations are the well-known failure mode.
- **Contract analysis, regulated work, billable output**: Use a purpose-built legal AI. The free tools will not pass review and you will not get malpractice cover for citations they invented. Pick Harvey or Vincent AI if your firm has procured them; otherwise escalate the request rather than improvise.

Pick the consumer tool if you are a non-lawyer doing background reading. Pick the purpose-built tool if the output goes into a client deliverable, court filing, or regulated decision.

---

**M\&A Due Diligence**

DD research compresses weeks of analyst work into days when done well. The pattern is "draft fast, verify slow."

- **Target profile prompt**: "Build a 3-page profile of \[target company] covering: ownership and cap table (public sources only), revenue and growth signals from last 3 years, customer concentration if visible, named risks (litigation, regulatory, key-person), recent leadership changes, and 5 questions I should put to management. Cite every source."
- **Market validation prompt**: "For the market this target operates in, give me: market growth rate (cite analyst sources), top 5 competitors with positioning, regulatory environment changes in last 24 months, and 3 reasons growth could stall in the next 36 months."

Use Gemini Deep Research or ChatGPT Deep Research for the first pass. Then a human analyst verifies financial claims against primary sources before anything goes into a committee memo.

---

**What This Means For You**

- **CEO / Founder**: Pick one research tool the whole company defaults to (Perplexity Pro and ChatGPT are the two most common defaults) so prompt patterns become shared muscle memory rather than per-person preferences.
- **AI Champion**: Build a starter prompt library mirroring the four use cases above, tuned to your actual departments, and circulate it. Adoption follows good examples faster than it follows training sessions.
- **Department Head**: Audit which research tasks your team does weekly that match these patterns. Pick two to standardise on this quarter and measure whether output quality holds.
- **IC employee**: Stop opening a blank prompt every time. Save the 3-4 prompts that match your weekly work into a notes file and adapt them in 30 seconds rather than reinventing each time.

---

**Apply It**

Pick the one use case above that maps closest to your weekly work. Copy the prompt pattern, run it against a real task you have on your desk this week, and compare the output to how you would have done it manually. If it saves you meaningful time without losing accuracy, save the prompt and reuse it tomorrow. If it misses, tighten the prompt with more context (your ICP, your jurisdiction, your competitors) and try again. Two iterations is usually enough to lock in a pattern you will use weekly for months.
