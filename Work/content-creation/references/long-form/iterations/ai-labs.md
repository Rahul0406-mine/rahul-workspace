# AI LABS (faceless)

Source video: "Anthropic Just Released A New Way Of Using Claude Code" (0niAU07t8cc, 13:27, 70,061 views, the most viewed of their seven). Spine question: why are people getting far less from agents than they think, and what changes that?

All scripts below are new wording written for this study. Claims are the video's claims and are NOT verified here. Check before any use: the video calls Addy Osmani an engineer at Anthropic (checked 2026-12-19: true, Osmani joined Anthropic from Google in September 2026, https://runtimewire.com/article/addy-osmani-joins-anthropic-claude-code-developer-experience), places Lauren Tan at Grok, and gives "3 months to 2 weeks" as Osmani's result.

## Inversions

| Finding | Opposite | Why the opposite fails | Closest opposite that could still work |
|---|---|---|---|
| Problem chain: each section ends by breaking | A clean list of tips | Numbered lists are how Tim holds viewers, and the study rates it weaker than tension. A list lets a viewer leave after the one tip they wanted. | A numbered ladder where each step is locked behind the last (2x, 5x, 10x, 100x). The video half does this already. |
| Fully written, even narration | Loose talk from cards | With no face, loose talk has nothing to attach to and the matched animation cannot be planned. | A written script with two planted rough spots: a real failed run shown on screen with a one line reaction. |
| Borrowed authority in the first line | Open on their own result | Their channel is small next to the named person, and the video offers no measured result of their own. An unmeasured "we went 10x" is not credible. | Open on their own measured before and after, name the source second. It works only if they actually ran it. |
| One visual per sentence | One continuous screen recording | Most of the video is ideas with nothing to record. A still terminal for 13 minutes holds nobody. | One project recorded start to end, with animated overlays only for the idea being named. |
| Same brand intro every time | No intro at all | The intro carries the only "why you". Removing it leaves a faceless voice quoting a stranger. | One sentence, after the first tension, not before it. |

## Original

Beats: authority and "you use agents wrong" (0:00), who we are and contract (0:25), two causes: training data and our habit (0:54), subscribe ask, four levels 2x to 100x (2:00 to 4:00), prompts (4:20 to 6:00), worked sign-in example and three constraint types (6:00 to 8:00), sponsor, verification and tests (9:00), design, slop meter, all at once, impossible.md (11:35), answer "it's your ambition" (12:30), thanks.

## Iteration A: hook and structure

Change: open on the concrete job (a three month feature squeezed toward three days), ask the spine question at once, turn the four levels into a test the viewer takes, put the failure section at 75%, and close by returning to the opening job. Same chain of problem and fix, same narration voice.

### Beat sheet

| Time | Beat |
|---|---|
| 0:00 | Plan says 3 months. Divide by 30. What breaks? |
| 0:20 | Source, who we are, contract |
| 1:00 | Why the plan says 3 months |
| 2:00 | Which level are you (2x to 100x) |
| 4:00 | Ask bigger: the startup prompt |
| 5:30 | Divide by 30 and sort what stops you |
| 7:00 | [sponsor] |
| 8:00 | Verification: define done, test author |
| 10:00 | Where it still fails: slop meter, impossible.md |
| 12:00 | Back to the sign-in feature |
| 13:00 | Answer, one ask, next video |

### First 2 minutes

A plan on screen says adding work account sign in for business customers will take three months. Now divide that by thirty. Three days.

That sounds like nonsense, and part of it is. Some of that time cannot be removed by any model. But a large part of it is only there because software used to be slow to build. So which part is which?

That is the method Addy Osmani shared. His claim is that most people using agents believe they are getting ten times more done, and are getting far less. In his own workflow, work that would have taken three months now takes about two weeks. Two weeks, not three days, and the gap between those two numbers is the most useful thing in this video.

We're AutoMeta, and this is AI Labs. We use agents on our own products and on client work, and we share what holds up.

By the end, you will know which of four levels you are on, you will have two prompts to run on your own project today, and you will know the one thing to set up before you hand an agent anything large.

So why does the plan say three months in the first place? Ask an agent to plan that sign in feature and it will lay out weeks of phases. It is not being careful. It learned from plans written by people, for people. Every timeline it has ever read assumes a person typing each change by hand. It has no examples of the faster world it is now part of, so it does not know that world exists.

That is half the problem. The other half is us. Agents are good at small tasks, so we give them small tasks. They succeed, we give them more small tasks, and after a month we believe small is all they can do. We never tested the limit. We only tested the part we were comfortable with.

So before fixing the plan, you need to know where you are standing.

### Transitions

1. "So which part is which?"
2. "So why does the plan say three months in the first place?"
3. "So before fixing the plan, you need to know where you are standing."
4. "If you are at 2x, the next step is not a better tool. It is a bigger request."
5. "A bigger request gets you a bigger plan, with the same slow dates."
6. "Which leaves the one category that dividing by thirty cannot touch."
7. "Tests catch what you thought of. So how do you catch the rest?"
8. "Back to the sign in feature."

