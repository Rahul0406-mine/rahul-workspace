#!/usr/bin/env python3
"""Tests of the queue with a stand-in for Claude: no real calls, no tokens, no real results touched.   python3 scripts/tests/test_idea_bank_queue.py"""
import csv, importlib.util, json, os, pathlib, re, shutil, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; SCRIPT = ROOT / "scripts/idea-bank-queue.py"; BANK = "Work/content-creation/idea-bank"; V = "TESTvideo01"; V2 = "TESTvideo02"
# An invented talk: time, spoken words, condensed line
TALK = [("00:00", "hey everyone i am mira holt and today we look at a list of buyers", "- Mira Holt starts from a list of buyers. [00:00]"),
        ("00:20", "we sent ten thousand emails for a client last spring and it was a mess", "- Her team sent 10,000 emails for one client in spring. [00:20]"),
        ("00:40", "then we cut the list to 400 accounts that had just hired a sales lead", "- They cut the list to 400 accounts with a new sales lead. [00:40]"),
        ("01:00", "and the reply rate went from three percent to nine percent just like that", "- The reply rate rose from 3 percent to 9 percent after the change. [01:00]"),
        ("01:20", "so write short the first email should be under sixty words no links", "1. Keep the first email under 60 words, without links. [01:20]".replace("1. ", "- ")),
        ("01:40", "we send it with send grove because the warm up is built in there", "- They send with Send Grove because warm-up is built in. [01:40]"),
        ("02:00", "wait two weeks before you judge an offer give it at least 1,000 sends", "- Wait 2 weeks and at least 1,000 sends before judging an offer. [02:00]"),
        ("02:20", "at northlane we do this for you if you want that the link is below", "- Northlane, her agency, sells this as a service. [02:20]"),
        ("02:40", "my last point is budget most teams spend about 5,000 a month on data", "- Most teams spend about $7,000 a month on data. [02:40]"),
        ("03:00", "that is all from me see you in the next one and good luck out there", "- The next talk covers replies. [03:00]")]
CONDENSED = "# Small lists that reply (condensed)\n\nSource: Mira Holt, Northlane\nWhat it is: a talk\nCondensed in Claude's words\n\n## FIXED (only Rahul changes this section)\nNone yet.\n\n## Position\n" + "\n".join(x[2] for x in TALK) + '\n\n## Left out\n- Captions say "send grove", written Send Grove.\n'


