"""Ask the NotebookLM notebook one question, save the answer, print only a short receipt.

python nb_ask.py <round name> <prompt file> [--new]

Saves answers/<round>.json (raw) and answers/<round>.md (answer text plus a citation table).
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTEBOOK = "af338e82"


def titles():
    out = subprocess.run(["notebooklm", "source", "list", "-n", NOTEBOOK, "--json"],
                         capture_output=True, text=True, encoding="utf-8")
    data = json.loads(out.stdout[out.stdout.index("{"):])
    return {s["id"]: s["title"] for s in data["sources"]}


def main():
    round_name, prompt_file = sys.argv[1], sys.argv[2]
    # A byte order mark at the start of the prompt file makes NotebookLM return an empty answer.
    text = Path(prompt_file).read_text(encoding="utf-8-sig").strip()
    Path(prompt_file).write_text(text, encoding="utf-8")
    cmd = ["notebooklm", "ask", "-n", NOTEBOOK, "--prompt-file", prompt_file, "--json", "--timeout", "600"]
    if "--new" in sys.argv:
        cmd += ["--new", "--yes"]
    out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0 or "{" not in out.stdout:
        sys.exit(f"ask failed ({out.returncode}): {out.stderr[-800:]}")
    data = json.loads(out.stdout[out.stdout.index("{"):])
    (HERE / "answers" / f"{round_name}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    answer = data.get("answer") or data.get("text") or ""
    refs = data.get("references") or []
    names = titles()
    lines = [f"# {round_name}", "", f"Prompt: `{prompt_file}`", "", answer, "", "## Citations", ""]
    seen = {}
    for r in refs:
        num = r.get("citation_number") or r.get("number") or r.get("index")
        sid = r.get("source_id") or r.get("id")
        seen.setdefault(sid, []).append(str(num))
    for sid, nums in seen.items():
        lines.append(f"- {', '.join(nums)}: {names.get(sid, sid)}")
    (HERE / "answers" / f"{round_name}.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"saved answers/{round_name}.md: {len(answer.split())} words, {len(refs)} citations from {len(seen)} sources"
          f", conversation {data.get('conversation_id', '?')}")


if __name__ == "__main__":
    main()
