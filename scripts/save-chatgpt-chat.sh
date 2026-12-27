#!/usr/bin/env bash
# Save one ChatGPT chat from the Orca browser as a log. Reads only, never sends a message.
# Usage: save-chatgpt-chat.sh <chat-url> <output.md> <title>
# Needs an open chatgpt.com tab in Orca. Refuses to overwrite: logs are history.
set -euo pipefail
[ $# -eq 3 ] || { echo "Usage: $0 <chat-url> <output.md> <title>" >&2; exit 2; }
url=$1 out=$2 title=$3
orca=${ORCA_CLI_COMMAND:-orca-ide}
case "$url" in https://chatgpt.com/*/c/*|https://chatgpt.com/c/*) ;; *) echo "Not a ChatGPT chat URL: $url" >&2; exit 2;; esac
[ ! -e "$out" ] || { echo "Already saved, not overwriting: $out" >&2; exit 1; }
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT

page=$("$orca" tab list --worktree all --json | python3 -c '
import json, sys
tabs = [t for t in json.load(sys.stdin)["result"]["tabs"] if t["url"].startswith("https://chatgpt.com")]
tabs.sort(key=lambda t: not t.get("active"))
print(tabs[0]["browserPageId"] if tabs else "")')
[ -n "$page" ] || { echo "No ChatGPT tab is open in Orca." >&2; exit 1; }
"$orca" goto --page "$page" --url "$url" --json > /dev/null

# Wait until the chat has loaded and two reads in a row match.
: > "$tmp/last"; ready=0
for _ in $(seq 1 12); do
  sleep 5
  "$orca" exec --page "$page" --command read --json > "$tmp/read.json" || continue
  "$orca" exec --page "$page" --command "get url" --json | grep -qF "${url##*/}" || continue
  python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["result"]["content"])' "$tmp/read.json" > "$tmp/now" || continue
  if grep -q '^#### You said' "$tmp/now" && grep -q '^#### Latest response' "$tmp/now" && cmp -s "$tmp/now" "$tmp/last"; then ready=1; break; fi
  cp "$tmp/now" "$tmp/last"
done
[ $ready = 1 ] || { echo "The chat did not finish loading, or ChatGPT is still replying. Nothing saved." >&2; exit 1; }

mkdir -p "$(dirname "$out")"
python3 - "$tmp/now" "$out" "$title" "$url" <<'PY'
import datetime, os, re, sys
src, out, title, url = sys.argv[1:]
text = open(src).read()
text = text[:text.rindex("\n#### Latest response")]
today = datetime.date.today().isoformat()
m = re.match(r"\d{4}-\d\d-\d\d", os.path.basename(out))
date = m.group(0) if m else today

parts = re.split(r"^#### (You said:You|ChatGPT said:ChatGPT)[ \t]*$", text, flags=re.M)
noise = re.compile(r"^(To pick up a draggable item|While dragging, use the arrow keys|Press space again to drop the item)")
attachments, turns, activity = [], [], []
for who, body in zip(parts[1::2], parts[2::2]):
    lines = [l for l in body.strip("\n").split("\n") if not noise.match(l)]
    if who.startswith("You"):
        # ChatGPT's activity list is shown after the message and before its reply.
        at = [i for i, l in enumerate(lines) if re.match(r"(Worked|Thought) for .{1,40}$", l)]
        if at:
            activity = [l for l in lines[at[-1]:] if l.strip()]
            lines = lines[:at[-1]]
        while lines and lines[-1].strip() in ("", "Show more"):
            lines.pop()
        while lines:
            a = re.match(r"(\S.*\.\w{1,5})(Document|File|Spreadsheet|Presentation|PDF|Image|Zip Archive)$", lines[0])
            if a:
                attachments.append(a.group(1))
            elif lines[0].strip():
                break
            lines.pop(0)
        name = "Claude"
    else:
        name = "ChatGPT"
    body = "\n".join(lines).strip()
    body = re.sub(r"^-\n\n(?=\S)", "- ", body, flags=re.M)      # rejoin bullets
    body = re.sub(r"\n{3,}", "\n\n", body)
    if name == "ChatGPT" and activity:
        body = "[Activity shown by ChatGPT: " + "; ".join(activity) + "]\n\n" + body
        activity = []
    turns.append((name, body))
if not turns or not all(b for _, b in turns):
    sys.exit("A turn came out empty. Nothing saved.")

log = "\n\n".join(f"{n}:\n\n{b}" for n, b in turns)
log, emails = re.subn(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "[email removed]", log)
if re.search(r"sk-[\w-]{20,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|xox[abprs]-[\w-]{10,}|BEGIN [A-Z ]*PRIVATE KEY", log):
    sys.exit("The chat looks like it holds a secret. Nothing saved.")
open(out, "x").write(f"""# {title}

- Date: {date}
- Chat: {url}
- ChatGPT project: Workspace

## FIXED (only Rahul changes this section)
- Conversations with ChatGPT are logged in the repo, one file per chat. (Rahul, Dec 22)
- Logs are history: never edited after saving except to add a correction note. (Rahul, Dec 22)

## Transcript

{log}

---
Saved from the browser on {today}; attachments listed here: {", ".join(attachments) or "none"}
""")
print(f"Saved {out}: {len(turns)} turns, {os.path.getsize(out)} bytes, {emails} emails removed")
PY
