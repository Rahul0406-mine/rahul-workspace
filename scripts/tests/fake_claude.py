#!/usr/bin/env python3
"""A stand-in for the claude command, for test_idea_bank_queue.py. It answers from the prompt with fixed rules and costs nothing.

Settings come from FAKE_DIR/plan.json: bad (steps whose first answer has a fault), bad_rows (the corrected rows do not fit either),
limit_at (this call meets a usage limit), kill_at (this call kills the queue, like a power cut).
"""
import json, os, pathlib, re, signal, sys, time

D = pathlib.Path(os.environ["FAKE_DIR"]); A = sys.argv[1:]; plan = json.loads((D / "plan.json").read_text()); good = (D / "condensed.md").read_text()
opt = lambda k: A[A.index(k) + 1] if k in A else None
system, prompt, resume = opt("--system-prompt"), sys.stdin.read(), opt("--resume")
(D / "calls").mkdir(exist_ok=True); (D / "sessions").mkdir(exist_ok=True)
while True:         # calls run side by side, so each takes its own number
    n = len(list((D / "calls").iterdir())) + 1
    try: f = open(D / "calls" / f"{n:03d}.json", "x"); break
    except FileExistsError: pass


def finish(text, kind="ok", **more):
    size = lambda s: len(s) // 4; old = size((D / "sessions" / resume).read_text()) if resume and kind == "ok" else 0
    r = {"type": "result", "is_error": kind != "ok", "result": text, "session_id": opt("--session-id") or "none", "stop_reason": "end_turn", "modelUsage": {opt("--model"): {}},
         "usage": {"input_tokens": 3, "cache_creation_input_tokens": size(system + prompt), "cache_read_input_tokens": old, "output_tokens": size(text)}}
    json.dump(dict(step=step, args=A, effort=opt("--effort"), system=system, prompt=prompt, answer=text, kind=kind), f); f.close()
    print(json.dumps({"type": "system", "subtype": "init", "apiKeySource": "none"}))
    print(json.dumps({"type": "rate_limit_event", "rate_limit_info": {"status": "rejected" if kind == "limit" else "allowed", "resetsAt": int(time.time()) - 120, "unifiedWindows": {}, **more}})); print(json.dumps(r))
    if kind == "ok" and opt("--session-id"): (D / "sessions" / opt("--session-id")).write_text(system + prompt + text)
    sys.exit(kind != "ok")


body = lambda t: [(int(m[1]), m[2]) for m in re.finditer(r"^(\d+): (.*)$", t, re.M)]
plain = lambda l: re.sub(r"^\s*(?:\d+\.|-)\s+", "", re.sub(r"\s*\[[\d:, ]+\]", "", l)).replace("|", " ").strip()
tag = lambda x, move="Continue:add": "\t".join([x, "Start:-" if x == "1" else move, "Claim:assertion", "-", "confident", "informed", "1", "-", "-"])
MARKS = [("condense", "Write the condensed file now."), ("check", "second reader"), ("check", "Another agent wrote"), ("check-rows", "A checker rejected these lines of the condensed"), ("names-rows", "You checked the names, tools"),
         ("names", "Check every person"), ("points-rows", "You turned a condensed script"), ("points", "Name all lines an item comes from"), ("extract", "becomes one item"), ("topic-names", "opened new topics"),
         ("merge", "Rewrite this list"), ("label", "Label points from one video"), ("second", "A first reader sorted"), ("tag-rows", "A checker rejected your rows"), ("tag", "Tag these lines")]
step = next(s for s, m in MARKS if m in prompt); again = "A checker rejected it. Correct these faults" in prompt; bad = step in plan.get("bad", []) and not again

if plan.get("kill_at") == n: f.close(); os.kill(os.getppid(), signal.SIGKILL); sys.exit(1)
if plan.get("limit_at") == n: finish("You've hit your session limit", "limit")
if resume and not (D / "sessions" / resume).exists(): step += "-gone"; print("No conversation found with session ID: " + resume, file=sys.stderr); finish("", "error")
if plan.get("bad_rows") and step.endswith("-rows"): finish("this is no answer to the question")

