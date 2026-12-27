# This New Release Just Gave Claude Code Its Own Skydive

AI LABS · long form · `uGon_IFPOpc` · [link](https://www.youtube.com/watch?v=uGon_IFPOpc)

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
| 170 | 3 | 4 | 0 | 13 | 13 | 30 | 33 | 7 | 11 | 124 | 1.38 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: matter-of-fact 93, confident 38, calm teacher 24, sincere 5, curious 4, excited 3, empathetic 3
- Viewer feelings (hypothesis): informed 105, curious 15, relieved 13, validated 11, wanting 8, impressed 8, surprised 4, motivated 3, anxious or FOMO 1, doubtful 1, hopeful 1
- Moves: Continue 113, Pivot 20, Reverse 13, Answer 10, Disagree 4, Callback 4, Agree 3, Escalate 2, Start 1
- Functions: Solution 42, Teach 25, Problem 22, Proof 21, Contrast 13, Setup 13, Payoff 10, CTA 7, Hook 5, Re-hook 5, Connect 4, Claim 2, Viewer voice 1

## Hook

- "OpenAI's SkyeDive is insane," (00:00): Hook:bold claim; devices: named person or brand; creator excited, viewer likely curious (intensity 3)
- "But someone made a free version of it that works with Claude Code and other agents as well." (00:06): Hook:curiosity gap; devices: open loop, named person or brand; creator excited, viewer likely wanting (intensity 3)
- "Now, before you start using it, there are a few settings you'll want to change because they make it work way better." (00:15): Hook:outcome promise; devices: tease of what's coming, direct you; creator confident, viewer likely curious (intensity 2)
- "And once that's done, there's a really cool way to make the stuff you do again and again a lot easier." (00:20): Hook:outcome promise; devices: tease of what's coming; creator excited, viewer likely wanting (intensity 2)
- "And in this video, we're going to show you how to set it up, how to actually use it, and the best ways it can help you while you build." (00:34): Hook:outcome promise; devices: tease of what's coming, rule of three or repetition; creator confident, viewer likely curious (intensity 2)

## Emotion curve (viewer feeling and intensity)

| Part of video | Starts | Main viewer feelings (lines) | Mean intensity |
|---|---|---|---|
| 0-10% | 00:00 | informed (8), curious (6) | 1.71 |
| 10-20% | 01:19 | informed (8), impressed (2) | 1.65 |
| 20-30% | 02:29 | informed (8), relieved (5) | 1.53 |
| 30-40% | 04:02 | informed (14), surprised (1) | 1.24 |
| 40-50% | 05:07 | informed (13), impressed (2) | 1.29 |
| 50-60% | 06:32 | informed (13), validated (2) | 1.35 |
| 60-70% | 07:38 | informed (12), relieved (3) | 1.18 |
| 70-80% | 08:59 | informed (14), impressed (1) | 1.12 |
| 80-90% | 10:18 | informed (6), validated (3) | 1.47 |
| 90-100% | 11:40 | informed (9), relieved (3) | 1.24 |

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | OpenAI's SkyeDive is insane, | Start | Hook:bold claim | named person or brand | excited | curious | 3 | SkyeDive is insane |  |
| 2 | 00:00 | but there's one big problem with it, and it's that it only works inside ChatGPT. | Reverse:twist | Problem:obstacle | open loop, named person or brand | confident | curious | 2 | one big problem with it |  |
| 3 | 00:06 | But someone made a free version of it that works with Claude Code and other agents as well. | Reverse:twist | Hook:curiosity gap | open loop, named person or brand | excited | wanting | 3 | someone made a free version |  |
| 4 | 00:10 | On top of that, SkyeDive keeps using up your limits the whole time it's running, and this one doesn't. | Continue:add | Contrast:old way vs new way | direct you | confident | wanting | 2 | and this one doesn't |  |
| 5 | 00:15 | Now, before you start using it, there are a few settings you'll want to change because they make it work way better. | Pivot:zoom in | Hook:outcome promise | tease of what's coming, direct you | confident | curious | 2 | make it work way better |  |
| 6 | 00:20 | And once that's done, there's a really cool way to make the stuff you do again and again a lot easier. | Continue:add | Hook:outcome promise | tease of what's coming | excited | wanting | 2 | a really cool way |  |
| 7 | 00:25 | If you're new here, we're AutoMeta, and this is our channel, AI Labs. | Pivot:new topic | Connect:greeting or series intro | named person or brand | matter-of-fact | informed | 1 | we're AutoMeta ... AI Labs |  |
| 8 | 00:25 | We work with AI agents on both our own products and on our clients as well, and this channel is where we share what actually holds up. | Continue:add | Setup:credential | - | confident | informed | 1 | share what actually holds up |  |
| 9 | 00:34 | And in this video, we're going to show you how to set it up, how to actually use it, and the best ways it can help you while you build. | Pivot:back to main topic | Hook:outcome promise | tease of what's coming, rule of three or repetition | confident | curious | 2 | set it up, how to actually use it |  |
| 10 | 00:42 | Now, models could already use your computer before SkyeDive came out, so why is everyone so hyped up about it? | Pivot:zoom in | Setup:rhetorical question | unanswered question, named person or brand | curious | curious | 2 | why is everyone so hyped up |  |
| 11 | 00:48 | SkyeDive lets your agent take over your device. | Continue:explain | Solution:feature | direct you | matter-of-fact | informed | 1 | take over your device |  |
| 12 | 00:48 | You just say what you want out loud, and it takes all the actions for you. | Continue:explain | Solution:how it works | direct you | matter-of-fact | informed | 1 | say what you want out loud |  |
| 13 | 00:54 | It sees your screen the whole time it works, so it can interact with anything on there and keep up with every single thing that changes. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | sees your screen the whole time |  |
| 14 | 01:01 | And because it sees what you see, it can also draw on your screen to show you where something is when you can't find it. | Continue:add | Solution:feature | direct you | matter-of-fact | informed | 1 | draw on your screen |  |
| 15 | 01:07 | You can also give it a new task while it's in the middle of another one, and it just moves on to what you asked for last. | Continue:add | Solution:feature | direct you | matter-of-fact | informed | 1 | moves on to what you asked for last |  |
| 16 | 01:12 | But none of that is the big difference that's got people hyped up. | Reverse:twist | Re-hook:best part coming | topper, delayed reveal | confident | curious | 2 | none of that is the big difference |  |
| 17 | 01:12 | What really sets SkyeDive apart is how fast it does all of this. | Answer:closes a question | Payoff:reveal | named person or brand | confident | informed | 2 | how fast it does all of this |  |
| 18 | 01:19 | OpenAI says a task that used to take 11 minutes with computer use now takes about two, and SkyeDive is quick enough to keep up with you while you're still talking. | Continue:explain | Proof:number | specific number, named person or brand | matter-of-fact | impressed | 2 | 11 minutes ... now takes about two |  |
| 19 | 01:28 | So how did it reach that level of speed? | Continue:add | Setup:rhetorical question | unanswered question | curious | curious | 2 | how did it reach that level of speed |  |
| 20 | 01:28 | It wasn't because the model got faster. | Disagree:myth-bust | Contrast:myth vs truth | delayed reveal | confident | surprised | 2 | wasn't because the model got faster |  |
| 21 | 01:32 | It was because SkyeDive got rid of computer use, which is the old way models controlled your computer. | Answer:answers own question | Payoff:reveal | named person or brand | confident | surprised | 3 | got rid of computer use |  |
| 22 | 01:37 | The problem with computer use is that when you ask it to do anything, you have to wait a long time for it to get done. | Continue:explain | Problem:pain | direct you | matter-of-fact | validated | 2 | wait a long time |  |
| 23 | 01:43 | It takes that long because it works from screenshots. | Continue:explain | Problem:obstacle | - | matter-of-fact | informed | 1 | works from screenshots |  |
| 24 | 01:43 | It needs one to find what to click, and after every click, it needs another one to see what happened. | Continue:explain | Problem:obstacle | - | matter-of-fact | informed | 1 | after every click, it needs another one |  |
| 25 | 01:51 | And since it does that every single time, even a small task ends up taking a really long time. | Continue:explain | Problem:pain | - | matter-of-fact | validated | 2 | even a small task ends up taking |  |
| 26 | 01:56 | Claude Code also has computer use, and it has another problem on top of the weight. | Continue:add | Problem:obstacle | named person or brand | matter-of-fact | informed | 1 | another problem on top | "weight" is likely a caption error for "wait". |
| 27 | 02:00 | It can't do any work that needs a browser because it only works in the apps you've installed on your system. | Continue:explain | Problem:obstacle | - | matter-of-fact | informed | 1 | can't do any work that needs a browser |  |
| 28 | 02:05 | But Skydive doesn't have any of these problems. | Pivot:back to main topic | Contrast:old way vs new way | named person or brand | confident | informed | 2 | doesn't have any of these problems |  |
| 29 | 02:05 | You're sharing your screen with it the whole time, so there are no screenshots to wait for. | Continue:explain | Solution:how it works | direct you | matter-of-fact | informed | 1 | no screenshots to wait for |  |
| 30 | 02:12 | It also hears you while you talk, which is why it can start working before you've even finished your sentence. | Continue:add | Solution:feature | direct you | confident | impressed | 2 | before you've even finished your sentence |  |
| 31 | 02:17 | But before we go into the tool, it would be great if you subscribe to the channel and hit the hype button. | Pivot:to CTA | CTA:subscribe | direct you | sincere | informed | 1 | subscribe to the channel | Also asks for the hype button (no own sub-tag), so subscribe was tagged. |
| 32 | 02:22 | This small gesture of support goes a long way for us. | Continue:explain | Connect:gratitude | - | sincere | informed | 1 | goes a long way for us |  |
| 33 | 02:22 | Now, Skydive has a problem of its own, which is that you only get it on the pro plan. | Pivot:back to main topic | Problem:obstacle | named person or brand | matter-of-fact | anxious or FOMO | 2 | only get it on the pro plan |  |
| 34 | 02:29 | So if you're not on that plan, how do you get something like Skydive? | Continue:add | Setup:rhetorical question | direct you, unanswered question | curious | curious | 2 | if you're not on that plan |  |
| 35 | 02:29 | Turns out someone already built an app that does the same kind of thing, and you don't need the pro plan to use this app because it's open source. | Answer:answers own question | Solution:price or free or access | - | confident | relieved | 2 | you don't need the pro plan |  |
| 36 | 02:37 | This means anyone can get it from GitHub and use it with their own preferred agents. | Continue:explain | Solution:price or free or access | named person or brand | matter-of-fact | informed | 1 | anyone can get it from GitHub |  |
| 37 | 02:44 | It has almost all the features Skydive has, so it works in both your browser and your apps, and all you have to do is talk to it. | Continue:add | Solution:feature | named person or brand, direct you | confident | wanting | 2 | almost all the features Skydive has |  |
| 38 | 02:51 | That app is called Freefall, and it works with Claude code just like Skydive. | Answer:delivers a promise | Solution:reveal | delayed reveal, named person or brand | confident | informed | 2 | That app is called Freefall |  |
| 39 | 02:55 | It only works on Macs right now, and it isn't out on other systems yet. | Agree:concede | Problem:obstacle | named person or brand | matter-of-fact | informed | 1 | only works on Macs right now |  |
| 40 | 02:59 | But you might think that if you let an app take control of your system, it might do something that you wouldn't want it to do. | Pivot:new topic | Viewer voice:voices an objection | direct you | empathetic | validated | 2 | you might think |  |
| 41 | 03:05 | That's not the case because Freefall has really strict guards built in, and they make it ask you before it does anything risky. | Disagree:rebut | Solution:feature | named person or brand | confident | relieved | 2 | That's not the case |  |
| 42 | 03:12 | The model you're using is told to check with you before it does anything like that, and in case it forgets, Freefall also stops by itself on risky buttons like send, buy, and delete. | Continue:explain | Solution:how it works | rule of three or repetition | matter-of-fact | relieved | 1 | stops by itself on risky buttons |  |
| 43 | 03:20 | You also get to pick which model that is. | Continue:add | Solution:feature | direct you | matter-of-fact | informed | 1 | pick which model that is |  |
| 44 | 03:20 | Aside from using Claude code through the plan you already have, you can connect any other model you want through its API key. | Continue:explain | Solution:feature | named person or brand | matter-of-fact | informed | 1 | connect any other model you want |  |
| 45 | 03:29 | This also means you don't have to deal with the limits on Skydive, which uses up your ChatGPT plan the whole time it's listening or working. | Continue:add | Contrast:them vs us | named person or brand, direct you | confident | relieved | 2 | don't have to deal with the limits |  |
| 46 | 03:36 | So on the $100 plan, you only get about 5 hours a week, even if you don't use that plan for anything else. | Continue:example-of | Proof:number | specific number | matter-of-fact | surprised | 2 | only get about 5 hours a week |  |
| 47 | 03:42 | Freefall doesn't use up your plan while it's just listening because it only uses tokens when it's doing something for you. | Continue:explain | Solution:how it works | named person or brand | matter-of-fact | informed | 1 | only uses tokens when it's doing something |  |
| 48 | 03:48 | And when we tested it, it only needed a small amount to get a lot of our work done. | Continue:add | Proof:personal story | - | confident | informed | 1 | only needed a small amount |  |
| 49 | 03:51 | So you get the same amount of work done without worrying about running out of your limits. | Continue:explain | Solution:benefit | direct you | confident | relieved | 2 | without worrying about running out |  |
| 50 | 03:56 | But whichever model you pick, there's one thing Freefall can't do like Skydive, and that's watching your screen the whole time. | Agree:concede | Contrast:them vs us | named person or brand | matter-of-fact | doubtful | 2 | one thing Freefall can't do |  |
| 51 | 04:02 | It take a picture for every click either, | Continue:add | Contrast:old way vs new way | - | matter-of-fact | informed | 1 | picture for every click either | Caption seems to drop "doesn't" (It doesn't take a picture...); tagged on that reading. |
| 52 | 04:02 | but it works just as fast. | Reverse:twist | Claim:assertion | short punch line after a long one | confident | surprised | 2 | works just as fast |  |
| 53 | 04:06 | So, how is that possible? | Continue:add | Setup:rhetorical question | unanswered question | curious | curious | 2 | how is that possible |  |
| 54 | 04:06 | That's because your system already keeps a list of all the buttons and things that show up on your screen and Freefall just gives that list to the model. | Answer:answers own question | Solution:how it works | - | matter-of-fact | informed | 2 | gives that list to the model |  |
| 55 | 04:14 | This means the model can find what to click just by reading it, which is a lot quicker and uses way fewer tokens than looking at a picture. | Continue:explain | Solution:benefit | - | matter-of-fact | informed | 1 | uses way fewer tokens |  |
| 56 | 04:22 | So, it only looks at a picture when the list doesn't tell it enough and the model doesn't even have to read the list again after every click because it plans a few steps at a time. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | plans a few steps at a time |  |
| 57 | 04:30 | Freefall doesn't wait for all of those steps to be written either. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | doesn't wait for all of those steps |  |
| 58 | 04:34 | As soon as the first one is there, Freefall starts on it while the model is still writing the rest. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | while the model is still writing |  |
| 59a | 04:39 | That's why you barely feel any weight, | Answer:closes a question | Payoff:conclusion | direct you | confident | impressed | 2 | barely feel any weight | Split at ", even though"; "weight" is likely a caption error for "wait". |
| 59b | 04:39 | even though it works in a completely different way from SkyDive. | Agree:concede | Contrast:them vs us | named person or brand | matter-of-fact | informed | 1 | completely different way from SkyDive |  |
| 60 | 04:44 | But to try Freefall for yourself, you first need to get it on your system. | Pivot:new topic | Teach:step | direct you | calm teacher | informed | 1 | get it on your system |  |
| 61 | 04:48 | The commands to install it are on its GitHub page and we've put the link in the description. | Continue:explain | CTA:link | named person or brand | matter-of-fact | informed | 1 | put the link in the description | Also a Teach:step (install commands on GitHub); link tagged as it comes last. |
| 62 | 04:52 | You just need to copy them and run them in your terminal. | Continue:explain | Teach:step | direct you | calm teacher | informed | 1 | copy them and run them |  |
| 63 | 04:52 | They download Freefall, turn it into an app your Mac can use, and then open it for you. | Continue:explain | Solution:how it works | rule of three or repetition | matter-of-fact | informed | 1 | download Freefall, turn it into an app |  |
| 64 | 04:59 | All of that took a little over a minute for us. | Continue:add | Proof:personal story | specific number | matter-of-fact | informed | 1 | a little over a minute |  |
| 65 | 04:59 | And when it's done, Freefall is installed, | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Freefall is installed |  |
| 66 | 04:59 | but it can't do anything yet because it needs some permissions from you first. | Reverse:twist | Problem:obstacle | direct you | matter-of-fact | informed | 1 | can't do anything yet |  |
| 67 | 05:07 | When it opens for the first time, it asks you for four of them. | Continue:explain | Teach:step | specific number | calm teacher | informed | 1 | asks you for four of them |  |
| 68 | 05:07 | One of them is accessibility, which lets Freefall read the list of buttons on your screen and click and type for you. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | One of them is accessibility |  |
| 69 | 05:15 | But when that list isn't enough, Freefall needs the next one, which is screen recording. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | the next one, which is screen recording |  |
| 70 | 05:21 | It lets Freefall take a picture of your screen. | Continue:explain | Setup:definition | - | matter-of-fact | informed | 1 | take a picture of your screen |  |
| 71 | 05:21 | The third one is the microphone because Freefall needs to hear you when you talk to it. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | The third one is the microphone |  |
| 72 | 05:27 | And the last one is speech recognition, which turns what you say into text so the model can read it. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | the last one is speech recognition |  |
| 73 | 05:32 | Once they're all on, Freefall has everything it needs to hear you, see your screen, and click for you. | Continue:explain | Payoff:conclusion | rule of three or repetition | confident | informed | 1 | hear you, see your screen, and click |  |
| 74 | 05:37 | But before we actually use it, let's have a word by our sponsor, Firecrawl's Alexandria. | Pivot:to offer or sponsor | Solution:sponsor read | named person or brand | matter-of-fact | informed | 1 | a word by our sponsor |  |
| 75 | 05:42 | Your agent can build a whole app, | Continue:add | Setup:context | direct you | matter-of-fact | informed | 1 | can build a whole app |  |
| 76 | 05:42 | but the moment it needs live data like current prices, someone has to build a scraper and that breaks the second the site changes. | Reverse:twist | Problem:pain | - | matter-of-fact | validated | 2 | breaks the second the site changes |  |
| 77 | 05:51 | Since Firecrawl is the knowledge infrastructure for AI agents, they built Alexandria to solve that problem with a library of data sources your agent can call, from company filings to court records to store catalogs. | Continue:explain | Solution:reveal | named person or brand, rule of three or repetition | matter-of-fact | informed | 1 | built Alexandria to solve that problem |  |
| 78 | 05:59 | So it gets the answer from the source, not a page about it. | Continue:explain | Contrast:reframe | short punch line after a long one | confident | informed | 2 | from the source, not a page about it |  |
| 79 | 06:06 | We built Wrapped, a holiday gift finder using Alexandria for Best Buy and Shopify. | Continue:example-of | Proof:demo | named person or brand | matter-of-fact | informed | 1 | We built Wrapped |  |
| 80 | 06:11 | Every search makes one live call to each store, and the app runs on the clean product data that comes back. | Continue:explain | Proof:demo | - | matter-of-fact | informed | 1 | one live call to each store |  |
| 81 | 06:17 | Then we typed in dad who loves coffee under $100 and Wrapped pulled 27 real gifts from both stores, each with a photo, a price, a rating, and a buy link. | Continue:add | Proof:demo | specific number | matter-of-fact | impressed | 2 | pulled 27 real gifts |  |
| 82 | 06:25 | And we never wrote a scraper. | Callback:returns to an earlier point | Payoff:conclusion | short punch line after a long one | confident | impressed | 2 | never wrote a scraper |  |
| 83 | 06:25 | If your agent needs real data instead of guesses, give it Alexandria. | Pivot:to CTA | CTA:soft CTA | direct you, named person or brand | confident | wanting | 2 | give it Alexandria |  |
| 84 | 06:32 | The link's in the description and pinned comment. | Continue:add | CTA:link | - | matter-of-fact | informed | 1 | description and pinned comment |  |
| 85 | 06:32 | But if you start using it right away, you'll run into a few problems that you can fix by changing some settings. | Pivot:back to main topic | Re-hook:tease ahead | tease of what's coming, direct you | confident | curious | 2 | you'll run into a few problems |  |
| 86 | 06:41 | The first problem is that it keeps cutting you off while you're speaking. | Continue:add | Problem:pain | list counter, direct you | matter-of-fact | validated | 2 | keeps cutting you off |  |
| 87 | 06:41 | When you take a little pause, it thinks that your instruction is complete and sends it to the model, which can't work out what you want from half a sentence. | Continue:explain | Problem:obstacle | direct you | matter-of-fact | informed | 1 | from half a sentence |  |
| 88 | 06:49 | That happens because it waits for less than a second before it decides you're done. | Continue:explain | Problem:obstacle | specific number | matter-of-fact | informed | 1 | waits for less than a second |  |
| 89 | 06:55 | To give yourself more time, you need to change that in the settings. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | change that in the settings |  |
| 90 | 06:55 | When you press control, option, and space from anywhere, a small bar appears at the top of your screen. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | press control, option, and space |  |
| 91 | 07:04 | If you click the model's name on that bar, you'll find settings at the bottom of the menu that opens. | Continue:explain | Teach:step | direct you | calm teacher | informed | 1 | settings at the bottom of the menu |  |
| 92 | 07:09 | In there, you need to find the pause setting and turn it all the way up. | Continue:explain | Teach:step | direct you | calm teacher | informed | 1 | turn it all the way up |  |
| 93 | 07:12 | That gives you one and a half seconds, which is about twice as long to think. | Continue:explain | Solution:benefit | specific number | matter-of-fact | informed | 1 | about twice as long to think |  |
| 94 | 07:16 | So now it hears your whole request, | Continue:add | Payoff:conclusion | - | matter-of-fact | relieved | 1 | hears your whole request |  |
| 95 | 07:16 | but then you run into the second problem, which is that it struggles a lot even on simple tasks. | Reverse:twist | Problem:pain | list counter | matter-of-fact | validated | 2 | struggles a lot even on simple tasks |  |
| 96 | 07:22 | That isn't because the tool is bad, | Disagree:correct | Contrast:myth vs truth | - | matter-of-fact | informed | 1 | isn't because the tool is bad |  |
| 97 | 07:22 | but because of the model it starts with. | Reverse:reveal | Contrast:reframe | short punch line after a long one | confident | informed | 2 | because of the model it starts with |  |
| 98 | 07:26 | Free Fall is set to use Haiku on low effort, and Haiku is Claude's fastest model, | Continue:explain | Setup:context | named person or brand, superlative | matter-of-fact | informed | 1 | Haiku is Claude's fastest model |  |
| 99 | 07:26 | but not its best one. | Reverse:twist | Claim:assertion | short punch line after a long one | matter-of-fact | informed | 2 | but not its best one |  |
| 100 | 07:32 | When we tried it with Haiku, Free Fall got stuck on a really simple task, | Continue:example-of | Proof:personal story | named person or brand | matter-of-fact | informed | 1 | got stuck on a really simple task |  |
| 101 | 07:32 | but as soon as we switched to Sonnet, it got it done. | Reverse:twist | Contrast:before/after | named person or brand | confident | informed | 2 | switched to Sonnet, it got it done |  |
| 102 | 07:38 | So you should switch to Sonnet in the settings as well, or to Opus for more complex tasks. | Continue:explain | Teach:tip | named person or brand, direct you | calm teacher | informed | 1 | switch to Sonnet ... or to Opus |  |
| 103 | 07:43 | But even a better model doesn't help with the third problem, which is that Free Fall stops if a task involves a lot of steps. | Continue:add | Problem:obstacle | list counter | matter-of-fact | informed | 2 | even a better model doesn't help |  |
| 104 | 07:50 | That's because it's set to pause after taking 40 of them, and a long job can need way more than that, and in those cases, it won't be able to finish. | Continue:explain | Problem:obstacle | specific number | matter-of-fact | informed | 1 | pause after taking 40 of them |  |
| 105 | 07:57 | So you need to go back to settings, find the one for max steps per task, and turn it up. | Continue:explain | Teach:step | direct you | calm teacher | informed | 1 | max steps per task, and turn it up |  |
| 106 | 08:02 | We set ours to 80, | Continue:example-of | Teach:tip | specific number | matter-of-fact | informed | 1 | We set ours to 80 |  |
| 107 | 08:02 | but you can go all the way up to 200. | Escalate:bigger number | Teach:tip | specific number, direct you | matter-of-fact | informed | 1 | all the way up to 200 |  |
| 108 | 08:02 | With those three settings changed, Free Fall can get the job done without running into any issues. | Callback:recap | Payoff:conclusion | specific number | confident | relieved | 2 | With those three settings changed |  |
| 109 | 08:10 | So now that everything is set up, how do you actually use it? | Pivot:new topic | Setup:rhetorical question | unanswered question, direct you | matter-of-fact | curious | 2 | how do you actually use it |  |
| 110 | 08:10 | First, if that small bar isn't open already, just press Control, Option, and Space to bring it up. | Answer:answers own question | Teach:step | list counter | calm teacher | informed | 1 | press Control, Option, and Space |  |
| 111 | 08:18 | Then you click the mic button so Freefall starts listening and tell it what you want done. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | click the mic button |  |
| 112 | 08:22 | For example, we had our own app open here and we asked Freefall to check if logging into it works. | Continue:example-of | Proof:demo | - | matter-of-fact | informed | 1 | check if logging into it works |  |
| 113 | 08:28 | Our app emails you a code when you sign up, so we told Freefall to make a temporary email and check if that code goes through. | Continue:explain | Proof:demo | - | matter-of-fact | informed | 1 | make a temporary email |  |
| 114 | 08:34 | And as you can see, the first thing it does is open a temporary email site and get a new address from there. | Continue:add | Proof:demo | direct you | matter-of-fact | informed | 1 | as you can see |  |
| 115 | 08:39 | Then it goes back to our app with that address, finds the sign up page, and fills in the name and the email by itself. | Continue:add | Proof:demo | - | matter-of-fact | impressed | 1 | fills in the name and the email |  |
| 116 | 08:45 | But when it gets to the password, it stops and leaves that part to us. | Continue:add | Proof:demo | - | matter-of-fact | relieved | 1 | stops and leaves that part to us |  |
| 117 | 08:49 | So we typed the password in ourselves and then we just told Freefall to go ahead. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | typed the password in ourselves |  |
| 118 | 08:53 | Before it creates the account, it asks for our approval because signing up also means accepting the app's terms. | Continue:add | Proof:demo | - | matter-of-fact | relieved | 1 | asks for our approval |  |
| 119 | 08:59 | Once we say yes, our app sends the code, so Freefall goes back to the inbox to get it. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | goes back to the inbox |  |
| 120 | 09:04 | Then it types that code into our app and checks with us one more time before submitting it. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | checks with us one more time |  |
| 121 | 09:08 | And now we're signed in, so we know that signing up to our app really works. | Continue:add | Payoff:conclusion | - | confident | impressed | 2 | signing up to our app really works |  |
| 122 | 09:12 | That whole test started with us just telling Freefall what we wanted, and a few things make that easier when you try it yourself. | Pivot:new topic | Re-hook:tease ahead | tease of what's coming, direct you | calm teacher | curious | 1 | a few things make that easier |  |
| 123 | 09:18 | The first one is that once it starts working, you should leave your mouse alone because Freefall is the one using it. | Continue:add | Teach:tip | list counter, direct you | calm teacher | informed | 1 | leave your mouse alone |  |
| 124 | 09:24 | If you do take control of the mouse, Freefall just pauses. | Continue:explain | Teach:warning | - | calm teacher | informed | 1 | Freefall just pauses |  |
| 125 | 09:24 | And you don't need the mouse to stop it from doing the wrong thing. | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | don't need the mouse to stop it |  |
| 126 | 09:30 | Just tell it what you want while it's still working and it'll switch to that instead. | Continue:explain | Teach:tip | direct you | calm teacher | informed | 1 | Just tell it what you want |  |
| 127 | 09:34 | It also remembers what you said before, so if something doesn't work, you can just tell it to try again. | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | tell it to try again |  |
| 128 | 09:39 | But some of the things you ask for are jobs you do again and again and you don't want to give the same instructions every time. | Callback:returns to the hook | Problem:pain | direct you | empathetic | validated | 2 | jobs you do again and again |  |
| 129 | 09:44 | That's why Freefall has a box in its settings called Custom Instructions. | Answer:delivers a promise | Solution:reveal | - | matter-of-fact | informed | 1 | called Custom Instructions |  |
| 130 | 09:44 | Whatever you write in that box gets added to every request, so you can add anything you want Freefall to remember all the time. | Continue:explain | Solution:how it works | direct you | matter-of-fact | informed | 1 | gets added to every request |  |
| 131 | 09:53 | You can also use the box to save the workflows you repeat a lot, so Freefall already knows how to do them. | Continue:add | Solution:feature | direct you | matter-of-fact | informed | 1 | save the workflows you repeat a lot |  |
| 132 | 10:00 | To save one, you just need to pick a short phrase and write down what Freefall should do when you say it. | Continue:explain | Teach:step | direct you | calm teacher | informed | 1 | pick a short phrase |  |
| 133 | 10:06 | We made one for the ideas we get while we're working. | Continue:example-of | Proof:demo | - | matter-of-fact | informed | 1 | ideas we get while we're working |  |
| 134 | 10:06 | In the box, we wrote that when we ask Freefall to save an idea, it should add that to the list we already keep in our notes app. | Continue:explain | Proof:demo | - | matter-of-fact | informed | 1 | add that to the list |  |
| 135 | 10:14 | So whenever we get an idea, we just tell Freefall to add it. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | we just tell Freefall to add it |  |
| 136 | 10:18 | It then opens our notes and puts the idea in that list right under the ones we already have. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | puts the idea in that list |  |
| 137 | 10:23 | So now you have your own custom commands and a couple of words do the whole job. | Continue:explain | Payoff:conclusion | direct you | confident | motivated | 2 | a couple of words do the whole job |  |
| 138 | 10:27 | And saving ideas is just one small job. | Pivot:zoom out | Re-hook:best part coming | topper | confident | curious | 2 | just one small job |  |
| 139 | 10:27 | Once you know how to use Freefall, it opens up a lot of ways to make your whole workflow better. | Escalate:raise stakes | Re-hook:outcome promise | tease of what's coming, direct you | confident | hopeful | 2 | make your whole workflow better |  |
| 140 | 10:34 | You can use it to make your research way easier to the point where your agent does it on its own. | Pivot:zoom in | Solution:benefit | direct you | confident | wanting | 2 | your agent does it on its own |  |
| 141 | 10:39 | Let's say you need reviews from real people so you can find the problems they actually face. | Continue:example-of | Setup:scene | direct you | calm teacher | informed | 1 | reviews from real people |  |
| 142 | 10:43 | Reddit is full of people talking about exactly those problems. | Continue:add | Setup:context | named person or brand | matter-of-fact | informed | 1 | Reddit is full of people |  |
| 143 | 10:43 | But if you ask Claude code to read their posts, its web tool can't open the site because sites like Reddit block agents. | Reverse:twist | Problem:obstacle | named person or brand | matter-of-fact | validated | 2 | sites like Reddit block agents |  |
| 144 | 10:52 | Freefall can still open it because it uses your own browser where you're already logged into your account. | Disagree:rebut | Solution:how it works | named person or brand | confident | impressed | 2 | Freefall can still open it |  |
| 145 | 10:59 | So you just need to tell Freefall what you're looking for and it opens the posts that are related to that. | Continue:explain | Solution:how it works | direct you | matter-of-fact | informed | 1 | opens the posts that are related |  |
| 146 | 11:04 | Then it goes through those posts and writes down what it finds in a note. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | writes down what it finds in a note |  |
| 147 | 11:07 | It does all the reading for you and then you give that note to Claude code so it can build something that fixes those problems. | Continue:add | Solution:benefit | named person or brand, direct you | confident | wanting | 1 | does all the reading for you |  |
| 148 | 11:13 | And aside from research, Freefall can also help you while Claude code is building. | Pivot:new topic | Solution:benefit | named person or brand | matter-of-fact | curious | 1 | help you while Claude code is building |  |
| 149 | 11:18 | That's because when you build an app, there are some setup steps you need to do on your own accounts and Claude code can't do those on its own. | Continue:explain | Problem:obstacle | direct you | matter-of-fact | validated | 1 | Claude code can't do those on its own |  |
| 150 | 11:25 | For example, if you want people to sign in to your app with Google, Claude code gives you a list of steps to do on Google's site, | Continue:example-of | Setup:scene | named person or brand | matter-of-fact | informed | 1 | sign in to your app with Google |  |
| 151 | 11:25 | but that list is long and you have to go back and forth with Claude code to get everything on it right. | Reverse:twist | Problem:pain | direct you | empathetic | validated | 2 | go back and forth with Claude code |  |
| 152 | 11:33 | Instead of figuring it all out yourself, you can let Freefall handle that for you. | Answer:delivers a promise | Contrast:old way vs new way | direct you | confident | relieved | 2 | let Freefall handle that for you |  |
| 153 | 11:40 | All you need to do is keep the list open on your screen and tell Freefall to do the steps. | Continue:explain | Teach:step | direct you | calm teacher | informed | 1 | keep the list open on your screen |  |
| 154 | 11:44 | It reads the list first so it knows exactly what needs to be set up. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | reads the list first |  |
| 155 | 11:48 | Then it opens Google site and goes through those steps one by one so you don't have to look for any of the buttons. | Continue:add | Solution:benefit | named person or brand, direct you | matter-of-fact | relieved | 1 | look for any of the buttons |  |
| 156 | 11:54 | And aside from setting up your app, Freefall can also help you launch it. | Pivot:new topic | Solution:benefit | - | matter-of-fact | curious | 1 | help you launch it |  |
| 157 | 11:57 | That's because a finished app still needs users and one way to get them is posting it on sites where people go to find new apps. | Continue:explain | Setup:context | - | matter-of-fact | informed | 1 | a finished app still needs users |  |
| 158 | 12:04 | But there are lots of these sites and each one has its own data entry form that asks for the same things. | Reverse:twist | Problem:pain | - | matter-of-fact | validated | 2 | asks for the same things |  |
| 159 | 12:10 | So instead of filling in the same answers over and over, you just need to tell FreeFall what your app does and which sites you want it on and let it handle the rest. | Answer:delivers a promise | Contrast:old way vs new way | direct you | confident | relieved | 2 | instead of filling in the same answers |  |
| 160 | 12:18 | It starts with the first site and fills in the form with what you told it about your app. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | fills in the form |  |
| 161 | 12:23 | Before it submits that form, it stops and asks you so you can check it and fix whatever you don't like. | Continue:add | Solution:feature | direct you | matter-of-fact | relieved | 1 | stops and asks you |  |
| 162 | 12:28 | And once you say yes, it submits the form and moves on to the next site on your list. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | moves on to the next site |  |
| 163 | 12:33 | So with these three use cases, your workflow gets so much better because you go from finding a real problem to launching the app that fixes it. | Callback:recap | Payoff:conclusion | specific number | confident | motivated | 2 | from finding a real problem to launching |  |
| 164 | 12:40 | Now, we've created a few skills that helps you set up these use cases and that skill is available in AI Labs Pro, which is our community. | Pivot:to offer or sponsor | Solution:price or free or access | named person or brand | matter-of-fact | wanting | 1 | available in AI Labs Pro |  |
| 165 | 12:48 | So if you've found value in what we do and want to support the channel, this is the best way to do it. | Continue:add | CTA:soft CTA | direct you, superlative | sincere | motivated | 2 | this is the best way to do it |  |
| 166 | 12:53 | The link's in the description. | Continue:add | CTA:link | - | matter-of-fact | informed | 1 | The link's in the description |  |
| 167 | 12:53 | That brings us to the end of this video. | Pivot:to CTA | Connect:sign-off | - | matter-of-fact | informed | 1 | the end of this video |  |
| 168 | 12:53 | If you'd like to support the channel and help us keep making videos like this, you can do so by using the Super Thanks button below. | Continue:add | CTA:soft CTA | direct you | sincere | informed | 1 | using the Super Thanks button |  |
| 169 | 13:01 | As always, thank you for watching and I'll see you in the next one. | Continue:add | Connect:sign-off | signature phrase or ritual | sincere | informed | 1 | see you in the next one | Also thanks the viewer (Connect:gratitude); sign-off tagged as it comes last. |
