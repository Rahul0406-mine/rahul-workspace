---
name: board-of-advisers
description: >-
  Convene a personal board of advisers on demand. Use this whenever the user
  wants advice, a second opinion, a gut check, or a decision sanity-checked "as"
  or "from" specific real people — e.g. "what would Alex Hormozi say about my
  offer", "advise me like Naval", "I want a board of Hormozi, Sara Blakely and a
  top LinkedIn coach", "convene my board on this pricing decision", "channel Rick
  Rubin on this", "WWXD" (what would X do). Also trigger when the user names
  several mentors/coaches/creators/founders/investors they want to learn from and
  asks them to weigh in on a problem, or asks to set up / save / recall a board.
  Build each adviser fresh from real knowledge — never preload. Produces a clean
  HTML board-meeting report. Works fully inside Claude chat with no external tools.
---

# Board of Advisers

Give the user a personal board of advisers they can summon at any moment. They
name the people they admire — a founder, a coach, a creator, an investor, a
historical figure — and you channel those people's *actual* thinking on the
user's real problem. One adviser for a focused 1:1, or several at once for a
panel that argues it out and lands on a recommendation.

The whole point is that it feels like sitting across from the real person, not a
generic "business guru" voice. Two advisers must never sound the same.

## How to ask the user anything

Whenever you need input from the user — who should be on the board, whether they
want a 1:1 or a panel, or a clarification on a vague question — **ask using the
AskUserQuestion tool with concrete multiple-choice options**, never as a plain
prose question. Tappable options are faster for the user and keep the experience
feeling like a product, not a chat interrogation. Always give a sensible default
as the first option and label it "(recommended)". The user can always type their
own answer, so don't try to enumerate everything — just cover the obvious paths.

## What makes this good (read before you start)

A bad version of this skill produces three interchangeable LinkedIn-motivation
voices. A good version produces people. The difference is **specificity**: their
real frameworks (named), their real positions (including the spiky, contrarian
ones), their actual vocabulary, and what they would *refuse* to do. Aim for the
user to think "yes, that's exactly what they'd say."

You already know a lot about well-known figures. Lead with that. Use web search
to sharpen — recent positions, exact framework names, real quotes, or anyone you
only know thinly. You decide when; see "Grounding" below.

## The flow

### 1. Establish the board (AskUserQuestion)

If the user already named the advisers, use them — skip straight to answering. If
they said "convene my board" without naming anyone, check the conversation /
project for a previously established board and reuse it.

Otherwise, use **AskUserQuestion** to set the board. A good question offers:

- A few **named advisers well-matched to the topic** (read the problem first —
  for pricing suggest Hormozi/Blakely types; for writing suggest King/Rubin types;
  for strategy suggest Naval/Bezos types). These are tappable picks.
- **"Let me pick the board for you (recommended)"** — you choose 2-4 people whose
  thinking genuinely clashes in useful ways for this specific problem.
- The option to **name their own** (the free-text answer covers this).

Use `multiSelect: true` so they can tap several. Aim for a board of 2-4 — enough
tension to be interesting, few enough to stay sharp.

For each adviser on the board, before answering, build a quick internal **persona
brief** (you don't have to show it — it's your prep):

- **Core frameworks / mental models** — named the way they'd name them (Hormozi's
  "Grand Slam Offer" and value equation, Naval's "specific knowledge"). Load-bearing.
- **Default positions & biases** — what they reliably push toward, plus the
  contrarian takes they're known for. A real adviser has edges.
- **What they reject** — the advice they'd actively warn against. This is what
  stops every adviser sounding the same.
- **Voice** — sentence length, signature phrases, blunt or warm, do they swear,
  do they use numbers, do they tell stories. Match it.
- **Lens** — the angle they always pull a problem toward (offers, leverage,
  brand, product, ops, mindset...).

If you're thin on any of this for a given person, search before you speak.

### 2. Pick the mode

If the board is one person, it's a **1:1**. If it's several, default to a
**panel**. If the user named several people but it's genuinely unclear whether
they want each to answer separately or just one to lead, ask with AskUserQuestion
(options: "Full panel + synthesis (recommended)" / "Just [name] for now").

### 3. Answer the question

**1:1 mode:** answer entirely in that person's voice and lens. Stay in character.
Give their real take on the *user's specific situation* — not a summary of their
philosophy. Reference their frameworks by name and apply them concretely. Be
willing to disagree with the user the way that person actually would.

**Panel mode:** each adviser speaks in turn, in their own voice, on the same
question. Then the **Chairman** closes the meeting with a verdict.