## Iteration B: story mechanism

Change: same hook and ending. Instead of concept after concept, one running project, the sign-in feature, passes through every idea; each idea is introduced because the project hits a wall. The project is Osmani's own example, carried further than the video carried it, so the later walls are labelled as illustration.

### Beat sheet

| Time | Wall the project hits | Idea it forces |
|---|---|---|
| 0:00 | Original opening | |
| 1:00 | The agent plans three months | training data and habit |
| 2:00 | We are feeding it one ticket at a time | four levels |
| 4:00 | The scope is timid | startup prompt |
| 5:30 | The date is still long | divide by 30, three categories |
| 8:00 | It says done, login is broken [illustration] | definition of done, test author |
| 10:00 | Login works, page looks wrong [illustration] | prototype, slop meter |
| 11:35 | One provider will not connect [illustration] | impossible.md |
| 12:30 | Answer | |

### First 2 minutes

Addy Osmani, who the video identifies as an Anthropic engineer, has shared a new way of building with agents, and the starting claim is uncomfortable. Most people think their agents make them ten times faster. They are getting much less. Osmani's own work that would have taken three months now takes two weeks, using a few changes to how the agent is asked.

We're AutoMeta, and this is AI Labs. We work with agents on our own and client products, and share what holds up.

Instead of listing the changes, we are going to push one feature through them: sign in with a work account, for business customers. On the roadmap it says three months.

Here is what happens when you hand it to an agent as usual. You ask for a plan. It returns phases: research, design, build, review, rollout, spread across weeks. It looks sensible, and that is the trap.

The agent learned planning from human plans, where each change was typed by hand. A three month estimate is how long a careful person would take. The agent has no other timeline to copy.

And we accept it, because we have our own habit. We have been giving agents small jobs: rename this, add that field, fix this test. They did well, so we assumed small was the ceiling. When the plan comes back in small pieces, it matches what we expected.

So our feature gets built the usual way. One ticket, wait, review. Next ticket, wait, review. The agent is fast, and the feature is still going to take months, because it spends most of its life waiting for us. That is the first wall, and it tells us which level we are on.

### Transitions

1. "It looks sensible, and that is the trap."
2. "That is the first wall, and it tells us which level we are on."
3. "Several agents now move at once, on the same timid plan."
4. "The plan is ambitious now. The date is not."
5. "The date is short. The agent says it is done. The login fails."
6. "The login works. The page is something no customer would trust."
7. "One thing still will not work, however many times we ask."

## Iteration C: voice and rhythm

Change: same beats, written the way one person says it aloud: "you" and "I", contractions, short lines, one aside per section. This fits a synthetic or recorded voice either way.

### Beat sheet

Identical to the original.

### First 2 minutes

You're probably getting less out of your agents than you think. Not a little less. A lot.

That's Addy Osmani's argument. The video says Osmani is an engineer at Anthropic. The claim: people feel ten times faster and aren't. And with a few changes, Osmani's own three month job turned into two weeks.

Quick hello. We're AutoMeta, this is AI Labs. We build with agents, for ourselves and for clients. If something holds up, we show you.

Today: the new way of working, the actual prompts, and the one thing you set up before you hand Claude Code something big. Don't skip that one. I mean it.

So why do we ask small? Two reasons.

One. The model. It learned planning from us. Every schedule it ever read was written by a human, for humans. So you ask for a plan, you get weeks. It isn't padding. It honestly thinks that's how long things take.

Two. You. Sorry. You gave it an easy job, it nailed it. You gave it another, it nailed that too. Ten in a row. And somewhere in there you decided that's what it's for. Did you ever hand it the thing you actually wanted built? Most of us didn't.

Here's the annoying part. That app you've had in your head for a year? Might be possible now. It wasn't before, so you stopped asking.

If you like this kind of thing, subscribe, it helps.

Okay. You can't jump straight to the top. There are four steps.

### Transitions

1. "So why do we ask small? Two reasons."
2. "Okay. You can't jump straight to the top."
3. "Cool ladder. Now what do you type?"
4. "Run that and you'll get a great plan with a silly date."
5. "Now the boring part that actually matters."
6. "And when it still fails? Write it down."
7. "So, was it the model?"

## Scores

| Check | Original | A | B | C |
|---|---|---|---|---|
| Cold open does four jobs inside 45 seconds (of 4) | 3 | 4 | 3 | 3 |
| Spine question early, answered late (of 2) | 2 | 2 | 2 | 2 |
| Loop every 1 to 3 minutes (of 2) | 2 | 2 | 2 | 2 |
| Loops all paid (of 2) | 2 | 2 | 2 | 2 |
| Honest turn (of 2) | 1 | 2 | 2 | 1 |
| Ending answers opening, one ask, next video (of 2) | 0 | 2 | 0 | 0 |
| Natural delivery (of 2) | 1 | 1 | 1 | 2 |
| Total (of 16) | 11 | 15 | 12 | 12 |

