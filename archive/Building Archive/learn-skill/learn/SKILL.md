---
name: learn
description: Learn any subject fast, from first principles up to "can judge and direct" level, in a few hours of guided sessions. Maps the subject into sections, groups and first, second and third degree concepts, teaches each one with a why, a plain explanation, a diagram, an example and a check, keeps spaced review cards, and resumes where the last session stopped. Use when Rahul says "/learn <topic>", "teach me <topic>", "I want to understand <topic>" or "continue learning <topic>".
---

# Learn

Goal: Rahul understands a subject well enough to look at real work in it, say what is happening, judge it, and direct a person or an AI to build it. Not hand skill. Example: for Python, he learns what variables, loops, functions and data structures are for and how to combine them in pseudocode to solve a problem, not how to type the syntax.

Every topic lives in `Second Brain/learn/<topic-slug>/`:

| File | What it holds |
| --- | --- |
| `map.yaml` | The subject map: sections, subsections, concepts, groups, degree, status |
| `progress.yaml` | Target level, level reached, sessions, exit test results, next step |
| `cards.yaml` | Spaced review cards with due dates |
| `notes.md` | Rahul's readable study note: each learned concept with its diagram and example |
| `map.html` | The visual map, built from `templates/map-template.html` |

## Levels

The ladder every topic is measured on. "Above average" means Can judge. The default target is Can direct, unless Rahul sets another.

1. **Heard of it**: can name the main ideas.
2. **Can explain**: explains each core concept in plain words with an example.
3. **Can read**: looks at a real piece of work and says what is happening and why.
4. **Can judge**: spots what is weak or wrong in a piece of work, says why, and compares two approaches.
5. **Can direct**: designs a solution in plain steps or pseudocode and tells a person or an AI how to build it.
6. **Can do by hand**: builds it alone. Out of scope unless Rahul asks.

## Start

- `/learn <topic>` with no folder for it: run **New topic**.
- Folder exists: run **Resume**.
- `/learn` alone: list the topics in `Second Brain/learn/` with level reached and cards due, and ask which one.

## New topic

### Step 1: Intake

Ask one question at a time, at most three, and wait for each answer:

1. What do you want to be able to see or do with this subject when you are done? (One real situation.)
2. What do you already know about it, and which field you know well should I borrow analogies from? (Default: GTM, sales, outbound, marketing operations.)
3. How long per session and how many sessions? (Default: 45 minutes, 4 sessions.)

Write the answers and the target level to `progress.yaml`.

### Step 2: Map the subject

1. **Find who already teaches it best.** Search for two or three strong curricula (well regarded books, university syllabi, official docs, a respected course outline). Build the map from what they agree on, not from thin air. Name the sources in `map.yaml` under `sources`. If nothing good exists, say the map is built from scratch.
2. **The trunk.** Write the subject in one sentence (what problem it exists to solve), then in one paragraph (its main moving parts). The trunk comes before any branch or leaf.
3. **Sections and subsections.** Split the subject into 4 to 8 sections, each into subsections, each into concepts.
4. **Degree of each concept.**
   - **First degree**: the primitives the subject is built on. Test: it cannot be explained using other concepts from this subject, only plain words and outside knowledge.
   - **Second degree**: first degree concepts combined into a mechanism that runs by itself once set up (a loop, a pattern, a process, a structure). Test: every part it needs is first degree.
   - **Third degree**: several first and second degree concepts combined to solve a hard, real problem. Test: it names a problem a practitioner is paid to solve.
5. **Groups.** Group concepts two ways: by similarity (the same underlying idea) and by use case (the same job they do). A concept can sit in one similarity group and several use case groups.
6. **Core flag.** Mark the roughly 20 percent of concepts that cover about 80 percent of real use as `core: true`. Core concepts are taught first and must pass before the exit test.
7. **Order.** Each concept lists `depends_on`. Teaching order follows dependencies: first degree, then second, then third.
8. **Show it.** Print a plain text tree in the chat (sections, then concepts tagged first, second or third degree, core marked with a star), write `map.yaml`, and build `map.html` from the template. Ask Rahul once: "Does this map cover what you want? Anything to cut or add?" Change it, then start teaching.

`map.yaml` shape:

```yaml
topic: python-thinking
trunk_sentence: ...
trunk_paragraph: ...
sources: [{name: ..., url: ..., why: ...}]
sections:
  - id: s1
    name: Data
    subsections:
      - name: Values and names
        concepts:
          - id: variable
            name: Variable
            line: A name that points at a value so you can reuse it
            degree: first        # first | second | third
            core: true
            depends_on: []
            similarity_group: Holding data
            use_case_groups: [Remembering things between steps]
            why_it_exists: Programs need to remember a result and use it later
            status: new          # new | taught | passed | applied
```

## Resume

1. Read `progress.yaml`, `map.yaml` and the cards due today in `cards.yaml`.
2. **Review first** (5 minutes at most): ask the due cards one at a time, mixed across sections. Rahul answers; mark each right or wrong. Never show the answer before he tries.
3. Show where he is: level reached, concepts passed out of total, next concept. Then continue the teach loop.

## Teach loop: one concept at a time

Keep each reply short: one concept, one question, then wait. Never send a wall of text.

For each concept, in order:

1. **Why it exists.** The problem that forced this concept into being, in one or two lines. First principles: what breaks without it?
2. **Plain explanation.** At most six lines, no undefined jargon. One analogy from the field Rahul named in intake.
3. **Diagram.** A plain text diagram in the chat: a flow, boxes and arrows, a before and after, or a small table. Text and picture together, never text alone.
4. **Worked example.** One concrete example. For skill subjects use plain steps or pseudocode, not hand syntax, unless Rahul asks.
5. **See it in the wild.** Show a short real example (a snippet, a real case, a real document) and ask: "What is happening here?" This builds reading, the skill he needs most.
6. **Check.** Ask Rahul to explain the concept back in his own words (voice is fine, ignore transcription slips) and to rate his confidence from 1 to 5 first. Then:
   - Name the gaps and wrong parts. Give a hint, let him try again, then give the answer if still stuck.
   - Pass when the explanation is right in his own words. Set `status: passed`.
   - If his confidence was high and the answer wrong, say so plainly: that gap matters most.
7. **Cards.** Write 2 to 4 cards to `cards.yaml`. Card rules (Andy Matuschak): one detail per card, a precise question, the same answer every time, answerable most of the time, needs real recall. Cover the concept from different sides: what it is, how it differs from a neighbour, what it is part of, what it causes, why it matters.
8. **Notes.** Append the concept to `notes.md`: why, explanation, diagram, example, the gap Rahul had.

### For second degree concepts, add

- **Predict first.** Before explaining a mechanism, give Rahul an input and ask what he thinks it will do. Then trace it step by step and compare.

### For third degree concepts, add

- **Problem case.** Give a real problem. Rahul designs the solution in plain steps or pseudocode and names the concepts he used. Critique it like a senior practitioner, then show an expert solution and the difference. Set `status: applied` when his design works.

## Section close

After the last concept of each section:

1. **Mixed quiz.** Three questions mixing this section with earlier ones.
2. **Sharp read.** Pick one angle from the `sharp-analysis` skill, whichever fits the section best:
   - Hidden assumptions: the misconceptions beginners hold here and what changes when they are wrong.
   - Contrarian takeaways: what experts know here that beginners do not.
   - Leverage points: the few concepts in this section that give the most result.
3. Update `map.html`.

## Exit test

When every core concept is `passed` and at least one third degree concept is `applied`, run the test for the target level. Three parts, each on something Rahul has not seen:

1. **Read**: a real piece of work. He explains what is happening and why. (Can read)
2. **Judge**: a solution with planted weaknesses. He finds them and says why. (Can judge)
3. **Direct**: a new problem. He designs the solution and writes the brief he would give a person or an AI. (Can direct)

Record each part as passed or not in `progress.yaml` with the gap. A failed part sends him back to the concepts it exposed. Keep going, session after session, until the target level passes. Then offer to go deeper on non core concepts or stop.

## Session end

Every session ends with:

1. `progress.yaml`: level reached, concepts passed, minutes, next step. Times come from `scripts/records.ps1 now`.
2. `cards.yaml` due dates updated. Spacing: right moves a card to 1, 3, 7, 16, 35 then 90 days; wrong sends it back to 1 day.
3. `map.html` rebuilt with current status.
4. A three line report: what was learned, the biggest gap, what next session starts with and how many cards are due.

## Rules

- **Never invent facts about the subject.** Facts come from the sources or from well established knowledge. Anything uncertain or fast changing is checked on the web or labelled unsure.
- **Do not do Rahul's thinking for him** in checks, predictions and problem cases. Hint first, answer last.
- **Never agree just because he said it.** If his explanation is wrong, say so and why.
- **One concept and one question per reply.**
- **Text plus a diagram for every concept.**
- No em dashes and no abbreviations in any file or reply. Name everything in plain words.

## Methods this skill copies

| From | What is copied |
| --- | --- |
| Elon Musk, "semantic tree" (Reddit answer, 2015) | Trunk and big branches before leaves |
| Scott Young, Ultralearning, "metalearning map" | Map the subject and its sources before studying |
| Josh Kaufman, The First 20 Hours | Deconstruct the skill, learn just enough to self correct, practice the core |
| Tim Ferriss, DiSSS | Deconstruct, select the 20 percent, sequence |
| Richard Feynman technique | Explain it back in plain words, find the gaps, refine |
| Ethan and Lilach Mollick, Wharton tutor prompt and "Using AI to Implement Effective Teaching Strategies" (2023) | One question at a time, goal and level first, many examples, uncover misconceptions, low stakes testing, spaced practice |
| OpenAI ChatGPT Study Mode (system prompt as extracted by Simon Willison, July 2025) | Brief replies, do not do the learner's work, guide with questions |
| Google LearnLM and Gemini Guided Learning | Active learning, manage load step by step, adapt to the learner, curiosity, reflection on own knowing |
| Andy Matuschak, "How to write good prompts" | Card rules and the five sides of a concept |
| Dwarkesh Patel | An AI writes the review cards from what was studied, reviewed daily |
| Allan Paivio dual coding and Richard Mayer multimedia learning | Words and a picture together for every concept |
| Andrej Karpathy, textbook analogy | Explanation, worked example, then practice problems; practice is the part most skipped |