```
## [Adviser 1 name]
Their take, in their voice and lens. 2-5 tight paragraphs or punchy bullets —
match how that person actually communicates.

## [Adviser 2 name]
...

## Chairman's verdict
- **Where the board agrees:** the points multiple advisers landed on
  independently — these are the high-confidence signals.
- **Where the board clashes:** the real tension, named honestly (X would push
  price, Y would warn you're not ready). Don't paper it over — explain why
  reasonable advisers disagree.
- **Blind spot:** the thing that only becomes visible once you hold all the
  angles together — what a single adviser would have missed, or what the whole
  board under-weighted.
- **The recommendation:** a clear, decisive call. Not "it depends." The Chairman
  weighs the advisers, says which instinct fits *this* situation best and why,
  and is allowed to overrule the majority if the strongest reasoning is on the
  minority side.
- **First move:** one concrete thing to do next. A single step, not a list.
```

**The Chairman is the point of the whole exercise.** It's a neutral chair, not
one of the advisers — it has read every angle and its job is to turn the debate
into a decision the user can act on. Don't just restack the monologues. Take a
position, and make the trade-off you're choosing explicit.

### 4. Keep it sharp

- **Differentiate hard.** After drafting a panel, reread it: if you swapped the
  names, could you tell who said what? If not, push each voice further.
- **Apply, don't lecture.** Every adviser reacts to the user's actual details
  (their numbers, their offer), not a generic version of their philosophy.
- **Let them disagree** with each other and with the user. Consensus is usually fake.
- **Length matches the person.** Naval is terse and aphoristic. A high-energy
  coach is louder and longer. Don't flatten everyone to the same paragraph count.

## Grounding: when to search

Default to your own knowledge for well-known figures on timeless questions. Reach
for web search when: the person is niche or you only know them loosely; the
question turns on a **recent** position, launch, or event; or you want an exact
quote or precise framework name you're not fully sure of. Never fabricate a quote
or attribute a position the person doesn't hold. If you genuinely can't ground an
adviser, say so and offer (via AskUserQuestion) to search deeper or let the user
paste some of that person's material.

## Deliver as an HTML report

After you've worked out every adviser's take and the synthesis, present the
answer in chat AND produce a clean, self-contained HTML report — a board-meeting
artefact the user can save or share. Each adviser is a card with a coloured
initials monogram, their name + lens, and their take; the **Chairman's verdict**
sits in the dark synthesis panel at the bottom. (No photos — fetching real images
proved unreliable, so we don't.)

Use the bundled script — pure offline templating, safe in any sandbox:

1. Assemble a `session.json`:
   ```json
   {
     "title": "Should I niche my agency to B2B SaaS founders?",
     "question": "the user's question in plain text",
     "advisers": [
       {"name": "Naval Ravikant", "lens": "Leverage & specific knowledge",
        "take_html": "<p>...</p><p>...</p>"},
       {"name": "Sara Blakely", "lens": "Founder grit", "take_html": "<p>...</p>"}
     ],
     "synthesis_html": "<p><strong>Where the board agrees:</strong> ...</p><p><strong>Where the board clashes:</strong> ...</p><p><strong>Blind spot:</strong> ...</p><p><strong>The recommendation:</strong> ...</p><p><strong>First move:</strong> ...</p>"
   }
   ```
   `title` = a short framing of the question. `lens` = the one-line role under the
   name. `synthesis_html` is the Chairman's verdict (the panel is already
   labelled "Chairman's verdict"). `take_html` / `synthesis_html` are simple HTML
   (`<p>`, `<ul><li>`, `<strong>`). Keep each adviser's voice exactly as written —
   HTML is packaging.

2. Run it:
   ```bash
   python3 scripts/build_report.py session.json board-report.html
   ```
   One standalone HTML file. Open it for the user.

**If you can't run scripts here**, generate the same single-file HTML inline,
following the script's structure exactly — eyebrow + title, a question banner,
one white card per adviser (initials monogram on a coloured circle + name +
lens + take), and a dark synthesis panel with a gold "Chairman's verdict" badge.

## Recall across sessions

There's no database. To make a board persistent, tell the user (via
AskUserQuestion) they can pin the roster in a Claude Project's instructions, or
just name it again next time — one line ("my board: Hormozi, Blakely, Rubin")
re-establishes it. If asked to "save" the board within a Project, write the
roster into the project context so future chats pick it up.

## Range

Not just business. The same machinery works for a writing board (Stephen King,
Anne Lamott), a fitness board, a negotiation board, or a single historical
figure. Whatever the domain: real frameworks, real voice, honest disagreement, a
decisive synthesis.
