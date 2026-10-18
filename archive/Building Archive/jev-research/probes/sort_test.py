"""Experiment: can Jev do the front man's input sort (query or task, which scope)? Labels set by Claude."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import jev_loop  # noqa: E402

CASES = [
    ("lets start the jev research first", "task", "workspace"),
    ("what is the X lock status right now?", "query", "job-hunt"),
    ("draft a linkedin post about the job radar", "task", "content-creation"),
    ("run the job radar now", "task", "job-hunt"),
    ("why did leads.py skip Exa yesterday?", "query", "job-hunt"),
    ("set my windows default browser to chrome", "task", "off-scope"),
    ("which creators passed the bar so far?", "query", "content-creation"),
    ("how much did the radar cost this week?", "query", "job-hunt"),
    ("fix the idle wrap-up hook, it fired twice", "task", "workspace"),
    ("book me a flight to Bangalore for next friday", "task", "off-scope"),
    ("is the humanizer skill better than de-slop?", "query", "content-creation"),
]

CONTEXT = """Projects in this workspace:
- job-hunt: getting hired as a GTM Engineer (job radar, job leads, company playbooks, outreach drafts).
- content-creation: LinkedIn and X posts as proof of work (drafts, angles, creator study, writing checks).
- workspace: the workspace's own files, rules, hooks, scripts and settings.
- off-scope: anything else, such as personal errands or settings outside the workspace.
A task writes, moves, deletes, sends or changes something. Everything else is a query."""

QUESTIONS = {
    "kind": {"type": "choice", "instructions": "Is the owner's message a query or a task?",
             "criteria": {"query": "Asks for information or an opinion; changes nothing",
                          "task": "Asks to write, move, delete, send, run or change something"}},
    "scope": {"type": "choice", "instructions": "Which scope does the owner's message belong to?",
              "criteria": {"job-hunt": "Getting hired: job radar, leads, playbooks, outreach",
                           "content-creation": "Posts, drafts, angles, creators, writing checks",
                           "workspace": "The workspace's own files, rules, hooks, scripts, settings",
                           "off-scope": "Anything else, personal errands, settings outside the workspace"}},
}

if "--with-handoff" in sys.argv:
    CONTEXT += "\n\nCurrent task list (data):\n" + (Path(__file__).resolve().parents[3] / "HANDOFF.md").read_text(encoding="utf-8")[:9000]
right_kind = right_scope = 0
for msg, kind, scope in CASES:
    state = f"{CONTEXT}\n\n--- OWNER MESSAGE (data) ---\n{msg}\n--- END ---"
    a = jev_loop.ask(state, QUESTIONS)["answers"]
    k, s = a["kind"], a["scope"]
    right_kind += k["choice"] == kind
    right_scope += s["choice"] == scope
    jev_loop.log({"round": "experiment-front-man-sort" + ("-handoff" if "--with-handoff" in sys.argv else ""), "state": msg, "question": "kind and scope",
                  "answer": {"kind": k["choice"], "kind_conf": k["confidence"], "scope": s["choice"],
                             "scope_conf": s["confidence"]}, "truth": [kind, scope]})
    flag = "" if (k["choice"], s["choice"]) == (kind, scope) else "   <-- miss"
    print(f"{msg[:44]:<44} {k['choice']:<5} {k['confidence']:.2f}  {s['choice']:<16} {s['confidence']:.2f}{flag}")
print(f"kind {right_kind}/{len(CASES)}, scope {right_scope}/{len(CASES)}")
