#!/usr/bin/env bash
# Pre-audit check for a handoff. Usage: bash scripts/pre-audit-check.sh <handoff.md> [base-branch]
# Checks: changed documents in the task folder (the folder above handoffs/) have a FIXED section, no banned stale strings, bug rows are unique with a valid status,
# every rule id in section 3 appears in section 14. Prints a result block to paste into section 12.
h="$1"; base="${2:-main}"; fail=0
scope="$(dirname "$(dirname "$h")")"   # the task folder that holds handoffs/; only its files are checked
[ -f "$h" ] || { echo "usage: $0 <handoff.md> [base-branch]"; exit 2; }
git rev-parse --verify "$base^{commit}" >/dev/null 2>&1 || { echo "ERROR: base ref '$base' does not resolve to a commit"; exit 2; }
git rev-parse --verify HEAD >/dev/null 2>&1 || { echo "ERROR: HEAD does not resolve to a commit"; exit 2; }
banned=("31 Dec" "Dec 31 deadline" "by 31 December")
echo "== pre-audit check $(date +%F) for $h =="

# 1. changed documents need a FIXED section (handoffs and replies excepted)
while IFS= read -r f; do
  case "$f" in *.md) ;; *) continue;; esac
  case "$f" in */handoffs/*|*/archive/*|.machine/*|.agents/*|Brain/MACHINE/timeline.md|NOW.md) continue;; esac
  [ -f "$f" ] || continue
  case "$f" in "$scope"/*) ;; *) continue;; esac
  grep -qi "fixed" "$f" && grep -Eqi '^#{1,3} .*FIXED' "$f" || { echo "NO FIXED SECTION: $f"; fail=1; }
done < <( { git diff --name-only "$base"...HEAD --diff-filter=AM; git ls-files --others --exclude-standard; } 2>/dev/null | sort -u)

# 2. banned stale strings in changed files
for b in "${banned[@]}"; do
  hits=$( { git diff --name-only "$base"...HEAD --diff-filter=AM; git ls-files --others --exclude-standard; } 2>/dev/null | sort -u | while read -r f; do [ -f "$f" ] && grep -l -- "$b" "$f"; done | grep -v -e '/handoffs/' -e '^Work/meta/chatgpt/logs/' -e 'scripts/pre-audit-check.sh' -e 'handoff-audit/SKILL.md')
  [ -n "$hits" ] && { echo "BANNED STRING '$b' in:"; echo "$hits"; fail=1; }
done

# 3. bug log: unique ids, valid status
rows=$(grep -E '^\| *(B|P)[0-9]+ *\|' "$h")
dups=$(echo "$rows" | awk -F'|' '{gsub(/ /,"",$2); print $2}' | sort | uniq -d)
[ -n "$dups" ] && { echo "DUPLICATE BUG IDS: $dups"; fail=1; }
bad=$(printf '%s\n' "$rows" | awk -F'|' '
function trim(s) { gsub(/^[[:space:]]+|[[:space:]]+$/, "", s); return s }
{
  status = tolower(trim($8))   # column 8 of the section 13 table is the status
  if (status !~ /^(open|suspected|fixed unverified|fixed verified|won.t fix|disputed|awaiting owner)$/)
    print trim($2) ": " status
}')
[ -n "$bad" ] && { echo "BUG ROWS WITHOUT A VALID STATUS:"; echo "$bad"; fail=1; }
echo "bug rows: $(echo "$rows" | grep -c .)"

# 4. rule ids in section 3 appear again in section 14
s3=$(awk '/^## 3\./{f=1;next}/^## 4\./{f=0}f' "$h" | grep -Eo '\b(R|T)[0-9]+\b' | sort -u)
s14=$(awk '/^## 14\./{f=1;next}/^## 15\./{f=0}f' "$h")
for r in $s3; do echo "$s14" | grep -q "\b$r\b" || { echo "RULE $r NOT IN SECTION 14"; fail=1; }; done

[ $fail = 0 ] && echo "RESULT: pass" || echo "RESULT: FAIL"; exit $fail
