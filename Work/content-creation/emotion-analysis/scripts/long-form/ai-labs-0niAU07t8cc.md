# Anthropic Just Released A New Way Of Using Claude Code

AI LABS · long form · `0niAU07t8cc` · [link](https://www.youtube.com/watch?v=0niAU07t8cc)

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

## Counts

| Lines | Agree | Disagree | Doubt | Reverse | Contrast lines | Contradictions | Statements | Creator stances | Viewer feelings | Emotion shifts | Mean intensity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 161 | 3 | 10 | 0 | 3 | 11 | 24 | 38 | 6 | 12 | 126 | 1.51 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: matter-of-fact 63, confident 47, calm teacher 36, sincere 9, curious 4, excited 2
- Viewer feelings (hypothesis): informed 92, curious 22, called out 8, hopeful 8, impressed 7, wanting 6, surprised 5, motivated 4, validated 3, relieved 3, amused 2, moved 1
- Moves: Continue 103, Pivot 14, Callback 12, Disagree 10, Escalate 7, Answer 5, Reverse 3, Judge 3, Agree 3, Start 1
- Functions: Teach 39, Solution 22, Problem 18, Claim 16, Setup 14, Proof 12, Contrast 11, Payoff 10, Hook 6, Stakes 5, Connect 4, CTA 4

## Hook

- "Addy Osmani, who is an engineer at Anthropic, just shared a new way of building with agents because according to him, the way we use them is wrong." (00:00): Hook:bold claim; devices: named person or brand, open loop; creator confident, viewer likely curious (intensity 3)
- "In fact, he says most of the people who use agents think they're getting 10 times more out of them," (00:07): Hook:contrarian; devices: specific number; creator confident, viewer likely curious (intensity 2)
- "but the fix is basically a few changes to how you work with them." (00:13): Hook:curiosity gap; devices: open loop; creator confident, viewer likely hopeful (intensity 2)
- "Addy also shared the exact prompts he uses to get much better results from them." (00:22): Hook:curiosity gap; devices: tease of what's coming, named person or brand; creator confident, viewer likely wanting (intensity 2)
- "With the changes he made to his workflow, he's building way faster, so the work that would have taken him and the agent 3 months now just takes 2 weeks." (00:26): Hook:result first; devices: specific number; creator confident, viewer likely impressed (intensity 3)
- "In this video, we're going to go through Addy's new way of building and the prompts behind it, plus the one thing you need in place before you hand Claude code anything big." (00:46): Hook:outcome promise; devices: tease of what's coming, open loop; creator confident, viewer likely curious (intensity 2)

## Emotion curve (viewer feeling and intensity)

| Part of video | Starts | Main viewer feelings (lines) | Mean intensity |
|---|---|---|---|
| 0-10% | 00:00 | informed (6), curious (5) | 1.88 |
| 10-20% | 01:35 | informed (8), called out (3) | 1.62 |
| 20-30% | 02:57 | informed (10), curious (3) | 1.69 |
| 30-40% | 04:22 | informed (8), curious (2) | 1.56 |
| 40-50% | 05:52 | informed (11), curious (3) | 1.44 |
| 50-60% | 07:09 | informed (10), relieved (2) | 1.38 |
| 60-70% | 08:13 | informed (10), curious (2) | 1.44 |
| 70-80% | 09:35 | informed (10), hopeful (2) | 1.31 |
| 80-90% | 10:57 | informed (10), wanting (3) | 1.31 |
| 90-100% | 12:09 | informed (9), curious (2) | 1.47 |

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | Addy Osmani, who is an engineer at Anthropic, just shared a new way of building with agents because according to him, the way we use them is wrong. | Start | Hook:bold claim | named person or brand, open loop | confident | curious | 3 | the way we use them is wrong |  |
| 2 | 00:07 | In fact, he says most of the people who use agents think they're getting 10 times more out of them, | Continue:explain | Hook:contrarian | specific number | confident | curious | 2 | think they're getting 10 times more |  |
| 3 | 00:07 | but in reality, they're getting way less. | Reverse:twist | Contrast:expectation vs reality | short punch line after a long one | confident | called out | 3 | in reality, they're getting way less |  |
| 4 | 00:13 | The problem is we're not using agents to their full potential, and part of the reason actually comes from the model itself, | Continue:explain | Problem:obstacle | open loop | matter-of-fact | curious | 2 | comes from the model itself |  |
| 5 | 00:13 | but the fix is basically a few changes to how you work with them. | Reverse:twist | Hook:curiosity gap | open loop | confident | hopeful | 2 | the fix is basically a few changes |  |
| 6 | 00:22 | Addy also shared the exact prompts he uses to get much better results from them. | Continue:add | Hook:curiosity gap | tease of what's coming, named person or brand | confident | wanting | 2 | the exact prompts he uses |  |
| 7 | 00:26 | With the changes he made to his workflow, he's building way faster, so the work that would have taken him and the agent 3 months now just takes 2 weeks. | Escalate:bigger number | Hook:result first | specific number | confident | impressed | 3 | 3 months now just takes 2 weeks |  |
| 8 | 00:35 | If this is your first time, we're AutoMeta, and this is our channel, AI Labs. | Pivot:new topic | Connect:greeting or series intro | named person or brand | matter-of-fact | informed | 1 | we're AutoMeta ... AI Labs |  |
| 9 | 00:39 | We work with AI agents on both our own products and on our clients as well, and this channel is where we share what actually holds up. | Continue:add | Setup:credential | - | confident | informed | 1 | share what actually holds up |  |
| 10 | 00:46 | In this video, we're going to go through Addy's new way of building and the prompts behind it, plus the one thing you need in place before you hand Claude code anything big. | Pivot:back to main topic | Hook:outcome promise | tease of what's coming, open loop | confident | curious | 2 | the one thing you need in place |  |
| 11 | 00:54 | Addy says that there are two things that keep us asking agents for small jobs, and the first one actually comes from how the models are actually trained. | Pivot:zoom in | Problem:obstacle | list counter, open loop | matter-of-fact | curious | 2 | two things that keep us asking |  |
| 12 | 01:01 | The data that they've been trained on contains a lot of examples of planning and divisions that were done by humans for humans. | Continue:explain | Setup:context | - | matter-of-fact | informed | 1 | done by humans for humans |  |
| 13 | 01:08 | So the only timelines they've ever seen are human ones. | Continue:explain | Claim:generalization | short punch line after a long one | confident | informed | 2 | only timelines they've ever seen are human ones |  |
| 14 | 01:08 | You might have seen this yourself when you ask an agent to plan a build, it often splits the work into parts that run for weeks, and that would have looked normal back when humans were building it since a project of that size really did take that long. | Continue:example-of | Proof:example | direct you | matter-of-fact | validated | 2 | You might have seen this yourself |  |
| 15 | 01:23 | But those timelines are basically how long a careful person would take. | Continue:explain | Claim:assertion | - | matter-of-fact | informed | 1 | how long a careful person would take |  |
| 16 | 01:27 | Before AI could write code, every change had to be made by hand, so even a small one that an agent can do in a few minutes took weeks, and that's why people never plan too much at once. | Continue:explain | Setup:context | - | matter-of-fact | informed | 1 | every change had to be made by hand |  |
| 17 | 01:35 | Now with agents doing the building, the same work often takes just days. | Continue:add | Contrast:old way vs new way | - | confident | informed | 2 | the same work often takes just days |  |
| 18 | 01:41 | But because they've only got those limited timelines in their training data, they don't know that going beyond that is even possible. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 2 | don't know going beyond is possible |  |
| 19 | 01:47 | But the second thing comes from us, and it's a habit we've picked up without even noticing. | Continue:add | Problem:mistake | list counter | matter-of-fact | called out | 2 | the second thing comes from us |  |
| 20 | 01:51 | Agents handle the easy tasks really well, so we keep giving them more of those, and after a bunch of good results, we start to assume they can't handle anything bigger, we've only ever tested them on small tasks, so we don't actually know how far they can go. | Continue:explain | Problem:mistake | - | matter-of-fact | called out | 2 | assume they can't handle anything bigger |  |
| 21 | 02:04 | This means the app you've always wanted to build might already be possible, even if older models just couldn't handle it. | Escalate:raise stakes | Stakes:gain | direct you | confident | hopeful | 2 | the app you've always wanted to build |  |
| 22 | 02:10 | But before we go over what the full potential looks like, it would be great if you subscribe to the channel and hit the hype button. | Pivot:to CTA | CTA:subscribe | tease of what's coming | sincere | informed | 1 | subscribe ... hit the hype button | Also teases what the full potential looks like; tagged the CTA that comes last. |
| 23 | 02:17 | This small gesture of support goes a long way for us. | Continue:add | Connect:gratitude | - | sincere | moved | 1 | goes a long way for us |  |
| 24 | 02:17 | So, Addy says agents can do way more than we give them, and you just have to change how you work with them. | Callback:recap | Claim:assertion | named person or brand, direct you | confident | hopeful | 2 | agents can do way more |  |
| 25 | 02:25 | But the full potential isn't something you can unlock straight away. | Disagree:correct | Claim:assertion | open loop | confident | curious | 2 | isn't something you can unlock straight away |  |
| 26 | 02:25 | There are steps you need to go through to get it, and Addy breaks them into four, named after how much faster and easier building gets. | Continue:explain | Teach:framework name | list counter, specific number | calm teacher | curious | 2 | Addy breaks them into four |  |
| 27 | 02:33 | Each step lets the agent do more on its own and get closer to its full potential, | Continue:explain | Claim:assertion | - | matter-of-fact | informed | 1 | closer to its full potential |  |
| 28 | 02:33 | but only once you've set things up for it. | Disagree:correct | Teach:warning | - | matter-of-fact | informed | 1 | only once you've set things up |  |
| 29 | 02:41 | So the first one is 2x, where you build the same small features faster. | Continue:add | Teach:step | list counter, specific number | calm teacher | informed | 1 | the first one is 2x |  |
| 30 | 02:45 | Here you connect the agent to outside tools through MCPs and give it reusable workflows as skills so it can take actions for you. | Continue:explain | Teach:step | named person or brand | calm teacher | informed | 1 | through MCPs ... as skills |  |
| 31 | 02:53 | So your job moves from doing each task yourself to reviewing what the agent does. | Continue:explain | Contrast:before/after | direct you | matter-of-fact | informed | 2 | from doing each task yourself to reviewing |  |
| 32 | 02:57 | And Addy says most people who are building with agents are stuck right here, | Judge:verdict | Problem:status quo | - | confident | called out | 2 | most people ... are stuck right here |  |
| 33 | 02:57 | but they think they're already at 10x. | Callback:returns to the hook | Contrast:expectation vs reality | specific number, short punch line after a long one | confident | called out | 3 | they think they're already at 10x | Also a turn on line 32; echoes the 10x from line 2. |
| 34 | 03:03 | So what actually changes once you go past that point? | Continue:add | Setup:rhetorical question | - | curious | curious | 2 | what actually changes? |  |
| 35 | 03:03 | At 2x, the agent is still doing one thing at a time. | Continue:explain | Setup:context | specific number | matter-of-fact | informed | 1 | still doing one thing at a time |  |
| 36 | 03:08 | But once you get to 5x, you've got several agents working at the same time and a clear workflow tells each one what to do and how. | Answer:answers own question | Teach:step | list counter, specific number | calm teacher | informed | 2 | once you get to 5x |  |
| 37 | 03:16 | This is basically what becomes a multi-agent system, and the slow steps that only existed for handing things back and forth drop out. | Continue:explain | Setup:definition | - | matter-of-fact | informed | 1 | basically what becomes a multi-agent system |  |
| 38 | 03:23 | So your job moves from reviewing to coordinating, | Continue:explain | Contrast:before/after | direct you, rule of three or repetition | matter-of-fact | informed | 1 | from reviewing to coordinating | Repeats the "your job moves from" frame of line 31. |
| 39 | 03:23 | but coordinating more work still keeps you on the same roadmap. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | still keeps you on the same roadmap |  |
| 40 | 03:29 | So at 10x, the plan itself changes and you hand the agent far more at once, like whole sets of features instead of single ones, and your job moves from coordinating to checking that it all works. | Continue:add | Teach:step | list counter, specific number | calm teacher | informed | 2 | at 10x, the plan itself changes |  |
| 41 | 03:37 | And at 100x, it goes past the plan entirely. | Escalate:bigger number | Teach:step | list counter, specific number | confident | curious | 2 | at 100x, it goes past the plan entirely |  |
| 42 | 03:42 | That's because the question changes from how to build things faster to what should actually exist and which parts should be dropped. | Continue:explain | Contrast:reframe | - | confident | curious | 2 | what should actually exist |  |
| 43 | 03:49 | By now, the agent handles everything on its own and your job is to have the judgment and taste to know what makes a good product. | Continue:explain | Claim:assertion | - | confident | informed | 2 | judgment and taste |  |
| 44 | 03:55 | All you need here is to set things up so the agent just takes the goal from you and figures out how to get there by itself. | Continue:explain | Teach:tip | direct you | calm teacher | informed | 1 | figures out how to get there by itself |  |
| 45 | 04:01 | So with every level you climb, you move further away from doing the work and closer to judging it. | Callback:recap | Payoff:lesson | - | confident | informed | 2 | closer to judging it |  |
| 46 | 04:06 | You need to change a different part of your workflow at each step, and it's usually the part that's keeping you from reaching that full potential. | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | change a different part of your workflow |  |
| 47 | 04:13 | But deciding what should actually exist is where most of us get stuck, because when you ask agents what to build, they usually just suggest small choices that they already know. | Callback:returns to an earlier point | Problem:obstacle | - | matter-of-fact | validated | 2 | where most of us get stuck |  |
| 48 | 04:22 | So Addy says to ask for way more than feels safe. | Continue:explain | Teach:tip | named person or brand | confident | motivated | 2 | ask for way more than feels safe |  |
| 49 | 04:22 | And Lauren Tan, who's an engineer at Grok, takes it even further. | Escalate:sharper claim | Proof:authority or quote | named person or brand | excited | curious | 2 | takes it even further |  |
| 50 | 04:28 | She says your prompts should feel a little delusional, so you need to push them until you're asking for something that sounds impossible. | Escalate:sharper claim | Teach:tip | - | confident | surprised | 3 | your prompts should feel a little delusional |  |
| 51 | 04:34 | But pushing isn't only about asking for more, and sometimes you also have to give the agent a little nudge. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | give the agent a little nudge |  |
| 52 | 04:40 | That's because, like we said earlier, the data it was trained on comes from a time when going that big just didn't make sense. | Callback:returns to an earlier point | Setup:context | - | matter-of-fact | informed | 1 | like we said earlier |  |
| 53 | 04:46 | So you can add a few words to your prompt that tell the agent it's okay to go big, like telling it to be bold or saying we can definitely do our own thing. | Continue:explain | Teach:tip | - | calm teacher | informed | 2 | telling it to be bold |  |
| 54 | 04:53 | And another one is telling it not to be scared of boiling the ocean, which basically just means go ahead and try the really big version. | Continue:add | Teach:tip | - | calm teacher | amused | 2 | not to be scared of boiling the ocean |  |
| 55 | 05:00 | Words like these tell the agent it's fine to just try things out, so it can take risks and go for ideas that might sound a bit crazy. | Continue:explain | Claim:assertion | - | matter-of-fact | informed | 1 | take risks and go for ideas |  |
| 56 | 05:06 | And Addy shares a prompt for exactly this, which you can run on your own project as well. | Continue:add | Solution:reveal | named person or brand, direct you | confident | wanting | 2 | a prompt for exactly this |  |
| 57 | 05:10 | It asks an agent to act like a two-person startup that's just getting started and uses the latest AI tools to go after your customers. | Continue:explain | Solution:how it works | - | matter-of-fact | curious | 2 | act like a two-person startup |  |
| 58 | 05:18 | This part of the prompt makes the agent drop the old plans and timelines and look at your product with fresh eyes. | Continue:explain | Solution:benefit | - | matter-of-fact | informed | 1 | look at your product with fresh eyes |  |
| 59 | 05:23 | Then the prompt asks where that startup would begin and what it would choose not to build. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | what it would choose not to build |  |
| 60 | 05:28 | It also asks what your users put up with today that the startup would get rid of. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | what your users put up with today |  |
| 61 | 05:32 | This lets the agent find the problems people are really facing so your product actually solves them and people actually start using what you build. | Continue:explain | Solution:benefit | - | confident | hopeful | 2 | people actually start using what you build |  |
| 62 | 05:39 | And last, it asks which of them you could build in two weeks and what would stop you. | Continue:add | Solution:how it works | list counter, specific number | matter-of-fact | informed | 1 | could build in two weeks |  |
| 63 | 05:44 | So the ideas turn into something you can start on right away. | Continue:explain | Solution:benefit | - | matter-of-fact | motivated | 1 | start on right away |  |
| 64 | 05:44 | So when you run it on your own app, what comes back is basically the product a brand new company would build to win your customers. | Continue:explain | Payoff:reveal | direct you | confident | impressed | 2 | the product a brand new company would build |  |
| 65 | 05:52 | And that's what aiming bigger actually looks like. | Judge:verdict | Payoff:lesson | - | confident | informed | 2 | what aiming bigger actually looks like |  |
| 66 | 05:52 | But even [snorts] once you know where you're headed, the timeline the agent gives you is probably still way too long. | Pivot:new topic | Problem:obstacle | - | matter-of-fact | curious | 2 | probably still way too long |  |
| 67 | 06:01 | So Addy shares a second prompt that makes the agent's plans a lot more focused. | Continue:add | Solution:reveal | named person or brand | confident | curious | 2 | a second prompt |  |
| 68 | 06:04 | It by telling the agent that building is now 10 times cheaper, | Continue:explain | Solution:how it works | specific number | matter-of-fact | informed | 1 | building is now 10 times cheaper |  |
| 69 | 06:04 | but your review time and your user's attention haven't changed. | Agree:concede | Solution:how it works | - | matter-of-fact | informed | 1 | your review time ... haven't changed |  |
| 70 | 06:11 | This tells the agent it doesn't need to be so careful because trying things out doesn't cost much anymore. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | trying things out doesn't cost much |  |
| 71 | 06:16 | And it says not to play it safe by shrinking the answer to fit your current pace. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | not to play it safe |  |
| 72 | 06:21 | Then comes its key line, which is to divide each estimate by 30, so three months becomes three days and three weeks becomes tomorrow. | Escalate:sharper claim | Solution:reveal | specific number, rule of three or repetition | excited | surprised | 3 | divide each estimate by 30 |  |
| 73 | 06:28 | Then it has the agent list everything that would stop you from hitting that date and sort that list into three categories. | Continue:add | Solution:how it works | list counter, specific number | matter-of-fact | informed | 1 | sort that list into three categories |  |
| 74 | 06:34 | The first is real constraints, and these are things that take time no matter how quickly the work gets done. | Continue:explain | Setup:definition | list counter | calm teacher | informed | 1 | real constraints |  |
| 75 | 06:39 | The second is inherited constraints, which are basically the steps that only exist because building used to be slow in the past. | Continue:add | Setup:definition | list counter | calm teacher | informed | 1 | inherited constraints |  |
| 76 | 06:45 | And the third is verification gaps, which are the parts for which there's no way to check the work yet. | Continue:add | Setup:definition | list counter | calm teacher | informed | 1 | verification gaps |  |
| 77 | 06:50 | So, what does that look like on a real project? | Pivot:zoom in | Setup:rhetorical question | - | curious | curious | 2 | what does that look like? |  |
| 78 | 06:50 | Addy's own example is adding sign in with a work account for business customers, and that's a project planned to take three months. | Answer:answers own question | Proof:example | named person or brand, specific number | matter-of-fact | informed | 1 | planned to take three months |  |
| 79 | 06:58 | When the agent divides that by 30, it turns into just three days. | Continue:explain | Proof:example | specific number | matter-of-fact | impressed | 2 | it turns into just three days |  |
| 80 | 07:03 | But some things still take time no matter what, like the security check and getting your customer's tech teams on board. | Agree:concede | Proof:example | - | matter-of-fact | informed | 1 | some things still take time no matter what |  |
| 81 | 07:09 | These are the real constraints. | Callback:returns to an earlier point | Proof:example | short punch line after a long one | matter-of-fact | informed | 1 | These are the real constraints |  |
| 82 | 07:09 | Then there's the planning document that has to be approved twice. | Continue:add | Proof:example | - | matter-of-fact | informed | 1 | approved twice |  |
| 83 | 07:13 | That's an inherited constraint from when you couldn't try a feature out quickly, so you drop it. | Callback:returns to an earlier point | Proof:example | - | confident | informed | 2 | inherited constraint ... so you drop it |  |
| 84 | 07:18 | And there's no test that can tell whether the sign-in page actually looks good, so the agent has no way to know if it did well. | Continue:add | Proof:example | - | matter-of-fact | informed | 1 | no test that can tell |  |
| 85 | 07:24 | That's the verification gap, and it's the real problem here. | Callback:returns to an earlier point | Payoff:reveal | - | confident | curious | 2 | it's the real problem here |  |
| 86 | 07:24 | So, Addy says the whole thing might end up taking two weeks instead of three days, | Agree:concede | Proof:example | specific number | matter-of-fact | informed | 1 | two weeks instead of three days |  |
| 87 | 07:24 | but it's definitely not as long as it used to take before. | Disagree:rebut | Contrast:before/after | - | confident | impressed | 2 | not as long as it used to |  |
| 88 | 07:32 | And he's really clear that this shorter date isn't some promise you have to keep. | Continue:add | Claim:assertion | - | sincere | relieved | 2 | isn't some promise you have to keep |  |
| 89 | 07:38 | It's basically just a way to find things out, so you can quietly go for the fast version without making a big deal out of it. | Continue:explain | Claim:assertion | - | calm teacher | relieved | 1 | quietly go for the fast version |  |
| 90 | 07:45 | Even if it doesn't work out, it still shows you where all that time was actually going. | Continue:add | Stakes:gain | - | calm teacher | hopeful | 1 | where all that time was actually going |  |
| 91 | 07:49 | And speed isn't really the point here either, because what it actually gets you is real users trying what you build sooner. | Continue:add | Contrast:reframe | - | confident | informed | 2 | speed isn't really the point |  |
| 92 | 07:55 | This means you get to decide what to keep and what to get rid of before users actually see the issues. | Continue:explain | Stakes:gain | - | matter-of-fact | hopeful | 1 | before users actually see the issues |  |
| 93 | 08:00 | And none of the categories say the agents need more help because they can do a lot more now. | Continue:add | Claim:assertion | - | confident | informed | 1 | they can do a lot more now |  |
| 94 | 08:04 | So your job is setting things up so the agent can go big instead of guiding it step by step. | Callback:recap | Payoff:lesson | direct you | confident | informed | 2 | so the agent can go big |  |
| 95 | 08:09 | But before we move forward, let's have a word by our sponsor, Intent One by Magic X. | Pivot:to offer or sponsor | Solution:sponsor read | named person or brand | matter-of-fact | informed | 1 | our sponsor, Intent One by Magic X |  |
| 96 | 08:13 | Adding AI to your app usually means a chat box. | Continue:explain | Problem:status quo | - | matter-of-fact | informed | 1 | usually means a chat box | Sponsor segment. |
| 97 | 08:13 | Your users type a whole message, hit send, and wait, and they still have to guess what your app can do. | Continue:explain | Problem:pain | - | matter-of-fact | validated | 2 | still have to guess | Sponsor segment. |
| 98 | 08:21 | Regular search is fast, | Continue:add | Setup:context | - | matter-of-fact | informed | 1 | Regular search is fast | Sponsor segment. |
| 99 | 08:21 | but it only matches words. | Disagree:correct | Problem:obstacle | short punch line after a long one | matter-of-fact | informed | 1 | it only matches words | Sponsor segment. |
| 100 | 08:21 | Intent One is the first intent model, and it figures out what users mean while they're still typing. | Answer:closes a question | Solution:reveal | superlative, named person or brand | confident | curious | 2 | the first intent model | Sponsor segment. |
| 101 | 08:30 | On every keystroke, it suggests what to say next based on what your product can do with its live data. | Continue:explain | Solution:feature | - | matter-of-fact | informed | 1 | On every keystroke | Sponsor segment. |
| 102 | 08:35 | So when someone types find flights to Tokyo, every detail becomes a filter, and if something's missing, it asks just that one question. | Continue:example-of | Proof:example | - | confident | impressed | 2 | every detail becomes a filter | Sponsor segment. |
| 103 | 08:43 | It all comes back in 200 milliseconds or less inside the text box you already have. | Continue:add | Solution:feature | specific number | confident | impressed | 2 | 200 milliseconds or less | Sponsor segment. |
| 104 | 08:48 | Setup is one line because we just pasted their install prompt into Claude code, and it added AI autocomplete to our app. | Continue:add | Proof:personal story | named person or brand | confident | informed | 1 | we just pasted their install prompt | Sponsor segment. |
| 105 | 08:55 | It works on web and iOS, and each call costs a fraction of a cent. | Continue:add | Solution:price or free or access | - | matter-of-fact | informed | 1 | a fraction of a cent | Sponsor segment. |
| 106 | 08:59 | It's in developer early access now, so grab your spot with the link in the description and pinned comment. | Pivot:to CTA | CTA:link | - | matter-of-fact | wanting | 2 | grab your spot with the link | Sponsor CTA; also signals scarcity (early access). |
| 107 | 09:04 | But [snorts] out of those three categories, verification gaps matter most because agents can build broken features as fast as working ones. | Pivot:back to main topic | Claim:assertion | - | confident | curious | 2 | verification gaps matter most | Returns to the third category from line 76. |
| 108 | 09:12 | That's why, like we've also mentioned in our previous videos, you need to write down what done means as something you can check before the agent starts on anything. | Continue:explain | Teach:tip | direct you | calm teacher | informed | 2 | write down what done means | Also points to the channel's previous videos. |
| 109 | 09:20 | Without that, the agent stops whenever it decides it's finished. | Continue:explain | Problem:mistake | - | matter-of-fact | informed | 1 | stops whenever it decides it's finished |  |
| 110 | 09:20 | But with that written definition, the agent gets a clear pass or fail to check its own work against. | Continue:add | Contrast:before/after | - | confident | informed | 1 | a clear pass or fail |  |
| 111 | 09:28 | And to make that happen every time, you can set up a test author agent, which basically writes all the tests for a feature first. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | set up a test author agent |  |
| 112 | 09:35 | Then the agent keeps building until every one of them passes. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | until every one of them passes |  |
| 113 | 09:35 | But the problem is the tests an agent writes often aren't good enough because it calls the work done before it's tried every way things could break. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 2 | often aren't good enough |  |
| 114 | 09:43 | And honestly, that's exactly where most people leave their agents. | Judge:verdict | Problem:status quo | - | sincere | called out | 2 | exactly where most people leave their agents |  |
| 115 | 09:49 | So to fix this, you just need to add a prompt that asks the agent what it's missing when it tries to check its work. | Continue:explain | Teach:tip | direct you | calm teacher | hopeful | 1 | asks the agent what it's missing |  |
| 116 | 09:55 | Then you set up whatever it tells you it needs so the agent can work for longer and bugs you way less because it checks that nothing's broken before it comes back to you. | Continue:explain | Teach:step | direct you | calm teacher | hopeful | 1 | bugs you way less |  |
| 117 | 10:03 | And that same problem comes up anytime you're designing a website because there's no test case for how it should look. | Pivot:new topic | Problem:obstacle | - | matter-of-fact | informed | 1 | no test case for how it should look |  |
| 118 | 10:09 | So instead, to judge it according to your taste, you can use a prototype skill to build a quick version of the site as a simple web page. | Continue:explain | Teach:tip | - | calm teacher | informed | 1 | use a prototype skill |  |
| 119 | 10:16 | That's because making changes in it is way faster than changing an app that's already built. | Continue:explain | Claim:assertion | - | matter-of-fact | informed | 1 | making changes in it is way faster |  |
| 120 | 10:21 | And once it looks right, it becomes the pixel perfect target and the coding agent matches what it builds against it. | Continue:add | Teach:step | - | calm teacher | informed | 1 | the pixel perfect target |  |
| 121 | 10:26 | So anything that fails your checks gets caught before it reaches you and you're not the one stuck finding it. | Continue:explain | Stakes:gain | direct you | confident | relieved | 2 | you're not the one stuck finding it |  |
| 122 | 10:32 | But a test only catches what it was written for, so some problems still get past it. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | some problems still get past it |  |
| 123 | 10:36 | So how do you know when that's happening? | Continue:add | Setup:rhetorical question | - | curious | curious | 2 | how do you know when that's happening? |  |
| 124 | 10:36 | It shows up in how often you have to undo or fix what the agent built. | Answer:answers own question | Claim:assertion | - | matter-of-fact | informed | 1 | how often you have to undo or fix |  |
| 125 | 10:42 | Addy has a name for it and he calls it the slop meter. | Continue:add | Teach:framework name | named person or brand | matter-of-fact | amused | 2 | the slop meter |  |
| 126 | 10:42 | To keep track of it, you add a file called learnings.md. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | a file called learnings.md |  |
| 127 | 10:48 | Its first line tells the agent to write down what it learned every time you ask it to undo or fix something. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | write down what it learned |  |
| 128 | 10:54 | But agents don't read files like this unless you ask them to read it. | Disagree:correct | Teach:warning | - | matter-of-fact | informed | 1 | agents don't read files like this |  |
| 129 | 10:57 | So you mention it in your claude.md or your agents.md if you use another tool. | Continue:explain | Teach:step | named person or brand | calm teacher | informed | 1 | mention it in your claude.md |  |
| 130 | 11:02 | That way, it gets read at the start of every session. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | read at the start of every session |  |
| 131 | 11:02 | Then once a week, you just glance at the list to see how long it's getting. | Continue:add | Teach:step | - | calm teacher | informed | 1 | glance at the list |  |
| 132 | 11:08 | So when that file starts growing, you tighten your checks before you ask the agent for anything bigger. | Continue:explain | Teach:tip | - | calm teacher | informed | 1 | tighten your checks |  |
| 133 | 11:13 | Now we've put every file from this video together in one place along with the test author agent we've built. | Pivot:to offer or sponsor | Solution:reveal | - | confident | wanting | 2 | every file ... in one place |  |
| 134 | 11:18 | All of it can be found in AI Labs Pro, which is our community. | Continue:add | Solution:price or free or access | named person or brand | matter-of-fact | wanting | 1 | AI Labs Pro, which is our community |  |
| 135 | 11:18 | So if you've found value in what we do and want to support the channel, this is the best way to do it and the links in the description. | Continue:add | CTA:link | direct you | sincere | wanting | 1 | the links in the description |  |
| 136 | 11:27 | So once your tests hold up, there are two things you can do that didn't really make sense in the past because agents weren't capable enough. | Pivot:back to main topic | Claim:assertion | list counter, open loop | confident | curious | 2 | two things you can do |  |
| 137 | 11:35 | First, you can hand the agent all of your features at once and it can keep working for hours until it meets your quality bar. | Continue:add | Teach:tip | list counter | confident | impressed | 2 | keep working for hours |  |
| 138 | 11:41 | So you can build a lot more in one go instead of giving the agent one feature at a time. | Continue:explain | Stakes:gain | - | matter-of-fact | informed | 1 | build a lot more in one go |  |
| 139 | 11:45 | Second, instead of debating which idea is right, you can have agents make quick versions of each one to see which actually works. | Continue:add | Teach:tip | list counter | calm teacher | informed | 1 | make quick versions of each one |  |
| 140 | 11:52 | And Addy's rule is that when building something takes less time than planning it, you skip the planning. | Continue:add | Claim:rule | named person or brand | confident | informed | 2 | you skip the planning |  |
| 141 | 11:57 | So both of these things used to cost too much to try, | Callback:recap | Contrast:old way vs new way | - | matter-of-fact | informed | 1 | used to cost too much to try |  |
| 142 | 11:57 | but they're cheaper than planning them out. | Reverse:twist | Contrast:old way vs new way | short punch line after a long one | confident | surprised | 2 | cheaper than planning them out |  |
| 143 | 12:01 | But even with good tests, the agent still fails at some of the bigger tasks you give it because it's hit the limit of the model or because something else is in the way. | Pivot:new topic | Problem:obstacle | - | matter-of-fact | informed | 1 | still fails at some of the bigger tasks |  |
| 144 | 12:09 | So Addy's answer is to keep a file in your project called impossible.md. | Continue:explain | Teach:tip | named person or brand | calm teacher | informed | 1 | a file in your project called impossible.md |  |
| 145 | 12:09 | Every task the agent can't finish goes on it, along with what you asked and what went wrong. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | Every task the agent can't finish |  |
| 146 | 12:18 | And each entry also gets one of three reasons, which are an unclear request, no way to check the work, or something the model really can't do yet. | Continue:add | Teach:step | specific number, rule of three or repetition | calm teacher | informed | 1 | one of three reasons |  |
| 147 | 12:26 | But like we said earlier, the agent won't read this file on its own, so you need to mention it in your claw.md too. | Callback:returns to an earlier point | Teach:warning | - | calm teacher | informed | 1 | like we said earlier |  |
| 148 | 12:32 | That way, it knows the file is there and it adds to it whenever a task fails. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | adds to it whenever a task fails |  |
| 149 | 12:36 | So, which of the three reasons we talked about shows up the most? | Continue:add | Setup:rhetorical question | - | curious | curious | 2 | which of the three reasons |  |
| 150 | 12:40 | In most cases, it's actually one of the first two, and that's Addy's whole point. | Answer:answers own question | Payoff:reveal | - | confident | surprised | 2 | it's actually one of the first two |  |
| 151 | 12:44 | Most of what agents couldn't do was never actually the model's limit. | Continue:explain | Payoff:conclusion | - | confident | surprised | 2 | never actually the model's limit |  |
| 152 | 12:48 | It was about how small we were asking all along. | Continue:explain | Payoff:lesson | short punch line after a long one | sincere | called out | 3 | how small we were asking all along |  |
| 153 | 12:48 | And that's why Addy says it's your ambition that holds your agent back. | Escalate:sharper claim | Payoff:lesson | named person or brand, direct you | confident | called out | 3 | your ambition that holds your agent back |  |
| 154 | 12:54 | So, every time a new model comes out, you hand it everything on that list again, | Continue:add | Teach:tip | - | calm teacher | motivated | 1 | hand it everything on that list again |  |
| 155 | 12:54 | but not with the exact same request. | Disagree:correct | Teach:warning | short punch line after a long one | matter-of-fact | curious | 1 | not with the exact same request |  |
| 156 | 13:00 | And Addy also points out that a lot of the stuff that seems impossible just wasn't explained clearly enough. | Continue:explain | Claim:assertion | named person or brand | matter-of-fact | informed | 1 | wasn't explained clearly enough |  |
| 157 | 13:05 | So, before you run those tasks again, you just need to make each request clearer and add a better way to check the work. | Continue:explain | Teach:step | direct you | calm teacher | informed | 1 | make each request clearer |  |
| 158 | 13:11 | And then you let your ambition grow with whatever works this time. | Callback:repeats a phrase | Payoff:lesson | - | sincere | motivated | 2 | let your ambition grow | Repeats "ambition" from line 153. |
| 159 | 13:11 | That brings us to the end of this video. | Pivot:new topic | Connect:sign-off | - | matter-of-fact | informed | 1 | the end of this video |  |
| 160 | 13:16 | If you'd like to support the channel and help us keep making videos like this, you can do so by using the super thanks button below. | Continue:add | CTA:soft CTA | - | sincere | informed | 1 | using the super thanks button below | Super Thanks (donation) ask; no exact CTA sub-tag, so soft CTA. |
| 161 | 13:23 | As always, thank you for watching and I'll see you in the next one. | Continue:add | Connect:sign-off | signature phrase or ritual | sincere | informed | 1 | thank you for watching |  |
