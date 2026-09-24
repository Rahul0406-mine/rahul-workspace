# MASCOT.md — Character Bible

> Status: PLACEHOLDER. Stage 0 step 2 fills this in: generate 3–4 candidate concepts, Rahul picks one, generate a character sheet, save approved images to `mascot/refs/`, then finalize this file. Until refs exist, generation runs WITHOUT character reference and mascot consistency is not guaranteed.

## Identity
- Name: (pick one — used in prompts internally, never on slides)
- Species/form: (e.g., "round pixel-art robot", "voxel fox", "blobby terminal ghost")
- Core colors: primary body color + 1 accent (must sit well on cream #F2EFE9; reference post used burnt-orange body)
- Personality: curious builder. Reacts to the slide's content — never decorative.

## Render rules
- Style: pixel-art / voxel, chunky silhouette, minimal face (simple rectangular eyes), soft drop shadow under feet.
- Scale: mascot occupies 20–35% of canvas. Never overlaps the headline.
- Always INTERACTING: holding, reading, pointing, reacting. Floating mascot = rejected slide.

## Pose library (generate one ref image per pose for `refs/`)
| Pose | Used on |
|---|---|
| neutral front | fallback, character sheet |
| working on laptop + coffee | step-receipt slides |
| magnifying glass / detective hat | search & analysis slides |
| overwhelmed (buried in papers) | problem slides |
| headphones, eyes closed, vibing | "easy path" / passive-result slides |
| lightbulb / wizard hat + wand | insight slides |
| celebrating, confetti | stats & cta slides |
| confused, question mark bubble | cliffhanger slides |

## Prompt line (Stage 2 injects; update after character locked)
```
The mascot: {one-sentence physical description}. Match the attached reference images exactly — same character, proportions, colors, and pixel-art style. Pose for this slide: {pose}.
```

## Do / Don't
- DO give it props that map to the slide's verb (flask = experiment, map = overview, parachute = "the catch").
- DON'T change body color between slides. DON'T add mouths/extra limbs. DON'T let it hold readable text.