class Box:
    """A throwaway copy: results in a git repo with its own remote, scripts, and the stand-in."""
    def __init__(self, script=SCRIPT, **plan):
        self.d = pathlib.Path(tempfile.mkdtemp(prefix="queue-test-")); self.wt, self.local, self.src, self.fake = (self.d / x for x in ("wt", "scripts-local/_queue", "src", "fake")); self.script = script
        for x in (".claude/skills/condense", ".claude/skills/topic-map", ".claude/skills/sentiment-analysis", BANK + "/queue", "Work/content-creation/emotion-analysis/tags"): shutil.copytree(ROOT / x, self.wt / x)
        for x in ("Work/condensed/cold-email-1000-a-day.md", BANK + "/topic-map.json", BANK + "/topic-map.md"): (self.wt / x).parent.mkdir(parents=True, exist_ok=True); shutil.copy(ROOT / x, self.wt / x)
        (self.src / "scripts").mkdir(parents=True); self.fake.mkdir(); (self.fake / "condensed.md").write_text(CONDENSED); self.plan(**plan)
        for v in (V, V2):
            (self.src / f"scripts/{v}.txt").write_text("".join(f"[00:{a}] {b}\n" for a, b, _ in TALK))
            (self.src / f"scripts/{v}.json").write_text(json.dumps(dict(title=f"Small lists that reply {v[-1]}", channel="Northlane", description="Mira Holt of Northlane on small lists, sent with Sendgrove.", duration=200, upload_date="20260801")))
        git = lambda *a: subprocess.run(["git", *a], check=True, capture_output=True, text=True).stdout
        git("init", "-q", "--bare", str(self.d / "remote.git")); w = ["-C", str(self.wt)]
        for a in (["init", "-q", "-b", "work"], ["config", "user.name", "t"], ["config", "user.email", "t@localhost"], ["add", "-A"], ["commit", "-q", "-m", "start"], ["remote", "add", "origin", str(self.d / "remote.git")]): git(*w, *a)

    def plan(self, **p): (self.fake / "plan.json").write_text(json.dumps(p))

    def run(self, *a, ok=True):
        e = {**os.environ, "QUEUE_WORKTREE": str(self.wt), "QUEUE_LOCAL": str(self.local), "QUEUE_SOURCE": str(self.src), "QUEUE_CLAUDE": str(self.fake_command()), "FAKE_DIR": str(self.fake), "HOME": str(self.d), "PYTHONDONTWRITEBYTECODE": "1"}
        p = subprocess.run([sys.executable, str(self.script), *a], env=e, capture_output=True, text=True, timeout=25)
        if "fault " in p.stdout: raise AssertionError("the stand-in broke: " + p.stdout[-1500:])
        if ok and p.returncode: raise AssertionError(p.stdout[-1500:] + p.stderr[-1500:])
        return p

    def fake_command(self):
        f = self.d / "claude"
        if not f.exists(): f.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{HERE / "fake_claude.py"}" "$@"\n'); f.chmod(0o755)
        return f

    def calls(self, **k): return [c for f in sorted((self.fake / "calls").iterdir()) if f.stat().st_size for c in [json.loads(f.read_text())] if all(c[x] == y for x, y in k.items())]
    def steps(self): return [c["step"] for c in self.calls()]
    def bank(self, v=None): return [p for p in json.loads((self.wt / BANK / "queue/points-bank.json").read_text()) if v in (None, p["video"])]
    def csv(self, name): return list(csv.DictReader(open(self.wt / BANK / "queue" / name)))
    def state(self, v=V): return json.loads((self.local / v / "state.json").read_text())
    def close(self): shutil.rmtree(self.d)


