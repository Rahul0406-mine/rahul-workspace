---
# content-brief.template.md: the brief for one post, written by the plan-content pipeline.
# Copy to Work/content-creation/drafts/<date>-<slug>-brief.md and fill every heading. Empty is not allowed; write "none" plus a reason.
# The draft pipeline reads this brief. Facts come only from the source; nothing is written as Rahul's words.
angle:          # the angle id and sentence from Work/content-creation/angles.md
source:         # the study note path, or the record path of Rahul's work
voice_source:   # Work/content-creation/voice-and-audience.md, or "draft-post voice references" while that file holds headings only
platforms:      # linkedin, x or both, as Rahul picked
format:         # text, carousel, thread or video
status: brief   # brief | confirmed (after Rahul confirms)
---

# Brief: <angle in a few words>

## The one point

The single thing a reader should take away, in one sentence.

## Who it is for

The reader this post is written for, taken from the voice file or the angle.

## Facts from the source

Each fact on its own line, with the section of the study note or the file in the record it came from.

## The receipt

A question for Rahul about what he did, assumed or got wrong. Never an answer written for him.

## Evidence

Links, files or screenshots that back the post, each with its path. Claims about people carry an evidence tier from `.claude/docs/human-truth.md`.

## Platforms and format

What changes between the LinkedIn and X versions, if both were picked.
