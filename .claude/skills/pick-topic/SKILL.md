---
name: pick-topic
description: Pick 5 topics for a long GTM YouTube video from the idea bank and Rahul's own work records. Input is a subject or nothing. Use when Rahul asks what to make a video about, for video topics or ideas.
---

# Pick a video topic

## FIXED (only Rahul changes this section)
None yet.

## Input and output
Input: a subject ("deliverability") or nothing. Output: 5 topics, in the layout below. Nothing is scored.

## Steps
1. `python3 -I .claude/skills/pick-topic/scripts/topics.py [subject]` lists candidate viewer questions with creator counts, idea ids and listed disagreements.
2. Read `Work/content-creation/script-system/own-work.md` (what Rahul can show, and what he cannot).
3. Choose about 10 candidates, then read their ideas in one call: `topics.py --ideas ID ID ...`. Join candidates that are one viewer question.
4. A disagreement counts only after reading both ideas and finding they cannot both be true in the same situation. Different emphasis, different channel or "it depends on the case" is not a disagreement. Say which listed ones you rejected.
5. "Nobody covers" means: a follow-up question the viewer would have that no idea in the group answers. Check it with one `topics.py <word>` search before saying it. It means nobody in this bank, not on YouTube.
6. Own work: only records that exist. Never invent a result, client or number. If there is no proof, say what Rahul has to do or record first.
7. Order the 5 by these, in this order, and print each as a plain yes, partly or no:
   a. Rahul has real work to show today.
   b. The viewer is someone Rahul wants to reach (GTM engineer or someone becoming one, founder doing outbound).
   c. Several creators answer it (give the count).
   d. There is a real disagreement or a gap he can fill.

8. Never use, name or search for Rahul's earlier lead generation business. (Rahul, Dec 25: keep it out.)

## Layout for each topic
    ### <n>. <viewer's question>
    For: <who>
    Main ideas: <one line each, with ids>
    Creators who answer it: <count>: <names>
    Where they disagree: <ids, one line> or "no real conflict found"
    What nobody in the bank covers: <line>
    What I could show: <record from own-work.md> or "no proof yet: first <do or record this>"
    Why here in the order: a <yes|partly|no>, b <..>, c <count>, d <..>