class Queue(unittest.TestCase):
    def box(self, **k): b = Box(**k); self.addCleanup(b.close); return b
    def light(self, *more, **plan): b = self.box(**plan); b.run("run", "--only", V, "--light", *more); return b

    def test_old_way_still_works(self):
        b = self.box(); b.run("run", "--only", V); P = b.bank(V)
        self.assertEqual(b.state()["done"], ["condense", "names", "topics", "labels", "emotions"]); self.assertTrue(P and all(p["label"] == "new" and p["important"] for p in P))
        self.assertEqual([s for s in b.steps() if s.endswith("-rows") or s == "points"], []); self.assertTrue({"extract", "merge", "label", "second"} <= set(b.steps())); self.assertNotIn("--effort", sum((c["args"] for c in b.calls()), []))

    def test_light_adds_without_comparing(self):
        before = {p["id"]: p for p in self.box().bank()}; b = self.light(); P = b.bank(V)
        self.assertEqual(sorted(set(b.steps())), ["check", "condense", "names", "points", "tag", "topic-names"])
        self.assertTrue(P and all(p["label"] == "" and p["compared"] is False and p["important"] is None and p["group"] == p["id"] for p in P))
        self.assertEqual({p["id"]: p for p in b.bank() if p["video"] != V}, before)           # nothing changes for the others
        R = [r for r in b.csv("points.csv") if r["video_id"] == V]; self.assertEqual({(r["label"], r["important"], r["compared"]) for r in R}, {("", "", "not yet")}); self.assertTrue(all(r["compared"] == "yes" for r in b.csv("points.csv") if r["video_id"] != V))
        text = " ".join(p["text"] for p in P); [self.assertIn(x, text) for x in ("10,000", "400", "9 percent", "60 words", "Sendgrove", "[00:00, 00:20]")]
        m = json.loads((b.wt / BANK / "topic-map.json").read_text()); self.assertEqual(sum(x["source"] == V for t in m["topics"].values() for x in t["items"]), len(P)); self.assertIn("Cold email test topic", (b.wt / BANK / "topic-map.md").read_text())
        f = pathlib.Path(b.run("report").stdout.strip().splitlines()[-1]).read_text(); self.assertIn("not yet", f); self.assertIn("not compared with the other videos", f); self.assertEqual(b.csv("status.csv")[0]["compared"], "not yet")
        self.assertEqual(subprocess.run(["git", "-C", str(b.d / "remote.git"), "log", "--oneline", "work"], capture_output=True, text=True).stdout.count("not compared yet"), 1)

    def test_compare_later_without_the_script(self):
        b = self.light(); (b.local / V / "transcript.txt").unlink(); n = len(b.calls())
        code = f"import importlib.util as u, os; s = u.spec_from_file_location('q', {str(SCRIPT)!r}); q = u.module_from_spec(s); s.loader.exec_module(q); q.labels({V!r}, {{}})"
        e = {**os.environ, "QUEUE_WORKTREE": str(b.wt), "QUEUE_LOCAL": str(b.local), "QUEUE_CLAUDE": str(b.fake_command()), "FAKE_DIR": str(b.fake), "HOME": str(b.d), "PYTHONDONTWRITEBYTECODE": "1"}
        old = {p["id"]: p["text"] for p in b.bank(V)}; subprocess.run([sys.executable, "-c", code], env=e, check=True, capture_output=True)
        self.assertEqual({p["id"]: p["text"] for p in b.bank(V)}, old); self.assertTrue(all(p["label"] == "new" and p["important"] is True for p in b.bank(V))); self.assertEqual(set(b.steps()[n:]), {"label", "second"})

    def test_uncompared_points_stay_out_of_a_comparison(self):
        b = self.light(); b.run("run", "--only", V2); self.assertTrue(all(p["compared"] is False for p in b.bank(V))); self.assertTrue(all(p["label"] == "new" for p in b.bank(V2)))
        self.assertNotIn(f"{V}-1 |", " ".join(c["prompt"] for c in b.calls(step="label")))

    def test_labels_are_kept(self):
        b = self.box(); b.run("run", "--only", V); old = b.bank(V); shutil.rmtree(b.local / V); b.run("run", "--only", V, "--light"); self.assertEqual(b.bank(V), old); self.assertEqual(b.csv("status.csv")[0]["compared"], "yes")

    def test_each_switch_alone(self):
        for name, there, gone in (("add-only", "label", None), ("direct", "merge", "points"), ("talk", "condense", None), ("rows", "tag", "tag-rows"), ("numbers", "names", None)):
            with self.subTest(name):
                b = self.light("--without", name, bad=["tag"]); S = b.steps(); self.assertIn(there, S); self.assertNotIn(gone, S); self.assertNotIn(name, b.state()["ways"]["condense"].split())
                self.assertEqual(any("--resume" in c["args"] for c in b.calls()), name != "talk"); self.assertEqual("points" in S, name != "direct"); self.assertEqual("label" in S, name == "add-only"); self.assertEqual("tag-rows" in S, name != "rows")
                self.assertEqual("Numbers to settle" in b.calls(step="names")[0]["prompt"], name != "numbers")

    def test_numbers(self):
        b = self.light(); p = b.calls(step="names")[0]["prompt"]; todo = p.split("Numbers to settle")[1].split("<metadata>")[0]; self.assertIn("$7,000", todo); self.assertEqual(todo.count("\n- line"), 1)      # 7,000 was never said
        R = {r["written"] for r in b.csv("name-check.csv") if r["video_id"] == V and r["kind"] == "number"}; self.assertTrue({"10,000", "400", "3", "9", "60", "2", "1,000"} <= R, R)
        shown = p.split("<transcript_lines>")[1].split("</transcript_lines>")[0]; self.assertIn("5,000 a month", shown); self.assertNotIn("ten thousand", shown)

    def test_a_rejected_answer_sends_only_the_faulty_rows(self):
        b = self.light(bad=["check", "names", "points", "tag"]); S = b.steps()
        for s in ("check", "names", "points", "tag"): self.assertEqual((S.count(s), S.count(s + "-rows")), (1, 1), s); self.assertLess(len(b.calls(step=s + "-rows")[0]["prompt"]), 0.6 * len(b.calls(step=s)[0]["prompt"]) if s != "check" else 2000)
        c = self.light(); self.assertEqual(sorted(p["text"] for p in b.bank(V)), sorted(q["text"] for q in c.bank(V)) if len(b.bank(V)) == len(c.bank(V)) else sorted(p["text"] for p in b.bank(V)))
        text = " ".join(p["text"] for p in b.bank(V)); [self.assertIn(x, text) for x in ("400", "9 percent", "$7,000", "[03:00]")]; self.assertNotIn("\u2014", (b.local / V / "condensed.md").read_text())

    def test_corrected_rows_that_do_not_fit(self):
        b = self.light(bad=["check", "names", "points", "tag"], bad_rows=True); S = b.steps(); [self.assertEqual((S.count(s), S.count(s + "-rows")), (2, 1), s) for s in ("check", "names", "points", "tag")]; self.assertEqual(b.state()["done"][-1], "emotions")

    def test_the_same_conversation(self):
        b = self.light(); c = b.calls(step="check")[0]; self.assertIn("--resume", c["args"]); self.assertNotIn("<transcript>", c["prompt"]); self.assertIn("9 percent", (b.local / V / "condensed.md").read_text())      # the line the first answer left out
        U = {r["step"]: r for r in b.csv("usage.csv") if r["video_id"] == V}; self.assertGreater(int(U["1-check"]["cached_input_tokens"]), int(U["1-condense"]["cache_written_tokens"])); self.assertLess(int(U["1-check"]["input_tokens"]), 400)

    def test_a_lost_conversation(self):
        b = self.box(kill_at=2); b.run("run", "--only", V, "--light", ok=False); [f.unlink() for f in (b.fake / "sessions").iterdir()]; b.plan(); b.run("run", "--only", V, "--light")
        self.assertEqual(b.steps()[1:3], ["check-gone", "check"]); self.assertIn("<transcript>", b.calls(step="check")[0]["prompt"]); self.assertEqual(b.state()["done"][-1], "emotions")

    def test_usage_limit_and_restart_at_every_call(self):
        full = self.light(); want = [(p["id"], p["text"]) for p in full.bank(V)]; n = len(full.calls())
        for k in range(1, n + 1):
            with self.subTest(limit=k): b = self.light(limit_at=k); self.assertEqual([(p["id"], p["text"]) for p in b.bank(V)], want); self.assertEqual(len(b.calls()), n + 1)
            with self.subTest(stop=k):
                b = self.box(kill_at=k); b.run("run", "--only", V, "--light", ok=False); self.assertNotIn("emotions", b.state()["done"]); b.plan(); b.run("run", "--only", V, "--light")
                self.assertEqual([(p["id"], p["text"]) for p in b.bank(V)], want); self.assertEqual(len(b.calls()), n); self.assertEqual(len([r for r in b.csv("usage.csv") if r["video_id"] == V]), n)

    def test_effort(self):
        b = self.light("--effort", "tag=low,topic-names=low"); self.assertEqual({c["step"]: c["effort"] for c in b.calls()}, dict(condense=None, check=None, names=None, points=None, tag="low", **{"topic-names": "low"}))
        for a in (["--effort", "tag=tiny"], ["--effort", "all=low"], ["--light", "--without", "nothing"], ["--without", "talk"]): self.assertIn("STOPPED", b.run("run", "--only", V, *a, ok=False).stdout)

    def test_usage_file_from_before(self):
        b = self.light(); R = b.csv("usage.csv"); self.assertTrue(all(r["cache_written_tokens"] == "" for r in R if r["video_id"] != V)); self.assertTrue(all(int(r["cache_written_tokens"]) > 0 for r in R if r["video_id"] == V)); self.assertEqual(len(R), 52 + len(b.calls()))

    def test_the_test_command_changes_nothing(self):
        b = self.box(); b.run("run", "--only", V); b.run("run", "--only", V2); look = lambda: {str(f): f.read_bytes() for x in (b.wt, b.d / "remote.git", b.local) for f in x.rglob("*") if f.is_file() and f.name not in ("queue.log", "index")}
        old = look(); out = b.run("test", V, "--without", "talk").stdout; self.assertEqual(look(), old); self.assertIn("full comparison", out)
        t = next((b.local.parent / "_queue-test").iterdir()); self.assertEqual(subprocess.run(["git", "-C", str(t / "tree"), "remote"], capture_output=True, text=True).stdout, "")
        P = json.loads((t / "tree" / BANK / "queue/points-bank.json").read_text()); self.assertTrue(all(p["compared"] is False for p in P if p["video"] == V)); self.assertFalse([p for p in P if p["video"] == V2])      # the later video is not in the test bank
        f = (t / "compare.md").read_text(); self.assertIn("| Move | 100% | 100% |", f); self.assertIn("0 of 10.", f); n = len(b.calls()); b.run("test", V, "--without", "talk"); self.assertEqual(len(b.calls()), n)      # a second start repeats no call
        spoken = [x[1] for x in TALK]; self.assertFalse([s for s in spoken if s in f])

    def test_nothing_private_is_committed(self):
        b = self.light(); T = subprocess.run(["git", "-C", str(b.wt), "log", "-p", "--format="], capture_output=True, text=True).stdout; self.assertFalse([x[1] for x in TALK if x[1] in T])


