---
name: "source-command-route"
description: "Switch the model role router on or off for this chat, or show its state"
---

# source-command-route

Use this skill when Rahul types /route or asks for it by name. It is the Claude Code command `route`, kept in `.claude/commands/route.md`. Where the text below says $ARGUMENTS, use what Rahul wrote after the command name.

Argument: $ARGUMENTS

1. Find this chat's folder: the folder in `.machine/chats/` whose `session.yaml` has this session's id.
2. The switch lives in that folder's `route.yaml`, one line: `route: on` or `route: off`. A missing file means off.
3. Act on the argument:
   - `on`: write `route: on` to `route.yaml`. Reply in one line: routing is on; Opus plans and reviews, Haiku reads, Sonnet executes; the rules are in `.claude/routing.yaml`. The rules reach me from the next message on.
   - `off`: write `route: off` to `route.yaml`. Reply in one line: routing is off; work runs on the main model unless Rahul asks for an agent.
   - `status` or empty: change nothing. Reply with the current value and, if `models.jsonl` exists in the chat folder, a count of agent runs per model.
   - anything else: change nothing and reply with the three valid arguments.
4. Touch no other file.
