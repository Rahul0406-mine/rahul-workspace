#!/usr/bin/env bash
# Fails if a staged file is a secret or over 50 MB. Run before every commit.
bad=0
while IFS= read -r f; do
  case "$f" in .env|.env.*|*.pem|*.key|.mcp.json) [ "$f" = ".env.template" ] || [ "$f" = ".env.example" ] || { echo "SECRET FILE: $f"; bad=1; };; esac
  [ -f "$f" ] && [ "$(stat -c %s "$f")" -gt 52428800 ] && { echo "TOO BIG (>50MB): $f"; bad=1; }
done < <(git diff --cached --name-only --diff-filter=AM)
[ $bad = 0 ] && echo "staged files ok"; exit $bad
