# Anthropic Just Revealed The Biggest Flaw In Your Claude Code Workflow

AI LABS · long form · `A7DCx2ZTEWg` · [link](https://www.youtube.com/watch?v=A7DCx2ZTEWg)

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
| 203 | 1 | 8 | 0 | 7 | 2 | 17 | 37 | 7 | 11 | 135 | 1.28 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: calm teacher 93, matter-of-fact 58, confident 41, sincere 6, curious 2, empathetic 2, humble 1
- Viewer feelings (hypothesis): informed 128, curious 18, relieved 17, wanting 10, validated 9, surprised 6, anxious or FOMO 6, called out 3, impressed 3, motivated 2, hopeful 1
- Moves: Continue 142, Pivot 15, Callback 12, Escalate 8, Disagree 8, Reverse 7, Answer 5, Judge 4, Start 1, Agree 1
- Functions: Solution 67, Teach 36, Problem 24, Setup 15, Payoff 13, Claim 12, Proof 12, CTA 7, Hook 4, Connect 4, Stakes 3, Contrast 2, Re-hook 2, Viewer voice 2

## Hook

- "Lydia Hallie from Anthropic's Claude code team says the way you've been using Claude code is wrong and it's actually holding it back, and the fix is a simple change," (00:00): Hook:contrarian; devices: named person or brand, open loop; creator confident, viewer likely called out (intensity 3)
- "but it's the opposite of what most people are doing right now." (00:00): Hook:contrarian; devices: open loop; creator confident, viewer likely curious (intensity 3)
- "They also give five questions that tell you if your setup is ready." (00:16): Hook:number promise; devices: specific number, direct you; creator confident, viewer likely curious (intensity 2)
- "And in this video, we're going to go through each part of it, the prompt behind it, and how to set it up so your agent gives you the work just the way you want." (00:30): Hook:outcome promise; devices: direct you; creator confident, viewer likely hopeful (intensity 2)

## Emotion curve (viewer feeling and intensity)

| Part of video | Starts | Main viewer feelings (lines) | Mean intensity |
|---|---|---|---|
| 0-10% | 00:00 | informed (9), curious (4) | 1.70 |
| 10-20% | 01:45 | informed (15), curious (1) | 1.25 |
| 20-30% | 03:18 | informed (14), curious (3) | 1.30 |
| 30-40% | 04:37 | informed (16), relieved (2) | 1.19 |
| 40-50% | 06:14 | informed (12), relieved (3) | 1.30 |
| 50-60% | 07:36 | informed (12), anxious or FOMO (3) | 1.35 |
| 60-70% | 08:58 | informed (14), validated (2) | 1.10 |
| 70-80% | 10:32 | informed (12), curious (3) | 1.15 |
| 80-90% | 12:06 | informed (12), curious (2) | 1.25 |
| 90-100% | 13:40 | informed (12), relieved (4) | 1.19 |

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | Lydia Hallie from Anthropic's Claude code team says the way you've been using Claude code is wrong and it's actually holding it back, and the fix is a simple change, | Start | Hook:contrarian | named person or brand, open loop | confident | called out | 3 | the way you've been using Claude code is wrong |  |
| 2 | 00:00 | but it's the opposite of what most people are doing right now. | Escalate:sharper claim | Hook:contrarian | open loop | confident | curious | 3 | the opposite of what most people are doing |  |
| 3 | 00:08 | So Anthropic put out a guide that goes through every part of it, and they shared the exact prompts for each part. | Continue:add | Setup:context | named person or brand | matter-of-fact | curious | 2 | shared the exact prompts for each part |  |
| 4 | 00:16 | They also give five questions that tell you if your setup is ready. | Continue:add | Hook:number promise | specific number, direct you | confident | curious | 2 | five questions that tell you if your setup is ready |  |
| 5 | 00:16 | If you're new here, we're AutoMeta, and this is our channel, AI Labs. | Pivot:new topic | Connect:greeting or series intro | named person or brand | sincere | informed | 1 | If you're new here, we're AutoMeta |  |
| 6 | 00:24 | We work with AI agents on both our own products and on our clients as well, and this channel is where we share what actually holds up. | Continue:add | Setup:credential | - | confident | informed | 1 | share what actually holds up |  |
| 7 | 00:30 | And in this video, we're going to go through each part of it, the prompt behind it, and how to set it up so your agent gives you the work just the way you want. | Pivot:back to main topic | Hook:outcome promise | direct you | confident | hopeful | 2 | gives you the work just the way you want |  |
| 8 | 00:38 | And one thing before we begin, even though we show everything in Claude code, the same ideas work with other agents too. | Continue:add | Setup:context | - | matter-of-fact | relieved | 1 | the same ideas work with other agents too |  |
| 9 | 00:44 | So before we get to what they say, why would Anthropic want you to change your way of using agents that's been doing just fine all this time? | Pivot:zoom out | Setup:rhetorical question | unanswered question, named person or brand | curious | curious | 2 | why would Anthropic want you to change |  |
| 10 | 00:51 | When you worked with older models, you had to keep telling the agent what to do because they weren't good enough to handle big tasks. | Answer:answers own question | Setup:context | - | calm teacher | informed | 1 | you had to keep telling the agent what to do |  |
| 11 | 00:58 | That was the right way back then because models couldn't figure out each step on their own, so they needed you to guide them. | Continue:explain | Setup:context | - | calm teacher | informed | 1 | That was the right way back then |  |
| 12 | 01:04 | But that's not the case anymore. | Reverse:twist | Contrast:old way vs new way | short punch line after a long one | confident | surprised | 2 | that's not the case anymore |  |
| 13 | 01:04 | Models are now much better at handling longer tasks, and they don't need you to walk them through every step. | Continue:explain | Claim:assertion | - | confident | informed | 1 | they don't need you to walk them through |  |
| 14 | 01:11 | That's why Anthropic says the best way to work with them has moved from your prompt to your setup. | Continue:explain | Contrast:old way vs new way | named person or brand | confident | informed | 2 | moved from your prompt to your setup |  |
| 15 | 01:15 | The idea is that every job you stop doing yourself has to be done by something else. | Continue:explain | Claim:rule | - | calm teacher | informed | 1 | has to be done by something else |  |
| 16 | 01:20 | That's either the model, which leads the work based on what you mean, the agent, which decides which steps are allowed and which aren't, or the computer it runs on. | Continue:explain | Claim:assertion | rule of three or repetition | calm teacher | informed | 1 | or the computer it runs on |  |
| 17 | 01:28 | So you need to change the way you work with agents because you're holding back a model that could do so much more. | Judge:verdict | Stakes:cost of not acting | direct you | confident | called out | 2 | you're holding back a model |  |
| 18 | 01:33 | But there are still steps you need to take to make sure it does what you want, and the first one you need to take is deciding the finish line. | Pivot:zoom in | Teach:step | list counter | calm teacher | informed | 2 | the first one ... deciding the finish line |  |
| 19 | 01:39 | It comes first because of the biggest problem with agents, which is that they hand you work they think is finished, | Continue:explain | Problem:pain | superlative | matter-of-fact | validated | 2 | hand you work they think is finished |  |
| 20 | 01:39 | but it isn't actually. | Reverse:twist | Problem:pain | short punch line after a long one | matter-of-fact | validated | 2 | but it isn't actually |  |
| 21 | 01:45 | So why does that keep happening? | Continue:explain | Setup:rhetorical question | unanswered question | curious | curious | 1 | why does that keep happening |  |
| 22 | 01:45 | It's because the agent has no idea what you mean by done, so it decides on its own when it's finished. | Answer:answers own question | Problem:obstacle | - | calm teacher | informed | 1 | the agent has no idea what you mean by done |  |
| 23 | 01:52 | Lydia tested a task by giving it to an agent three times, and each time it came back with a different result, and the agent thought all of were right. | Continue:example-of | Proof:example | named person or brand, specific number | matter-of-fact | surprised | 2 | each time it came back with a different result |  |
| 24 | 02:00 | That's why Boris Cherny, who made Claude code, says the most important thing is giving the model a way to check its own work. | Continue:explain | Proof:authority or quote | named person or brand, superlative | confident | informed | 2 | giving the model a way to check its own work |  |
| 25 | 02:06 | He says that makes the result two to three times better, | Escalate:bigger number | Proof:number | specific number | confident | impressed | 2 | two to three times better |  |
| 26 | 02:06 | but done has to be something the model can check, and it has to be set before the work starts. | Continue:explain | Claim:rule | - | calm teacher | informed | 1 | set before the work starts |  |
| 27 | 02:13 | The easiest place to set it is your prompt. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | The easiest place to set it is your prompt |  |
| 28 | 02:13 | Lydia says to tell the model what done looks like and ask it for proof since you weren't watching it work the whole time. | Continue:explain | Teach:tip | named person or brand | calm teacher | informed | 1 | tell the model what done looks like |  |
| 29 | 02:22 | But a model can skip a line in a prompt, so done needs to be written down somewhere it stays. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | a model can skip a line in a prompt |  |
| 30 | 02:27 | Lydia shares a prompt for exactly that, and you can use it on your own project too. | Continue:add | Solution:reveal | named person or brand, direct you | confident | wanting | 2 | you can use it on your own project too |  |
| 31 | 02:31 | It starts by having the agent write tests before it changes anything. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | write tests before it changes anything |  |
| 32 | 02:35 | Writing them first means the agent decides what done means at the start, and it can't change that later. | Continue:explain | Solution:benefit | - | calm teacher | informed | 1 | it can't change that later |  |
| 33 | 02:40 | Then it tells the agent to look for things that could look fine but still be wrong. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | could look fine but still be wrong |  |
| 34 | 02:44 | That points the tests at real mistakes. | Continue:explain | Solution:benefit | short punch line after a long one | calm teacher | informed | 1 | points the tests at real mistakes |  |
| 35 | 02:44 | It also asks for tests that use the app the way a person would, because that's where you see the problems people would run into. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | use the app the way a person would |  |
| 36 | 02:53 | Next, it tells the model every test will be checked and asks it to keep the list short. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | every test will be checked |  |
| 37 | 02:57 | Knowing its work will be checked makes it more careful, and a short list keeps the tests on track. | Continue:explain | Solution:benefit | - | calm teacher | informed | 1 | makes it more careful |  |
| 38 | 03:03 | The key line asks it to show which tests failed today and why, and then stop. | Continue:add | Solution:feature | - | calm teacher | informed | 2 | show which tests failed today and why, and then stop |  |
| 39 | 03:07 | A test that already passes isn't testing anything, and the stop means the model builds nothing until you've gone through them. | Continue:explain | Solution:benefit | - | calm teacher | informed | 1 | A test that already passes isn't testing anything |  |
| 40 | 03:13 | So before anything gets built, you've said yes to a short list of checks that spell out what done means. | Callback:recap | Payoff:conclusion | - | confident | relieved | 1 | spell out what done means |  |
| 41 | 03:18 | But agents have a habit that can turn into a bigger problem. | Escalate:raise stakes | Problem:obstacle | open loop | matter-of-fact | curious | 2 | a habit that can turn into a bigger problem |  |
| 42 | 03:18 | Your agent can change any file in your project, so Lydia says that it can also change the tests to make its own work easier. | Answer:delivers a promise | Problem:mistake | named person or brand, direct you | matter-of-fact | anxious or FOMO | 2 | change the tests to make its own work easier |  |
| 43 | 03:26 | Once you're happy with the tests, you need to lock them so the agent can't do that. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | lock them so the agent can't do that |  |
| 44 | 03:32 | Lydia's fix is to commit the tests to Git first, which saves that exact copy of them. | Continue:explain | Teach:tip | named person or brand | calm teacher | informed | 1 | commit the tests to Git first |  |
| 45 | 03:36 | You can also ask your agent to add an edit rule that stops it from changing your tests folder. | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | add an edit rule |  |
| 46 | 03:41 | So now the agent knows exactly what done means, and it can't change that just to make its own work easier. | Callback:recap | Payoff:conclusion | - | confident | relieved | 1 | it can't change that just to make its own work easier |  |
| 47 | 03:47 | But before we move to the next step, it would be great if you subscribe to the channel and hit the hype button. | Pivot:to CTA | CTA:subscribe | direct you | sincere | informed | 1 | subscribe to the channel and hit the hype button | Two CTAs: subscribe, then the hype button, which has no sub-tag of its own. |
| 48 | 03:53 | This small gesture of support goes a long way for us. | Continue:explain | Connect:gratitude | - | humble | informed | 1 | goes a long way for us |  |
| 49 | 03:53 | The tests are locked, | Pivot:back to main topic | Setup:context | - | matter-of-fact | informed | 1 | The tests are locked |  |
| 50 | 03:53 | but they only check what they were written to check. | Reverse:twist | Problem:obstacle | - | matter-of-fact | curious | 2 | they only check what they were written to check |  |
| 51 | 03:59 | Passing the tests doesn't mean something works the way you wanted. | Continue:explain | Claim:assertion | - | confident | informed | 2 | Passing the tests doesn't mean something works |  |
| 52 | 03:59 | The only way to know is to open the app and try it the way a real person would. | Continue:explain | Claim:rule | - | confident | informed | 1 | The only way to know is to open the app |  |
| 53 | 04:06 | And the agent can do that too. | Continue:add | Solution:reveal | short punch line after a long one | confident | curious | 2 | the agent can do that too |  |
| 54 | 04:06 | Claude Code's verify command does this with no setup. | Continue:explain | Solution:feature | named person or brand | matter-of-fact | informed | 1 | verify command does this with no setup |  |
| 55 | 04:11 | After a change, it starts the app and goes through what changed, | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | starts the app and goes through what changed |  |
| 56 | 04:11 | but you'd have to remember to run it every time. | Disagree:correct | Problem:obstacle | direct you | matter-of-fact | informed | 1 | you'd have to remember to run it every time |  |
| 57 | 04:16 | So Lydia shares a prompt that makes the check stay. | Continue:add | Solution:reveal | named person or brand | confident | wanting | 2 | a prompt that makes the check stay |  |
| 58 | 04:16 | The prompt has the agent write a Claude code skill that saves the steps for using your project like a person would, from starting it up to adding test data. | Continue:explain | Solution:how it works | named person or brand | calm teacher | informed | 1 | saves the steps for using your project |  |
| 59 | 04:25 | For every change, the agent tries the part that changed and something that should fail and then shows you what happened. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | something that should fail |  |
| 60 | 04:32 | It also tries those steps in a fresh copy first and fixes any that don't work. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | fixes any that don't work |  |
| 61 | 04:37 | Once that skill is saved, your agent reminds the model to run it before every commit, so it comes back with proof instead of just saying it's done. | Continue:explain | Solution:benefit | - | confident | relieved | 2 | comes back with proof instead of just saying it's done |  |
| 62 | 04:44 | But that's only a reminder and the model still decides for itself when it's finished. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | that's only a reminder |  |
| 63 | 04:48 | Telling it not to stop doesn't fix that because Lydia says a prompt doesn't make sure a model will follow it. | Continue:explain | Proof:authority or quote | named person or brand | matter-of-fact | informed | 1 | a prompt doesn't make sure a model will follow it |  |
| 64 | 04:54 | Lydia points to Claude Code's goal command instead. | Continue:add | Solution:reveal | named person or brand | confident | curious | 2 | Claude Code's goal command instead |  |
| 65 | 04:54 | You just need to type it with what finished looks like. | Continue:explain | Teach:step | direct you | calm teacher | informed | 1 | type it with what finished looks like |  |
| 66 | 04:59 | After every turn, a second model checks whether that's true or not, so the agent keeps going until it really is. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | keeps going until it really is |  |
| 67 | 05:05 | But for checks that make sure the agent doesn't slack off, you need something even stricter. | Escalate:raise stakes | Re-hook:tease ahead | open loop | confident | curious | 2 | you need something even stricter |  |
| 68 | 05:10 | The goal command still isn't enough because a model can get it wrong. | Continue:explain | Problem:obstacle | - | matter-of-fact | informed | 1 | a model can get it wrong |  |
| 69 | 05:14 | To make sure the agent doesn't stop early, Claude Code has hooks. | Answer:delivers a promise | Solution:reveal | named person or brand | confident | informed | 2 | Claude Code has hooks |  |
| 70 | 05:17 | They run by themselves at set moments, so the agent doesn't have to remember to check anything. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | run by themselves at set moments |  |
| 71 | 05:22 | The one you need here is a stop hook. | Continue:explain | Solution:feature | - | calm teacher | informed | 1 | The one you need here is a stop hook |  |
| 72 | 05:22 | It runs your checks every time the agent tries to finish and sends it back with whatever failed. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | sends it back with whatever failed |  |
| 73 | 05:29 | But a check that can never pass would keep the agent trying again and again, and that's why Lydia's hook gives up after three tries. | Continue:explain | Solution:feature | named person or brand, specific number | calm teacher | informed | 1 | gives up after three tries |  |
| 74 | 05:36 | So your checks decide when the agent is done and it can't go around in circles forever. | Callback:recap | Payoff:conclusion | - | confident | relieved | 1 | can't go around in circles forever |  |
| 75 | 05:40 | To set it up, Lydia's short prompt puts all your checks into one command for the hook to run. | Continue:add | Teach:step | named person or brand | calm teacher | informed | 1 | puts all your checks into one command |  |
| 76 | 05:45 | Her tip is to break one test on purpose and watch the hook send the agent back. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | break one test on purpose |  |
| 77 | 05:49 | Even with all that, your checks only catch what you wrote them for, and the agent that did the work thinks it got it right. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | only catch what you wrote them for |  |
| 78 | 05:55 | So a fresh chat should look over every change and other agents should double check each bug it finds. | Continue:explain | Teach:tip | - | calm teacher | informed | 1 | a fresh chat should look over every change |  |
| 79 | 06:01 | You can set up your own checking agents the same way with Lydia's prompt. | Continue:add | Solution:reveal | named person or brand, direct you | confident | wanting | 1 | the same way with Lydia's prompt |  |
| 80 | 06:04 | It hands the changes to a subagent that hasn't seen the work, and a second subagent checks what the first one finds. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | a subagent that hasn't seen the work |  |
| 81 | 06:10 | Then the main agent fixes the real problems since it knows the work best. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | since it knows the work best |  |
| 82 | 06:14 | The key line says one round is enough because one of her team's changes went through more than 50 rounds of tiny style fixes overnight. | Continue:explain | Proof:example | specific number | matter-of-fact | surprised | 2 | more than 50 rounds of tiny style fixes overnight |  |
| 83 | 06:21 | So this way, an agent can't call a job done until it really is. | Callback:recap | Payoff:conclusion | - | confident | relieved | 2 | can't call a job done until it really is |  |
| 84 | 06:25 | Now, bad work can't get through anymore, | Callback:recap | Setup:context | - | confident | informed | 1 | bad work can't get through anymore |  |
| 85 | 06:25 | but some mistakes do their damage the moment they happen. | Reverse:twist | Problem:pain | - | matter-of-fact | anxious or FOMO | 2 | do their damage the moment they happen |  |
| 86 | 06:30 | Most aren't like that since you can undo them by asking the agent or with the rewind command, | Agree:concede | Setup:context | - | calm teacher | relieved | 1 | you can undo them |  |
| 87 | 06:30 | but some can't be undone at all, like deleting your data or leaking a password. | Escalate:raise stakes | Problem:pain | - | matter-of-fact | anxious or FOMO | 2 | deleting your data or leaking a password |  |
| 88 | 06:38 | You could warn the agent in your prompt not to make changes like these until you've said yes, | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | You could warn the agent in your prompt |  |
| 89 | 06:38 | but that warning can get lost in a long chat. | Disagree:rebut | Problem:obstacle | - | matter-of-fact | informed | 1 | that warning can get lost in a long chat |  |
| 90 | 06:45 | So for the rules that cost a lot, Lydia's test is whether you can undo something if the agent gets it wrong once. | Continue:add | Teach:tip | named person or brand | calm teacher | informed | 1 | whether you can undo something |  |
| 91 | 06:51 | If you can't, it needs a hard block and not just an instruction. | Continue:explain | Claim:rule | - | confident | informed | 2 | a hard block and not just an instruction |  |
| 92 | 06:51 | That's because an instruction can still be ignored or forgotten, and a block is the only way to be sure the agent never does it. | Continue:explain | Claim:assertion | - | confident | informed | 1 | a block is the only way to be sure |  |
| 93 | 06:59 | Lydia shares a prompt for that. | Continue:add | Solution:reveal | named person or brand | matter-of-fact | wanting | 1 | Lydia shares a prompt for that |  |
| 94 | 07:03 | It asks the model to list everything in your project that can't be undone. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | everything in your project that can't be undone |  |
| 95 | 07:07 | Then it asks for a block for each one. | Continue:add | Solution:how it works | short punch line after a long one | calm teacher | informed | 1 | a block for each one |  |
| 96 | 07:07 | Its key line asks which other ways of doing that same thing the block wouldn't catch because a block only matches the exact words. | Continue:add | Solution:feature | - | calm teacher | informed | 1 | which other ways ... the block wouldn't catch |  |
| 97 | 07:15 | It also tells the model not to run any of them and to only give you the list. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | only give you the list |  |
| 98 | 07:20 | So you get everything that can't be undone, a block for each one and the gaps without the agent changing anything. | Callback:recap | Payoff:conclusion | rule of three or repetition | confident | relieved | 1 | a block for each one and the gaps |  |
| 99 | 07:26 | Then you can set up the blocks it gives you. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | set up the blocks it gives you |  |
| 100 | 07:26 | But before we move forward, let's have a word from our sponsor, Unstoppable Code. | Pivot:to offer or sponsor | Solution:sponsor read | named person or brand | matter-of-fact | informed | 1 | a word from our sponsor, Unstoppable Code |  |
| 101 | 07:32 | Most AI coding tools ask you to trust a black box with your whole codebase. | Continue:explain | Problem:status quo | - | matter-of-fact | validated | 2 | trust a black box with your whole codebase |  |
| 102 | 07:36 | You can't see what's actually running your agents and you can't change it if you don't like how it works. | Continue:explain | Problem:pain | direct you | matter-of-fact | validated | 2 | you can't change it if you don't like |  |
| 103 | 07:41 | Unstoppable Code has now open sourced the entire app under the MIT license. | Continue:add | Solution:reveal | named person or brand | confident | wanting | 2 | open sourced the entire app under the MIT license |  |
| 104 | 07:46 | The full repo is GitHub synced every night with automatic releases, so you can read it, fork it, and run it yourself. | Continue:explain | Solution:feature | rule of three or repetition | matter-of-fact | informed | 1 | read it, fork it, and run it yourself |  |
| 105 | 07:53 | Go and give it a star while you're there. | Pivot:to CTA | CTA:soft CTA | direct you | matter-of-fact | informed | 1 | give it a star | Sponsor CTA (star the repo). |
| 106 | 07:53 | Then we opened the desktop app on our Mac and gave it two tasks on the same project, one for Claude and one for Codex. | Continue:example-of | Proof:demo | named person or brand | matter-of-fact | informed | 1 | one for Claude and one for Codex |  |
| 107 | 08:01 | Each task got its own git work tree so they couldn't collide and we didn't have to re-explain our codebase to each one. | Continue:explain | Proof:demo | - | matter-of-fact | informed | 1 | its own git work tree so they couldn't collide |  |
| 108 | 08:08 | Before anything ran, it showed us the plan, and nothing landed until we approved it. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | nothing landed until we approved it |  |
| 109 | 08:12 | It's free to use with no card needed, so trying it costs you 5 minutes. | Continue:add | Solution:price or free or access | specific number | confident | wanting | 2 | free to use with no card needed |  |
| 110 | 08:17 | Download the desktop app or grab the repo. | Pivot:to CTA | CTA:link | direct you | matter-of-fact | informed | 1 | Download the desktop app or grab the repo |  |
| 111a | 08:17 | Both links are in the description. | Continue:add | CTA:link | - | matter-of-fact | informed | 1 | Both links are in the description |  |
| 111b | 08:17 | Now, before you leave the agent running on its own, Anthropic gives a list of five questions to ask first. | Callback:returns to the hook | Teach:framework name | named person or brand, specific number | calm teacher | curious | 2 | a list of five questions to ask first | Split: input line 111 holds the sponsor link line and the return to the main topic. |
| 112 | 08:27 | The first one is whether the agent knows what done looks like. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | The first one is whether the agent knows |  |
| 113 | 08:27 | The second is whether it can check its own work. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | The second is whether it can check |  |
| 114 | 08:32 | The third is what the agent is allowed to use. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | The third is what the agent is allowed to use |  |
| 115 | 08:32 | Because nobody's watching, it can reach anything you didn't block off. | Continue:explain | Stakes:fear | - | matter-of-fact | anxious or FOMO | 2 | it can reach anything you didn't block off |  |
| 116 | 08:38 | That includes anything private that could do damage in the wrong hands. | Escalate:raise stakes | Stakes:fear | - | matter-of-fact | anxious or FOMO | 2 | could do damage in the wrong hands |  |
| 117 | 08:41 | Your app's keys are one example because, as Lydia puts it, an agent can use them for anything they allow. | Continue:example-of | Proof:authority or quote | named person or brand | matter-of-fact | informed | 1 | an agent can use them for anything they allow |  |
| 118 | 08:47 | The fourth is what stops the agent, since a run that gets stuck can keep going until it's used up your plan. | Continue:add | Teach:step | list counter | calm teacher | anxious or FOMO | 2 | keep going until it's used up your plan |  |
| 119 | 08:52 | And the last is who says yes to the result, because something has to stand between the agent's work and your live app. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | who says yes to the result |  |
| 120 | 08:58 | If you can answer all five, you can leave it running. | Continue:explain | Payoff:conclusion | - | confident | relieved | 1 | you can leave it running |  |
| 121 | 08:58 | The first four are already covered by your tests, your checks, your blocks, and the three try limit. | Callback:recap | Payoff:conclusion | rule of three or repetition | confident | validated | 1 | your tests, your checks, your blocks |  |
| 122 | 09:06 | That leaves who says yes, and that's you. | Continue:add | Payoff:reveal | direct you, short punch line after a long one | confident | validated | 2 | that's you |  |
| 123 | 09:06 | Lydia's advice from there is to give the agent bigger jobs and let it run. | Continue:add | Teach:tip | named person or brand | calm teacher | motivated | 1 | give the agent bigger jobs and let it run |  |
| 124 | 09:12 | But when you hand the agent a bigger job and walk away, you won't be there to answer anything it gets stuck on. | Disagree:correct | Problem:obstacle | direct you | matter-of-fact | informed | 1 | you won't be there to answer |  |
| 125 | 09:18 | So Lydia shares a prompt for exactly this. | Continue:add | Solution:reveal | named person or brand | matter-of-fact | wanting | 1 | a prompt for exactly this |  |
| 126 | 09:18 | The prompt starts with what needs to happen, why, and what it shouldn't touch, because knowing why helps the model make good choices. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | knowing why helps the model make good choices |  |
| 127 | 09:26 | Then it says the model is done when every check passes, not when it thinks so. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | done when every check passes, not when it thinks so |  |
| 128 | 09:31 | Its key line tells it to solve the real problem and not just the cases the tests cover. | Continue:add | Solution:feature | - | calm teacher | informed | 1 | solve the real problem |  |
| 129 | 09:36 | Since you won't be around, the agent can make the small choices itself so it doesn't sit there waiting. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | make the small choices itself |  |
| 130 | 09:41 | It also commits to Git as it goes, so every commit is a point you can go back to. | Continue:add | Solution:feature | - | calm teacher | informed | 1 | every commit is a point you can go back to |  |
| 131 | 09:46 | And if it gets stuck, it tells you what's stopping it instead of trying to get around it. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | tells you what's stopping it |  |
| 132 | 09:50 | So when you come back, it's written you a report that explains everything since you weren't there to see it. | Continue:add | Solution:benefit | direct you | calm teacher | relieved | 1 | it's written you a report |  |
| 133 | 09:55 | It shows how the agent tested the work and what it chose, along with what could go wrong and how to undo it. | Continue:explain | Solution:feature | - | calm teacher | informed | 1 | what could go wrong and how to undo it |  |
| 134 | 10:00 | The prompt's last line leaves the merge to you. | Continue:add | Solution:feature | - | calm teacher | informed | 1 | leaves the merge to you |  |
| 135 | 10:00 | That's where the work goes into your main project, and it's the one step you can't take back. | Continue:explain | Setup:definition | - | calm teacher | informed | 1 | the one step you can't take back |  |
| 136 | 10:07 | That works for one job, | Judge:verdict | Claim:assertion | - | matter-of-fact | informed | 1 | That works for one job |  |
| 137 | 10:07 | but some jobs are too big for chat. | Reverse:twist | Problem:obstacle | short punch line after a long one | matter-of-fact | curious | 2 | some jobs are too big for chat |  |
| 138 | 10:10 | For those, Lydia's team has a main chat split up the work and start a new agent for each part, so you talk to one chat instead of eight. | Continue:explain | Solution:how it works | named person or brand, specific number | calm teacher | informed | 1 | talk to one chat instead of eight |  |
| 139 | 10:18 | Lydia suggests a model that's good at judging, like fable for the lead, and one that's good at doing the work, like opus for the other agents. | Continue:add | Teach:tip | named person or brand | calm teacher | informed | 1 | like fable for the lead |  |
| 140 | 10:25 | But every agent works in the same project folder, so the lead has to be told how to split the work or two agents end up changing the same thing. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | two agents end up changing the same thing |  |
| 141 | 10:32 | Lydia shares two prompts that do this. | Continue:add | Solution:reveal | named person or brand, specific number | matter-of-fact | wanting | 1 | Lydia shares two prompts |  |
| 142 | 10:32 | The first one is a single line with the goal and the reason for it, what done means as a check, and what's off limits. | Continue:explain | Solution:how it works | list counter, rule of three or repetition | calm teacher | informed | 1 | The first one is a single line |  |
| 143 | 10:40 | The lead is told to remember that line for later. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | remember that line for later |  |
| 144 | 10:40 | The second prompt makes a plan first and gives each task its reason and its own check. | Continue:add | Solution:how it works | list counter | calm teacher | informed | 1 | The second prompt makes a plan first |  |
| 145 | 10:48 | The lead says how it would split the work and waits for you to say go. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | waits for you to say go |  |
| 146 | 10:52 | Then it runs three tasks at a time at most, and never two that change the same files. | Continue:add | Solution:feature | specific number | calm teacher | informed | 1 | three tasks at a time at most |  |
| 147 | 10:56 | Its key line says if an agent comes back without the result of its check, the lead sends it back. | Continue:add | Solution:feature | - | calm teacher | informed | 1 | the lead sends it back |  |
| 148 | 11:02 | So now even a job that's too big for one chat can run without you. | Callback:recap | Payoff:conclusion | - | confident | impressed | 2 | even a job that's too big for one chat |  |
| 149 | 11:05 | With that much happening without you, the instructions your agent reads are worth a second look. | Pivot:new topic | Setup:context | - | matter-of-fact | curious | 1 | worth a second look |  |
| 150 | 11:10 | They live in your agent's instructions file, like Claude. md in Claude code, and it reads that file every time it starts. | Continue:explain | Setup:definition | named person or brand | calm teacher | informed | 1 | it reads that file every time it starts |  |
| 151 | 11:18 | Anthropic says the instructions in it are now holding the model back. | Continue:add | Claim:assertion | named person or brand | confident | surprised | 2 | now holding the model back |  |
| 152 | 11:21 | Lydia shows how instructions hold a model back with a rule in capitals telling it to always use one helper for logging people in. | Continue:example-of | Proof:example | named person or brand | matter-of-fact | curious | 1 | a rule in capitals |  |
| 153 | 11:29 | Today's models take that so seriously that they use the helper everywhere, even where it isn't needed. | Continue:explain | Proof:example | - | matter-of-fact | surprised | 2 | use the helper everywhere, even where it isn't needed |  |
| 154 | 11:34 | That's why rules in capitals should become normal sentences. | Judge:verdict | Teach:tip | - | calm teacher | informed | 1 | rules in capitals should become normal sentences |  |
| 155 | 11:34 | Notes about your folders can go too, since the agent looks through your project anyway. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | Notes about your folders can go too |  |
| 156 | 11:42 | Steps you repeat fit better in a skill, and fixes for older models aren't needed. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | fixes for older models aren't needed |  |
| 157 | 11:47 | One line worth adding asks the agent to tell you whenever something surprises it, and that shows you where your project confuses it. | Continue:add | Teach:tip | - | calm teacher | curious | 1 | tell you whenever something surprises it |  |
| 158 | 11:54 | Everything else should be what the agent can't find out for itself with a reason for each rule. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | what the agent can't find out for itself |  |
| 159 | 11:59 | You don't have to find the lines to cut yourself. | Continue:add | Viewer voice:permission | direct you | empathetic | relieved | 1 | You don't have to find the lines to cut |  |
| 160 | 11:59 | Claude code's doctor prompt audit command finds the ones to cut, and it doesn't change anything until you say so. | Continue:explain | Solution:feature | named person or brand | matter-of-fact | relieved | 1 | doesn't change anything until you say so |  |
| 161 | 12:06 | It's worth running again on every new model, | Continue:add | Teach:tip | - | calm teacher | informed | 1 | worth running again on every new model |  |
| 162 | 12:06 | but some rules really can never be broken. | Pivot:new topic | Claim:assertion | open loop | matter-of-fact | curious | 2 | some rules really can never be broken |  |
| 163 | 12:11 | And Lydia says a never or an in your instructions file is still up to the model. | Continue:explain | Problem:obstacle | named person or brand | matter-of-fact | surprised | 2 | still up to the model | Caption looks garbled ("a never or an"), probably "a never or an always". |
| 164 | 12:15 | So she shares a prompt that turns those rules into real blocks. | Continue:add | Solution:reveal | named person or brand | confident | wanting | 1 | turns those rules into real blocks |  |
| 165 | 12:15 | The prompt finds every never, always, must, and don't. | Continue:explain | Solution:how it works | rule of three or repetition | calm teacher | informed | 1 | every never, always, must, and don't |  |
| 166 | 12:22 | Then it sorts each rule into a block, a hook, or an instruction where the model has to use its own thinking. | Continue:add | Solution:how it works | rule of three or repetition | calm teacher | informed | 1 | a block, a hook, or an instruction |  |
| 167 | 12:28 | It also points out rules that only matter for one skill since a block works everywhere, and its key line keeps one plain sentence about each rule in your instructions file, too. | Continue:add | Solution:feature | - | calm teacher | informed | 1 | one plain sentence about each rule |  |
| 168 | 12:37 | So your hard rules become real blocks or stay instructions, and the ones that can't be broken no longer depend on the agent remembering them. | Callback:recap | Payoff:conclusion | - | confident | relieved | 1 | no longer depend on the agent remembering them |  |
| 169 | 12:45 | Now the agent should be able to keep going on its own, | Callback:recap | Setup:context | - | matter-of-fact | informed | 1 | keep going on its own |  |
| 170 | 12:45 | but it still stops and waits for you to say yes. | Reverse:twist | Problem:pain | - | matter-of-fact | validated | 2 | it still stops and waits for you to say yes |  |
| 171 | 12:50 | And that comes down to how auto mode works. | Continue:explain | Setup:context | open loop | matter-of-fact | curious | 1 | how auto mode works |  |
| 172 | 12:50 | Auto mode is on from the start now, and it lets the agent keep working while a second model checks anything risky. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | a second model checks anything risky |  |
| 173 | 12:58 | Lydia says it's way better than people at catching dangerous actions, even though it doesn't catch every single one. | Continue:add | Proof:authority or quote | named person or brand | matter-of-fact | impressed | 2 | way better than people at catching dangerous actions | Praise plus caveat ("doesn't catch every single one"); both are Lydia's quote, so tagged as authority. |
| 174 | 13:04 | But at the start, auto mode only trusts the project folder you're in. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | only trusts the project folder you're in |  |
| 175 | 13:07 | If it blocks something three times in a row, it asks you instead, and you're back to saying yes to every step by hand. | Escalate:raise stakes | Problem:pain | specific number | matter-of-fact | validated | 2 | back to saying yes to every step by hand |  |
| 176 | 13:14 | So auto mode keeps pulling you back in because it doesn't know what you trust, and you have to tell it. | Continue:explain | Claim:assertion | direct you | calm teacher | informed | 1 | you have to tell it |  |
| 177 | 13:19 | You can tell it in plain English with four lists, like in Lydia's example. | Continue:add | Teach:framework name | named person or brand, specific number | calm teacher | informed | 1 | in plain English with four lists |  |
| 178 | 13:22 | The first is what you trust, like her company's account on GitHub. | Continue:add | Teach:step | list counter, named person or brand | calm teacher | informed | 1 | The first is what you trust |  |
| 179 | 13:22 | The second is what's fine to do, like putting the app on a test site that resets every night. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | The second is what's fine to do |  |
| 180 | 13:31 | The third is what to block unless you ask, like putting the app on the live site. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | The third is what to block unless you ask |  |
| 181 | 13:34 | And the last is what to block even if you ask, like sending your project to outside checking services. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | what to block even if you ask |  |
| 182 | 13:40 | You don't have to write these lists by hand because the auto mode setup command writes a first version from your project. | Continue:add | Solution:feature | direct you | matter-of-fact | relieved | 1 | You don't have to write these lists by hand |  |
| 183 | 13:45 | You just need to read it before you say yes since the lists count for every project on your computer. | Continue:add | Teach:warning | direct you | calm teacher | informed | 1 | the lists count for every project on your computer |  |
| 184 | 13:51 | So auto mode now lets through what you have and blocks what you wouldn't. | Callback:recap | Payoff:conclusion | - | confident | relieved | 1 | blocks what you wouldn't |  |
| 185 | 13:54 | If it still blocks something that's fine, you can let the agent try it again from the permissions command. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | try it again from the permissions command |  |
| 186 | 13:59 | But there's one more way things get past auto mode without being checked. | Escalate:raise stakes | Re-hook:tease ahead | open loop | matter-of-fact | curious | 2 | one more way things get past auto mode |  |
| 187 | 14:03 | Every time you clicked yes and don't ask again, Claude Code saved a rule that lets that action skip auto mode's check. | Answer:delivers a promise | Problem:mistake | named person or brand, direct you | matter-of-fact | called out | 2 | Every time you clicked yes and don't ask again |  |
| 188 | 14:09 | You can clear the ones you don't need in the permissions command, too. | Continue:add | Teach:tip | - | calm teacher | informed | 1 | clear the ones you don't need |  |
| 189 | 14:09 | Once those are gone, everything risky gets checked again, and auto mode only lets through what's safe or what you've told it you trust. | Continue:explain | Payoff:conclusion | - | confident | relieved | 1 | everything risky gets checked again |  |
| 190 | 14:18 | That's a lot of setup, | Judge:verdict | Viewer voice:empathy | - | empathetic | validated | 1 | That's a lot of setup |  |
| 191 | 14:18 | but Lydia's last prompt does it all for you. | Reverse:twist | Solution:reveal | named person or brand | confident | relieved | 2 | Lydia's last prompt does it all for you |  |
| 192 | 14:22 | It checks what you already have, then asks you one question at a time with its best guess. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | asks you one question at a time |  |
| 193 | 14:27 | After that, it fixes the riskiest gaps first and tells you what each change keeps you safe from. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | fixes the riskiest gaps first |  |
| 194 | 14:32 | One line says, a small setup you understand is better than a complete one. | Continue:add | Solution:feature | - | calm teacher | informed | 1 | a small setup you understand is better |  |
| 195 | 14:36 | And you can add a line telling it to set everything up for your own computer. | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | set everything up for your own computer |  |
| 196 | 14:40 | Her closing advice is to watch where your agent still gets stuck or needs you because that's the next thing to hand over to it. | Pivot:zoom out | Payoff:lesson | named person or brand | sincere | motivated | 2 | that's the next thing to hand over to it |  |
| 197 | 14:47 | Now, if you want the skills and other workflows that we build and show you in our videos, you can get them in AI Labs Pro, which is our community. | Pivot:to offer or sponsor | Solution:price or free or access | named person or brand | matter-of-fact | wanting | 1 | get them in AI Labs Pro |  |
| 198 | 14:54 | So if you've found value in what we do and want to support the channel, this is the best way to do it. | Continue:explain | CTA:soft CTA | superlative | sincere | informed | 1 | this is the best way to do it |  |
| 199 | 14:59 | The link's in the description. | Continue:add | CTA:link | - | matter-of-fact | informed | 1 | The link's in the description |  |
| 200 | 14:59 | That brings us to the end of this video. | Pivot:new topic | Connect:sign-off | - | matter-of-fact | informed | 1 | That brings us to the end of this video |  |
| 201 | 14:59 | If you'd like to support the channel and help us keep making videos like this, you can do so by using the super thanks button below. | Pivot:to CTA | CTA:soft CTA | direct you | sincere | informed | 1 | using the super thanks button below | Super Thanks (paid tip) has no own sub-tag; tagged soft CTA. |
| 202 | 15:07 | As always, thank you for watching and I'll see you in the next one. | Continue:add | Connect:sign-off | signature phrase or ritual | sincere | informed | 1 | thank you for watching and I'll see you in the next one |  |