if step == "condense": finish(good.replace("- The reply rate rose from 3 percent to 9 percent after the change. [01:00]\n", ""))
if step == "check": finish(good.replace("- Keep the first email", "- Keep \u2014 the first email") if bad else good)
if step == "check-rows": finish("\n".join(f"{k}: {l.replace(chr(0x2014) + ' ', '')}" for k, l in body(prompt)))
if step.startswith("names"):
    row = lambda n, w, kind="company", src="title or description": dict(item=w + " in the script", kind=kind, line=n, status="confirmed", written=w, old="", source=src)
    if step == "names-rows":
        k = int(re.search(r"first the (\d+) rejected", prompt)[1]); old = [json.loads(l) for l in prompt.split("Rejected rows:\n")[1].split("\n\n")[0].splitlines() if l.startswith("{")][:k]
        finish(json.dumps([{**x, "status": "confirmed", "source": "transcript"} for x in old]))
    L = body(prompt.split("<condensed>")[-1]); R = [row(n, w, "person" if w == "Mira Holt" else "company") for w in ("Mira Holt", "Northlane") for n, l in L if w in l][:4]
    if "Numbers to settle" in prompt: R += [row(int(m[1]), m[2], "number", "transcript") for m in re.finditer(r"^- line (\d+): (\S+(?: \w+)?) \(", prompt, re.M)]
    R += [dict(item="tool misheard", kind="tool", line=n, status="corrected", written="Sendgrove", old="Send Grove", source="title or description") for n, l in L if "Send Grove" in l and "aptions" not in l]
    if bad: R[0]["source"] = "a guess"
    finish(json.dumps(R))
if step in ("points", "points-rows"):
    L = body(prompt.split("<script>")[1]) if step == "points" else [(n, l.split(" > ")[-1]) for n, l in body(prompt.split("The lines of the script:\n")[1])]; item = lambda ls: dict(lines=[n for n, _ in ls], type="claim", kind="advice", interest="unknown", topic="Cold email test topic", speaker="Mira Holt", text=". ".join(plain(l) for _, l in ls))
    if step == "points-rows":
        gone = [int(x) for x in re.findall(r"^item (\d+):", prompt, re.M)]; out = [{**item([(n, l) for n, l in L if n in json.loads(j)["lines"]]), "replaces": k} for k, j in zip(gone, re.findall(r"^item \d+: (\{.*\})$", prompt, re.M))]
        used = {n for o in out for n in o["lines"]}; finish(json.dumps({"items": out + [{**item([x]), "replaces": None} for x in L if x[0] not in used]}))
    I = [item(L[a:a + 2]) for a in range(0, len(L), 2)]
    if bad: I[1]["text"] = re.sub(r"\d", "", I[1]["text"]); I.pop()        # figures lost in one point, and two lines in no point
    finish(json.dumps({"source": {"speaker": "Mira Holt"}, "topics": [{"name": "Cold email test topic", "aliases": [], "related": []}], "links": [], "interests": [{"name": "Northlane", "kind": "own-offer", "line": L[0][0]}], "items": I, "skipped": []}))
if step == "extract":
    L = [l for l in prompt.split("<script>")[1].split("## Left out")[0].splitlines() if re.match(r"- |\d+\. ", l)]
    finish(json.dumps({"source": {}, "topics": [], "links": [], "interests": [], "items": [dict(type="claim", kind="advice", interest="unknown", topic="Cold email test topic", speaker="Mira Holt", text=re.sub(r"^\S+ ", "", l), quote=re.sub(r"^\S+ ", "", l)) for l in L]}))
if step == "topic-names": finish('{"map": {}}')
if step == "merge": finish(json.dumps([{"from": [int(m[1])], "type": "claim", "kind": "advice", "topic": "Cold email test topic", "text": m[2]} for m in re.finditer(r"^(\d+) \| claim/advice \| [^|]*\|[^|]*\|[^|]*\| (.*)$", prompt, re.M)]))
if step == "label":
    a, b = map(int, re.search(r"Label points P(\d+) to P(\d+)", prompt).groups()); finish(json.dumps([dict(p=f"P{k}", label="new", match=None, agrees=False, reason="not in the bank", job="writing messages", use=True, backing="shown", disagree_reason=False) for k in range(a, b + 1)]))
if step == "second": finish("[]")
if step == "tag":
    X = re.findall(r"^(\d+)\t\d\d:", prompt.split("<lines>")[1], re.M); R = [tag(x) for x in X]
    if bad: R[2] = tag(X[2], "Wander:off")
    finish("\n".join(R))
if step == "tag-rows": finish("\n".join(tag(x) for x in re.findall(r"^(\d+)\t\d\d:", prompt, re.M)))
