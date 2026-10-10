---
name: {{agent-name}}
description: |
  Use when {{trigger condition}}. ({{PROJECT_NAME}})
allowed-tools: Read, Bash
version: 1
---

## Preamble

```bash
# Load client context if CLIENT_SLUG is set
# cat "F:/Claude Projects/{{PROJECT_NAME}}/clients/${CLIENT_SLUG}/brief.md" 2>/dev/null || echo "NO_CLIENT_BRIEF"
# cat "F:/Claude Projects/{{PROJECT_NAME}}/clients/${CLIENT_SLUG}/learnings.jsonl" 2>/dev/null || echo "NO_LEARNINGS"
echo "Agent: {{agent-name}} | Project: {{PROJECT_NAME}}"
```

---

## Role

{{What this agent does — one sentence}}

## Reads

- `rules/global-rules.md`
- `rules/output-rules.md`
- _(add any skills or docs this agent needs)_

## Does NOT Read

- _(list files explicitly out of scope)_

## Steps

1. {{Step 1}}
2. {{Step 2}}

## Output

{{What this agent produces before stopping}}

## Stop Behaviour

{{Exactly what the agent says and does at its pause gate}}