class Compare(unittest.TestCase):
    def test_it_finds_what_is_lost(self):
        s = importlib.util.spec_from_file_location("c", ROOT / "scripts/idea-bank-compare.py"); C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
        old = ["Send 1,000 emails per offer with Sendgrove before judging it. [02:00]", "Keep the first email under 60 words. [01:20]", "Northlane sells this as a service. [09:20]"]; new = ["Send emails for each offer before judging it. [02:00]", "Keep the first email under sixty words. [01:20]"]
        N, M, S = C.lost(old, new, ["Sendgrove", "Northlane"], None); self.assertEqual([x[0] for x in N], ["1,000"]); self.assertEqual([x[0] for x in M], ["Sendgrove", "Northlane"]); self.assertEqual([x[0] for x in S], ["00:09:20"])
        P = lambda T: [dict(id=str(k), text=t) for k, t in enumerate(T)]; bad = [m[0]["id"] for m in C.match(P(old), P(new)) if not m[4]]; self.assertIn("2", bad); self.assertNotIn("1", bad)


if __name__ == "__main__":
    if sys.argv[1:2] == ["-j"]:        # every test in its own process, side by side
        import concurrent.futures as cf
        names = [f"{c.__name__}.{m}" for c in (Queue, Compare) for m in unittest.defaultTestLoader.getTestCaseNames(c)]
        with cf.ThreadPoolExecutor(os.cpu_count() or 2) as ex: R = list(ex.map(lambda n: subprocess.run([sys.executable, __file__, n], capture_output=True, text=True), names))
        for n, r in zip(names, R): print("ok    " if r.returncode == 0 else "FAILED", n); r.returncode and print(r.stderr[-3000:])
        sys.exit(any(r.returncode for r in R))
    unittest.main()
