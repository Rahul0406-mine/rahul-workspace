# Line-by-line emotion and rhetoric analysis (Dec 20)

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

## What is here
- `tag-system-v1.md`: the locked tag list, the changes from v0 with the line behind each, and the pilot results.
- `scripts/shorts/` (36) and `scripts/long-form/` (27): one file per script with counts, hook, emotion curve and the full line table.
- `hooks.md`: every short-form hook grouped by hook type, plus long-form openings.
- `retention-patterns.md`: recurring tag sequences, short skeletons, turn phrases, retention devices by creator.
- `short-vs-long.md`: the two formats compared.
- `other-notes.md`: the 2 `other` lines, tag gaps the taggers flagged, and every tagger note.
- `raw/`: the tagged TSV files as written by the taggers (n, ts, line, move, function, devices, stance, feeling, intensity, key words, note).
- `pilot/`: the two independent pilot taggings, the brief and the scripts used.

## Coverage
- Found: 36 shorts (Greg Isenberg 16, Nate Herk 13, Nick Saraev 5, Harry Long 2) and 27 long videos (NetworkChuck 7, AI LABS 7, Andres Vidoza 5, Jordan Pulmano 4, Tim Yakubson 4). All 63 read and tagged: 9,667 lines (501 short, 9,166 long).
- Source text: the transcripts in the content backup (.backup/content/20261220-0216, references zip, checksums verified), because the transcripts themselves are not tracked in git.
- Every tagged file was checked by script against its transcript: every line present, text unchanged, only v1 tags used.
- Not included: the 11 personal-brand course transcripts under Work/content-creation/brand-library/ (courses, not creator scripts in the reference set).
- Tagging: Opus 5.5 subagents, at most 4 at a time, 44 long-form chunks of about 250 lines plus 4 short batches.

