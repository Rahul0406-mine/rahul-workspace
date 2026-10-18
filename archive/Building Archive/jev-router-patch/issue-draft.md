# Issue draft for gargpratyush/jev-router (Rahul posts it)

**Title:** Routing never runs on Claude Code 2.1.301: trailing system-role message hides the user prompt

**Body:**

On Claude Code 2.1.301 (Windows, jev-router 0.3.0), every turn is rewritten to the default tier without a Jev call. The debug log shows only `rewrite jev-router -> claude-opus-5`, with no routing line.

Cause: when a hook adds context (for example a SessionStart hook), Claude Code 2.1.301 ends the request with a `system` role message after the user message. `newTurnPrompt` in `src/proxy.mjs` reads only the last message and returns null unless its role is `user`, so the turn is treated as a continuation.

Captured with `JEV_DUMP`: messages are `[user (4 text blocks), system (hook output)]`, 69 tools.

Fix I am running locally: skip trailing `system` role messages before reading the last message.

```js
const messages = body?.messages ?? [];
let i = messages.length - 1;
while (i >= 0 && messages[i]?.role === "system") i--;
const last = messages[i];
```

After the change: `what is 2+2?` routes to Haiku (p=1.00) and a migration design prompt stays on Opus (p=0.77). Tool-result continuations still return null.

Happy to open a pull request if you approve this issue.
