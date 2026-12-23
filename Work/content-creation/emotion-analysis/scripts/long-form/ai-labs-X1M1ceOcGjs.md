# Google's New Way Of Using Claude Code Is Actually Insane

AI LABS · long form · `X1M1ceOcGjs` · [link](https://www.youtube.com/watch?v=X1M1ceOcGjs)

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
| 163 | 3 | 6 | 0 | 5 | 5 | 16 | 39 | 5 | 12 | 96 | 1.33 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: matter-of-fact 106, confident 26, calm teacher 23, sincere 7, empathetic 1
- Viewer feelings (hypothesis): informed 115, curious 12, impressed 8, wanting 7, validated 7, surprised 3, relieved 3, called out 2, hopeful 2, anxious or FOMO 2, motivated 1, doubtful 1
- Moves: Continue 109, Pivot 20, Answer 8, Disagree 6, Escalate 5, Reverse 5, Callback 4, Agree 3, Judge 2, Start 1
- Functions: Solution 55, Proof 31, Teach 21, Problem 18, Setup 8, CTA 6, Claim 5, Contrast 5, Connect 4, Hook 3, Payoff 3, Re-hook 3, Stakes 1

## Hook

- "Google's really stepped up its design game and it's put out a set of skills that change how AI agents design by default." (00:00): Hook:bold claim; devices: named person or brand; creator confident, viewer likely curious (intensity 3)
- "Google even tested these skills on Opus 5.5 and the results show how much the agent gets wrong when it builds on its own." (00:18): Hook:curiosity gap; devices: named person or brand, open loop; creator confident, viewer likely curious (intensity 2)
- "And by the end of this video, you'll know what each part of the kit does and how to make sure your agent actually uses it." (00:36): Hook:outcome promise; devices: direct you, tease of what's coming; creator confident, viewer likely hopeful (intensity 2)

## Emotion curve (viewer feeling and intensity)

| Part of video | Starts | Main viewer feelings (lines) | Mean intensity |
|---|---|---|---|
| 0-10% | 00:00 | informed (7), curious (3) | 1.69 |
| 10-20% | 01:41 | informed (16) | 1.00 |
| 20-30% | 02:40 | informed (11), impressed (2) | 1.25 |
| 30-40% | 04:04 | informed (8), validated (2) | 1.65 |
| 40-50% | 05:16 | informed (9), wanting (3) | 1.44 |
| 50-60% | 06:45 | informed (11), impressed (2) | 1.38 |
| 60-70% | 07:58 | informed (15), doubtful (1) | 1.18 |
| 70-80% | 09:37 | informed (8), curious (3) | 1.56 |
| 80-90% | 11:09 | informed (14), hopeful (1) | 1.12 |
| 90-100% | 12:25 | informed (16), wanting (1) | 1.06 |

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | Google's really stepped up its design game and it's put out a set of skills that change how AI agents design by default. | Start | Hook:bold claim | named person or brand | confident | curious | 3 | change how AI agents design by default |  |
| 2 | 00:06 | Each one goes after the biggest mistakes agents make when they build stuff. | Continue:add | Problem:mistake | superlative | confident | curious | 2 | the biggest mistakes agents make |  |
| 3 | 00:10 | And they don't stop at how your site looks because a site can look great on your screen but still cause problems for the people who actually use it. | Escalate:raise stakes | Problem:pain | direct you | confident | called out | 2 | still cause problems for the people |  |
| 4 | 00:18 | Google even tested these skills on Opus 5.5 and the results show how much the agent gets wrong when it builds on its own. | Escalate:sharper claim | Hook:curiosity gap | named person or brand, open loop | confident | curious | 2 | how much the agent gets wrong |  |
| 5 | 00:25 | On top of that, Google took one of the best parts of its design tool Stitch and turned it into a skill so you can use it with other agents too. | Continue:add | Solution:reveal | named person or brand, superlative | confident | wanting | 2 | turned it into a skill |  |
| 6 | 00:32 | If this is your first time, we're a software company and this is our channel AI Labs. | Pivot:digression | Connect:greeting or series intro | named person or brand | sincere | informed | 1 | this is our channel AI Labs |  |
| 7 | 00:36 | And by the end of this video, you'll know what each part of the kit does and how to make sure your agent actually uses it. | Pivot:back to main topic | Hook:outcome promise | direct you, tease of what's coming | confident | hopeful | 2 | by the end of this video, you'll know |  |
| 8 | 00:43 | The first skill we're going to look at is called Gemini front end design and the whole idea behind it is that a good site should stick to one clear look. | Pivot:zoom in | Solution:reveal | list counter, named person or brand | matter-of-fact | informed | 2 | stick to one clear look |  |
| 9 | 00:50 | That look comes from what the site is actually about and the fonts and colors carry it along with the pictures and motion, not extra decoration that's only there for the sake of it. | Continue:explain | Solution:how it works | - | calm teacher | informed | 1 | not extra decoration |  |
| 10 | 00:58 | The skill also tells the agent to carry the one look it's decided on from the top of the page all the way to the bottom. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | from the top of the page |  |
| 11 | 01:05 | And to make sure it actually comes out that way, the agent has to take screenshots of the finished page and check its own work before calling the job done. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | check its own work |  |
| 12 | 01:12 | Its goal is to get better designs out of Gemini models, | Continue:add | Setup:context | named person or brand | matter-of-fact | informed | 1 | get better designs out of Gemini models |  |
| 13 | 01:12 | but the mistakes it tries to stop aren't just Geminis because every AI model makes them all the time. | Reverse:twist | Claim:generalization | - | confident | validated | 2 | every AI model makes them all the time |  |
| 14 | 01:21 | It bans the colors these models keep going back to like beige with rusty orange or dark pages with a purple glow. | Continue:example-of | Solution:feature | - | matter-of-fact | validated | 2 | beige with rusty orange |  |
| 15 | 01:27 | It also bans the little labels above headings, the row of stats under the main title, and filler words like seamless, which are the giveaways you see on a lot of the sites they build. | Continue:add | Solution:feature | rule of three or repetition | matter-of-fact | validated | 2 | the giveaways you see |  |
| 16 | 01:35 | This skill comes from a GitHub repo that actually has two skills in it and we've linked it in the description. | Pivot:zoom out | CTA:link | named person or brand | matter-of-fact | informed | 1 | we've linked it in the description | Line also says where the skill comes from (Solution:price or free or access); tagged the link, which comes last. |
| 17 | 01:41 | The first one is the design skill we'll be using and the other one is a deep research skill. | Continue:explain | Setup:context | - | matter-of-fact | informed | 1 | the other one is a deep research skill |  |
| 18 | 01:46 | The deep research skill sends out several sub agents at the same time so they can look through different sources at once. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | sends out several sub agents |  |
| 19 | 01:52 | It's kind of similar to the one that Claude Code already has. | Continue:add | Setup:context | named person or brand | matter-of-fact | informed | 1 | similar to the one that Claude Code |  |
| 20 | 01:52 | You can install both, | Continue:add | Teach:tip | direct you | calm teacher | informed | 1 | You can install both |  |
| 21 | 01:52 | but if you're only working on design, you just need the front end design skill. | Pivot:zoom in | Teach:tip | direct you | calm teacher | informed | 1 | you just need the front end design skill |  |
| 22 | 02:00 | When you scroll down to the install section, you'll see all the ways to install them. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | scroll down to the install section |  |
| 23 | 02:04 | It's available as a plugin for Claude code, cursor, and codex, | Continue:add | Solution:price or free or access | named person or brand | matter-of-fact | informed | 1 | plugin for Claude code, cursor, and codex |  |
| 24 | 02:04 | but the plugin adds both skills at once. | Disagree:correct | Problem:obstacle | - | matter-of-fact | informed | 1 | the plugin adds both skills at once |  |
| 25 | 02:10 | So since we only wanted the design skill, we copied the command that installs just that one and pasted it into our terminal. | Answer:closes a question | Proof:demo | - | matter-of-fact | informed | 1 | copied the command that installs just that one |  |
| 26 | 02:17 | It starts running and asks you a few questions. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | asks you a few questions |  |
| 27 | 02:17 | The first one is where you want to install it, and we picked the project scope so it's only in this project. | Continue:explain | Proof:demo | list counter | matter-of-fact | informed | 1 | we picked the project scope |  |
| 28 | 02:24 | Next, you need to pick the agents you want to install it for. | Continue:add | Teach:step | direct you, list counter | calm teacher | informed | 1 | pick the agents you want |  |
| 29 | 02:24 | By default, it picks the .agents folder, | Continue:explain | Setup:context | - | matter-of-fact | informed | 1 | it picks the .agents folder |  |
| 30 | 02:24 | but you can choose whichever ones you use. | Disagree:correct | Teach:tip | direct you | calm teacher | informed | 1 | you can choose whichever ones you use |  |
| 31 | 02:32 | Once you go through all the steps, it adds the skill to your project. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | it adds the skill to your project |  |
| 32 | 02:32 | The whole skill is just one file called skill.md and everything it needs is inside it. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | just one file called skill.md |  |
| 33 | 02:40 | It tells the agent to stick to one look for the whole site and it covers every detail from the fonts to the sizes of things. | Continue:explain | Solution:feature | - | matter-of-fact | informed | 1 | covers every detail |  |
| 34 | 02:47 | It also says how the first screen should work and how the images should look. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | how the first screen should work |  |
| 35 | 02:51 | Since the skill targets Gemini models, it actually tells the agent how to use Gemini's image generation tool to make pictures that match the look of the site. | Continue:add | Solution:feature | named person or brand | matter-of-fact | informed | 1 | use Gemini's image generation tool |  |
| 36 | 02:58 | But if there's no image tool, it asks the agent to draw those pictures with code instead. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | draw those pictures with code instead |  |
| 37 | 03:04 | Then there's a list of all the patterns it has to avoid along with a checklist of everything that has to be there before the site counts as done. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | a checklist of everything |  |
| 38 | 03:11 | With the skill installed, you just need to open Claude code or whichever agent you build with and run the skill/command. | Continue:add | Teach:step | direct you, named person or brand | calm teacher | informed | 1 | run the skill/command |  |
| 39 | 03:18 | Then you need to tell it what app you want to build and it loads the skill, picks one look, and starts building. | Continue:add | Solution:how it works | direct you, rule of three or repetition | matter-of-fact | informed | 1 | loads the skill, picks one look |  |
| 40 | 03:23 | At the end, it checks how the site looks on both a laptop screen and a phone screen. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | both a laptop screen and a phone screen |  |
| 41 | 03:27 | Once everything looks right, it marks the site as done and gives you a report of what it built. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | gives you a report of what it built |  |
| 42 | 03:31 | So when you open the site, you'll see that it looks way different from what Claude usually puts out. | Answer:delivers a promise | Payoff:reveal | named person or brand, direct you | confident | impressed | 2 | looks way different from what Claude |  |
| 43 | 03:36 | In the test app we ran, Claude drew all the flowers with code because it can't make pictures on its own. | Continue:example-of | Proof:demo | named person or brand | matter-of-fact | informed | 1 | Claude drew all the flowers with code |  |
| 44 | 03:42 | There are also buttons that react when you hover over them and it picked the fonts well, so everything's easy to read. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | it picked the fonts well |  |
| 45 | 03:48 | Overall, it's a much better site than what Claude would normally put out. | Judge:verdict | Payoff:conclusion | named person or brand | confident | impressed | 2 | a much better site |  |
| 46 | 03:51 | When we asked plain Claude to build the same app, it went for the classic beige layout it always picks. | Continue:add | Contrast:before/after | named person or brand | matter-of-fact | validated | 2 | the classic beige layout it always picks |  |
| 47 | 03:57 | It also had all the patterns that giveaway that Claude designed it. | Continue:add | Problem:mistake | - | matter-of-fact | validated | 1 | the patterns that giveaway that Claude designed it |  |
| 48 | 04:00 | We also tried it on several other test sites and we found a problem. | Reverse:twist | Problem:obstacle | open loop | matter-of-fact | curious | 2 | we found a problem |  |
| 49 | 04:04 | Each site really matched the business it was made for, and it stuck to one look from top to bottom. | Agree:concede | Proof:case study | delayed reveal | matter-of-fact | informed | 1 | stuck to one look from top to bottom |  |
| 50 | 04:09 | When we tested it with one demo app, the site was noticeably better, | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | the site was noticeably better |  |
| 51 | 04:09 | but once we tested it on more, we saw everything look the same with a huge headline in the middle, and almost all of them used the same font too. | Reverse:reveal | Problem:obstacle | delayed reveal | matter-of-fact | surprised | 3 | everything look the same with a huge headline | Also pays off the problem opened in line 48. |
| 52 | 04:17 | This skill stops the slop, | Agree:concede | Claim:assertion | short punch line after a long one | confident | validated | 2 | This skill stops the slop |  |
| 53 | 04:17 | but if you want your site to really stand out, you still need to guide it with your prompts. | Disagree:correct | Payoff:lesson | direct you | confident | informed | 2 | you still need to guide it |  |
| 54 | 04:25 | So we changed the skill a bit to push the agent to be more creative with the design. | Answer:closes a question | Solution:reveal | - | confident | wanting | 2 | push the agent to be more creative |  |
| 55 | 04:30 | If you want our version, you can get it in AI Labs Pro, which is our community. | Pivot:to offer or sponsor | Solution:price or free or access | named person or brand, direct you | matter-of-fact | wanting | 2 | get it in AI Labs Pro |  |
| 56 | 04:34 | So if you found value in what we do and want to support the channel, this is the best way to do it. | Continue:add | CTA:soft CTA | direct you | sincere | informed | 1 | want to support the channel |  |
| 57 | 04:39 | The links in the description. | Continue:add | CTA:link | - | matter-of-fact | informed | 1 | The links in the description |  |
| 58 | 04:39 | But the look isn't the only thing that matters. | Pivot:back to main topic | Re-hook:tease ahead | open loop | confident | curious | 2 | the look isn't the only thing that matters |  |
| 59 | 04:39 | Even a site that looks good on our screen might not work for everyone who visits it. | Callback:returns to the hook | Problem:pain | - | matter-of-fact | anxious or FOMO | 2 | might not work for everyone who visits it | Returns to the line 3 hook (looks great on your screen but causes problems). |
| 60 | 04:47 | Some problems only show up once lots of people start using the site and the agent can't spot those just by looking at the page. | Continue:explain | Problem:obstacle | - | matter-of-fact | informed | 1 | the agent can't spot those just by looking |  |
| 61 | 04:53 | That's why the next skill checks for exactly these things. | Continue:add | Re-hook:tease ahead | tease of what's coming | confident | curious | 2 | the next skill checks for exactly these things |  |
| 62 | 04:53 | But before we move to the next skill, let's have a word by our sponsor, Web Share. | Pivot:to offer or sponsor | Solution:sponsor read | named person or brand, delayed reveal | matter-of-fact | informed | 1 | a word by our sponsor, Web Share |  |
| 63 | 05:00 | If you're building agents that pull data from websites, you've probably hit this. | Continue:add | Problem:pain | direct you | empathetic | called out | 2 | you've probably hit this |  |
| 64 | 05:04 | After a handful of requests, the site starts throwing four to nine rate limit errors and captures, or it just bans your IP. | Continue:explain | Problem:pain | specific number | matter-of-fact | validated | 2 | it just bans your IP | Caption likely garbles "429 rate limit errors and CAPTCHAs" as "four to nine ... captures". |
| 65 | 05:11 | That's because every request comes from the same machine, so the site spots it fast. | Continue:explain | Setup:context | - | calm teacher | informed | 1 | every request comes from the same machine |  |
| 66 | 05:16 | Web Share fixes that with proxies, so your requests go out through lots of different IPs and the site never sees one machine hammering it, and there's no infrastructure to manage. | Answer:closes a question | Solution:sponsor read | named person or brand | confident | wanting | 2 | Web Share fixes that with proxies |  |
| 67 | 05:25 | In the dashboard, we picked a proxy type and a country, copied the proxy details and handed them to Claude Code. | Continue:example-of | Proof:demo | named person or brand | matter-of-fact | informed | 1 | handed them to Claude Code |  |
| 68 | 05:31 | It dropped them into our research agent and the same requests that were getting blocked went straight through. | Continue:add | Proof:demo | - | matter-of-fact | impressed | 2 | went straight through |  |
| 69 | 05:36 | Web Share is self-serve and quick to set up with data center, static residential, and rotating residential proxies depending on what you need. | Continue:add | Solution:feature | rule of three or repetition | matter-of-fact | informed | 1 | data center, static residential, and rotating residential |  |
| 70 | 05:45 | There's also a free plan so you can test it before paying. | Continue:add | Solution:price or free or access | - | matter-of-fact | wanting | 1 | a free plan so you can test it |  |
| 71 | 05:45 | Grab it with the link in the description and the pinned comment and use code AI Labs 20 for 20% off your first purchase. | Pivot:to CTA | CTA:link | specific number, named person or brand | matter-of-fact | wanting | 2 | code AI Labs 20 for 20% off |  |
| 72 | 05:54 | The second one's called Modern Web Guidance, and it's basically up-to-date advice on how to build websites written by the people who make the browsers. | Pivot:back to main topic | Solution:reveal | list counter, named person or brand | matter-of-fact | informed | 2 | written by the people who make the browsers |  |
| 73 | 06:02 | It goes after one of the biggest problems with how AI models build websites, and that comes down to how they were trained. | Continue:explain | Problem:obstacle | superlative, open loop | matter-of-fact | curious | 2 | comes down to how they were trained |  |
| 74 | 06:09 | These models learned from a huge amount of old website code. | Answer:closes a question | Setup:context | - | calm teacher | informed | 1 | a huge amount of old website code |  |
| 75 | 06:09 | So agents often build things the old way even when there's a better one now. | Continue:explain | Problem:mistake | - | matter-of-fact | informed | 1 | build things the old way |  |
| 76 | 06:16 | The old way usually means more code than the page needs, and it often makes the site harder to use. | Continue:explain | Problem:pain | - | matter-of-fact | informed | 1 | makes the site harder to use |  |
| 77 | 06:21 | The models also picked up habits from people's code that work well enough for a few users, | Continue:add | Problem:mistake | - | matter-of-fact | informed | 1 | work well enough for a few users |  |
| 78 | 06:21 | but once lots of people start using the site, the problems start showing up. | Reverse:twist | Problem:pain | - | matter-of-fact | anxious or FOMO | 2 | the problems start showing up |  |
| 79 | 06:30 | So this skill gives the agent the right advice while it works, and the teams behind Edge and Firefox help the Chrome team keep it up to date. | Answer:closes a question | Solution:how it works | named person or brand | confident | relieved | 2 | the teams behind Edge and Firefox |  |
| 80 | 06:38 | This means the agent doesn't just build from what it learned in training. | Continue:explain | Contrast:old way vs new way | - | matter-of-fact | informed | 1 | doesn't just build from what it learned |  |
| 81 | 06:38 | It follows guides that are kept up to date and show the right way to build. | Continue:explain | Solution:benefit | - | matter-of-fact | informed | 1 | guides that are kept up to date |  |
| 82 | 06:45 | That covers how the page looks as well, like text that's easy to read and no pop-ups jumping out the second you open a site. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | no pop-ups jumping out |  |
| 83 | 06:51 | These things might look small, | Agree:concede | Claim:assertion | - | matter-of-fact | informed | 1 | These things might look small |  |
| 84 | 06:51 | but they make a huge difference in how people see your product. | Disagree:rebut | Stakes:gain | direct you | confident | motivated | 2 | a huge difference |  |
| 85 | 06:56 | Google also tested how much it actually helps, and they shared the results. | Callback:returns to the hook | Proof:case study | named person or brand | matter-of-fact | curious | 2 | Google also tested how much it actually helps | Returns to line 4 (Google tested these skills). |
| 86 | 07:00 | In their own tests, Claude Code got these details right 54% of the time without this skill installed. | Continue:explain | Proof:number | specific number, named person or brand | matter-of-fact | surprised | 2 | 54% of the time without this skill |  |
| 87 | 07:06 | Once the skill was added, that number went up to 94%. | Escalate:bigger number | Proof:number | specific number, short punch line after a long one | confident | impressed | 3 | that number went up to 94% |  |
| 88 | 07:06 | They ran these tests on Claude Code with Opus 5.5. | Continue:add | Proof:case study | named person or brand | matter-of-fact | informed | 1 | Claude Code with Opus 5.5 |  |
| 89 | 07:13 | To install this skill, you just need to scroll down to the quick start section of its GitHub repo where you'll find the install command. | Pivot:zoom in | Teach:step | direct you | calm teacher | informed | 1 | scroll down to the quick start section |  |
| 90 | 07:20 | Then you need to copy that command and run it in your terminal. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | run it in your terminal |  |
| 91 | 07:20 | Just like the first skill, this command also asks you a few questions first, like where to install it and which agents it's for. | Callback:returns to an earlier point | Setup:context | - | matter-of-fact | informed | 1 | Just like the first skill |  |
| 92 | 07:28 | Once you go through the steps, it adds the skill and you can find it in your project folder. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | you can find it in your project folder |  |
| 93 | 07:34 | This skill comes with a skill.md file and a guides folder that holds over 200 guides, each one about a different part of building a site. | Continue:explain | Solution:feature | specific number | matter-of-fact | impressed | 2 | over 200 guides |  |
| 94 | 07:42 | The skill.md's description tells the agent to use it for anything the people visiting your site will see or use. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | anything the people visiting your site |  |
| 95 | 07:49 | It lists all the areas it covers and the kinds of jobs that should start it right away. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | jobs that should start it |  |
| 96 | 07:54 | So whenever the agent is working on the parts of a site people see, it should use this skill. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | it should use this skill |  |
| 97 | 07:58 | The file also has the main steps the agent needs to follow. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | the main steps the agent needs to follow |  |
| 98 | 07:58 | The skill works through its own command line tool, so the agent first searches it with a few short keywords to find the right advice. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | searches it with a few short keywords |  |
| 99 | 08:07 | Once it finds the advice that fits, it pulls it up, applies it to the site, and then checks the work against it. | Continue:add | Solution:how it works | rule of three or repetition | matter-of-fact | informed | 1 | pulls it up, applies it |  |
| 100 | 08:15 | It also has a separate set of steps for checking a site you've already built. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | checking a site you've already built |  |
| 101 | 08:18 | In the guides that it has, it holds a huge amount of advice across lots of areas that includes making sites usable for everyone and fast to load, keeping people's data private, and making them easy to use. | Continue:add | Solution:feature | rule of three or repetition | matter-of-fact | informed | 1 | a huge amount of advice |  |
| 102 | 08:27 | So if you install the skill before you start building, the agent will use it on its own while it works. | Continue:explain | Teach:tip | direct you | calm teacher | informed | 1 | install the skill before you start building |  |
| 103 | 08:35 | But if you've already built an app like ours, you need to run the skills slash command and ask it to check the whole app or just the part you want. | Disagree:correct | Teach:step | direct you | calm teacher | informed | 1 | run the skills slash command |  |
| 104 | 08:43 | It then runs its command line tool and searches for advice on each part of the page, like the buttons you pick options with and the drop down menus. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | advice on each part of the page |  |
| 105 | 08:51 | The first thing it does is run a quick scan before the agent looks at anything itself. | Continue:explain | Proof:demo | list counter | matter-of-fact | informed | 1 | run a quick scan |  |
| 106 | 08:55 | That scan isn't very deep because it only covers about a fifth of all the advice. | Judge:criticize | Claim:assertion | specific number | matter-of-fact | informed | 1 | only covers about a fifth |  |
| 107 | 08:59 | After that, the agent goes through the whole site on its own and gives you a report of everything that needs fixing. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | goes through the whole site on its own |  |
| 108 | 09:05 | In our case, it found some things that were too faint on the light background. | Continue:example-of | Proof:demo | - | matter-of-fact | informed | 1 | too faint on the light background |  |
| 109 | 09:08 | The biggest problem was that smaller screens didn't have any menu, so people on those screens would struggle to get around the site. | Escalate:sharper claim | Proof:demo | superlative | matter-of-fact | informed | 2 | smaller screens didn't have any menu |  |
| 110 | 09:15 | Then you can ask it to fix all of them or just the ones you pick and the agent starts working through them. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | fix all of them |  |
| 111 | 09:20 | Once it's done, it checks its work a few times and gives you a review. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | checks its work a few times |  |
| 112 | 09:24 | That review lists every fix it made, what each one changes, and the choices it made along the way. | Continue:explain | Proof:demo | rule of three or repetition | matter-of-fact | informed | 1 | lists every fix it made |  |
| 113 | 09:29 | When we opened the site again, it didn't look very different. | Reverse:twist | Proof:demo | - | sincere | doubtful | 2 | it didn't look very different |  |
| 114 | 09:29 | Still, you'll definitely see a difference in the long term, especially in how easy things are to read. | Disagree:rebut | Claim:prediction | direct you | confident | relieved | 2 | you'll definitely see a difference |  |
| 115 | 09:37 | But sometimes the agent doesn't reach for this skill on its own, even when it's installed. | Pivot:new topic | Problem:obstacle | open loop | matter-of-fact | curious | 2 | doesn't reach for this skill |  |
| 116 | 09:41 | In a test by a Google developer expert, Claude Code only used it in one out of three runs on a project that already existed. | Continue:explain | Proof:case study | named person or brand, specific number | matter-of-fact | surprised | 2 | one out of three runs |  |
| 117 | 09:48 | Adding two short lines to the project's instructions fixed that and it used the skill in all three runs. | Answer:closes a question | Proof:case study | specific number | confident | relieved | 2 | Adding two short lines |  |
| 118 | 09:54 | So you can add a line to your project's instructions file that tells the agent to check this skill before it changes anything on the site. | Continue:explain | Teach:tip | direct you | calm teacher | informed | 1 | add a line to your project's instructions file |  |
| 119 | 10:01 | For most agents, that file is agents.md and on Claude Code, it's cloud.md. | Continue:explain | Teach:tip | named person or brand | matter-of-fact | informed | 1 | that file is agents.md |  |
| 120 | 10:06 | But these fixes only make the site easier to use and they don't tell you how fast it shows up for someone. | Pivot:new topic | Problem:obstacle | - | matter-of-fact | curious | 2 | how fast it shows up |  |
| 121 | 10:12 | A site can feel quick on a new laptop and still be slow on an older one or on a weak internet connection. | Continue:explain | Contrast:expectation vs reality | - | matter-of-fact | informed | 1 | feel quick on a new laptop |  |
| 122 | 10:17 | So to check that, there's another tool that hands the agent the testing tools that are built inside Chrome so it can measure your site the way a pro would. | Continue:add | Re-hook:tease ahead | tease of what's coming, named person or brand | confident | curious | 2 | measure your site the way a pro would |  |
| 123 | 10:25 | But before that, it would be great if you subscribe to the channel and hit the hype button. | Pivot:to CTA | CTA:subscribe | direct you, delayed reveal | sincere | informed | 1 | hit the hype button | Two CTAs in one line (subscribe, then hype button); hype button has no sub-tag, so tagged subscribe. |
| 124 | 10:30 | This small gesture of support goes a long way for us. | Continue:add | Connect:gratitude | - | sincere | informed | 1 | goes a long way for us |  |
| 125 | 10:30 | The third one's called Chrome DevTools MCP and it basically lets the agent control the Chrome browser along with all the tools built into it. | Pivot:back to main topic | Solution:reveal | list counter, named person or brand | matter-of-fact | informed | 2 | lets the agent control the Chrome browser |  |
| 126 | 10:38 | So it's a lot more than the usual browser check where the agent just opens a page and takes a screenshot. | Continue:explain | Contrast:old way vs new way | - | confident | impressed | 2 | a lot more than the usual browser check |  |
| 127 | 10:46 | The agent opens your site, actually uses it the way a visitor would and records exactly how long each part of the page takes to show up. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | records exactly how long |  |
| 128 | 10:54 | And when something's slow, it finds what's causing it and fixes it. | Continue:add | Solution:feature | - | confident | impressed | 2 | finds what's causing it and fixes it |  |
| 129 | 10:57 | It can even make Chrome act like a slower computer without leaving your own machine. | Escalate:sharper claim | Solution:feature | - | confident | impressed | 2 | It can even make Chrome act |  |
| 130 | 11:01 | Google's own goal is for the main part of a page to show up in about two and a half seconds and anything that takes longer than that isn't counted as good. | Pivot:zoom out | Setup:context | named person or brand, specific number | matter-of-fact | informed | 1 | about two and a half seconds |  |
| 131 | 11:09 | This is how the agent checks whether your site makes it in time. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | checks whether your site makes it in time |  |
| 132 | 11:09 | On top of that, it checks your site for the basic things every good site should have. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | the basic things every good site should have |  |
| 133 | 11:16 | To install this tool, you need to scroll down to the getting started section and copy the setup code there. | Pivot:zoom in | Teach:step | direct you | calm teacher | informed | 1 | copy the setup code there |  |
| 134 | 11:21 | Then you need to give it to Claude Code and ask it to add the MCP for you. | Continue:add | Teach:step | direct you, named person or brand | calm teacher | informed | 1 | ask it to add the MCP for you |  |
| 135 | 11:25 | It's also available as a plugin for most of the popular agents so you can install it with those commands as well if you'd rather use the plugin. | Continue:add | Solution:price or free or access | - | matter-of-fact | informed | 1 | available as a plugin |  |
| 136 | 11:33 | After that, you need to open a new Claude Code session and run the MCP command. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | run the MCP command |  |
| 137 | 11:38 | You'll see Chrome DevTools MCP in the list and you can look through all the tools it comes with. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | You'll see Chrome DevTools MCP in the list |  |
| 138 | 11:43 | Now with the MCP in place, you just need to ask the agent to use it to check how fast the app is and give you a full report. | Continue:add | Teach:step | direct you | calm teacher | informed | 1 | check how fast the app is |  |
| 139 | 11:49 | It starts the app in the background and opens a Chrome window. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | opens a Chrome window |  |
| 140 | 11:49 | Then it loads the app at different screen sizes to see how fast it shows up. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | loads the app at different screen sizes |  |
| 141 | 11:56 | Whenever it finds a problem, it goes through the code to find out what's causing it. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | find out what's causing it |  |
| 142 | 12:00 | After running a bunch of tests, it gives you the full report. | Continue:add | Proof:demo | - | matter-of-fact | informed | 1 | gives you the full report |  |
| 143 | 12:00 | That report tells you what it found along with the exact numbers the app should hit and how close it actually got to each one. | Continue:explain | Proof:demo | - | matter-of-fact | informed | 1 | the exact numbers the app should hit |  |
| 144 | 12:08 | In our case, it said the animation we added could be making the site slower to start up and it gave us all its other findings as well. | Continue:example-of | Proof:demo | - | matter-of-fact | informed | 1 | the animation we added |  |
| 145 | 12:16 | Then you can run whichever fixes you need and you'll find it speeds up your whole site. | Continue:add | Solution:benefit | direct you | confident | hopeful | 2 | speeds up your whole site |  |
| 146 | 12:20 | And if you already have a site whose look you like, there's one more skill that can copy that look for you. | Pivot:new topic | Solution:reveal | direct you | matter-of-fact | curious | 2 | one more skill |  |
| 147 | 12:25 | It's called extractdesign.md and instead of coming up with a new design, it copies the design of a site that already exists. | Continue:explain | Solution:how it works | named person or brand | matter-of-fact | informed | 1 | it copies the design | Dropped the [snorts] marker from the line text (tag-system section 1). |
| 148 | 12:32 | You just need to give it a link to any site and it opens that page in a browser on your own computer. | Continue:add | Solution:how it works | direct you | matter-of-fact | informed | 1 | give it a link to any site |  |
| 149 | 12:38 | Then it reads the real colors and fonts from the page along with the spacing and button styles. | Continue:add | Solution:how it works | rule of three or repetition | matter-of-fact | informed | 1 | reads the real colors and fonts |  |
| 150 | 12:42 | It writes all of that into a design.md file which holds every detail the agent needs to build new pages in that same look. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | every detail the agent needs |  |
| 151 | 12:50 | This helps when you have a site you like for inspiration and want to turn its look into something the agent can understand. | Continue:explain | Solution:benefit | direct you | matter-of-fact | informed | 1 | something the agent can understand |  |
| 152 | 12:56 | So instead of starting from a template someone else made, your design comes from the exact site you like. | Continue:explain | Contrast:old way vs new way | direct you | confident | wanting | 2 | the exact site you like |  |
| 153 | 13:01 | It's also careful not to make anything up about the site's design. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | careful not to make anything up |  |
| 154 | 13:01 | Some things just don't show up on one page like how a button changes when you hover over it. | Continue:explain | Problem:obstacle | - | matter-of-fact | informed | 1 | don't show up on one page |  |
| 155 | 13:09 | So it marks those as unknown instead of guessing them. | Answer:closes a question | Solution:how it works | - | matter-of-fact | informed | 1 | marks those as unknown instead of guessing |  |
| 156 | 13:09 | Before you build with the file, you can ask the agent to check it with a free tool called design.md lint. | Continue:add | Teach:tip | direct you, named person or brand | calm teacher | informed | 1 | a free tool called design.md lint |  |
| 157 | 13:18 | It's made for agents to run and it gives them a list of anything that needs fixing like text that's too hard to read on its background or a missing main color. | Continue:explain | Solution:feature | - | matter-of-fact | informed | 1 | a list of anything that needs fixing |  |
| 158 | 13:27 | Once the file is ready, you can use it with the design skill from the start of this video. | Callback:returns to an earlier point | Teach:tip | direct you | calm teacher | informed | 1 | from the start of this video |  |
| 159 | 13:31 | That skills rules tell it to stick to a project's own design when it finds one. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | stick to a project's own design |  |
| 160 | 13:36 | So your new pages come out in the look you copied. | Continue:explain | Solution:benefit | direct you | matter-of-fact | informed | 1 | in the look you copied |  |
| 161 | 13:36 | That brings us to the end of this video. | Pivot:zoom out | Connect:sign-off | - | matter-of-fact | informed | 1 | the end of this video |  |
| 162 | 13:40 | If you'd like to support the channel and help us keep making videos like this, you can do so by using the super thanks button below. | Pivot:to CTA | CTA:soft CTA | direct you | sincere | informed | 1 | using the super thanks button below |  |
| 163 | 13:47 | As always, thank you for watching and I'll see you in the next one. | Continue:add | Connect:sign-off | signature phrase or ritual | sincere | informed | 1 | thank you for watching |  |