## All scripts
| Kind | Creator | Script | Lines | Agree | Contradictions | Statements | Stances | Feelings | Emotion shifts |
|---|---|---|---|---|---|---|---|---|---|
| short | Greg Isenberg | [Feel behind on AI? You're probably ahead](scripts/shorts/greg-isenberg-0uwWzdWdaWg.md) | 12 | 0 | 2 | 7 | 5 | 7 | 10 |
| short | Greg Isenberg | [Claude Code clearly explained](scripts/shorts/greg-isenberg-5G9PAIUs5Pk.md) | 12 | 0 | 3 | 0 | 5 | 6 | 9 |
| short | Greg Isenberg | [iMessage as an executive assistant](scripts/shorts/greg-isenberg-DirGcMXm4zw.md) | 8 | 0 | 1 | 0 | 4 | 6 | 7 |
| short | Greg Isenberg | [Four steps to selling voice agents](scripts/shorts/greg-isenberg-MOhOTv1oG6o.md) | 19 | 0 | 0 | 6 | 4 | 5 | 15 |
| short | Greg Isenberg | [Micro-influencer campaign manager](scripts/shorts/greg-isenberg-WMysexc35qg.md) | 10 | 0 | 0 | 0 | 3 | 3 | 5 |
| short | Greg Isenberg | [How to prompt GPT-6.3 Astra](scripts/shorts/greg-isenberg-XJZS1CBMNjE.md) | 20 | 0 | 2 | 13 | 4 | 7 | 13 |
| short | Greg Isenberg | [Real estate or small automated apps](scripts/shorts/greg-isenberg-ZithiWI0IbM.md) | 15 | 0 | 1 | 3 | 5 | 8 | 9 |
| short | Greg Isenberg | [Startup idea: AI secret shopper](scripts/shorts/greg-isenberg-bjdJ51vWMR0.md) | 31 | 0 | 3 | 5 | 5 | 8 | 22 |
| short | Greg Isenberg | [Design beautiful interfaces with Weavy](scripts/shorts/greg-isenberg-cUG0TGwE9-4.md) | 9 | 0 | 0 | 0 | 2 | 5 | 4 |
| short | Greg Isenberg | [Claude Code for Facebook ads](scripts/shorts/greg-isenberg-cf6WEZUVbEI.md) | 7 | 0 | 0 | 0 | 2 | 3 | 4 |
| short | Greg Isenberg | [Does better AI help or hurt your business?](scripts/shorts/greg-isenberg-ei66ioxvD6s.md) | 8 | 0 | 4 | 3 | 4 | 5 | 4 |
| short | Greg Isenberg | [AX is the new UX](scripts/shorts/greg-isenberg-rITtk9H4d_w.md) | 9 | 0 | 2 | 3 | 5 | 6 | 8 |
| short | Greg Isenberg | [How Grok Bot runs my business](scripts/shorts/greg-isenberg-sQtye43eyTs.md) | 14 | 0 | 1 | 5 | 3 | 4 | 10 |
| short | Greg Isenberg | [Skydive against computer use](scripts/shorts/greg-isenberg-v4Ze_BUV9xw.md) | 9 | 0 | 3 | 3 | 4 | 4 | 5 |
| short | Greg Isenberg | [AI writing coach for non-native speakers](scripts/shorts/greg-isenberg-xOYO3Zk7M98.md) | 21 | 1 | 3 | 7 | 3 | 7 | 12 |
| short | Greg Isenberg | [Claude Code with Obsidian](scripts/shorts/greg-isenberg-yJK5GueSHmU.md) | 10 | 0 | 0 | 2 | 3 | 4 | 6 |
| short | Harry Long | [Day 18: ending a post](scripts/shorts/harry-long-BmHPUJnQmi0.md) | 19 | 0 | 1 | 5 | 6 | 5 | 13 |
| short | Harry Long | [Day 17: writing a hook](scripts/shorts/harry-long-zVlFrK1WRL8.md) | 18 | 0 | 0 | 2 | 6 | 6 | 16 |
| short | Nate Herk | [Agents that work on their own](scripts/shorts/nate-herk-AWKnQEPqkmk.md) | 18 | 0 | 1 | 1 | 4 | 6 | 12 |
| short | Nate Herk | [Get your Claude Wrapped](scripts/shorts/nate-herk-A_bVS6B_Ll8.md) | 7 | 0 | 0 | 3 | 3 | 6 | 6 |
| short | Nate Herk | [Manage every agent from one app](scripts/shorts/nate-herk-CXk6RzbaDJE.md) | 13 | 0 | 2 | 4 | 3 | 6 | 9 |
| short | Nate Herk | [Did AI hack the banks?](scripts/shorts/nate-herk-FwWuO8ZUzV8.md) | 17 | 1 | 3 | 12 | 6 | 8 | 16 |
| short | Nate Herk | [Assistant that does the busywork](scripts/shorts/nate-herk-W7jwa7aD0R0.md) | 14 | 0 | 2 | 1 | 3 | 6 | 11 |
| short | Nate Herk | [Astra as a 3D animator](scripts/shorts/nate-herk-XubpWLQbqZg.md) | 16 | 0 | 1 | 13 | 5 | 6 | 15 |
| short | Nate Herk | [I built my own scheduling tool](scripts/shorts/nate-herk-_gnKuGCk850.md) | 17 | 0 | 2 | 6 | 5 | 8 | 15 |
| short | Nate Herk | [What is the singularity](scripts/shorts/nate-herk-hB5sq4QV6NA.md) | 12 | 0 | 2 | 6 | 6 | 7 | 11 |
| short | Nate Herk | [Outbound campaigns that work](scripts/shorts/nate-herk-jkyNtE7BXlc.md) | 13 | 0 | 1 | 5 | 3 | 5 | 11 |
| short | Nate Herk | [Jensen's exit and the economy](scripts/shorts/nate-herk-lJXEzzYaktY.md) | 16 | 0 | 2 | 6 | 3 | 9 | 15 |
| short | Nate Herk | [Claude did 100 freelance jobs](scripts/shorts/nate-herk-oiGL80JVD80.md) | 19 | 0 | 3 | 11 | 6 | 9 | 16 |
| short | Nate Herk | [Hitting your Claude limit](scripts/shorts/nate-herk-sljH_6ptzrI.md) | 17 | 0 | 0 | 3 | 3 | 5 | 15 |
| short | Nate Herk | [Selling AI to large companies](scripts/shorts/nate-herk-zmVtWmWrfFY.md) | 10 | 1 | 2 | 1 | 3 | 8 | 9 |
| short | Nick Saraev | [Repo that replaces paid data interfaces](scripts/shorts/nick-saraev-DhAYRmuAyt4.md) | 9 | 0 | 0 | 1 | 3 | 6 | 8 |
| short | Nick Saraev | [Claude consulting tool](scripts/shorts/nick-saraev-DhAncJEg_RI.md) | 8 | 0 | 0 | 0 | 3 | 5 | 7 |
| short | Nick Saraev | [Meta Muse Video 2](scripts/shorts/nick-saraev-DhFPY3lA3Xq.md) | 24 | 0 | 4 | 13 | 5 | 5 | 21 |
| short | Nick Saraev | [Stardive phone control](scripts/shorts/nick-saraev-DhGAIhSh5Pq.md) | 9 | 1 | 0 | 2 | 4 | 5 | 7 |
| short | Nick Saraev | [jcode coding agent](scripts/shorts/nick-saraev-DhIsxr5hCrX.md) | 11 | 0 | 4 | 4 | 3 | 4 | 10 |
| long | AI LABS | [Anthropic Just Released A New Way Of Using Claude Code](scripts/long-form/ai-labs-0niAU07t8cc.md) | 161 | 3 | 24 | 38 | 6 | 12 | 126 |
| long | AI LABS | [Vercel Just Fixed Claude Code's Greatest Flaw](scripts/long-form/ai-labs-1mdFSbyKEB4.md) | 160 | 2 | 16 | 42 | 9 | 11 | 110 |
| long | AI LABS | [Anthropic Just Revealed The Biggest Flaw In Your Claude Code](scripts/long-form/ai-labs-A7DCx2ZTEWg.md) | 203 | 1 | 17 | 37 | 7 | 11 | 135 |
| long | AI LABS | [Google's New Way Of Using Claude Code Is Actually Insane](scripts/long-form/ai-labs-X1M1ceOcGjs.md) | 163 | 3 | 16 | 39 | 5 | 12 | 96 |
| long | AI LABS | [Stripe’s Designer Revealed How To Actually Design Using Clau](scripts/long-form/ai-labs-lF2SJeaDHFI.md) | 185 | 1 | 34 | 57 | 8 | 12 | 145 |
| long | AI LABS | [How To Make Insane 3D Websites With Claude Code (GitHub's #1](scripts/long-form/ai-labs-ruE12tnSDI8.md) | 170 | 2 | 17 | 40 | 8 | 13 | 117 |
| long | AI LABS | [This New Release Just Gave Claude Code Its Own Skydive](scripts/long-form/ai-labs-uGon_IFPOpc.md) | 170 | 3 | 30 | 33 | 7 | 11 | 124 |
| long | Andres Vidoza | [Apple Just Made PCs Pointless](scripts/long-form/andres-vidoza-0LqLBHercIo.md) | 223 | 11 | 17 | 56 | 13 | 11 | 159 |
| long | Andres Vidoza | [Amazon Can Run a Home Server… Too](scripts/long-form/andres-vidoza-AR3DJ_EniCk.md) | 142 | 8 | 8 | 50 | 9 | 9 | 114 |
| long | Andres Vidoza | [What If the Fold 8 Was a Laptop…](scripts/long-form/andres-vidoza-HKPEUrd2H1Y.md) | 243 | 10 | 25 | 83 | 11 | 10 | 193 |
| long | Andres Vidoza | [NVIDIA Is Trying to Kill Apple](scripts/long-form/andres-vidoza-VWWRnwN_wDE.md) | 362 | 13 | 62 | 163 | 12 | 12 | 256 |
| long | Andres Vidoza | [iPhone Duo Before You Regret It...](scripts/long-form/andres-vidoza-Xjldl31O3BA.md) | 386 | 21 | 60 | 164 | 15 | 13 | 277 |
| long | Jordan Pulmano | [Staying Motivated When Posting For No Views | Vlogmas day 12](scripts/long-form/jordan-pulmano-7LLNao54H9Y.md) | 277 | 5 | 22 | 99 | 11 | 12 | 174 |
| long | Jordan Pulmano | [How to Talk to Camera | Showing My Mistakes](scripts/long-form/jordan-pulmano-EUlCb_TGxuI.md) | 174 | 0 | 8 | 52 | 11 | 12 | 124 |
| long | Jordan Pulmano | [I Upgraded My Desk Setup for 2027 | Desk Setup Tour | Vlogma](scripts/long-form/jordan-pulmano-cqBK8d_AvdY.md) | 220 | 3 | 18 | 46 | 12 | 12 | 131 |
| long | Jordan Pulmano | [I Almost Ruined Vlogmas...Day 15](scripts/long-form/jordan-pulmano-fRW-8keafg8.md) | 172 | 2 | 18 | 33 | 13 | 11 | 111 |
| long | NetworkChuck | [you need to use Herdr RIGHT NOW!!](scripts/long-form/networkchuck-9_FzA-J9S2E.md) | 524 | 6 | 18 | 173 | 13 | 13 | 378 |
| long | NetworkChuck | [why EVERYONE is copying this](scripts/long-form/networkchuck-Ck7wB7pdebQ.md) | 450 | 11 | 61 | 177 | 14 | 13 | 314 |
| long | NetworkChuck | [you need to self-host Google Photos RIGHT NOW!!](scripts/long-form/networkchuck-Z9q4S0Phq_Q.md) | 657 | 11 | 40 | 146 | 15 | 15 | 422 |
| long | NetworkChuck | [you need to try Nod RIGHT NOW!! (n8n's open-source AI agent)](scripts/long-form/networkchuck-_rUMZwo_bY0.md) | 421 | 11 | 27 | 120 | 14 | 15 | 287 |
| long | NetworkChuck | [you need to learn Git RIGHT NOW!!](scripts/long-form/networkchuck-c5TSRxrDEK8.md) | 1010 | 3 | 52 | 296 | 13 | 15 | 625 |
| long | NetworkChuck | [you need to self-host Github RIGHT NOW!!](scripts/long-form/networkchuck-jHnQycWHW-s.md) | 664 | 10 | 29 | 122 | 13 | 13 | 416 |
| long | NetworkChuck | [Skylight Calendar? I Built My Own (and It's Better)](scripts/long-form/networkchuck-qiE3QlP8YDc.md) | 502 | 12 | 45 | 162 | 14 | 13 | 358 |
| long | Tim Yakubson | [How to use Floqer (Complete beginner guide 2026)](scripts/long-form/tim-yakubson-10aZXUJWuzU.md) | 242 | 1 | 4 | 93 | 9 | 12 | 115 |
| long | Tim Yakubson | [2 years of GTM engineering knowledge in 40 minutes](scripts/long-form/tim-yakubson-7eSWr0KFySQ.md) | 424 | 12 | 24 | 122 | 13 | 14 | 325 |
| long | Tim Yakubson | [10 New Clay Features Explained in 19 Minutes](scripts/long-form/tim-yakubson-G0EIIXZPgbI.md) | 172 | 1 | 5 | 53 | 8 | 11 | 93 |
| long | Tim Yakubson | [f*ck it, full GrokBot cold outreach course for beginners (1 ](scripts/long-form/tim-yakubson-RyfZTXiVkgc.md) | 689 | 5 | 23 | 280 | 13 | 12 | 367 |
