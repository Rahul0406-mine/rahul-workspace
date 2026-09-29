# Output Rules — {{PROJECT_NAME}}

Defines what every agent output must contain before stopping.

---

## Every Output Must Be Saved First

Output confirmed in conversation AFTER saved to destination, with exact location stated.

## Stop Confirmation Format

State:
1. What was completed
2. Where it was saved
3. The next defined step (do not suggest — only state what the pipeline defines)

---

<!-- Add per-agent output requirements below -->

## {{Agent Name}} Output

Required fields:
- {{field 1}}
- {{field 2}}

Incomplete if any field is missing.
