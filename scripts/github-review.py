"""GitHub review mod: reads the repos Rahul has starred, finds the ones not graded yet,
and records the verdict. Grading itself is done in chat (Claude reads the README and
gives a tag). This script only fetches and keeps the ledger.

Commands (run from the workspace root, with -I):
  python -I scripts/github-review.py fetch
      Print new starred repos (not in the ledger) and repos tagged regrade, with README text.
      Writes the same list to the scratchpad file queue.json for Claude to read.
  python -I scripts/github-review.py record <owner/repo> <tag> "<reason>" [next step]
      Save a verdict. Tags: worth-it, useful, regrade, skip.
  python -I scripts/github-review.py status
      Count verdicts by tag.

Read-only on GitHub: only lists stars and reads READMEs through gh.
"""
import base64, datetime as dt, json, os, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path("E:/Workspace")
LEDGER = ROOT / "Work" / "github-review" / "graded.json"
QUEUE = Path(os.environ.get("TEMP", ".")) / "github-review-queue.json"
TAGS = {
    "worth-it": "Interesting and helpful for Job Hunt or Content Creation: go in depth next.",
    "useful": "Helpful as a reference or a method, no deep dive needed.",
    "regrade": "Not clear yet: read again later.",
    "skip": "Not useful for us. Never read again.",
}
README_LIMIT = 8000  # characters kept per README


def gh(args):
    result = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        sys.exit(f"gh {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def load_ledger():
    if not LEDGER.exists():
        return {"repos": {}}
    return json.loads(LEDGER.read_text(encoding="utf-8"))


def save_ledger(ledger):
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def starred_repos():
    out = gh(["api", "--paginate", "user/starred", "--jq",
              ".[] | {full_name, html_url, description, language, stargazers_count, pushed_at}"])
    rows = []
    for line in out.splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def readme_text(full_name):
    try:
        raw = gh(["api", f"repos/{full_name}/readme", "--jq", ".content"]).strip()
        return base64.b64decode(raw).decode("utf-8", errors="replace")[:README_LIMIT]
    except SystemExit:
        return "(no README found)"


def fetch():
    ledger = load_ledger()
    known = ledger["repos"]
    queue = []
    for repo in starred_repos():
        name = repo["full_name"]
        entry = known.get(name)
        if entry and entry["tag"] != "regrade":
            continue  # already graded: worth-it, useful or skip
        repo["why"] = "new star" if entry is None else "regrade"
        repo["readme"] = readme_text(name)
        queue.append(repo)
    QUEUE.write_text(json.dumps(queue, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{len(queue)} repo(s) to grade. Full list with README text: {QUEUE}")
    for repo in queue:
        print(f"- {repo['full_name']} ({repo['why']}): {repo['description'] or 'no description'}")


def record(full_name, tag, reason, next_step=""):
    if tag not in TAGS:
        sys.exit(f"Unknown tag '{tag}'. Use one of: {', '.join(TAGS)}")
    ledger = load_ledger()
    ledger["repos"][full_name] = {
        "tag": tag,
        "reason": reason,
        "next_step": next_step,
        "graded": dt.date.today().isoformat(),
    }
    save_ledger(ledger)
    print(f"Saved {full_name}: {tag}")


def status():
    counts = {tag: 0 for tag in TAGS}
    for entry in load_ledger()["repos"].values():
        counts[entry["tag"]] += 1
    for tag, count in counts.items():
        print(f"{tag}: {count}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] not in {"fetch", "record", "status"}:
        sys.exit(__doc__)
    if args[0] == "fetch":
        fetch()
    elif args[0] == "record":
        if len(args) < 4:
            sys.exit('Usage: record <owner/repo> <tag> "<reason>" [next step]')
        record(args[1], args[2], args[3], args[4] if len(args) > 4 else "")
    else:
        status()
