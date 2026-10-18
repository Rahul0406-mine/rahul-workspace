# Plan result: AI model comparison, OpenAI, xAI, Z.ai, Anthropic (as of 12 October 2026)

Purpose: give Rahul one table of models, prices and benchmark scores, with rankings, to pick which models to run.

## How to read this

- Window: models released 12 April 2026 to 12 October 2026, where the release date could be confirmed. Rows marked "date not confirmed" are included because the official price page lists them as current.
- Prices: official price pages, standard tier, US dollars per million tokens. Cached input is the discounted price for repeated prompt text.
- Benchmark: only one consistent benchmark was retrieved for every provider: the Artificial Analysis Intelligence Index (higher is better). "Cost per task" is the cost to run the index's test set at that effort level. The core coding and agent benchmarks (SWE-bench, Terminal-Bench, GPQA, and others) were not gathered for every model. See the gaps section.
- Effort level: each model is scored at its highest listed effort level, with the cost per task for that same level.

## Price table

### Anthropic

| Model | Input | Cached input | Output | Release date |
| --- | --- | --- | --- | --- |
| Claude Fable 5.1 | $10 | $0.25 | $50 | date not confirmed |
| Claude Mythos 5.1 (limited access) | $10 | $0.25 | $50 | date not confirmed |
| Claude Fable 5 | $10 | $1.00 | $50 | date not confirmed |
| Claude Mythos 5 (limited access) | $10 | $1.00 | $50 | date not confirmed |
| Claude Opus 5.5 | $4 | $0.20 | $20 | date not confirmed |
| Claude Opus 5 | $5 | $0.50 | $25 | date not confirmed |
| Claude Sonnet 5.5 | $2 | $0.10 | $10 | date not confirmed |
| Claude Sonnet 5 | $2 | $0.20 | $10 | date not confirmed |
| Claude Haiku 5.5 (prompts up to 100K tokens) | $0.10 | $0.01 | $0.50 | date not confirmed |
| Claude Haiku 5.5 (prompts over 100K tokens) | $0.50 | $0.05 | $2.50 | date not confirmed |

### OpenAI

| Model | Input | Cached input | Output | Release date |
| --- | --- | --- | --- | --- |
| GPT-6 Astra | $10.00 | $1.00 | $50.00 | 3 September 2026 (per third-party sources) |
| GPT-6.1 Sol | $2.00 | $0.10 | $10.00 | date not confirmed |
| GPT-6 Sol | $2.00 | $0.20 | $10.00 | date not confirmed |
| GPT-6 Luna | $0.10 | $0.01 | $0.50 | date not confirmed |
| GPT-5.6 Sol | $4.00 | $0.40 | $20.00 | July 2026 (per third-party sources) |
| GPT-5.6 Terra | $2.00 | $0.20 | $12.00 | July 2026 (per third-party sources) |
| GPT-5.6 Luna | $0.20 | $0.02 | $1.20 | July 2026 (per third-party sources) |
| GPT-5.5 Instant | not on price page | not on price page | not on price page | June 2026 |

### xAI (Grok)

| Model | Input (under 200K tokens) | Cached input | Output | Context | Release date |
| --- | --- | --- | --- | --- | --- |
| Grok 4.7 | $2.00 | $0.50 | $6.00 | 500K | 21 September 2026 (per third-party sources) |
| Grok 4.6 | $2.00 | $0.50 | $6.00 | 500K | 12 August 2026 (per third-party sources) |
| Grok 4.5 | $2.00 | $0.30 | $6.00 | 500K | date not confirmed |
| Grok 4.3 | $1.25 | $0.20 | $2.50 | 1M | date not confirmed |
| Grok Build 0.1 (coding) | $1.00 | $0.20 | $2.00 | 256K | date not confirmed |

Grok 4.7, 4.6 and 4.5 cost double above 200K input tokens ($4 input, $12 output).

### Z.ai (GLM)

| Model | Input | Cached input | Output | Context | Release date |
| --- | --- | --- | --- | --- | --- |
| GLM-5.3 | $1.40 | $0.26 | $4.40 | 1M | August 2026 (per third-party sources) |
| GLM-5.3-FlashX | $0.37 | $0.075 | $1.25 | not confirmed | August 2026 (per third-party sources) |
| GLM-5.3-Flash | $0.15 | $0.03 | $0.50 | not confirmed | 26 August 2026 (per third-party sources) |
| GLM-5.2 | $1.40 | $0.26 | $4.40 | not confirmed | 16 June 2026 (per third-party sources) |

