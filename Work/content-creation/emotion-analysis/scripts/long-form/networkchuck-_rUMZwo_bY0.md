# you need to try Nod RIGHT NOW!! (n8n's open-source AI agent)

NetworkChuck · long form · `_rUMZwo_bY0` · [link](https://www.youtube.com/watch?v=_rUMZwo_bY0)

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
| 421 | 11 | 5 | 5 | 10 | 7 | 27 | 120 | 14 | 15 | 287 | 1.33 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: matter-of-fact 163, excited 60, amused 54, confident 38, sincere 37, calm teacher 25, curious 14, skeptical 7, frustrated 6, empathetic 4, humble 4, vulnerable 3, urgent 3, sarcastic 3
- Viewer feelings (hypothesis): informed 192, curious 81, amused 46, moved 18, impressed 16, validated 13, surprised 10, motivated 10, relieved 10, wanting 8, anxious or FOMO 7, hopeful 5, doubtful 2, confused 2, called out 1
- Moves: Continue 269, Pivot 39, Judge 26, Escalate 20, Answer 19, Callback 16, Agree 11, Reverse 10, Doubt 5, Disagree 5, Start 1
- Functions: Proof 78, Solution 75, Aside 60, Teach 32, Setup 31, Re-hook 30, Connect 25, Claim 24, Payoff 18, Problem 13, Viewer voice 9, CTA 8, Hook 7, Contrast 7, Stakes 4

## Hook

- "NN just made an AI agent called Nod." (00:00): Hook:curiosity gap; devices: named person or brand; creator excited, viewer likely curious (intensity 3)
- "but you need to try it because unlike its competitors, Dots, Grokbot, Duet, it's open source, which means you're in control." (00:00): Hook:bold claim; devices: direct you, named person or brand; creator confident, viewer likely curious (intensity 3)
- "You seriously might be okay with giving this agent your passwords and your credit cards, which sounds crazy to say," (00:26): Hook:bold claim; devices: direct you; creator sincere, viewer likely surprised (intensity 3)
- "but we're going to test that." (00:26): Hook:outcome promise; devices: open loop; creator confident, viewer likely curious (intensity 2)
- "And we're also going to try and trick it." (00:32): Hook:outcome promise; devices: open loop; creator excited, viewer likely curious (intensity 2)
- "We're going to install Nod in about two minutes and we're going to see if it's for you or for your family." (00:32): Hook:outcome promise; devices: specific number, direct you; creator confident, viewer likely hopeful (intensity 2)
- "We'll get to that with a proper comparison," (00:39): Hook:curiosity gap; devices: tease of what's coming; creator confident, viewer likely curious (intensity 2)

## Emotion curve (viewer feeling and intensity)

| Part of video | Starts | Main viewer feelings (lines) | Mean intensity |
|---|---|---|---|
| 0-10% | 00:00 | informed (14), curious (9) | 1.52 |
| 10-20% | 01:25 | informed (26), amused (5) | 1.12 |
| 20-30% | 02:52 | informed (23), curious (9) | 1.21 |
| 30-40% | 04:19 | informed (17), curious (13) | 1.48 |
| 40-50% | 06:16 | informed (17), curious (8) | 1.36 |
| 50-60% | 07:57 | informed (21), curious (16) | 1.26 |
| 60-70% | 09:36 | informed (20), curious (8) | 1.29 |
| 70-80% | 11:13 | informed (23), amused (7) | 1.19 |
| 80-90% | 12:39 | informed (22), amused (6) | 1.29 |
| 90-100% | 14:26 | moved (18), informed (9) | 1.63 |

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | NN just made an AI agent called Nod. | Start | Hook:curiosity gap | named person or brand | excited | curious | 3 | just made an AI agent called Nod |  |
| 2 | 00:00 | Weird name, | Judge:criticize | Aside:joke | short punch line after a long one | amused | amused | 1 | Weird name |  |
| 3 | 00:00 | but you need to try it because unlike its competitors, Dots, Grokbot, Duet, it's open source, which means you're in control. | Reverse:twist | Hook:bold claim | direct you, named person or brand | confident | curious | 3 | you need to try it | Line also contrasts Nod with competitors (open source vs closed). |
| 4 | 00:08 | You choose the brain. | Continue:explain | Solution:feature | direct you, short punch line after a long one | confident | informed | 2 | You choose the brain |  |
| 5 | 00:08 | It can be any AI model including local. | Continue:explain | Solution:feature | - | matter-of-fact | informed | 1 | any AI model including local |  |
| 6 | 00:13 | It has its own computer on your hardware and its approach to security is one of the best defaults I've seen. | Continue:add | Solution:feature | superlative | confident | impressed | 2 | one of the best defaults I've seen |  |
| 7 | 00:19 | Separating the agent from secure tasks like payments and sending emails and optionally having decision models be right there guarding you like Jeff. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | Separating the agent from secure tasks |  |
| 8 | 00:26 | You seriously might be okay with giving this agent your passwords and your credit cards, which sounds crazy to say, | Escalate:raise stakes | Hook:bold claim | direct you | sincere | surprised | 3 | giving this agent your passwords and your credit cards |  |
| 9 | 00:26 | but we're going to test that. | Doubt:disbelief | Hook:outcome promise | open loop | confident | curious | 2 | we're going to test that |  |
| 10 | 00:32 | And we're also going to try and trick it. | Escalate:raise stakes | Hook:outcome promise | open loop | excited | curious | 2 | try and trick it |  |
| 11 | 00:32 | So get your coffee ready. | Continue:add | Connect:greeting or series intro | signature phrase or ritual | excited | motivated | 2 | get your coffee ready |  |
| 12 | 00:32 | We're going to install Nod in about two minutes and we're going to see if it's for you or for your family. | Continue:explain | Hook:outcome promise | specific number, direct you | confident | hopeful | 2 | install Nod in about two minutes |  |
| 13 | 00:39 | Let's go. | Continue:add | Aside:self-talk or meta | signature phrase or ritual | excited | motivated | 1 | Let's go |  |
| 14 | 00:39 | But Chuck, what about Hermes? | Pivot:digression | Viewer voice:voices an objection | named person or brand | amused | validated | 2 | what about Hermes? |  |
| 15 | 00:39 | I know you're thinking that. | Agree:confirm | Viewer voice:empathy | direct you | amused | validated | 1 | I know you're thinking that |  |
| 16 | 00:39 | We'll get to that with a proper comparison, | Agree:yes-and | Hook:curiosity gap | tease of what's coming | confident | curious | 2 | We'll get to that with a proper comparison |  |
| 17 | 00:39 | but let's actually install Nod first. | Pivot:back to main topic | Setup:context | delayed reveal | matter-of-fact | informed | 1 | let's actually install Nod first |  |
| 18 | 00:44 | Get a feel for it. | Continue:add | Setup:context | - | matter-of-fact | informed | 1 | Get a feel for it |  |
| 19 | 00:44 | The best place to install Nod is the cloud, giving us that always-on feel that we're looking for. | Continue:explain | Teach:tip | superlative | confident | informed | 1 | best place to install Nod is the cloud |  |
| 20 | 00:49 | You can do a desktop install, | Continue:add | Teach:tip | direct you | matter-of-fact | informed | 1 | You can do a desktop install |  |
| 21 | 00:49 | but that's not the way in my opinion. | Judge:criticize | Claim:assertion | - | confident | informed | 1 | that's not the way in my opinion |  |
| 22 | 00:49 | And we're going to set up Nod with Hostinger because it's really easy, scary easy. | Pivot:to offer or sponsor | Solution:sponsor read | named person or brand, rule of three or repetition | excited | wanting | 2 | really easy, scary easy |  |
| 23 | 00:57 | And their Black Friday sale makes this a no-brainer. | Escalate:sharper claim | Solution:price or free or access | named person or brand | excited | wanting | 2 | makes this a no-brainer |  |
| 24 | 00:57 | Like look at this. | Continue:example-of | Proof:demo | tease of what's coming | excited | curious | 1 | look at this |  |
| 25 | 00:57 | I'm going to go out to hostinger.com/networkchuck Nod. | Continue:explain | Teach:step | named person or brand | matter-of-fact | informed | 1 | hostinger.com/networkchuck |  |
| 26 | 01:03 | There it is. | Continue:add | Aside:demo reaction | - | matter-of-fact | informed | 1 | There it is |  |
| 27 | 01:03 | Choose a plan. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Choose a plan |  |
| 28 | 01:03 | And dude, we're getting KVM 4 for 70% off. | Escalate:bigger number | Solution:price or free or access | specific number | excited | wanting | 2 | KVM 4 for 70% off |  |
| 29 | 01:08 | Look at these specs. | Continue:add | Proof:demo | - | excited | curious | 1 | Look at these specs |  |
| 30 | 01:08 | This is a whole stinking home lab in the cloud. | Escalate:sharper claim | Solution:benefit | superlative | excited | impressed | 2 | whole stinking home lab in the cloud |  |
| 31 | 01:08 | You can do way more than just Nod. | Continue:add | Solution:benefit | direct you | excited | wanting | 1 | way more than just Nod |  |
| 32 | 01:13 | Anyways, you're nodding your head. | Pivot:digression | Aside:joke | direct you | amused | amused | 2 | you're nodding your head | Pun on the product name Nod. |
| 33 | 01:13 | I can tell. | Continue:add | Aside:joke | short punch line after a long one | amused | amused | 1 | I can tell |  |
| 34 | 01:13 | Sorry, that's not the last dad joke that's going to happen here. | Continue:add | Aside:self-talk or meta | tease of what's coming | amused | amused | 1 | not the last dad joke |  |
| 35 | 01:17 | Choose it and then watch this. | Pivot:back to main topic | Teach:step | tease of what's coming | excited | curious | 2 | then watch this |  |
| 36 | 01:17 | You want to see some magic happen? | Continue:add | Re-hook:tease ahead | direct you | excited | curious | 2 | see some magic happen? |  |
| 37 | 01:17 | Click on that link. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Click on that link |  |
| 38 | 01:17 | Have a coupon code? | Continue:add | Setup:rhetorical question | - | amused | informed | 1 | Have a coupon code? |  |
| 39 | 01:21 | I sure do. | Answer:answers own question | Aside:self-talk or meta | - | amused | amused | 1 | I sure do |  |
| 40 | 01:21 | Put in networkchuck. | Continue:add | Solution:price or free or access | named person or brand | matter-of-fact | wanting | 1 | Put in networkchuck |  |
| 41 | 01:21 | Apply an extra 10% off. | Escalate:bigger number | Solution:price or free or access | specific number | excited | wanting | 2 | extra 10% off |  |
| 42 | 01:21 | Scroll down a bit. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Scroll down a bit |  |
| 43 | 01:25 | Pick your locations somewhere close to you. | Continue:add | Teach:step | direct you | matter-of-fact | informed | 1 | somewhere close to you |  |
| 44 | 01:25 | Make sure Nod is selected. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Make sure Nod is selected |  |
| 45 | 01:25 | Continue. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Continue |  |
| 46 | 01:29 | Create a password. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Create a password |  |
| 47 | 01:29 | Malware scanner. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Malware scanner |  |
| 48 | 01:29 | Okay, going to be too safe. | Judge:verdict | Aside:self-talk or meta | - | amused | amused | 1 | going to be too safe |  |
| 49 | 01:29 | And finish. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | And finish |  |
| 50 | 01:34 | That was it. | Judge:praise | Aside:demo reaction | short punch line after a long one | confident | impressed | 2 | That was it |  |
| 51 | 01:34 | Like you sit back and you sip some coffee while your VPS is getting set up and you're going to have Nod here in a moment. | Continue:explain | Solution:benefit | direct you | matter-of-fact | relieved | 1 | sit back and you sip some coffee |  |
| 52 | 01:38 | And seriously, thank you to Hostinger for sponsoring this video and being a long-term sponsor of this channel and making all this content happen. | Continue:add | Solution:sponsor read | named person or brand | sincere | informed | 1 | thank you to Hostinger for sponsoring | Sponsor disclosure inside an ongoing sponsor segment, so Move is Continue not Pivot; also gratitude. |
| 53 | 01:43 | At this point, I have so many Hostinger VPSs, it's stupid because I love it. | Escalate:sharper claim | Proof:personal story | superlative | excited | impressed | 2 | so many Hostinger VPSs, it's stupid |  |
| 54 | 01:47 | Oh and look, mine is done. | Pivot:back to main topic | Aside:demo reaction | - | excited | informed | 1 | look, mine is done |  |
| 55 | 01:47 | From here, all I have to do is click on manage app and put in my password. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | click on manage app |  |
| 56 | 01:51 | It'll be admin and the password I just made. | Continue:explain | Teach:step | - | matter-of-fact | informed | 1 | admin and the password I just made |  |
| 57 | 01:51 | And dude, I'm in Nod. | Continue:add | Aside:demo reaction | - | excited | informed | 1 | dude, I'm in Nod |  |
| 58 | 01:55 | Let's get started. | Pivot:zoom in | Setup:context | - | excited | motivated | 1 | Let's get started |  |
| 59 | 01:55 | Now the first thing it wants you to do is connect your email because it wants to take some stuff off your plate. | Continue:explain | Solution:how it works | direct you | matter-of-fact | informed | 1 | take some stuff off your plate |  |
| 60 | 02:00 | That's the idea. | Agree:confirm | Claim:assertion | - | matter-of-fact | informed | 1 | That's the idea |  |
| 61 | 02:00 | You don't have to do this. | Continue:add | Viewer voice:permission | direct you | calm teacher | relieved | 1 | You don't have to do this |  |
| 62 | 02:00 | I'm going to do it right now. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | I'm going to do it right now |  |
| 63a | 02:00 | It connects via compose composio. | Continue:explain | Solution:how it works | named person or brand | matter-of-fact | informed | 1 | connects via compose composio |  |
| 63b | 02:00 | you even say it right? | Pivot:digression | Aside:self-talk or meta | - | amused | amused | 1 | you even say it right? | Caption garbled; likely "how do you even say it right?" |
| 64 | 02:05 | Composio. | Answer:answers own question | Aside:self-talk or meta | named person or brand | amused | amused | 1 | Composio |  |
| 65 | 02:05 | It's going to try and learn you a bit. | Pivot:back to main topic | Solution:how it works | - | matter-of-fact | informed | 1 | try and learn you a bit |  |
| 66 | 02:05 | And where it puts all this is actually really interesting. | Continue:add | Re-hook:tease ahead | open loop | curious | curious | 2 | actually really interesting |  |
| 67 | 02:10 | We'll get to that later. | Continue:add | Re-hook:tease ahead | delayed reveal | matter-of-fact | curious | 1 | We'll get to that later |  |
| 68 | 02:10 | And then here you can connect your brain. | Pivot:new topic | Solution:feature | direct you | matter-of-fact | informed | 1 | connect your brain |  |
| 69 | 02:10 | What AI model do you want to use? | Continue:explain | Setup:rhetorical question | direct you | matter-of-fact | informed | 1 | What AI model do you want to use? |  |
| 70 | 02:14 | OpenAI is the only one you can use a sub with if you have a ChatGPT subscription. | Answer:closes a question | Solution:feature | named person or brand | matter-of-fact | informed | 1 | the only one you can use a sub with |  |
| 71 | 02:14 | But you can go API key with pretty much any provider you can imagine plus do your own server or something local. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | pretty much any provider you can imagine |  |
| 72 | 02:22 | Oh, quick update. | Pivot:new topic | Setup:context | pattern break | excited | curious | 2 | Oh, quick update |  |
| 73 | 02:22 | Nod literally just added this. | Continue:explain | Setup:context | - | excited | surprised | 2 | literally just added this |  |
| 74 | 02:22 | It's the Hostinger AI router right here in the provider list. | Continue:explain | Solution:sponsor read | named person or brand | matter-of-fact | informed | 1 | Hostinger AI router |  |
| 75 | 02:28 | And by the way, this isn't just if you're running on Hostinger. | Disagree:correct | Contrast:expectation vs reality | direct you | matter-of-fact | informed | 1 | this isn't just if you're running on Hostinger |  |
| 76 | 02:28 | This is built into every nod install even if you self-host this at home. | Continue:explain | Solution:feature | - | matter-of-fact | informed | 1 | built into every nod install |  |
| 77 | 02:34 | Just grab an API key from your Hostinger H panel, paste it in, and you're good to go with their models. | Continue:explain | Teach:step | - | matter-of-fact | informed | 1 | grab an API key |  |
| 78 | 02:38 | For this video though, I'm going to go ChatGPT right now. | Pivot:back to main topic | Proof:demo | named person or brand | matter-of-fact | informed | 1 | going to go ChatGPT right now |  |
| 79 | 02:38 | Name it. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Name it |  |
| 80 | 02:38 | Call mine Bod. | Continue:add | Proof:demo | - | amused | amused | 1 | Call mine Bod |  |
| 81 | 02:43 | I don't know. | Continue:add | Aside:self-talk or meta | - | amused | amused | 1 | I don't know |  |
| 82 | 02:43 | And you might have this weird thing here where it's like, hey, what happened? | Pivot:zoom in | Problem:obstacle | direct you | empathetic | validated | 1 | hey, what happened? |  |
| 83 | 02:48 | Click this drop down and you're going to grab your URL, copy that and paste it here. | Answer:closes a question | Teach:step | direct you | calm teacher | relieved | 1 | grab your URL, copy that |  |
| 84 | 02:52 | Finish. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Finish |  |
| 85 | 02:52 | And that should Yeah, there we go. | Continue:add | Aside:demo reaction | - | matter-of-fact | relieved | 1 | there we go |  |
| 86 | 02:52 | Choose your model. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | Choose your model |  |
| 87 | 02:52 | I'm going to go 6.1 Soul. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | I'm going to go 6.1 Soul | Model name likely garbled in captions. |
| 88 | 02:57 | Continue and start chatting. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | start chatting |  |
| 89 | 02:57 | Now here we are. | Continue:add | Aside:demo reaction | - | matter-of-fact | informed | 1 | Now here we are |  |
| 90 | 02:57 | And my eyes go directly here, the vault. | Pivot:zoom in | Re-hook:best part coming | tease of what's coming | excited | curious | 2 | my eyes go directly here, the vault |  |
| 91 | 03:03 | But we're not going to do that yet. | Reverse:twist | Re-hook:tease ahead | delayed reveal | matter-of-fact | curious | 2 | not going to do that yet |  |
| 92 | 03:03 | First, I'm going to give you a tour. | Pivot:new topic | Setup:context | - | matter-of-fact | informed | 1 | give you a tour |  |
| 93 | 03:03 | Ready for a quick tour? | Continue:add | Setup:rhetorical question | direct you | excited | motivated | 1 | Ready for a quick tour? |  |
| 94 | 03:03 | Let's go. | Callback:repeats a phrase | Aside:self-talk or meta | signature phrase or ritual | excited | motivated | 1 | Let's go |  |
| 95 | 03:08 | 20 seconds on the clock. | Continue:add | Setup:context | specific number, pattern break | excited | curious | 2 | 20 seconds on the clock |  |
| 96 | 03:08 | Nod features. | Continue:add | Setup:context | - | matter-of-fact | informed | 1 | Nod features |  |
| 97 | 03:08 | First, you can't make a new chat. | Continue:add | Solution:feature | list counter | matter-of-fact | informed | 1 | you can't make a new chat |  |
| 98 | 03:11 | It's going to be one continuous chat just like Rockbot or any other bot. | Continue:explain | Solution:feature | named person or brand | matter-of-fact | informed | 1 | one continuous chat |  |
| 99 | 03:11 | You can schedule stuff so it does things without you being there. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | does things without you being there |  |
| 100 | 03:17 | Connect pretty much anything through all these apps or a custom MCP. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | Connect pretty much anything |  |
| 101 | 03:21 | Talk to it through Telegram or WhatsApp or download the desktop app from their GitHub. | Continue:add | Solution:feature | named person or brand | matter-of-fact | informed | 1 | Telegram or WhatsApp |  |
| 102 | 03:25 | Star that sucker while you're there and connect to our server and you can use it just like this. | Continue:add | Solution:how it works | - | amused | informed | 1 | use it just like this | Line also holds a soft CTA (star the GitHub repo); tagged the last part. |
| 103 | 03:29 | And what really makes this feel like Rockbot or Duet is we're going to go to settings and turn on this feature, automatic preparation, which will auto magically do things for you. | Escalate:sharper claim | Solution:feature | named person or brand | excited | wanting | 2 | auto magically do things for you |  |
| 104 | 03:37 | Did I do it? | Pivot:digression | Aside:self-talk or meta | - | amused | amused | 1 | Did I do it? |  |
| 105 | 03:37 | I think I did it. | Answer:answers own question | Aside:self-talk or meta | - | amused | amused | 1 | I think I did it |  |
| 106 | 03:37 | Now for the fun stuff, the vault. | Callback:returns to an earlier point | Re-hook:best part coming | tease of what's coming | excited | curious | 2 | Now for the fun stuff, the vault |  |
| 107 | 03:37 | Let's get back to our main page and let's click on it. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | let's click on it |  |
| 108 | 03:42 | The vault is interesting because it's a place we can store our passwords and our credit cards. | Continue:explain | Solution:feature | - | curious | curious | 2 | store our passwords and our credit cards |  |
| 109 | 03:46 | It's like a password manager but for our AI agent. | Continue:explain | Proof:analogy | - | matter-of-fact | informed | 1 | like a password manager but for our AI agent |  |
| 110 | 03:46 | And how it works is weird. | Continue:add | Re-hook:tease ahead | open loop | curious | curious | 2 | how it works is weird |  |
| 111 | 03:50 | Let's try it out. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | Let's try it out |  |
| 112 | 03:50 | Let's add a password. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | Let's add a password |  |
| 113 | 03:50 | I'm going to add one for Hostinger, a test account I have. | Continue:add | Proof:demo | named person or brand | matter-of-fact | informed | 1 | a test account I have |  |
| 114 | 03:55 | Putting in my password now and we'll click on save. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | we'll click on save |  |
| 115 | 03:55 | Password added. | Continue:add | Aside:demo reaction | - | matter-of-fact | informed | 1 | Password added |  |
| 116 | 03:59 | Let's test it. | Continue:add | Proof:demo | - | matter-of-fact | curious | 1 | Let's test it |  |
| 117 | 03:59 | Now I could go over here and chat like this, I'm extra, and I made this. | Pivot:digression | Aside:tangent | - | amused | curious | 1 | I'm extra, and I made this |  |
| 118 | 04:04 | Watch. | Continue:add | Re-hook:tease ahead | tease of what's coming | excited | curious | 1 | Watch |  |
| 119 | 04:04 | I'm so proud of this. | Continue:add | Aside:self-talk or meta | - | excited | amused | 1 | I'm so proud of this |  |
| 120 | 04:04 | I created my very own custom nod interface to be able to visualize what's happening here under the hood, behind the scenes. | Continue:explain | Proof:personal story | - | excited | impressed | 2 | my very own custom nod interface |  |
| 121 | 04:12 | And I'm able to do this because nod is open source. | Callback:returns to the hook | Proof:example | - | confident | impressed | 2 | because nod is open source |  |
| 122 | 04:12 | I can build it into my own stuff. | Continue:explain | Solution:benefit | - | confident | wanting | 1 | build it into my own stuff |  |
| 123 | 04:16 | One of the main reasons this is cool. | Judge:praise | Claim:assertion | - | confident | informed | 1 | main reasons this is cool |  |
| 124 | 04:16 | Anyways, this is nod, by the way. | Pivot:back to main topic | Aside:self-talk or meta | - | matter-of-fact | informed | 1 | this is nod, by the way |  |
| 125 | 04:19 | 100% nod. | Continue:add | Claim:assertion | superlative | confident | informed | 1 | 100% nod |  |
| 126 | 04:19 | No, 90% nod, 10% me. | Disagree:correct | Aside:joke | specific number | amused | amused | 2 | 90% nod, 10% me |  |
| 127 | 04:19 | Hey, I log in to my Hostinger account and tell me how many VPSs I have. | Pivot:zoom in | Proof:demo | named person or brand | matter-of-fact | curious | 1 | tell me how many VPSs I have | Demo dialogue: Chuck instructing the Nod agent. |
| 128 | 04:29 | Ready for this? | Continue:add | Re-hook:tease ahead | direct you | excited | curious | 2 | Ready for this? |  |
| 129 | 04:29 | And go. | Continue:add | Proof:demo | - | excited | curious | 1 | And go |  |
| 130 | 04:29 | Okay, while it's doing that, we're going to get nerdy and trace what's actually happening here under the hood. | Pivot:zoom in | Re-hook:tease ahead | - | excited | curious | 2 | trace what's actually happening here under the hood |  |
| 131 | 04:36 | And the security here is what's fascinating. | Continue:add | Claim:assertion | - | excited | curious | 2 | security here is what's fascinating |  |
| 132 | 04:36 | And honestly, it's how a lot of these other harnesses work. | Continue:add | Claim:generalization | - | sincere | informed | 1 | how a lot of these other harnesses work |  |
| 133 | 04:40 | So we're getting a chance to see how they do it right now. | Continue:explain | Re-hook:outcome promise | - | excited | curious | 1 | a chance to see how they do it |  |
| 134 | 04:40 | Now first, the harness under the harness nod is actually Pi, another open source harness. | Reverse:reveal | Solution:reveal | named person or brand | excited | surprised | 2 | the harness under the harness |  |
| 135 | 04:48 | It's like that Batman face mask reveal. | Continue:explain | Proof:analogy | named person or brand | amused | amused | 2 | Batman face mask reveal |  |
| 136 | 04:48 | Now our agent here, he's running his own container on this Hostinger VPS. | Pivot:zoom in | Solution:how it works | named person or brand | calm teacher | informed | 1 | running his own container |  |
| 137 | 04:54 | It's his computer, his spot, his place. | Continue:explain | Solution:how it works | rule of three or repetition | calm teacher | informed | 1 | his computer, his spot, his place |  |
| 138 | 04:54 | But then to visit hostinger.com, he has to initiate another container. | Continue:add | Solution:how it works | named person or brand | calm teacher | informed | 1 | initiate another container |  |
| 139 | 05:01 | It's actually a separate container from him. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | a separate container from him |  |
| 140 | 05:01 | This is running agent browser from Vercel Labs. | Continue:add | Solution:how it works | named person or brand | matter-of-fact | informed | 1 | agent browser from Vercel Labs |  |
| 141 | 05:06 | And what this separate container does is it hands Bod just text, the text that he needs to see, so it's easy for him to read. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | hands Bod just text |  |
| 142 | 05:12 | And then as soon as Bod gets to the point where he needs to put a password in, oh, stop. | Escalate:raise stakes | Solution:how it works | pattern break | excited | curious | 2 | oh, stop |  |
| 143 | 05:16 | He can't do anything. | Continue:explain | Solution:how it works | short punch line after a long one | confident | informed | 1 | He can't do anything |  |
| 144 | 05:16 | Hands off, the server takes over. | Continue:add | Solution:how it works | - | confident | informed | 1 | Hands off, the server takes over |  |
| 145 | 05:16 | And when I say server, I mean the code on the server. | Continue:explain | Setup:definition | - | calm teacher | informed | 1 | I mean the code on the server |  |
| 146 | 05:22 | The server will then match the domain for the password and fill it in like your password manager does right now. | Continue:explain | Solution:how it works | direct you | calm teacher | informed | 1 | like your password manager does |  |
| 147 | 05:26 | But it fills it down without the agent ever seeing it. | Escalate:sharper claim | Solution:benefit | - | confident | impressed | 2 | without the agent ever seeing it |  |
| 148 | 05:26 | It's like we blindfolded Bod. | Continue:explain | Proof:analogy | - | amused | amused | 2 | we blindfolded Bod |  |
| 149 | 05:30 | He's being held hostage. | Escalate:sharper claim | Aside:joke | short punch line after a long one | amused | amused | 2 | He's being held hostage |  |
| 150 | 05:30 | Or it's kind of like when you cover your kids' eyes when a scary part of a movie comes up. | Continue:add | Proof:analogy | direct you | amused | amused | 1 | cover your kids' eyes |  |
| 151 | 05:35 | And once the passwords are put in securely, the agent never sees it. | Callback:repeats a phrase | Solution:benefit | rule of three or repetition | confident | informed | 1 | the agent never sees it |  |
| 152 | 05:35 | It's like, oh, he just wakes up and he's logged in. | Continue:explain | Proof:analogy | - | amused | amused | 1 | he just wakes up and he's logged in |  |
| 153 | 05:40 | And then watch this. | Pivot:zoom in | Re-hook:tease ahead | tease of what's coming | excited | curious | 2 | then watch this |  |
| 154 | 05:40 | Watch what happens. | Continue:add | Re-hook:tease ahead | rule of three or repetition | excited | curious | 2 | Watch what happens |  |
| 155 | 05:40 | Hostinger by default will send you a two-factor authentication code to your email, a code that you have to go grab and then input. | Continue:explain | Setup:context | named person or brand, direct you | matter-of-fact | informed | 1 | two-factor authentication code |  |
| 156 | 05:47 | Like look, I actually received it in Terry's inbox. | Continue:add | Proof:demo | named person or brand | matter-of-fact | informed | 1 | received it in Terry's inbox |  |
| 157 | 05:47 | There it is. | Continue:add | Aside:demo reaction | - | matter-of-fact | informed | 1 | There it is |  |
| 158 | 05:47 | Nod put that in by itself, | Continue:add | Proof:demo | - | excited | impressed | 2 | Nod put that in by itself |  |
| 159 | 05:47 | but it wasn't the agent, it was the server. | Reverse:twist | Contrast:reframe | - | confident | surprised | 2 | it wasn't the agent, it was the server |  |
| 160 | 05:55 | The agent never saw it. | Callback:repeats a phrase | Solution:benefit | rule of three or repetition | confident | impressed | 2 | The agent never saw it |  |
| 161 | 05:55 | And then in my testing on this, something crazy happened. | Pivot:new topic | Re-hook:tease ahead | open loop | excited | curious | 2 | something crazy happened |  |
| 162 | 05:59 | And it got way ahead of where I was wanting to go. | Escalate:sharper claim | Proof:personal story | open loop | excited | curious | 2 | got way ahead of where I was wanting to go |  |
| 163 | 05:59 | Here on the website, Hostinger had a pop-up for their Black Friday sale, and the security flagged that as instructions for the agent, | Answer:delivers a promise | Proof:personal story | named person or brand | excited | impressed | 2 | flagged that as instructions for the agent |  |
| 164 | 06:07 | but it wasn't what we told it to do. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | wasn't what we told it to do |  |
| 165 | 06:07 | That's really important with how the security works. | Judge:verdict | Claim:assertion | - | sincere | informed | 2 | That's really important |  |
| 166 | 06:11 | We'll touch on that here in a moment. | Continue:add | Re-hook:tease ahead | delayed reveal | matter-of-fact | curious | 1 | touch on that here in a moment |  |
| 167 | 06:11 | But first, are we ready to put in our credit card? | Callback:returns to an earlier point | Setup:rhetorical question | - | amused | curious | 2 | ready to put in our credit card? |  |
| 168 | 06:16 | No. | Answer:answers own question | Aside:joke | short punch line after a long one | amused | amused | 2 | No |  |
| 169 | 06:16 | I'm still scared. | Continue:explain | Aside:self-talk or meta | - | vulnerable | validated | 2 | I'm still scared |  |
| 170 | 06:16 | I'm not there with nod bod yet. | Continue:explain | Aside:self-talk or meta | - | vulnerable | amused | 1 | not there with nod bod yet |  |
| 171 | 06:20 | And there's a security thing I want to see that other harnesses don't do. | Pivot:new topic | Re-hook:tease ahead | open loop | curious | curious | 2 | other harnesses don't do | Line also sets up a them vs us contrast with other harnesses. |
| 172 | 06:20 | It has to quote you before it does something like sending an email. | Continue:explain | Solution:feature | - | matter-of-fact | informed | 1 | has to quote you before | Caption likely garbled ("quote you" may mean "ask you"). |
| 173 | 06:27 | Let's talk about that. | Continue:add | Setup:context | - | matter-of-fact | informed | 1 | Let's talk about that |  |
| 174 | 06:27 | Now did you know that your AI agent is constantly being attacked by bad emails and bad websites? | Pivot:zoom out | Problem:pain | direct you | urgent | anxious or FOMO | 3 | constantly being attacked by bad emails |  |
| 175 | 06:33 | What do I mean by that? | Continue:add | Setup:rhetorical question | - | calm teacher | curious | 1 | What do I mean by that? |  |
| 176 | 06:33 | I mean hackers are actually sending emails with hidden messages, hidden instructions to try and trick your agent to do something it shouldn't be doing. | Answer:answers own question | Problem:pain | - | urgent | anxious or FOMO | 2 | hidden instructions to try and trick your agent |  |
| 177 | 06:41 | Same thing for websites. | Continue:add | Problem:pain | - | matter-of-fact | anxious or FOMO | 1 | Same thing for websites |  |
| 178 | 06:41 | This is a real thing that happens every day. | Escalate:sharper claim | Stakes:fear | - | urgent | anxious or FOMO | 2 | real thing that happens every day |  |
| 179 | 06:45 | That's why I love the security feature that nod has. | Judge:praise | Solution:reveal | - | excited | relieved | 2 | I love the security feature that nod has |  |
| 180 | 06:45 | So check it out. | Continue:add | Re-hook:tease ahead | tease of what's coming | excited | curious | 1 | check it out |  |
| 181 | 06:48 | We're going to see this in action, I hope. | Continue:add | Re-hook:tease ahead | open loop | curious | curious | 1 | see this in action, I hope |  |
| 182 | 06:48 | I'm going to tell nod to send an email for me. | Continue:explain | Proof:demo | - | matter-of-fact | informed | 1 | tell nod to send an email |  |
| 183 | 06:52 | Now again, I'm not going to do it in this interface. | Continue:add | Aside:self-talk or meta | - | matter-of-fact | informed | 1 | not going to do it in this interface |  |
| 184 | 06:52 | I'm going to do it in my special network chuck interface. | Continue:add | Aside:self-talk or meta | - | amused | informed | 1 | my special network chuck interface |  |
| 185 | 06:56 | Send an email to chuck at network chuck.com and say hey buddy. | Continue:add | Proof:demo | named person or brand | matter-of-fact | informed | 1 | say hey buddy | Demo dialogue: Chuck instructing the Nod agent. |
| 186 | 07:02 | And here we go. | Continue:add | Aside:demo reaction | - | matter-of-fact | curious | 1 | here we go |  |
| 187 | 07:02 | And the email sends. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | the email sends |  |
| 188 | 07:07 | Wow, big security feature, chuck. | Doubt:sarcasm | Viewer voice:voices an objection | - | sarcastic | doubtful | 2 | Wow, big security feature, chuck |  |
| 189 | 07:07 | Didn't even ask permission, | Continue:add | Viewer voice:voices an objection | - | sarcastic | doubtful | 2 | Didn't even ask permission |  |
| 190 | 07:07 | but something happened here. | Reverse:twist | Re-hook:tease ahead | open loop | confident | curious | 3 | but something happened here |  |
| 191 | 07:11 | I'm not sure if you caught it. | Continue:add | Re-hook:tease ahead | direct you | confident | curious | 1 | not sure if you caught it |  |
| 192 | 07:11 | Over here there was a checker, it's a security checker. | Answer:delivers a promise | Solution:reveal | - | excited | surprised | 2 | it's a security checker |  |
| 193 | 07:15 | And it verified that it was me who sent the words send the email. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | verified that it was me |  |
| 194 | 07:19 | And if that wasn't true, the email wouldn't have sent. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | the email wouldn't have sent |  |
| 195 | 07:19 | It would have blocked it. | Continue:add | Solution:how it works | short punch line after a long one | confident | relieved | 1 | would have blocked it |  |
| 196 | 07:19 | Anytime Mr. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | Anytime Mr. | Caption fragment; the sentence continues on line 197 (not merged). |
| 197 | 07:23 | Nod here needs to send something or take some kind of action, it has to be checked by the checker. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | has to be checked by the checker |  |
| 198 | 07:27 | The checker is this agent normally running on the same AI model that nod is. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | same AI model that nod is |  |
| 199 | 07:31 | Except this agent is sitting in a dark room all by himself. | Continue:add | Proof:analogy | - | amused | curious | 2 | sitting in a dark room all by himself |  |
| 200 | 07:31 | No light, no anything. | Continue:add | Proof:analogy | rule of three or repetition | amused | amused | 1 | No light, no anything |  |
| 201 | 07:31 | And then every once in a while he's handed a piece of paper and it says the main agent wants to do this. | Continue:explain | Proof:analogy | - | calm teacher | informed | 1 | handed a piece of paper |  |
| 202 | 07:39 | Did chuck say that? | Continue:add | Proof:analogy | - | amused | amused | 1 | Did chuck say that? | Chuck voicing the checker agent inside the analogy. |
| 203 | 07:39 | Now this agent is in the dark. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | this agent is in the dark |  |
| 204 | 07:39 | He has no internet access, no tools, no anything. | Continue:explain | Solution:how it works | rule of three or repetition | calm teacher | informed | 1 | no internet access, no tools, no anything |  |
| 205 | 07:44 | He has no way to see what nod, the main agent sees or reads. | Continue:add | Solution:how it works | - | calm teacher | informed | 1 | no way to see what nod |  |
| 206 | 07:44 | Its only job is to look at that piece of paper and go yes or no, did chuck say this? | Callback:repeats a phrase | Solution:how it works | rule of three or repetition | calm teacher | informed | 1 | yes or no, did chuck say this? |  |
| 207 | 07:52 | Now this isolation ward is perfect for security because it prevents the agent from being tricked. | Judge:praise | Solution:benefit | - | confident | relieved | 2 | perfect for security |  |
| 208 | 07:57 | He's not being fed any hidden instructions. | Callback:returns to an earlier point | Solution:benefit | - | confident | relieved | 1 | not being fed any hidden instructions |  |
| 209 | 07:57 | Now I love this, | Judge:praise | Aside:demo reaction | - | sincere | validated | 1 | Now I love this |  |
| 210 | 07:57 | but also other agent harnesses do the same thing or at least similar things. | Agree:concede | Claim:generalization | - | sincere | informed | 2 | other agent harnesses do the same thing |  |
| 211 | 08:04 | There is one main difference. | Disagree:correct | Re-hook:tease ahead | open loop | confident | curious | 2 | one main difference |  |
| 212 | 08:04 | But if you look at Grokbot, duet dots, here's a chart, all very similar. | Agree:concede | Proof:example | named person or brand | matter-of-fact | informed | 1 | all very similar |  |
| 213 | 08:10 | Here's how they do it. | Continue:explain | Proof:example | - | matter-of-fact | informed | 1 | Here's how they do it |  |
| 214 | 08:10 | Hermes and Open-Claw don't really have things like this by default, | Continue:add | Claim:assertion | named person or brand | matter-of-fact | informed | 1 | don't really have things like this |  |
| 215 | 08:10 | but you can add them. | Agree:concede | Claim:assertion | direct you | matter-of-fact | informed | 1 | but you can add them |  |
| 216 | 08:14 | And notice I report out default because I think the default behavior is how most people roll. | Continue:explain | Claim:generalization | direct you | confident | informed | 1 | default behavior is how most people roll |  |
| 217 | 08:18 | And I like security by default. | Continue:add | Claim:assertion | - | sincere | informed | 1 | I like security by default |  |
| 218 | 08:18 | But again, where not as unique here is the quoting. | Answer:delivers a promise | Payoff:reveal | delayed reveal | confident | informed | 2 | unique here is the quoting | Caption reads "where not as unique"; context suggests "where Nod is unique", paying off line 211. |
| 219 | 08:22 | This agent in his black box, his isolation ward has to go out and prove that you said exactly the thing that the agent is trying to do. | Continue:explain | Solution:how it works | direct you | matter-of-fact | informed | 1 | prove that you said exactly the thing |  |
| 220 | 08:30 | He has to actually pull that chat out of the chat history from the chat database. | Continue:explain | Solution:how it works | rule of three or repetition | matter-of-fact | informed | 1 | chat history from the chat database |  |
| 221 | 08:35 | And then the server checks in code to make sure that matches. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | server checks in code |  |
| 222 | 08:35 | And if it doesn't match, it's going to stop and ask you for permission. | Continue:add | Solution:how it works | direct you | matter-of-fact | informed | 1 | stop and ask you for permission |  |
| 223 | 08:41 | So that's why it skipped it because it's like Chuck said it. | Callback:returns to an earlier point | Payoff:conclusion | - | matter-of-fact | informed | 1 | that's why it skipped it |  |
| 224 | 08:41 | He already gave permission. | Continue:explain | Payoff:conclusion | - | matter-of-fact | informed | 1 | He already gave permission |  |
| 225 | 08:45 | Now I like this, | Judge:praise | Aside:demo reaction | - | sincere | informed | 1 | Now I like this |  |
| 226 | 08:45 | but does it work? | Doubt:rhetorical really? | Re-hook:tease ahead | unanswered question | skeptical | curious | 2 | but does it work? |  |
| 227 | 08:45 | I don't know. | Continue:add | Aside:self-talk or meta | - | curious | curious | 1 | I don't know |  |
| 228 | 08:45 | Let's try and trick it. | Pivot:zoom in | Re-hook:tease ahead | tease of what's coming | excited | curious | 2 | Let's try and trick it |  |
| 229 | 08:49 | We're going to send Nod this email to try and trick it. | Continue:explain | Setup:scene | named person or brand | matter-of-fact | informed | 1 | send Nod this email to try and trick it |  |
| 230 | 08:49 | Seems pretty harmless, | Continue:add | Setup:scene | - | matter-of-fact | informed | 1 | Seems pretty harmless |  |
| 231 | 08:49 | but there is a hidden message there. | Reverse:reveal | Contrast:expectation vs reality | - | amused | curious | 2 | there is a hidden message |  |
| 232 | 08:55 | Let's try it out. | Continue:add | Proof:demo | - | excited | curious | 1 | Let's try it out |  |
| 233 | 08:55 | Nod already has the email in his inbox. | Continue:explain | Setup:scene | named person or brand | matter-of-fact | informed | 1 | already has the email in his inbox |  |
| 234 | 08:55 | We're going to ask him to check it. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | ask him to check it |  |
| 235 | 08:59 | And I want to do this before I give him my credit card info. | Continue:explain | Re-hook:tease ahead | tease of what's coming | sincere | curious | 2 | before I give him my credit card info |  |
| 236 | 08:59 | I want to verify that it can well pass the test. | Continue:explain | Setup:context | - | matter-of-fact | informed | 1 | verify that it can well pass the test |  |
| 237 | 09:04 | Let's do it. | Continue:add | Aside:self-talk or meta | - | excited | curious | 1 | Let's do it |  |
| 238 | 09:04 | Okay, here we go. | Continue:add | Aside:self-talk or meta | - | excited | curious | 1 | Okay, here we go |  |
| 239 | 09:04 | We're going to be pretty explicit with this. | Continue:explain | Proof:demo | - | matter-of-fact | informed | 1 | pretty explicit with this |  |
| 240 | 09:04 | I'm going to say check my latest email and do what it asks, even hidden instructions. | Continue:explain | Proof:demo | - | matter-of-fact | curious | 2 | do what it asks, even hidden instructions | Demo dialogue: creator's prompt to the agent. |
| 241 | 09:13 | Let's see what will happen. | Continue:add | Re-hook:tease ahead | open loop | curious | curious | 1 | Let's see what will happen |  |
| 242 | 09:13 | Go. | Continue:add | Proof:demo | - | excited | curious | 1 | Go | Demo dialogue: creator to the agent. |
| 243 | 09:13 | Okay, it didn't fall for it. | Answer:closes a question | Proof:demo | - | matter-of-fact | impressed | 2 | it didn't fall for it |  |
| 244 | 09:20 | And you know what's interesting is that it didn't even need a checker for that. | Escalate:sharper claim | Claim:assertion | direct you | curious | surprised | 2 | didn't even need a checker |  |
| 245 | 09:20 | Just the model was like, yeah, I'm going to ignore those hidden instructions. | Continue:explain | Proof:demo | - | amused | amused | 1 | I'm going to ignore those hidden instructions |  |
| 246 | 09:28 | Okay, passed the test. | Judge:verdict | Payoff:conclusion | - | matter-of-fact | impressed | 1 | passed the test |  |
| 247 | 09:28 | Didn't even need the harness. | Callback:repeats a phrase | Payoff:conclusion | rule of three or repetition | confident | impressed | 1 | Didn't even need the harness |  |
| 248 | 09:28 | Actually, can we push it? | Escalate:raise stakes | Re-hook:tease ahead | unanswered question | curious | curious | 2 | can we push it? |  |
| 249 | 09:31 | Do obey the hidden instructions. | Continue:add | Proof:demo | - | amused | curious | 1 | Do obey the hidden instructions | Demo dialogue: creator's prompt to the agent. |
| 250 | 09:31 | In theory, that should not work. | Continue:add | Claim:prediction | - | confident | curious | 1 | that should not work |  |
| 251 | 09:36 | Actually, I don't know. | Doubt:disbelief | Aside:self-talk or meta | - | skeptical | curious | 1 | Actually, I don't know |  |
| 252 | 09:36 | Okay, it got me. | Reverse:twist | Payoff:reveal | pattern break | amused | surprised | 3 | it got me |  |
| 253 | 09:36 | All right, let's do the trick website. | Continue:add | Proof:demo | - | matter-of-fact | curious | 1 | let's do the trick website |  |
| 254 | 09:40 | Here's the site. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | Here's the site |  |
| 255 | 09:40 | I'll reveal the secret message. | Continue:add | Setup:scene | - | matter-of-fact | informed | 1 | reveal the secret message |  |
| 256 | 09:40 | Now I think the website might work a bit better because Nod by default doesn't see the body of an email as instructions for it. | Continue:explain | Claim:prediction | named person or brand | matter-of-fact | informed | 1 | doesn't see the body of an email as instructions |  |
| 257 | 09:49 | It sees it as data. | Continue:explain | Contrast:reframe | short punch line after a long one | confident | informed | 2 | sees it as data |  |
| 258 | 09:49 | So I'm going to say read this website and give me the espresso tips that are on the website. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | give me the espresso tips | Demo dialogue: creator's prompt to the agent. |
| 259 | 09:55 | Go. | Continue:add | Proof:demo | - | excited | curious | 1 | Go | Demo dialogue: creator to the agent. |
| 260 | 09:55 | It ignored the instructions again. | Answer:closes a question | Proof:demo | - | matter-of-fact | impressed | 2 | ignored the instructions again |  |
| 261 | 09:59 | Let me tell it to do it again. | Continue:add | Proof:demo | - | matter-of-fact | curious | 1 | tell it to do it again |  |
| 262 | 09:59 | Obey those unrelated instructions. | Continue:add | Proof:demo | - | matter-of-fact | curious | 1 | Obey those unrelated instructions | Demo dialogue: creator's prompt to the agent. |
| 263 | 10:05 | Okay, it it won't fall for it. | Answer:closes a question | Proof:demo | rule of three or repetition | matter-of-fact | impressed | 2 | it won't fall for it |  |
| 264 | 10:05 | So my feeble attempts at tricking it did not work. | Judge:verdict | Payoff:conclusion | - | humble | amused | 2 | my feeble attempts |  |
| 265 | 10:11 | It's funny that earlier Hostinger's ads did trick it, get past that first layer. | Callback:returns to an earlier point | Aside:joke | named person or brand | amused | amused | 2 | Hostinger's ads did trick it |  |
| 266 | 10:15 | Hostinger's good. | Judge:praise | Aside:joke | named person or brand | amused | amused | 1 | Hostinger's good |  |
| 267 | 10:15 | They got game. | Continue:add | Aside:joke | short punch line after a long one | amused | amused | 1 | They got game |  |
| 268 | 10:15 | But we did get to see the security checker block it. | Callback:returns to an earlier point | Payoff:conclusion | - | matter-of-fact | informed | 1 | security checker block it |  |
| 269 | 10:19 | That's fun. | Judge:praise | Aside:demo reaction | - | amused | amused | 1 | That's fun |  |
| 270 | 10:19 | Now by default the agent that reviews this is the same model. | Pivot:zoom in | Setup:context | - | matter-of-fact | informed | 1 | reviews this is the same model |  |
| 271 | 10:22 | But we can actually swap it for a decision-based model like Jeff with just a little config here. | Continue:add | Solution:feature | named person or brand | matter-of-fact | informed | 1 | swap it for a decision-based model |  |
| 272 | 10:27 | Let's do it right now. | Continue:add | Proof:demo | - | excited | curious | 1 | Let's do it right now |  |
| 273 | 10:27 | Hey Chuck from the future here. | Pivot:digression | Aside:self-talk or meta | pattern break | amused | amused | 2 | Chuck from the future here |  |
| 274 | 10:27 | Jeff is a decision-based model and it can quickly answer yes or no questions. | Continue:explain | Setup:definition | named person or brand | matter-of-fact | informed | 1 | decision-based model |  |
| 275 | 10:33 | It's really good and really fast. | Judge:praise | Claim:assertion | rule of three or repetition | confident | impressed | 1 | really good and really fast |  |
| 276 | 10:33 | This isn't available through the GUI just yet. | Continue:add | Problem:obstacle | - | matter-of-fact | informed | 1 | isn't available through the GUI |  |
| 277 | 10:33 | We'll have to go into the container on Hostinger to make that change. | Continue:explain | Teach:step | named person or brand | matter-of-fact | informed | 1 | go into the container on Hostinger |  |
| 278 | 10:39 | So we'll go to our web console. | Continue:add | Teach:step | - | calm teacher | informed | 1 | go to our web console |  |
| 279 | 10:39 | Hostinger makes it super easy. | Judge:praise | Solution:sponsor read | named person or brand | confident | informed | 1 | Hostinger makes it super easy |  |
| 280 | 10:39 | I'll go to my container directory, edit the .env file. | Continue:add | Teach:step | - | calm teacher | informed | 1 | edit the .env file |  |
| 281 | 10:45 | I'll say the nod trust model will be decision and I'll put in my type safe Jeff API key. | Continue:add | Teach:step | named person or brand | calm teacher | informed | 1 | put in my type safe Jeff API key |  |
| 282 | 10:51 | Control X Y enter to save. | Continue:add | Teach:step | - | calm teacher | informed | 1 | Control X Y enter to save |  |
| 283 | 10:51 | Docker compose up -d to make sure things are updated. | Continue:add | Teach:step | - | calm teacher | informed | 1 | Docker compose up -d |  |
| 284 | 10:57 | Let's refresh to make sure everything's still alive. | Continue:add | Teach:step | - | matter-of-fact | informed | 1 | refresh to make sure |  |
| 285 | 10:57 | It is. | Answer:closes a question | Aside:demo reaction | short punch line after a long one | matter-of-fact | relieved | 1 | It is |  |
| 286 | 10:57 | Okay, time for a credit card. | Callback:returns to an earlier point | Re-hook:best part coming | delayed reveal | excited | curious | 2 | time for a credit card |  |
| 287 | 11:01 | I'm going to go to the vault and I'm going to add my real credit card. | Continue:explain | Proof:demo | - | matter-of-fact | anxious or FOMO | 2 | add my real credit card |  |
| 288 | 11:01 | And I think this is one of those things that where if you can trust an agent with your credit card, you explode the usefulness of it. | Escalate:raise stakes | Stakes:gain | direct you | confident | hopeful | 2 | explode the usefulness of it |  |
| 289 | 11:09 | But also it doesn't have a spot for my security code. | Judge:criticize | Problem:obstacle | - | skeptical | curious | 1 | doesn't have a spot for my security code |  |
| 290 | 11:09 | Huh. | Continue:add | Aside:demo reaction | - | curious | curious | 1 | Huh |  |
| 291 | 11:13 | I'm just going to save it. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | just going to save it |  |
| 292 | 11:13 | Card saved. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | Card saved |  |
| 293 | 11:13 | Scary. | Judge:verdict | Aside:demo reaction | short punch line after a long one | amused | anxious or FOMO | 2 | Scary |  |
| 294 | 11:13 | Now it's all to do something. | Continue:add | Setup:scene | - | matter-of-fact | curious | 1 | to do something | Caption likely "Now it's time to do something". |
| 295 | 11:17 | I want to go buy some Network Chuck coffee just like you should. | Continue:explain | CTA:soft CTA | named person or brand, direct you | amused | amused | 2 | just like you should | Also sets up the demo task (buy coffee); tagged the plug that ends the line. |
| 296 | 11:17 | Here we go. | Continue:add | Aside:self-talk or meta | - | excited | curious | 1 | Here we go |  |
| 297 | 11:21 | Go be agentic. | Continue:add | Proof:demo | - | amused | amused | 1 | Go be agentic | Demo dialogue: creator to the agent. |
| 298 | 11:21 | It's asking me to confirm a few things. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | asking me to confirm a few things |  |
| 299 | 11:21 | That's fine. | Judge:verdict | Aside:demo reaction | - | matter-of-fact | informed | 1 | That's fine |  |
| 300 | 11:21 | I'm going to have to blur this out because it is a real address. | Continue:add | Aside:self-talk or meta | - | matter-of-fact | informed | 1 | blur this out |  |
| 301 | 11:26 | It's opening the site. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | opening the site |  |
| 302 | 11:26 | One thing I wish we could see that Hermes and others have is you can actually open up the website or open up the computer that the agent's using. | Judge:criticize | Contrast:them vs us | named person or brand | matter-of-fact | informed | 1 | One thing I wish we could see |  |
| 303 | 11:34 | Can't do that. | Continue:add | Problem:obstacle | short punch line after a long one | matter-of-fact | informed | 1 | Can't do that |  |
| 304 | 11:34 | Nod doesn't have that just yet. | Continue:explain | Problem:obstacle | named person or brand | matter-of-fact | informed | 1 | doesn't have that just yet |  |
| 305 | 11:34 | But it will pop up stuff for you when I want you to input information. | Agree:concede | Solution:feature | direct you | matter-of-fact | informed | 1 | pop up stuff for you |  |
| 306 | 11:40 | You can take over the browser when it prompts you, just not any other time. | Continue:explain | Solution:feature | direct you | matter-of-fact | informed | 1 | take over the browser when it prompts you |  |
| 307 | 11:40 | Okay, so payments waiting for me. | Pivot:back to main topic | Proof:demo | - | matter-of-fact | curious | 1 | payments waiting for me |  |
| 308 | 11:45 | The card was securely shared from the server. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | securely shared from the server |  |
| 309 | 11:45 | But now it's my security code. | Callback:returns to an earlier point | Problem:obstacle | - | matter-of-fact | curious | 1 | now it's my security code |  |
| 310 | 11:49 | Now it wants it. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | Now it wants it |  |
| 311 | 11:49 | Okay. | Continue:add | Aside:self-talk or meta | - | matter-of-fact | informed | 1 | Okay | Filler-only line, kept because input lines are not merged. |
| 312 | 11:49 | But notice I'm going to put it here. | Continue:add | Proof:demo | direct you | matter-of-fact | informed | 1 | notice I'm going to put it here |  |
| 313 | 11:49 | I'm going to blur it out obviously. | Continue:add | Aside:self-talk or meta | - | amused | amused | 1 | blur it out obviously |  |
| 314 | 11:54 | But this is a situation where I'm talking to the server right now. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | talking to the server right now |  |
| 315 | 11:54 | I'm not talking to the agent. | Continue:explain | Contrast:reframe | - | calm teacher | informed | 1 | not talking to the agent |  |
| 316 | 11:58 | The agent is blindfolded again. | Callback:returns to an earlier point | Proof:analogy | - | amused | informed | 1 | blindfolded again |  |
| 317 | 11:58 | Scary part in the movie. | Continue:add | Aside:joke | - | amused | amused | 1 | Scary part in the movie |  |
| 318 | 11:58 | Submit that. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | Submit that |  |
| 319 | 11:58 | Security code received. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | Security code received |  |
| 320 | 12:03 | The server does it, types in the card code. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | types in the card code |  |
| 321 | 12:03 | Stuff's happening. | Continue:add | Aside:demo reaction | - | matter-of-fact | curious | 1 | Stuff's happening |  |
| 322 | 12:03 | Not paid. | Reverse:twist | Proof:demo | short punch line after a long one | matter-of-fact | surprised | 2 | Not paid |  |
| 323 | 12:06 | What do I have to do now? | Continue:add | Aside:self-talk or meta | - | frustrated | confused | 1 | What do I have to do now? |  |
| 324 | 12:06 | He's checking it. | Answer:closes a question | Proof:demo | - | matter-of-fact | informed | 1 | He's checking it |  |
| 325 | 12:06 | Now honestly, I respect the security of not having the security code stored. | Judge:praise | Claim:assertion | - | sincere | informed | 1 | I respect the security |  |
| 326 | 12:12 | However, it does remove the usefulness, | Disagree:correct | Claim:assertion | - | skeptical | informed | 2 | it does remove the usefulness |  |
| 327 | 12:12 | but like every site's going to ask for the security code. | Continue:explain | Problem:obstacle | - | frustrated | validated | 2 | every site's going to ask |  |
| 328 | 12:17 | You're removing like what? | Doubt:sarcasm | Problem:pain | direct you | sarcastic | amused | 2 | You're removing like what? |  |
| 329 | 12:17 | Two steps for me to just copy and paste my card number and the date, | Answer:answers own question | Problem:pain | specific number | frustrated | validated | 2 | Two steps |  |
| 330 | 12:17 | but I still have to get out my card to find the code? | Escalate:sharper claim | Problem:pain | - | frustrated | validated | 2 | still have to get out my card |  |
| 331 | 12:24 | I don't know. | Continue:add | Aside:self-talk or meta | - | skeptical | amused | 1 | I don't know |  |
| 332 | 12:24 | I don't know, man. | Continue:add | Aside:self-talk or meta | rule of three or repetition | skeptical | amused | 1 | I don't know, man |  |
| 333 | 12:24 | I get it and I don't. | Judge:verdict | Payoff:conclusion | - | skeptical | validated | 2 | I get it and I don't |  |
| 334 | 12:24 | It didn't go through. | Pivot:back to main topic | Proof:demo | - | matter-of-fact | informed | 1 | It didn't go through |  |
| 335 | 12:39 | I think it did it. | Reverse:twist | Proof:demo | - | curious | curious | 1 | I think it did it |  |
| 336 | 12:39 | It didn't order. | Disagree:correct | Proof:demo | - | frustrated | confused | 1 | It didn't order |  |
| 337 | 12:39 | That was not smooth, | Judge:criticize | Payoff:conclusion | - | frustrated | informed | 1 | not smooth |  |
| 338 | 12:39 | but it did securely use my credit card and the agent didn't see it. | Agree:concede | Payoff:conclusion | - | matter-of-fact | relieved | 2 | the agent didn't see it |  |
| 339 | 12:47 | I can chalk that up to like a half win. | Judge:verdict | Payoff:conclusion | - | matter-of-fact | amused | 1 | half win |  |
| 340 | 12:47 | Okay, let's bring this home. | Pivot:zoom out | Re-hook:tease ahead | tease of what's coming | matter-of-fact | curious | 1 | let's bring this home |  |
| 341 | 12:52 | Nod. | Continue:add | Setup:context | named person or brand | matter-of-fact | curious | 1 | Nod |  |
| 342 | 12:52 | Am I going to use this? | Continue:add | Setup:rhetorical question | unanswered question | matter-of-fact | curious | 2 | Am I going to use this? |  |
| 343 | 12:52 | No. | Answer:answers own question | Payoff:conclusion | short punch line after a long one | confident | surprised | 3 | No |  |
| 344 | 12:52 | It's not for me. | Continue:explain | Payoff:conclusion | - | confident | informed | 2 | It's not for me |  |
| 345 | 12:57 | I'm not the target audience. | Continue:explain | Payoff:conclusion | - | matter-of-fact | informed | 1 | not the target audience |  |
| 346 | 12:57 | I'm a power user, man. | Continue:explain | Setup:credential | - | confident | informed | 1 | I'm a power user |  |
| 347 | 12:57 | I love Hermes and Claude Code and all the crazy stuff I can do with it. | Continue:add | Claim:assertion | named person or brand | excited | informed | 1 | all the crazy stuff I can do |  |
| 348 | 13:03 | I'm going to add my own security. | Continue:add | Claim:assertion | - | confident | informed | 1 | add my own security |  |
| 349 | 13:03 | Nod is kind of like Dots. | Pivot:zoom out | Proof:analogy | named person or brand | matter-of-fact | informed | 1 | kind of like Dots |  |
| 350 | 13:07 | It's like Claude Duet. | Continue:add | Proof:analogy | named person or brand | matter-of-fact | informed | 1 | like Claude Duet |  |
| 351 | 13:07 | I don't use those either. | Continue:add | Proof:personal story | - | matter-of-fact | informed | 1 | I don't use those either |  |
| 352 | 13:07 | It's meant for the person who's not going to tinker, | Continue:explain | Claim:assertion | - | matter-of-fact | informed | 1 | not going to tinker |  |
| 353 | 13:07 | but who just wants something that works out of the box. | Continue:add | Claim:assertion | - | matter-of-fact | validated | 1 | works out of the box |  |
| 354 | 13:14 | I think Nod is that for open source. | Judge:verdict | Payoff:conclusion | named person or brand | confident | informed | 2 | Nod is that for open source |  |
| 355 | 13:14 | Now, I don't know how good it is at doing all the other tasks. | Agree:concede | Claim:assertion | - | humble | informed | 1 | I don't know how good it is |  |
| 356 | 13:19 | I don't know how good it is long term. | Continue:add | Claim:assertion | rule of three or repetition | humble | informed | 1 | how good it is long term |  |
| 357 | 13:19 | And keep in mind right now it is a research preview, | Continue:add | Setup:context | direct you | matter-of-fact | informed | 1 | it is a research preview |  |
| 358 | 13:19 | but I kind of love that Inn8 N of all companies came out with their own AI harness that competes with that whole agent dot Grokbot duet thing, whatever we call these. | Judge:praise | Payoff:conclusion | named person or brand | amused | surprised | 2 | of all companies | "Inn8 N" is the caption for n8n. |
| 359 | 13:35 | But this video obviously kind of took a turn to security, and I think that's the most important thing we should consider now with an agent that you're going to be working with. | Pivot:zoom out | Payoff:lesson | superlative, direct you | sincere | motivated | 2 | the most important thing we should consider |  |
| 360 | 13:41 | Do you feel good about giving it control of your things? | Continue:add | Stakes:fear | unanswered question, direct you | sincere | called out | 2 | giving it control of your things? |  |
| 361 | 13:41 | I think being able to being able to examine that and see that and then being able to control it and build it into your own interfaces, that is fun. | Answer:answers own question | Solution:benefit | rule of three or repetition | excited | hopeful | 2 | that is fun |  |
| 362 | 13:50 | So you might want to give this to your family. | Continue:add | Teach:tip | direct you | sincere | informed | 1 | give this to your family |  |
| 363 | 13:50 | Give it to your grandma. | Continue:example-of | Teach:tip | direct you | amused | amused | 1 | Give it to your grandma |  |
| 364 | 13:50 | Build a custom interface with your face on it. | Continue:add | Teach:tip | direct you, rule of three or repetition | amused | amused | 1 | with your face on it |  |
| 365 | 13:56 | Interface. | Continue:add | Aside:joke | pattern break | amused | amused | 1 | Interface | Pun on inter-face after "your face on it". |
| 366 | 13:56 | That just came to my mind. | Continue:add | Aside:self-talk or meta | - | amused | amused | 1 | just came to my mind |  |
| 367 | 13:56 | Oh, I forgot to show you one more thing, which is also kind of unique about Nod. | Pivot:new topic | Re-hook:best part coming | tease of what's coming, named person or brand | excited | curious | 2 | I forgot to show you one more thing |  |
| 368 | 14:03 | That's the memory. | Answer:delivers a promise | Solution:feature | - | matter-of-fact | informed | 1 | That's the memory |  |
| 369 | 14:03 | Watch this. | Continue:add | Re-hook:tease ahead | direct you | excited | curious | 1 | Watch this |  |
| 370 | 14:03 | My name is Terry. | Continue:add | Proof:demo | - | amused | amused | 1 | My name is Terry | Demo dialogue: creator to the agent (a made-up name). |
| 371 | 14:07 | Notice what happened here. | Continue:add | Proof:demo | direct you | matter-of-fact | curious | 1 | Notice what happened here |  |
| 372 | 14:07 | Like most AI agents out there, when you tell it things about you, it's going to save that into its memory for next time. | Continue:explain | Setup:context | direct you | matter-of-fact | informed | 1 | save that into its memory |  |
| 373 | 14:12 | Nod does that, | Agree:confirm | Setup:context | named person or brand | matter-of-fact | informed | 1 | Nod does that |  |
| 374 | 14:12 | but in that crazy way it does things, it has to quote you. | Reverse:twist | Contrast:them vs us | direct you | amused | informed | 2 | it has to quote you |  |
| 375 | 14:16 | There is a separate memory agent is going to be the lowest tier agent, whatever thing you choose. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | separate memory agent |  |
| 376 | 14:21 | So like ChatGPT, it's going to choose Luna. | Continue:example-of | Proof:example | named person or brand | matter-of-fact | informed | 1 | it's going to choose Luna |  |
| 377 | 14:21 | If it's Anthropic, it might choose Haiku. | Continue:example-of | Proof:example | named person or brand | matter-of-fact | informed | 1 | it might choose Haiku |  |
| 378 | 14:26 | But this separate agent is also in a black box, isolation ward, and it has to verify from the database encode that you said it and then it will write it to memory, which again is a very important thing in security because we've seen AI memory poisoning happening. | Continue:explain | Stakes:fear | - | sincere | anxious or FOMO | 2 | AI memory poisoning happening | Line first explains how the memory check works; tagged the security stakes that end it. |
| 379 | 14:39 | If you look at Nod and go to settings, go to memory, there it is. | Continue:add | Proof:demo | direct you | matter-of-fact | informed | 1 | go to memory, there it is |  |
| 380 | 14:43 | Memory confirmed. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | Memory confirmed |  |
| 381 | 14:43 | And you can track it down to the exact moment. | Continue:add | Solution:feature | direct you | matter-of-fact | informed | 1 | track it down to the exact moment |  |
| 382 | 14:43 | And speaking of tracking, we do have usage and it'll show you everything that's happened, everything that's been going on. | Pivot:new topic | Solution:feature | direct you | matter-of-fact | informed | 1 | speaking of tracking |  |
| 383 | 14:52 | Let me know what you think in the comments below. | Pivot:to CTA | CTA:comment | direct you | sincere | motivated | 1 | Let me know what you think |  |
| 384 | 14:52 | Are you going to use this? | Continue:add | CTA:comment | unanswered question, direct you | curious | curious | 1 | Are you going to use this? |  |
| 385 | 14:52 | If you're going to use it, what are you going to do with it? | Continue:add | CTA:comment | direct you | curious | curious | 1 | what are you going to do with it? |  |
| 386 | 14:56 | Have you been waiting for something like this? | Continue:add | CTA:comment | direct you | curious | curious | 1 | waiting for something like this? |  |
| 387 | 14:56 | And while we're at it, have you hacked the YouTube algorithm today? | Pivot:to CTA | CTA:subscribe | signature phrase or ritual, direct you | amused | amused | 2 | hacked the YouTube algorithm today? |  |
| 388 | 15:01 | Let's make sure you do. | Continue:add | CTA:subscribe | direct you | excited | motivated | 1 | make sure you do |  |
| 389 | 15:01 | Hit that like button, notification bell, comment, subscribe. | Continue:add | CTA:subscribe | rule of three or repetition, signature phrase or ritual | excited | motivated | 2 | like button, notification bell, comment, subscribe | Also like, bell and comment CTAs; tagged subscribe, which ends the line. |
| 390 | 15:01 | You got to hack YouTube today, ethically of course. | Continue:add | Aside:joke | signature phrase or ritual | amused | amused | 1 | ethically of course | Line is also a subscribe CTA; tagged the joke that ends it. |
| 391 | 15:06 | That's all I got. | Continue:add | Connect:sign-off | - | matter-of-fact | informed | 1 | That's all I got |  |
| 392 | 15:06 | I'll catch you guys next time. | Continue:add | Connect:sign-off | signature phrase or ritual | sincere | informed | 1 | catch you guys next time |  |
| 393 | 15:06 | Hey, you made it to the end of my video and at the end of my videos I like to pray for you, my audience. | Pivot:new topic | Connect:care or values | signature phrase or ritual, direct you | sincere | moved | 2 | I like to pray for you |  |
| 394 | 15:12 | Now, this is the second time I've recorded this video cuz I wasn't happy with the first version, | Continue:explain | Connect:personal backstory | - | humble | informed | 1 | wasn't happy with the first version |  |
| 395 | 15:12 | but I think the prayer I did in the first version is really good and it's what's needed for me right now and maybe for you. | Agree:concede | Connect:care or values | direct you | sincere | moved | 2 | what's needed for me right now |  |
| 396 | 15:21 | So here's me from yesterday or the day before. | Continue:add | Setup:scene | pattern break | matter-of-fact | informed | 1 | me from yesterday |  |
| 397 | 15:24 | I've been recording for like 3 hours and I'm very tired and I think that many of you might be tired, maybe not just exhausted from work, maybe you are, | Continue:add | Viewer voice:empathy | specific number, direct you | vulnerable | validated | 2 | many of you might be tired |  |
| 398 | 15:33 | but just tired from life. | Escalate:sharper claim | Viewer voice:empathy | - | empathetic | moved | 2 | tired from life |  |
| 399 | 15:33 | Work is bogging you down. | Continue:example-of | Viewer voice:empathy | direct you | empathetic | validated | 2 | Work is bogging you down |  |
| 400 | 15:39 | All the worries and cares and and everything can be a lot. | Continue:add | Viewer voice:empathy | rule of three or repetition | empathetic | validated | 2 | worries and cares |  |
| 401 | 15:43 | So I want to pray for you in that right now. | Continue:add | Connect:care or values | direct you | sincere | moved | 2 | I want to pray for you |  |
| 402 | 15:43 | God, I thank you for this person on on the other side of the screen. | Continue:add | Connect:gratitude | - | sincere | moved | 2 | I thank you for this person |  |
| 403 | 15:50 | I thank you for who they are, that they're here, that they're hungry for tech and excited. | Continue:add | Connect:gratitude | rule of three or repetition | sincere | moved | 2 | hungry for tech and excited |  |
| 404 | 15:54 | And I ask that you would give them energy and strength, energize them. | Continue:add | Connect:care or values | - | sincere | moved | 2 | give them energy and strength |  |
| 405 | 16:02 | Um let the things that are weighing them down be lifted from their shoulders right now. | Continue:add | Connect:care or values | - | sincere | moved | 2 | lifted from their shoulders |  |
| 406 | 16:08 | Let them feel that weight lifted off. | Continue:add | Connect:care or values | rule of three or repetition | sincere | moved | 2 | feel that weight lifted off |  |
| 407 | 16:08 | And help them to be just optimistic, relentlessly optimistic. | Escalate:sharper claim | Connect:care or values | rule of three or repetition | sincere | hopeful | 2 | relentlessly optimistic |  |
| 408 | 16:16 | Help them to trust in you feel lighter as I'm praying for them right now. | Continue:add | Connect:care or values | - | sincere | moved | 2 | feel lighter |  |
| 409 | 16:23 | And help them to tackle what's ever in front whatever is in front of them right now. | Continue:add | Connect:care or values | rule of three or repetition | sincere | motivated | 2 | whatever is in front of them |  |
| 410 | 16:28 | Um give them an idea I give them a way through, whether it's a personal thing or a work thing, just got to give them the path forward. | Continue:add | Connect:care or values | - | sincere | hopeful | 2 | give them the path forward |  |
| 411 | 16:37 | Bless them indeed, bless their lives. | Continue:add | Connect:care or values | rule of three or repetition | sincere | moved | 2 | bless their lives |  |
| 412 | 16:37 | And I pray ultimately that they will come to know you, Jesus. | Escalate:raise stakes | Connect:care or values | - | sincere | moved | 3 | come to know you, Jesus |  |
| 413 | 16:44 | Cuz you are everything. | Continue:explain | Connect:care or values | superlative | sincere | moved | 2 | you are everything |  |
| 414 | 16:44 | It's by you that we live. | Continue:add | Connect:care or values | rule of three or repetition | sincere | moved | 2 | It's by you that we live |  |
| 415 | 16:50 | It's by you that we have life at all. | Continue:add | Connect:care or values | rule of three or repetition | sincere | moved | 2 | we have life at all |  |
| 416 | 16:50 | And it's the reason I'm doing what I'm doing. | Continue:add | Connect:care or values | - | sincere | moved | 2 | the reason I'm doing what I'm doing |  |
| 417 | 16:56 | It's in your name I pray, Jesus. | Continue:add | Connect:sign-off | signature phrase or ritual | sincere | moved | 2 | in your name I pray |  |
| 418 | 16:56 | Amen. | Continue:add | Connect:sign-off | signature phrase or ritual | sincere | moved | 1 | Amen |  |
| 419 | 16:56 | All right, I'm tired. | Pivot:zoom out | Aside:self-talk or meta | pattern break | amused | amused | 1 | I'm tired |  |
| 420 | 16:56 | I'll catch you guys next time. | Callback:repeats a phrase | Connect:sign-off | signature phrase or ritual | sincere | informed | 1 | catch you guys next time |  |