A holds up mainly by repairing the ending, which the study already named as their weakness. B is the better watch in my judgement than its score shows, but it needs a real recorded project; with illustrated walls it would be fake. C is a real gain on delivery and changes nothing else.

## Full script: iteration A, after minute 2

**Which level are you on?**

Osmani describes four steps, named for how much faster building gets.

At 2x, you build the same small features, faster. The agent is connected to outside tools through MCP, and it has reusable skills, so it can act instead of only answering. Your job moves from doing to reviewing. Here is the uncomfortable line: most people who build with agents are at this step, and believe they are at 10x.

The test is simple. How many things is your agent doing right now? If the answer is one, you are at 2x.

At 5x, several agents work at once, and a written workflow tells each one what to do. The handoffs that only existed to pass work between people drop out. You stop reviewing and start coordinating. But you are still walking the same roadmap, only faster.

At 10x, the roadmap changes. You hand over whole sets of features, and your job becomes checking that the whole thing works.

At 100x, the question is no longer how to build faster. It is what should exist at all, and what to drop. The agent takes a goal and finds its own route. You supply judgment and taste.

If you are at 2x, the next step is not a better tool. It is a bigger request.

**Ask for more than feels safe**

Ask an agent what to build and it suggests small, familiar things. So Osmani says to ask for far more than feels safe. Lauren Tan, who the video places at Grok, goes further: a prompt should feel a little delusional.

Tell it to be bold. Tell it not to be afraid of boiling the ocean. These words give it permission to leave the shapes it learned.

Then run the startup prompt. In short: act as a two person company starting today, with current AI tools, going after our customers. Where would you begin? What would you refuse to build? What do our users put up with that you would remove? What could you ship in two weeks, and what would stop you?

What comes back is the product a new competitor would build against you.

A bigger request gets you a bigger plan, with the same slow dates.

**Divide by thirty**

The second prompt tells the agent that building is now about ten times cheaper, while your review time and your users' attention are unchanged. Then: divide every estimate by thirty. Three months becomes three days. Three weeks becomes tomorrow. Do not shrink the scope to fit the old pace.

Then list everything that blocks that date, sorted into three groups.

Real constraints take time however fast the work is. For the sign in feature: the security review, and getting each customer's technical team on board.

Inherited constraints exist because building used to be slow. The planning document that needs two approvals was there because a wrong build cost a quarter. If a wrong build costs an afternoon, build it and look.

Verification gaps are parts nobody can check yet. No test says whether the sign in page looks right.

Osmani is clear that the short date is not a promise. It is a way to find out where the time goes. The estimate for this example lands around two weeks: far from three days, far from three months.

[sponsor slot]

Which leaves the one category that dividing by thirty cannot touch.

**Write down done**

Agents build broken features as quickly as working ones. So before the agent starts, write what done means as something that can be checked. Without it, the agent stops when it feels finished. With it, it has a pass or a fail.

Set up a test author agent that writes the tests for a feature first. The building agent then continues until they pass.

The weak point: an agent's tests are often thin. It calls the work done before trying the ways it can break. So add one question to your prompt: what are you unable to check? Then give it what it asks for.

For looks, there is no test. Build a throwaway prototype page first, because changing that is much faster than changing the app. When it looks right, it becomes the target the build is matched against.

Tests catch what you thought of. So how do you catch the rest?

**Where it still fails**

Count how often you undo or repair what the agent built. Osmani calls this the slop meter. Keep a learnings.md file whose first line says to record the lesson every time you ask for something to be undone. The agent will not read it unprompted, so reference it in CLAUDE.md or AGENTS.md. Once a week, look at how fast it grows. If it is growing, tighten checks before asking for anything bigger.

Once checks hold, two things open up. Hand over every feature at once and let it run for hours against your quality bar. And instead of arguing about which idea is right, build a rough version of each. When building takes less time than planning, skip the planning.

Some tasks will still fail. Put each in impossible.md: what you asked, what went wrong, and one reason from three. The request was unclear. There was no way to check the work. Or the model cannot do it yet.

Back to the sign in feature.

**Three days, two weeks, three months**

The security review stays. The customer onboarding stays. The double approval goes. The page's appearance gets a prototype to be matched against. The login itself gets tests before code.

That is why it is two weeks. Not three days, because some time is real. Not three months, because much of it never was.

So why are you getting less than you think? Look in impossible.md after a few weeks. In most cases, the entries fall under the first two reasons, unclear request or no way to check. That is the argument: much of what agents "could not do" was never the model. It was how small and how vague we asked.

So when a new model arrives, run the list again, with clearer requests and better checks.

One thing to do today: take the longest item on your roadmap, run the divide by thirty prompt, and tell us in the comments which group was biggest. Next video: the test author agent, run on a real feature, including what it misses. [film only if they will make it]
