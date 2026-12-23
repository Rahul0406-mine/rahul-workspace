# Vercel Just Fixed Claude Code's Greatest Flaw

AI LABS · long form · `1mdFSbyKEB4` · [link](https://www.youtube.com/watch?v=1mdFSbyKEB4)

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
| 160 | 2 | 3 | 1 | 7 | 5 | 16 | 42 | 9 | 11 | 110 | 1.32 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: matter-of-fact 65, calm teacher 41, confident 37, sincere 10, empathetic 3, excited 1, frustrated 1, curious 1, skeptical 1
- Viewer feelings (hypothesis): informed 92, curious 17, impressed 13, surprised 9, relieved 8, validated 7, hopeful 6, wanting 5, called out 1, doubtful 1, motivated 1
- Moves: Continue 111, Pivot 16, Reverse 7, Escalate 7, Answer 6, Callback 3, Judge 3, Disagree 3, Agree 2, Start 1, Doubt 1
- Functions: Solution 38, Proof 30, Problem 22, Teach 19, Setup 18, Claim 9, Hook 5, CTA 5, Contrast 5, Connect 4, Payoff 3, Viewer voice 1, Re-hook 1

## Hook

- "but the way they do it right now is broken." (00:00): Hook:contrarian; creator confident, viewer likely curious (intensity 3)
- "It works completely differently from the built-in version, and that's exactly why it's so much better." (00:15): Hook:curiosity gap; devices: open loop; creator confident, viewer likely curious (intensity 2)
- "We tested the two against each other, and Agent Desktop used about 18% fewer tokens." (00:20): Hook:result first; devices: specific number; creator confident, viewer likely impressed (intensity 3)
- "But there's still one kind of check where the built-in version does a better job." (00:34): Hook:curiosity gap; devices: open loop; creator sincere, viewer likely curious (intensity 3)
- "And in this video, we're going to show you how Agent Desktop works, how to set it up, and how to use it to test your own app." (00:42): Hook:outcome promise; devices: tease of what's coming, rule of three or repetition; creator confident, viewer likely hopeful (intensity 2)

## Emotion curve (viewer feeling and intensity)

| Part of video | Starts | Main viewer feelings (lines) | Mean intensity |
|---|---|---|---|
| 0-10% | 00:00 | curious (5), informed (4) | 1.81 |
| 10-20% | 01:06 | informed (8), curious (3) | 1.44 |
| 20-30% | 02:25 | informed (6), relieved (4) | 1.25 |
| 30-40% | 03:48 | informed (9), curious (3) | 1.25 |
| 40-50% | 05:05 | informed (15), motivated (1) | 1.00 |
| 50-60% | 06:26 | informed (8), wanting (3) | 1.31 |
| 60-70% | 08:01 | informed (9), impressed (5) | 1.25 |
| 70-80% | 09:20 | informed (11), surprised (3) | 1.25 |
| 80-90% | 10:25 | informed (10), surprised (3) | 1.56 |
| 90-100% | 11:40 | informed (12), wanting (2) | 1.12 |

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | Agents can use the apps on your computer for you, | Start | Setup:context | direct you | matter-of-fact | curious | 2 | use the apps on your computer for you |  |
| 2 | 00:00 | but the way they do it right now is broken. | Reverse:twist | Hook:contrarian | - | confident | curious | 3 | the way they do it right now |  |
| 3 | 00:04 | They're really slow and they use up a lot of tokens. | Continue:explain | Problem:pain | - | confident | validated | 2 | really slow |  |
| 4 | 00:04 | That's why most people never get the most out of computer use. | Continue:explain | Problem:status quo | - | confident | called out | 2 | most people never get the most |  |
| 5 | 00:10 | So Vercel released a tool called Agent Desktop that fixes both of those problems. | Pivot:zoom in | Solution:reveal | named person or brand | excited | hopeful | 2 | fixes both of those problems |  |
| 6 | 00:15 | It works completely differently from the built-in version, and that's exactly why it's so much better. | Continue:add | Hook:curiosity gap | open loop | confident | curious | 2 | that's exactly why it's so much better |  |
| 7 | 00:20 | We tested the two against each other, and Agent Desktop used about 18% fewer tokens. | Continue:example-of | Hook:result first | specific number | confident | impressed | 3 | used about 18% fewer tokens | Result of their own test, given as proof of line 6 inside the hook window. |
| 8 | 00:25 | It also found more problems in our app than the built-in version did, and it has a feature that stops your agent from doing damage you can't undo, which the built-in version doesn't have. | Continue:add | Solution:feature | direct you | confident | impressed | 2 | stops your agent from doing damage | Line also holds a test result (found more problems); tagged the feature that comes last. |
| 9 | 00:34 | But there's still one kind of check where the built-in version does a better job. | Reverse:twist | Hook:curiosity gap | open loop | sincere | curious | 3 | where the built-in version does a better job |  |
| 10 | 00:37 | If this is your first time, we're a software company, and this is our channel, AI Labs. | Pivot:new topic | Connect:greeting or series intro | named person or brand | matter-of-fact | informed | 1 | this is our channel, AI Labs |  |
| 11 | 00:42 | And in this video, we're going to show you how Agent Desktop works, how to set it up, and how to use it to test your own app. | Pivot:back to main topic | Hook:outcome promise | tease of what's coming, rule of three or repetition | confident | hopeful | 2 | how to set it up |  |
| 12 | 00:48 | We're going to be using it in Claude Code, | Continue:add | Setup:context | named person or brand | matter-of-fact | informed | 1 | using it in Claude Code |  |
| 13 | 00:48 | but it works the same way in any other coding agent, so you can use it with whichever one you already have. | Continue:add | Solution:benefit | direct you | matter-of-fact | relieved | 1 | works the same way in any other |  |
| 14 | 00:55 | So to see why computer use is broken, you first need to know how it works. | Callback:returns to the hook | Setup:context | direct you | calm teacher | curious | 1 | to see why computer use is broken |  |
| 15 | 00:59 | Computer use basically lets an agent like Claude Code open the apps that you've installed on your system and use them the way you would. | Continue:explain | Setup:definition | named person or brand | calm teacher | informed | 1 | open the apps that you've installed |  |
| 16 | 01:06 | And most of the time, the way it does that is by looking at screenshots. | Continue:explain | Setup:context | - | calm teacher | informed | 1 | by looking at screenshots |  |
| 17 | 01:06 | Whenever you give your agent a task that needs another app, it takes a screenshot of the app and figures out from that picture where to click. | Continue:explain | Setup:context | direct you | calm teacher | informed | 1 | takes a screenshot of the app |  |
| 18 | 01:14 | Then it clicks with your actual mouse and takes another screenshot just to see if the click worked, and it keeps doing that for every single step. | Continue:add | Setup:context | - | matter-of-fact | informed | 1 | keeps doing that for every single step |  |
| 19 | 01:23 | Computer use is really helpful when you're testing your app because a lot of what your users do actually happens outside the browser. | Pivot:zoom out | Claim:assertion | direct you | confident | informed | 1 | really helpful when you're testing your app |  |
| 20 | 01:30 | For example, when your user has to upload a file, the system opens its own window for them to pick it. | Continue:example-of | Proof:example | - | calm teacher | informed | 1 | the system opens its own window |  |
| 21 | 01:35 | The browser testing tools you'd normally use can't see that file window because they only work inside the web page. | Continue:explain | Problem:obstacle | - | matter-of-fact | informed | 1 | can't see that file window |  |
| 22 | 01:41 | So computer use is the only way your agent can check steps like those. | Judge:verdict | Payoff:conclusion | superlative | confident | informed | 2 | the only way your agent can check |  |
| 23 | 01:45 | But the way Claude Code does it has a problem. | Reverse:twist | Problem:obstacle | named person or brand | confident | curious | 2 | Claude Code does it has a problem |  |
| 24 | 01:45 | It's really slow because it has to take a screenshot before and after every click. | Answer:closes a question | Problem:pain | - | frustrated | validated | 2 | It's really slow |  |
| 25 | 01:51 | Even Anthropic's own docs actually say that computer use is the slowest tool Claude has. | Escalate:sharper claim | Proof:authority or quote | named person or brand, superlative | confident | surprised | 2 | the slowest tool Claude has |  |
| 26 | 01:56 | And there's another problem that's even bigger, which is that it uses your mouse to do its work. | Escalate:raise stakes | Problem:pain | topper | confident | curious | 2 | another problem that's even bigger |  |
| 27 | 02:01 | As soon as it starts, it takes over your mouse until the task is done. | Continue:explain | Problem:pain | - | matter-of-fact | validated | 1 | it takes over your mouse |  |
| 28 | 02:05 | So while Claude is testing your app, you can't use your system for anything else and you're just waiting on Claude until it finishes. | Escalate:raise stakes | Problem:pain | direct you | empathetic | validated | 2 | you're just waiting on Claude |  |
| 29 | 02:11 | But before we see what solved it, it would be great if you subscribe to the channel and hit the hype button. | Pivot:to CTA | CTA:subscribe | tease of what's coming | sincere | informed | 1 | subscribe to the channel | Opens with a tease of the fix (before we see what solved it); tagged the CTA that comes last. |
| 30 | 02:16 | This small gesture of support goes a long way for us. | Continue:add | Connect:gratitude | - | sincere | informed | 1 | goes a long way for us |  |
| 31 | 02:16 | So to fix the problems with computer use, Vercel just released a tool called Agent Desktop. | Pivot:back to main topic | Solution:reveal | named person or brand | confident | hopeful | 2 | Vercel just released a tool called Agent Desktop | Repeats the reveal from line 5. |
| 32 | 02:25 | It works differently from the built-in computer use in two ways. | Continue:explain | Contrast:old way vs new way | specific number | confident | curious | 1 | works differently from the built-in computer use |  |
| 33 | 02:25 | It doesn't work from screenshots like most tools do, and it doesn't even need your mouse. | Continue:explain | Contrast:old way vs new way | - | confident | impressed | 2 | doesn't even need your mouse |  |
| 34 | 02:33 | So your agent can use your apps in the background while you keep working on the same system. | Continue:explain | Solution:benefit | direct you | confident | relieved | 2 | in the background while you keep working |  |
| 35 | 02:37 | And the good thing is that it gives computer use to agents that don't have it built in at all. | Continue:add | Solution:benefit | - | confident | hopeful | 1 | agents that don't have it built in |  |
| 36 | 02:42 | This means it works with whatever agent you already use, even if that agent can't control your apps on its own. | Continue:explain | Solution:benefit | direct you | matter-of-fact | relieved | 1 | works with whatever agent you already use |  |
| 37 | 02:47 | It also comes with a few features the built-in computer use doesn't have. | Continue:add | Solution:feature | tease of what's coming | confident | curious | 1 | features the built-in computer use doesn't have |  |
| 38 | 02:51 | The first one is a sandbox, which is basically another computer running inside yours that's completely separate from whatever you're doing. | Continue:example-of | Solution:feature | list counter | calm teacher | informed | 1 | The first one is a sandbox |  |
| 39 | 02:58 | Your agent can do its work inside that sandbox, so it can't change any of your real files. | Continue:explain | Solution:benefit | direct you | matter-of-fact | relieved | 1 | it can't change any of your real files |  |
| 40 | 03:02 | Right now, the sandbox only works on newer Macs. | Agree:concede | Problem:obstacle | named person or brand | matter-of-fact | informed | 1 | only works on newer Macs |  |
| 41 | 03:02 | Agent Desktop can also run more than one agent at the same time, and each agent can get its own cursor on the screen. | Continue:add | Solution:feature | - | confident | impressed | 2 | each agent can get its own cursor |  |
| 42 | 03:11 | That means two agents can work on two different apps at once, while the built-in computer use only lets one agent use your system at a time. | Continue:explain | Contrast:old way vs new way | - | confident | impressed | 2 | two agents can work on two different apps |  |
| 43 | 03:19 | You can watch each agent work by following its cursor because you can see exactly where it 's clicking while your own mouse stays free. | Continue:explain | Solution:benefit | direct you | matter-of-fact | informed | 1 | your own mouse stays free |  |
| 44 | 03:26 | And Agent Desktop also has a safety check built in. | Continue:add | Solution:feature | - | matter-of-fact | curious | 1 | a safety check built in |  |
| 45 | 03:26 | Every click it makes comes back with a delivery status, which basically tells your agent whether the click actually reached the app. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | comes back with a delivery status |  |
| 46 | 03:35 | So when a click fails, it only tries again if the status says the click never got there. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | only tries again if the status says |  |
| 47 | 03:40 | If it's not sure, it checks the app first so it can't end up pressing the same button twice. | Continue:add | Solution:benefit | - | matter-of-fact | relieved | 1 | can't end up pressing the same button twice |  |
| 48 | 03:45 | You can add it to your agent as a skill or as an MCP server. | Continue:add | Solution:price or free or access | - | matter-of-fact | informed | 1 | as a skill or as an MCP server |  |
| 49 | 03:48 | But since it doesn't work from screenshots, you might be wondering how it knows what's on your screen. | Pivot:zoom in | Viewer voice:voices an objection | direct you, open loop | curious | curious | 2 | you might be wondering how it knows |  |
| 50 | 03:53 | The answer is that it doesn't need to look because most apps on your system already describe themselves. | Answer:closes a question | Solution:how it works | - | confident | surprised | 2 | it doesn't need to look |  |
| 51 | 03:58 | They keep a list of all their buttons, text boxes, and menus along with their names, and that list is called the accessibility tree. | Continue:explain | Setup:definition | - | calm teacher | informed | 1 | that list is called the accessibility tree |  |
| 52 | 04:05 | This list is actually there for screen readers, which are tools that read everything in an app out loud. | Continue:explain | Setup:context | - | calm teacher | informed | 1 | actually there for screen readers |  |
| 53 | 04:10 | Agent Desktop reads that list and gives every button on it a short label that your agent can use to press it. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | gives every button on it a short label |  |
| 54 | 04:16 | So let's say your agent wants to send a message, it finds the button called send in the list and presses it using its label. | Continue:example-of | Proof:example | - | calm teacher | informed | 1 | finds the button called send |  |
| 55 | 04:23 | And because agent desktop presses buttons through that list, it doesn't need your mouse to press them. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | doesn't need your mouse to press them |  |
| 56 | 04:28 | The app doesn't even have to be in front of your other windows, so agent desktop can work in the background while you use the same system without any problem. | Continue:add | Solution:benefit | - | confident | relieved | 1 | work in the background while you use |  |
| 57 | 04:36 | And after every press, agent desktop reads the list again to check that the press worked. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | reads the list again to check |  |
| 58 | 04:40 | But reading the whole list again and again would be slow for an app with a lot on screen. | Disagree:rebut | Problem:obstacle | - | calm teacher | curious | 1 | would be slow for an app |  |
| 59 | 04:45 | So for a big app, agent desktop first reads a short outline and then opens only the part of the list it needs. | Answer:closes a question | Solution:how it works | - | calm teacher | informed | 1 | first reads a short outline |  |
| 60 | 04:51 | All of this sounds like it should be faster than the built-in computer use, | Callback:recap | Claim:prediction | - | matter-of-fact | hopeful | 1 | sounds like it should be faster |  |
| 61 | 04:51 | but Vercel never actually says that anywhere. | Doubt:disbelief | Claim:assertion | named person or brand | skeptical | doubtful | 2 | Vercel never actually says that anywhere |  |
| 62 | 04:57 | So we set it up and tested it ourselves. | Continue:explain | Re-hook:tease ahead | tease of what's coming | confident | curious | 2 | tested it ourselves |  |
| 63 | 04:57 | So to set it up, you first need to open its GitHub repo from the link in the description and copy the commands from the install section. | Pivot:zoom in | Teach:step | direct you | calm teacher | informed | 1 | open its GitHub repo |  |
| 64 | 05:05 | Then you need to paste them into your terminal. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | paste them into your terminal |  |
| 65 | 05:05 | The first command installs agent desktop on your system, and the second one shows you which permissions it already has. | Continue:explain | Teach:step | list counter | calm teacher | informed | 1 | The first command installs agent desktop |  |
| 66 | 05:14 | The third one opens your system settings with a small guide on screen. | Continue:add | Teach:step | list counter | calm teacher | informed | 1 | The third one opens your system settings |  |
| 67 | 05:19 | That guide helps you turn on the accessibility permission, which lets agent desktop click and type in your apps. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | turn on the accessibility permission |  |
| 68 | 05:25 | The guide also helps you turn on screen recording, which agent desktop only needs for the few times it takes a screenshot. | Continue:add | Teach:step | - | calm teacher | informed | 1 | turn on screen recording |  |
| 69 | 05:31 | Agent desktop can also ask for one more permission called automation, which lets it send commands to the system's own apps. | Continue:add | Teach:step | - | calm teacher | informed | 1 | one more permission called automation |  |
| 70 | 05:38 | That permission didn't turn on by itself, so we just asked Claude to set it up for us, and it did. | Continue:add | Teach:tip | named person or brand | matter-of-fact | informed | 1 | we just asked Claude to set it up |  |
| 71 | 05:43 | Once the permissions are on, there's one more thing to install, which is the skill that comes with agent desktop and teaches your agent how to use it. | Continue:add | Teach:step | - | calm teacher | informed | 1 | the skill that comes with agent desktop |  |
| 72 | 05:50 | To install it, you need to run the command from the repo, and it asks which agents you want it for. | Continue:explain | Teach:step | - | calm teacher | informed | 1 | run the command from the repo |  |
| 73 | 05:55 | You can pick as many agents as you want. | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | pick as many agents as you want |  |
| 74 | 05:55 | Then you need to pick whether it works in just this project or everywhere on your system. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | just this project or everywhere on your system |  |
| 75 | 06:02 | After that, you you to go through the last few steps and then the skill gets installed. | Continue:add | Teach:step | - | calm teacher | informed | 1 | then the skill gets installed | Transcript has a garbled phrase (you you to go through). |
| 76 | 06:06 | Inside the skills folder there's a skill.md file that tells your agent how to use the tool and which commands to use for different kinds of tasks. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | a skill.md file that tells your agent |  |
| 77 | 06:14 | Next to it are four reference files. | Continue:add | Solution:feature | specific number | calm teacher | informed | 1 | four reference files |  |
| 78 | 06:14 | Two of them cover how to read what's on the screen and how to act on it. | Continue:explain | Solution:feature | - | calm teacher | informed | 1 | how to read what's on the screen |  |
| 79 | 06:20 | The third covers system commands like opening apps and managing windows and the fourth has a set of examples. | Continue:add | Solution:feature | list counter | calm teacher | informed | 1 | the fourth has a set of examples |  |
| 80 | 06:26 | So with this in place you're ready to use the tool. | Continue:explain | Payoff:conclusion | direct you | calm teacher | motivated | 1 | you're ready to use the tool |  |
| 81 | 06:26 | But before we use it let's have a word by our sponsor Paradev. | Pivot:to offer or sponsor | Solution:sponsor read | named person or brand | matter-of-fact | informed | 1 | a word by our sponsor Paradev |  |
| 82 | 06:32 | If you already build with coding agents you know how much of the day is spent waiting. | Continue:add | Problem:pain | direct you | empathetic | validated | 2 | how much of the day is spent waiting | Opening line of the sponsor read. |
| 83 | 06:36 | Claude code works through one task at a time so every other idea waits its turn or you end up juggling terminals and branches by hand. | Continue:explain | Problem:pain | named person or brand | empathetic | validated | 1 | every other idea waits its turn |  |
| 84 | 06:43 | Paradev is a Mac and Linux app with a mobile companion that runs many coding agents in parallel whether that's Claude code, Codex, open code or any other AI subscription you already use. | Answer:closes a question | Solution:reveal | named person or brand | confident | hopeful | 2 | runs many coding agents in parallel | Sponsor read (Paradev). |
| 85 | 06:52 | Each agent gets its own Git branch and work tree so their files stay separate. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | its own Git branch and work tree |  |
| 86 | 06:59 | Now open a real project and hand out five tasks at once like a bug fix, a new settings page and a round of tests and they all move together in one window. | Continue:example-of | Solution:benefit | specific number, direct you | confident | wanting | 2 | hand out five tasks at once |  |
| 87 | 07:07 | On paid plans they can even keep running with your laptop closed. | Escalate:sharper claim | Solution:feature | - | confident | impressed | 2 | keep running with your laptop closed |  |
| 88 | 07:11 | When one finishes you review its diff and merge it right there. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | review its diff and merge it right there |  |
| 89 | 07:15 | You bring your own agent subscription or API key so Paradev never sits between you and your model. | Continue:add | Solution:benefit | direct you | sincere | relieved | 1 | never sits between you and your model |  |
| 90 | 07:21 | It's open source with over 15,000 stars on GitHub and it's free to get started. | Continue:add | Solution:price or free or access | specific number | confident | wanting | 2 | it's free to get started | Also gives 15,000 GitHub stars as proof; tagged the free offer that comes last. |
| 91 | 07:25 | Download Paradev with the link in the description. | Pivot:to CTA | CTA:link | named person or brand | matter-of-fact | wanting | 1 | Download Paradev with the link |  |
| 92 | 07:25 | Once agent desktop is set up you just need to open a new Claude code session and give it a prompt. | Pivot:back to main topic | Teach:step | - | calm teacher | informed | 1 | open a new Claude code session |  |
| 93 | 07:34 | To test agent desktop we built a study planner app with features like lecture recording, calendar sync and a focus timer. | Continue:explain | Setup:context | rule of three or repetition | matter-of-fact | informed | 1 | we built a study planner app |  |
| 94 | 07:40 | A lot of what a student does in the app happens outside the browser so we told Claude to use agent desktop and go through the app like a brand new user would and in the prompt we listed every feature it should check. | Continue:explain | Setup:context | - | matter-of-fact | informed | 1 | like a brand new user would |  |
| 95 | 07:48 | That included uploading a file from the documents folder, adding the schedule to the calendar and recording a lecture. | Continue:example-of | Setup:context | rule of three or repetition | matter-of-fact | informed | 1 | uploading a file from the documents folder |  |
| 96 | 07:57 | You also need to tell Claude in your prompt to turn on agent desktop's own cursor. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | turn on agent desktop's own cursor |  |
| 97 | 08:01 | This puts a second cursor on your screen that only the agent uses so so can see exactly where it's clicking while your own cursor stays free. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | a second cursor on your screen | Transcript repeats a word (so so). |
| 98 | 08:09 | When we gave Claude that prompt, it loaded the skill first and then looked through the project. | Pivot:zoom in | Proof:demo | - | matter-of-fact | curious | 1 | it loaded the skill first |  |
| 99 | 08:13 | Then it turned on its cursor and opened a separate Chrome window so our own browser wasn't touched. | Continue:add | Proof:demo | named person or brand | matter-of-fact | informed | 1 | opened a separate Chrome window |  |
| 100 | 08:19 | From there, it went through the features one by one. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | went through the features one by one |  |
| 101 | 08:19 | On the sign up page, it first pressed create account with the form still empty just to see what the app would do. | Continue:example-of | Proof:demo | - | matter-of-fact | curious | 1 | pressed create account with the form still empty |  |
| 102 | 08:26 | The app didn't let it through, which showed us the form stops empty sign ups. | Answer:closes a question | Proof:demo | - | matter-of-fact | informed | 1 | the form stops empty sign ups |  |
| 103 | 08:30 | Then it filled the form in, signed up and confirmed the email. | Continue:add | Proof:demo | rule of three or repetition | matter-of-fact | informed | 1 | signed up and confirmed the email |  |
| 104 | 08:30 | After that, it went into the documents folder through the system's file window and uploaded our file. | Continue:add | Proof:demo | - | matter-of-fact | impressed | 2 | through the system's file window |  |
| 105 | 08:39 | Next, it tested the lecture recording by blocking the mic first and then allowing it from Chrome's own settings for the site and the app started recording by itself. | Continue:add | Proof:demo | named person or brand | matter-of-fact | impressed | 1 | the app started recording by itself |  |
| 106 | 08:47 | And Claude checked the rest really carefully. | Judge:praise | Claim:assertion | - | confident | impressed | 2 | checked the rest really carefully |  |
| 107 | 08:47 | It switched the whole system to light mode and found that the app turned light within about four seconds without reloading, then switched the system back. | Continue:example-of | Proof:demo | specific number | matter-of-fact | impressed | 2 | within about four seconds without reloading |  |
| 108 | 08:56 | It also found that turning on reminders took two clicks because the first click only asks for permission to send notifications and the second one actually turns them on. | Continue:add | Proof:demo | specific number | matter-of-fact | informed | 1 | turning on reminders took two clicks |  |
| 109 | 09:04 | It even checked the app's own records for the calendar and found that the calendar app never asked our app for the schedule. | Escalate:sharper claim | Proof:demo | - | matter-of-fact | impressed | 2 | It even checked the app's own records |  |
| 110 | 09:11 | At the end, it gave us a full report of everything it found. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | a full report of everything it found |  |
| 111 | 09:11 | Three tests failed, which were the deadlines it pulled from the file, the calendar link, and turning the lecture into text. | Continue:explain | Proof:demo | specific number, rule of three or repetition | matter-of-fact | informed | 1 | Three tests failed |  |
| 112 | 09:20 | Two more tests only partly passed. | Continue:add | Proof:demo | specific number | matter-of-fact | informed | 1 | Two more tests only partly passed |  |
| 113 | 09:20 | The whole run took around 15 minutes and it used around 15 million tokens. | Continue:add | Proof:number | specific number | matter-of-fact | informed | 2 | around 15 million tokens |  |
| 114 | 09:27 | To see how agent desktop compares, we tested the same thing with Claude code's built in computer use. | Pivot:zoom out | Setup:context | named person or brand | matter-of-fact | curious | 1 | To see how agent desktop compares |  |
| 115 | 09:33 | It's actually off by default, so we just turned it on first with the MCP command. | Continue:add | Setup:context | - | matter-of-fact | informed | 1 | It's actually off by default |  |
| 116 | 09:38 | Then we gave it the exact same prompt that we gave agent desktop. | Continue:add | Setup:context | - | matter-of-fact | informed | 1 | the exact same prompt |  |
| 117 | 09:38 | But there's a problem with Claude's computer use, which is that it can't click anything inside your browser. | Reverse:twist | Problem:obstacle | named person or brand | confident | surprised | 2 | can't click anything inside your browser |  |
| 118 | 09:46 | It can see the browser, | Agree:concede | Setup:context | - | matter-of-fact | informed | 1 | It can see the browser |  |
| 119 | 09:46 | but to click and type on a web page, it needs a separate browser tool. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | it needs a separate browser tool |  |
| 120 | 09:51 | Our tests needed both. | Continue:add | Problem:obstacle | - | matter-of-fact | informed | 1 | Our tests needed both |  |
| 121 | 09:51 | So for the web page, we told Claude to control the browser using code. | Continue:explain | Setup:context | - | matter-of-fact | informed | 1 | control the browser using code |  |
| 122 | 09:56 | Computer use handled everything else. | Continue:add | Setup:context | - | matter-of-fact | informed | 1 | Computer use handled everything else |  |
| 123 | 09:56 | Then it gives you a list of the apps it needs for the task and you have to allow each one of them. | Continue:add | Problem:obstacle | direct you | matter-of-fact | informed | 1 | you have to allow each one of them |  |
| 124 | 10:03 | You need to allow those apps even if you're on skip permissions mode. | Escalate:sharper claim | Problem:obstacle | direct you | matter-of-fact | surprised | 2 | even if you're on skip permissions mode |  |
| 125 | 10:03 | Computer use also asks for more permissions as it goes, so you need to keep allowing them, or it keeps getting blocked. | Continue:add | Problem:pain | direct you | matter-of-fact | validated | 1 | or it keeps getting blocked |  |
| 126 | 10:11 | After that, Claude went through every feature and it found the same problems in our app. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | it found the same problems in our app |  |
| 127 | 10:17 | But it couldn't actually go through the system steps the way a real user would. | Reverse:twist | Problem:obstacle | - | confident | surprised | 2 | couldn't actually go through the system steps |  |
| 128 | 10:21 | When it tried to drag the file from Finder into the browser, the drag was blocked. | Continue:example-of | Proof:demo | named person or brand | matter-of-fact | informed | 1 | the drag was blocked |  |
| 129 | 10:25 | So it used code to attach it instead. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | used code to attach it instead |  |
| 130 | 10:25 | It couldn't click Chrome's mic pop-up either, so it just switched the mic to block and then allow in the background. | Continue:add | Proof:demo | named person or brand | matter-of-fact | informed | 1 | couldn't click Chrome's mic pop-up either |  |
| 131 | 10:33 | And when the app's calendar button made Chrome ask to open the calendar app, it couldn't click that either. | Continue:add | Proof:demo | named person or brand | matter-of-fact | informed | 1 | it couldn't click that either |  |
| 132 | 10:38 | So it opened the calendar app itself and added the calendar a different way. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | added the calendar a different way |  |
| 133 | 10:42 | The whole run took more than 15 minutes, | Continue:add | Proof:number | specific number | matter-of-fact | informed | 1 | took more than 15 minutes |  |
| 134 | 10:42 | but it only finished that fast because it controlled the browser using code. | Disagree:correct | Claim:assertion | - | confident | surprised | 2 | only finished that fast because |  |
| 135 | 10:48 | Code runs way faster than Claude's own browser tool, which has to go through each page one click at a time. | Continue:explain | Claim:assertion | named person or brand | confident | informed | 1 | Code runs way faster |  |
| 136 | 10:54 | So if Claude had used that tool instead, the same test would have taken even longer. | Escalate:raise stakes | Claim:hypothetical | - | confident | surprised | 2 | would have taken even longer |  |
| 137 | 10:59 | And this run used around 18 million tokens. | Continue:add | Proof:number | specific number | matter-of-fact | informed | 2 | around 18 million tokens |  |
| 138 | 10:59 | So if we put the two side by side, both runs took around 15 minutes. | Callback:recap | Proof:number | specific number | matter-of-fact | informed | 1 | both runs took around 15 minutes |  |
| 139 | 11:06 | But Claude's built-in computer use skipped the steps a real user would go through because it used code for the browser. | Reverse:twist | Contrast:old way vs new way | - | confident | informed | 2 | skipped the steps a real user would |  |
| 140 | 11:12 | Agent Desktop went through all of those steps and it only needed our actual mouse for the file window. | Continue:add | Contrast:old way vs new way | named person or brand | confident | impressed | 2 | went through all of those steps |  |
| 141 | 11:17 | But when it comes to tokens, there's a clear difference between the two runs. | Pivot:zoom in | Claim:assertion | delayed reveal | confident | curious | 2 | there's a clear difference between the two runs |  |
| 142 | 11:21 | Agent Desktop used around 15 million against Claude's 18 million, which is about 18% fewer for the same test. | Answer:delivers a promise | Payoff:reveal | specific number | confident | impressed | 3 | about 18% fewer for the same test | Also returns to the 18% figure from the hook (line 7). |
| 143 | 11:28 | But since it reads each app's list of buttons instead of looking at the screen, there's a downside, which is that it can't see what your app looks like. | Reverse:twist | Problem:obstacle | - | sincere | surprised | 2 | it can't see what your app looks like | Pays off the open loop from line 9 (one check where the built-in version is better). |
| 144 | 11:35 | For example, if a pop-up covers a button, the list still says the button is there. | Continue:example-of | Proof:example | - | calm teacher | informed | 1 | if a pop-up covers a button |  |
| 145 | 11:40 | So Agent Desktop says it's fine even though nobody could click it. | Continue:explain | Proof:example | - | matter-of-fact | surprised | 2 | even though nobody could click it |  |
| 146 | 11:43 | That's why you still want the built-in computer use for anything about how your app looks because that one looks at the screen. | Judge:verdict | Teach:tip | direct you | sincere | informed | 2 | you still want the built-in computer use |  |
| 147 | 11:50 | You also need the built-in computer use for apps that barely describe themselves. | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | apps that barely describe themselves |  |
| 148 | 11:54 | Some apps like games and a few design tools only list a handful of buttons or none at all. | Continue:example-of | Proof:example | - | calm teacher | informed | 1 | games and a few design tools |  |
| 149 | 11:59 | In those apps, Agent Desktop has to go back to using screenshots as well, so there's really no benefit to using it over the built-in computer use. | Continue:explain | Claim:assertion | - | sincere | informed | 1 | there's really no benefit to using it |  |
| 150 | 12:07 | There are also a few moves Agent Desktop can't do without your actual mouse, like double clicking and dragging. | Continue:add | Problem:obstacle | - | matter-of-fact | informed | 1 | like double clicking and dragging |  |
| 151 | 12:13 | It won't do those moves without asking first. | Continue:explain | Solution:benefit | - | matter-of-fact | relieved | 1 | won't do those moves without asking first |  |
| 152 | 12:13 | So for that one step, you can either let it use your actual mouse or just do it yourself. | Continue:explain | Teach:tip | direct you | calm teacher | informed | 1 | let it use your actual mouse |  |
| 153 | 12:20 | And it also gets a lot slower on very long lists, like an inbox with hundreds of emails. | Continue:add | Problem:obstacle | - | matter-of-fact | informed | 1 | a lot slower on very long lists |  |
| 154 | 12:24 | That's why it's better to run your tests on a small test account. | Continue:explain | Teach:tip | - | calm teacher | informed | 1 | run your tests on a small test account |  |
| 155 | 12:24 | Now, all the skills and workflows that you see in our videos are all available in AI Labs Pro, which is our community. | Pivot:to offer or sponsor | Solution:price or free or access | named person or brand | matter-of-fact | wanting | 1 | all available in AI Labs Pro |  |
| 156 | 12:33 | So if you found value in what we do and want to support the channel, this is the best way to do it. | Continue:add | CTA:soft CTA | direct you | sincere | wanting | 1 | this is the best way to do it |  |
| 157 | 12:39 | The links in the description. | Continue:add | CTA:link | - | matter-of-fact | informed | 1 | The links in the description |  |
| 158 | 12:39 | That brings us to the end of this video. | Pivot:zoom out | Connect:sign-off | - | matter-of-fact | informed | 1 | the end of this video |  |
| 159 | 12:39 | If you'd like to support the channel and help us keep making videos like this, you can do so by using the super thanks button below. | Continue:add | CTA:soft CTA | direct you | sincere | informed | 1 | using the super thanks button below |  |
| 160 | 12:47 | As always, thank you for watching and I'll see you in the next one. | Continue:add | Connect:sign-off | signature phrase or ritual | sincere | informed | 1 | I'll see you in the next one | Thanks plus sign-off; tagged the sign-off that comes last. |