## Benchmark table (Artificial Analysis Intelligence Index, highest effort level)

| Provider | Model | Index score | Cost per task (USD) |
| --- | --- | --- | --- |
| Anthropic | Claude Opus 5.5 (max) | 58 | $5.98 |
| Anthropic | Claude Sonnet 5.5 (max) | 56 | $5.46 |
| Anthropic | Claude Fable 5.1 (max) | 53 | $7.63 |
| Anthropic | Claude Haiku 5.5 (max) | 43 | $0.21 |
| OpenAI | GPT-6 Astra (max) | 53 | $3.26 |
| OpenAI | GPT-6.1 Sol (max) | 52 | $0.72 |
| OpenAI | GPT-5.6 Terra (max) | 42 | $1.40 |
| OpenAI | GPT-6 Luna (max) | 38 | $0.07 |
| OpenAI | GPT-5.5 Instant | 26 | $0.69 |
| xAI | Grok 4.7 (xhigh) | 46 | $3.74 |
| xAI | Grok 4.7 (high) | 46 | $2.73 |
| xAI | Grok 4.7 (low) | 42 | $1.25 |
| Z.ai | GLM-5.3 (max) | 45 | $2.01 |
| Z.ai | GLM-5.3-Flash | 42 | $0.25 |
| Z.ai | GLM-5.3 (low) | 34 | $0.85 |

Not scored in this source: Grok 4.6, Grok 4.5, Grok 4.3, Grok Build 0.1, GLM-5.2, all Opus 5, Sonnet 5, Fable 5, Mythos models, GPT-6 Sol, GPT-5.6 Sol.

## Rankings

Ranked by Intelligence Index score. Where two rows have the same score, the cheaper cost per task wins, as Rahul asked.

### Top five, Anthropic

1. Claude Opus 5.5: 58, $5.98 per task (at high effort, 54 for $1.82)
2. Claude Sonnet 5.5: 56, $5.46 per task (at high effort, 47 for $0.88)
3. Claude Fable 5.1: 53, $7.63 per task
4. Claude Haiku 5.5: 43, $0.21 per task
5. Not scored: only four Anthropic models were scored in this source

### Top five, OpenAI

1. GPT-6 Astra: 53, $3.26 per task
2. GPT-6.1 Sol: 52, $0.72 per task
3. GPT-5.6 Terra: 42, $1.40 per task
4. GPT-6 Luna: 38, $0.07 per task
5. GPT-5.5 Instant: 26, $0.69 per task

### Top five, xAI

1. Grok 4.7: 46 (tie between high at $2.73 and xhigh at $3.74). High wins on cost: $2.73 per task.
2. Grok 4.7 (low): 42, $1.25 per task
3. Not scored: only one Grok model was scored in this source

### Top five, Z.ai (GLM)

1. GLM-5.3 (max): 45, $2.01 per task
2. GLM-5.3-Flash: 42, $0.25 per task
3. GLM-5.3 (low): 34, $0.85 per task
4. Not scored: only GLM-5.3 variants were scored in this source

### Top three overall, one per provider

1. Claude Opus 5.5 (Anthropic): 58, $5.98 per task at max. Strongest score.
2. GPT-6.1 Sol (OpenAI): 52, $0.72 per task. One point below GPT-6 Astra (53, $3.26) and about 4.5 times cheaper per task. Treated as the same output for ranking.
3. Grok 4.7 (xAI): 46, $2.73 per task at high. Ranks above GLM-5.3 (45).

## Gaps and caveats

- Benchmarks: only one benchmark was retrieved for every provider. Vendor-reported benchmarks (SWE-bench, Terminal-Bench, GPQA, Humanity's Last Exam, ARC-AGI-2, tau2-bench) are not in this file. These can be added as a second pass.
- Release dates are mostly from third-party sites. Several are not confirmed.
- Several sources disagree on single prices (for example GPT-5.6 Sol and Sonnet 5). The official price pages were used where they loaded.
- Model names such as Fable, Mythos and Astra come from the official pages and third-party sources. They were not confirmed against vendor launch posts.

## Sources

- Anthropic pricing: https://platform.claude.com/docs/en/about-claude/pricing
- OpenAI pricing: https://developers.openai.com/api/docs/pricing
- xAI models and pricing: https://docs.x.ai/docs/models
- Z.ai pricing: https://docs.z.ai/guides/overview/pricing
- Z.ai GLM-5.3 guide: https://docs.z.ai/guides/llm/glm-5.3
- Artificial Analysis leaderboard: https://artificialanalysis.ai/leaderboards/models
