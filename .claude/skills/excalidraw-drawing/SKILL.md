---
name: excalidraw-drawing
description: Plan, build, check and learn from an Excalidraw drawing in the Obsidian vault. Use when Rahul asks for an Excalidraw drawing, a flow or mind map of a repo or pipeline, a timeline, or a redo or fix of an existing drawing. Single source of truth for Excalidraw rules; the builder scripts and pulled repo notes are referenced, not copied.
---

# Excalidraw drawing

One place for how drawings are made. Rules live in `rules.yaml`, the form to use in `drawing-kinds.yaml`, source notes in `references/`. Read those two files before drawing; this file only sets the order.

## When to use

- Rahul asks for a drawing, a flow, a mind map, a timeline or a diagram in Obsidian.
- Rahul asks to redo or fix an existing `.excalidraw.md`.
- Not for HTML or SVG diagrams: that is the `diagram-design` skill (it only imports Excalidraw, never writes it).

## Steps

1. **Pick the form.** Read `drawing-kinds.yaml`. Step representation, flow or mind map: blocks with text. Anything else: lines and dots with a few small words. Ask Rahul once if unsure, naming the two forms.
2. **Write the flow file.** One `<name>.flow.yaml` next to the drawing in `Brain/MACHINE/gtm-map/repos/`. Every step is marked read or inferred. Real names (file, event, tool) so Rahul can learn from it. Example: `gtm-signal-scoring.flow.yaml`.
3. **Build.** `python Brain/MACHINE/gtm-map/build_repo.py <flow file>` writes `<repo>.excalidraw.md` beside the flow file. The scripts reuse the Canvas class in `build_map_v2.py`; extra views come from `views.py`. Never hand-edit the drawing; change the flow file and rebuild. Close the drawing in Obsidian first.
4. **Check numbers.** `python Brain/MACHINE/gtm-map/structure_test.py <drawing>` and `python Brain/MACHINE/gtm-map/overlap_test.py <drawing>`. Both must report nothing.
5. **Check the picture.** Follow `Brain/MACHINE/gtm-map/picture-check.yaml` in the built-in browser (`make_preview.py`, no installs). Two to four rounds until a round finds nothing new.
6. **Two tests, then show Rahul.** Text removed: does the structure still say the idea? Does a viewer learn one concrete fact? Say what is good and what is wrong, and which parts were guessed (inferred).

## Rules to remember

- Text at least 16 pixels. Six lane colors. Diamonds only as small gate markers. Arrow labels at most 12 characters. At most 15 steps in a view. Details and the sources of each rule: `rules.yaml`.
- Rules marked `to_build` in `rules.yaml` are not enforced by the scripts yet; check them by eye until built.
- The dot-and-line form and the mind map have no builder yet. Say so before promising one.
- Files in `references/` are paraphrased study notes. Two repos have no licence (coleam00, robonuggets): never copy their wording.
- The workspace rules still apply: no em dashes, no codes in names, drafts only for anything posted.
