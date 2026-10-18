# Summary of "Jev 1.13: Fastest, Cheapest, Twelfth" (devx AI lab)

Source: https://www.devxlabs.ai/blogs/jev-1-13-cheapest-and-twelfth (summary made from the page; the original failed to import).

- Tested Jev 1.13 against 10 other models on ticket routing (100 tickets, 5 queues) and search reranking (350 questions).
- Ticket routing: Jev 92 percent accuracy, 12th of 19 arms; top was DeepSeek v4.1 Flash without reasoning at 97 percent. Jev cost 0.018 dollars per 1,000 tickets versus 0.026; median latency 385 ms versus 1,732 ms. Accuracy gaps sit inside overlapping confidence intervals; cost and speed gaps are clear.
- Reranking: per-passage Jev did reasonably; a single request with all passages answered only 75.7 percent of questions (85 of 350 rejected as too large). Batching cut calls per question from 100 to 2 at about the same quality. Retrieval limited every model (46.5 percent of relevant passages ever shown).
- Would use Jev for: sorting into fixed categories, filtering a large set down for a more expensive model, latency-sensitive features.
- Would not use Jev for: confidence as a probability (one independent evaluation found confidence 1.00 on 86 percent of answers); long inputs; adversarial settings such as hiring screens or moderation (one line claiming authority flipped 147 of 200 answers).
- Open questions: exact input size limit, calibration of confidence, non-English text, batching under tighter token budgets.
