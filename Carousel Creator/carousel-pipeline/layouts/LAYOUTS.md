# LAYOUTS.md — Layout Pattern Library

Nine named patterns reverse-engineered from the reference 19-slide post. Every storyboard row picks exactly one. Stage 2 pastes the pattern's "prompt fragment" into the slide prompt.

Rule of thumb for sequencing: never use the same pattern twice in a row, except `step-receipt` which may repeat for consecutive proof steps.

---

## 1. hook-hero (slide 1 only)
**Job:** stop the scroll, promise the payoff.
**Anatomy:** giant multi-line headline stack ("A + B + C = PAYOFF") filling top half, payoff word in accent; one-line subtitle; 2–3 icon+label rows for the named tools; large mascot scene bottom-right; small terminal card bottom-left with 3–4 fake command lines.
**Reader feeling:** curiosity + "this is a system, not a tip."
**Prompt fragment:** `Layout: hero cover slide. A large stacked headline fills the top half. Below left: three icon chips with tool names and two-word descriptions. Bottom right: the mascot in a playful scene. Bottom left: a small dark terminal card with a few short green command lines.`

## 2. problem-split
**Job:** make the pain concrete.
**Anatomy:** headline states the tension; short body with 1–2 accent words; visual of the pain (pile of documents, mess); optional PROBLEM vs IMPACT two-column card; cliffhanger question bar at bottom with arrow.
**Reader feeling:** "ugh, yes, that's me."
**Prompt fragment:** `Layout: problem slide. Headline top-left, short body text under it, a visual metaphor of the problem on the right (the mascot overwhelmed), and a two-column comparison card in the lower half labeled with a red X and a purple ! icon. Bottom: a teaser question bar with a right arrow.`

## 3. tool-cards
**Job:** introduce the ingredients.
**Anatomy:** optional fake browser/GitHub panel up top; 2–3 horizontal cards, each = app icon + "TOOL N" pill + name + one-line role + small mascot vignette; verdict bar at bottom.
**Reader feeling:** oriented — "I know the pieces now."
**Prompt fragment:** `Layout: tool introduction slide. A dark fake browser window panel at top. Below it, two rounded horizontal cards, each with an app icon on the left, a small colored pill label, a bold tool name, a one-line description, and a tiny mascot illustration on the right of the card. Bottom: a takeaway bar.`

## 4. comparison-abc
**Job:** explain why the combination beats the parts.
**Anatomy:** headline question; 2–3 icon+text reason rows on left; character/metaphor illustration right; bottom equation strip: icon + icon = icon with labels under each.
**Reader feeling:** "ohh, that's the trick."
**Prompt fragment:** `Layout: reasoning slide. Headline top-left, three icon rows with short explanations down the left side, a character illustration on the right, and at the bottom a visual equation strip: first icon plus second icon equals third icon, with labels and short captions under each.`

## 5. step-receipt (workhorse — repeatable)
**Job:** prove one step actually happened.
**Anatomy:** "STEP NN" badge; one-word verb headline ("Download.", "Find the ideas."); 1–2 short body lines; big fake screenshot panel (terminal/app) as centerpiece; 3–4 icon checklist rows bottom-left; mascot doing the step bottom-right.
**Reader feeling:** trust — "receipts, not claims."
**Prompt fragment:** `Layout: step slide. Small orange "STEP {nn}" label at top, a huge one-or-two-word headline ending with an orange period, two short body lines, then a large dark rounded screenshot panel as the centerpiece, a small checklist of icon rows at bottom-left, and the mascot performing the action at bottom-right.`

## 6. stats-grid
**Job:** dump the numbers, let scale impress.
**Anatomy:** headline "The numbers."; 2×2 grid of stat rows (icon chip + giant colored number + small label); one-line synthesis bar; playful mascot scene below with floating digits.
**Reader feeling:** "whoa, that's a lot from one command."
**Prompt fragment:** `Layout: statistics slide. Headline at top. A two-by-two grid of stat blocks, each with a pastel icon chip, a giant colored number, and a small two-word label. Below: a one-sentence summary bar with a sparkle icon, then the mascot surrounded by floating colorful pixel numbers.`

## 7. insight-list
**Job:** teach one concept in 3 beats.
**Anatomy:** two-line headline, second line accent; 3 icon+text rows stacked left with divider lines; big expressive mascot right; bold two-line takeaway bar bottom ("It's not just X. It's Y.").
**Reader feeling:** smarter — "I get WHY now."
**Prompt fragment:** `Layout: insight slide. A two-line headline with the second line in orange. Three icon rows with short sentences stacked on the left with thin divider lines between them. A large expressive mascot illustration on the right half. Bottom: a light bar with a two-sentence bold takeaway.`

## 8. cliffhanger
**Job:** reset attention before a new section; force the next swipe.
**Anatomy:** sparse. Big headline ("But there's a catch." / "The big question."); 1–3 short lines OR 3 icon rows; large mascot scene as the emotional core; tiny "next →" line at bottom. Lots of empty cream.
**Reader feeling:** suspense.
**Prompt fragment:** `Layout: cliffhanger slide, intentionally sparse with lots of empty cream space. A big dramatic headline, one or two short lines of text, a large emotional mascot scene as the centerpiece, and a small "next" arrow line at the very bottom.`

## 9. cta (last slide)
**Job:** convert attention into the action (comment keyword / follow / save).
**Anatomy:** headline = the command ("Comment SEND."); one line of what they get; mascot celebrating; comment-bubble UI mock; small recap strip of 3 icons.
**Reader feeling:** momentum — obvious single next action.
**Prompt fragment:** `Layout: call-to-action slide. A short imperative headline with the keyword in orange, one line explaining what the reader receives, a fake comment-input UI bubble in the middle, the mascot celebrating beside it, and a small strip of three recap icons at the bottom.`

---

## Sequencing template (the 19-slide arc, compressed)

hook-hero → problem-split → tool-cards → comparison-abc → cliffhanger ("the experiment") → step-receipt ×N (proof) → stats-grid → insight-list ×2 → cliffhanger ("the catch") → comparison-abc or insight-list (the fix) → step-receipt ×2–3 (setup) → insight-list (result) → cta

Short posts (5–8 slides): hook-hero → problem-split → step-receipt ×2–3 → stats-grid or insight-list → cta.
