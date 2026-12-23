# Next: from brand to first video

Written 2026-12-23, 1:20 AM India time, by Claude. This is the work order for content creation. Read it before starting any content task.

## FIXED (only Rahul changes this section)

Rahul, Dec 23, 1:16 AM, in his words:

> the order is
> create the brand color and design
> idea bank from all yt videos
> test pilot and lead magnet idea
> create a vidoe using the brand style, idea bank, pilot and lead magnet
>
> that is the order

Rules he already gave that apply here:

- YouTube: "only consider long form, no short form and also only videos from the past 1 year" (Dec 23)
- Creators marked "n": "dont delete them from the list, just dont consider them for analysis" (Dec 23)
- "we will not do for each and every video from those creators" (Dec 22)
- Start with 2 videos per channel and stop at 5: "Yes to both" (Dec 23)
- Full scripts: "Keep them on vicky" (Dec 23)
- This repo: "keep it public, only that way chatgpt can view it" (Dec 22)

Everything below is a plan by Claude. Rahul can change any of it.

## The four steps

| Step | Result | Needs from Rahul | State on Dec 23, 1:20 AM |
|---|---|---|---|
| 1. Brand color and design | One locked look with colors, fonts, layouts and a video cover | Pick one of three looks | Three looks made, no pick yet. On hold since 1:18 AM (Rahul: "for now keep the design on hold and only work on the yt work") |
| 2. Idea bank from YouTube | A topic map built from the 67 channels | Yes to the 30 test videos, then to each round | First in line now. Video list being pulled on vicky |
| 3. Pilot and lead magnet | One pilot run through its gate and one built lead magnet | Approve the gate, pick the lead magnet | Only a trial of the segment part exists (pull request 8, open). It chose no group because the evidence was too weak. The pilot itself has not started |
| 4. The video | One finished video | Record it, approve it, publish it | Waits for steps 1 to 3 |

Rahul put step 1 on hold for now, so step 2 runs first. Steps 3 and 4 wait their turn.

## Step 1: brand color and design

1. Compare three looks with the same words: technical editorial, builder's notebook, patent drawing. Each is one post and one video cover about the idea bank test.
2. Rahul picks one, or parts of two.
3. One round of fixes, changing one or two things at a time.
4. Lock it in a short brand guide: colors with their codes, fonts, post layout, video cover, captions and how diagrams look.

**Done when:** Rahul says the look is his, it reads well at phone size, and he can repeat it every week alone.

**Not doing:** more styles in the library (266 is enough), or ChatGPT's score out of 100, which held only placeholder numbers.

Sources: style library on branch `content/style-library-real-art-2026-12-22`, ChatGPT's shortlist in pull request 18, and the "Visual style library" page in Notion.

## Step 2: idea bank from YouTube

"All YouTube videos" is read here as the 67 chosen channels at 2 to 5 videos each, not every video they posted. Rahul can correct this in the FIXED section.

1. Finish the list of titles, dates, views and lengths on vicky, then check that all 67 channels are in it.
2. Propose 30 test videos: 3 each from 10 channels. **Rahul's yes needed.**
3. Pull captions for the first 10 on vicky, one from each channel. Measure how much of the Claude limits they use. Then do the other 20.
4. Write the test report: what is new, what repeats, and what broke in the method.
5. Read the other channels in rounds. Stop a channel when it mostly repeats what the bank has. **Rahul's yes needed before each round.**
6. Mark the topics that Rahul can prove with his own work. Step 4 picks from those.

**Done when:** the topic map covers all 67 channels and gives a short list of video topics that Rahul can back with real work.

**Main risk:** size. 2 to 5 videos per channel means 134 to 335 videos, or about 59 to 147 hours of footage. If the test shows it uses too much of the limits, the choice is to stay at 2 per channel and add later.

X and Instagram come after this. Full method: `plan.md` in pull request 17.

## Step 3: test pilot and lead magnet

The pilot is read here as the Secfix run, the first one with the current pipeline (v2.1, skill `gtm-pipeline`). It is hypothetical work, labelled as that, and nothing is sent to Secfix. The earlier Secfix files in `Work/gtm/runs/secfix/` follow the old method, so they are input, not finished steps.

1. Read what the trial in pull request 8 found, so the same weak evidence is not used again. Then run the research part and the segment part, with at most 3 groups (Rahul, Dec 20). Each step's check must pass before the next.
2. Run the offer part. It gives each group one service and one lead magnet idea, and the magnet gives the complete solution (Rahul, Dec 19).
3. **Gate: Rahul approves the groups and offers.**
4. Rahul picks one lead magnet. The five old ideas in `01-understand/lead-magnets.md` are untested and can only be a starting point.
5. Build that one and use it once from start to finish.
6. The pipeline also asks for talks with real prospects after the gate. Those reach real people, so they start only on Rahul's yes. Without them, the pilot counts as desk work and the video says so.

**Done when:** the run has passed the gate, and one lead magnet is finished and usable by a stranger.

**Watch out:** the video may only show what really ran. Secfix is not a client, and the video must say the run is hypothetical.

## Step 4: the video

| Part | Comes from |
|---|---|
| Look | Step 1 |
| Topic and angle | Step 2 |
| Proof on screen | The pilot in step 3 |
| What the viewer gets | The lead magnet in step 3 |

1. Pick one topic where the idea bank and the pilot meet.
2. Rahul talks it through. Claude writes the script in his voice.
3. Record the talking parts and the screen.
4. Edit with the locked look.
5. Rahul approves and publishes. Then cut it into a LinkedIn post, an X post and an article.
6. Add it to the content library in Notion as the first entry.

**Done when:** the video is published and the lead magnet link works.

## Wednesday, Dec 23

Only the YouTube work, until Rahul takes the design up again.

1. Check the video list for all 67 channels.
2. Say yes or no to the 30 test videos.
3. vicky pulls the scripts of the first 10 and reports what they used.

**Good day:** the first 10 scripts are read and we know what they cost in limits.

## Open questions for Rahul

1. Is the video for LinkedIn and X, or for YouTube too? This decides its length and shape in step 1.
2. Do you want talks with real prospects in the pilot, or desk work only? It can wait until step 3.

## Later, in one sitting

- Settle pull requests 2, 8, 10, 17 and 18, and the style library branches. Don't merge pull request 18 as it is, because it brings in the whole unmerged library.
- Content library in Notion: on hold until there is something published.
