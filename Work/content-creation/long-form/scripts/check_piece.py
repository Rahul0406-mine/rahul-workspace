"""Check one long piece. FIXED (only Rahul changes this line): none yet.

Usage: python3 -I check_piece.py FOLDER          steps, approvals, order of changes, source IDs
       python3 -I check_piece.py --clean FILE    print a draft without header and source notes
"""
import re
import sys
from pathlib import Path
from statistics import median

STEPS = [("1-topic.md", "pick-topic"), ("2a-talk.md", "interview-me"), ("2b-sources.md", "interview-me"),
         ("3-plan.md", "plan-long"), ("4a-openings.md", "write-long"), ("4b-draft-1.md", "write-long"),
         ("5-review.md", "review-long")]
APPROVED = {"1-topic.md": "2a-talk.md", "3-plan.md": "4a-openings.md", "4a-openings.md": "4b-draft-1.md"}  # file: first file that needs its approval
ID = re.compile(r"\b[FR]\d+\b")
NOTE = re.compile(r"<!--(.*?)-->", re.S)
SLOT = re.compile(r"\[Rahul:.*?\](?=\s*(<!--|\n|$))", re.S)
NOTES = re.compile(r"(?m)^## Notes\b")


def split(text):
    """Return (header dict, body)."""
    m = re.match(r"---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    head = dict(l.split(":", 1) for l in m[1].splitlines() if ":" in l)
    return {k.strip(): v.strip() for k, v in head.items()}, text[m.end():]


def clean(text, slot="[This part is still missing. Rahul gives it.]"):
    body = NOTE.sub("", SLOT.sub(slot, NOTES.split(split(text)[1])[0]))
    body = re.sub(r"(?m)^## (Opening|Ending)[ \t]*$", "", body)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", body)).strip() + "\n"


def sentence_lengths(text):
    """Words per sentence, without headings, table rows and list numbers."""
    text = re.sub(r"(?m)^\s*(#.*|\|.*)$", "", text)
    text = re.sub(r"(?m)^[ \t>]*(\d+\.|[-*])[ \t]+", "", text)
    return [len(re.findall(r"[\w'’]+", s)) for s in re.split(r"(?<=[.?!])[\"”]?\s+", text) if re.search(r"\w", s)]


def paragraphs(body):
    """Paragraphs of the piece itself: no headings, and nothing after a '## Notes' heading."""
    body = re.sub(r"(?m)^#.*$", "\n", NOTES.split(body)[0])
    return [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]


def check(folder):
    problems, texts = [], {}
    for f in sorted(folder.glob("*.md")):
        texts[f.name] = f.read_text(encoding="utf-8")
    drafts = sorted((n for n in texts if re.fullmatch(r"4b-draft-\d+\.md", n)), key=lambda n: int(re.findall(r"\d+", n)[1]))
    for name in texts:
        if "step" not in split(texts[name])[0]:
            problems.append(f"{name}: no header")
    for name, needed_by in APPROVED.items():
        if needed_by in texts and split(texts.get(name, ""))[0].get("status", "").split(" ")[0] != "approved":
            problems.append(f"{name}: not approved by Rahul, but {needed_by} exists")
    for name, text in texts.items():
        head = split(text)[0]
        if head.get("status", "").startswith("approved") and not head.get("approved"):
            problems.append(f"{name}: approved, but Rahul's words are missing")
    if "final.md" in texts:
        if split(texts["final.md"])[0].get("status", "").split(" ")[0] != "approved":
            problems.append("final.md: no final yes from Rahul in its header")
        if SLOT.search(texts["final.md"]):
            problems.append("final.md: a part Rahul has to give is still missing")

    # an input that changed after a file was made from it
    for name, text in texts.items():
        if name in drafts[:-1]:
            continue  # replaced by a newer draft
        for source in re.findall(r"(?<![\w/.-])[\w.-]+\.md", split(text)[0].get("made-from", "")):
            if source not in texts:
                problems.append(f"{name}: made from {source}, which is missing")
            elif (folder / source).stat().st_mtime > (folder / name).stat().st_mtime + 1:
                problems.append(f"{name}: out of date, {source} changed after it")

    unreviewed = drafts and "5-review.md" in texts and drafts[-1] not in split(texts["5-review.md"])[0].get("made-from", "")
    if unreviewed and "final.md" in texts:
        problems.append(f"5-review.md: {drafts[-1]} was never checked (made-from doesn't name it)")

    known = set(re.findall(r"(?m)^\|\s*([FR]\d+)\s*\|", texts.get("2b-sources.md", "")))
    for name in ["3-plan.md", "4a-openings.md", *drafts[-1:], "5-review.md", "final.md", "6-card.md"]:
        if name in texts:
            missing = sorted(set(ID.findall(texts[name])) - known, key=lambda i: (i[0], int(i[1:])))
            if missing:
                problems.append(f"{name}: not in 2b-sources.md: {', '.join(missing)}")
    for name in ["4a-openings.md", *drafts[-1:], "final.md"]:
        for p in paragraphs(split(texts.get(name, ""))[1]):
            note = NOTE.search(p)
            if not note or not (ID.search(note[1]) or note[1].strip().startswith(("link", "slot", "missing"))):
                problems.append(f"{name}: no source note on \"{NOTE.sub('', p).strip()[:60]}\"")
            elif note[1].strip().startswith("link") and re.search(r"\d", NOTE.sub("", p)):
                problems.append(f"{name}: a link paragraph holds a number: \"{NOTE.sub('', p).strip()[:60]}\"")

    done = [n for n, _ in STEPS if n in texts]
    video = re.search(r"(?m)^Format:.*(video|both)", texts.get("1-topic.md", ""))
    if "2b-sources.md" in texts and not known:
        nxt = "interview-me (2b-sources.md has no IDs yet)"
    elif len(done) < len(STEPS):
        nxt = next(f"{s} ({n})" for n, s in STEPS if n not in texts)
    elif unreviewed:
        nxt = f"review-long ({drafts[-1]} isn't checked yet)"
    elif "final.md" not in texts:
        nxt = "Rahul reads it aloud, then write-long (final.md)"
    else:
        nxt = "write-long (6-card.md)" if video and "6-card.md" not in texts else "done"
    print(f"files: {', '.join(done) or 'none'}")
    print(f"drafts: {len(drafts)}  source IDs: {len(known)}  next: {nxt}")
    if drafts:
        spoken = re.sub(r"(?m)^#.*$", "", clean(texts[drafts[-1]], ""))
        words = len(re.findall(r"[\w'’]+", spoken))
        lengths = sentence_lengths(spoken)
        print(f"{drafts[-1]}: {words} words, about {words / 150:.1f} minutes spoken, middle sentence {median(lengths) if lengths else 0:.0f} words")
        own = [n for q in re.findall(r'(?m)^\|\s*R\d+\s*\|\s*(.*?)\s*\|', texts.get("2b-sources.md", "")) for n in sentence_lengths(q.strip('"“”'))]
        if own:
            print(f"his {len(own)} sentences in 2b-sources.md: middle {median(own):.0f} words")
    for p in problems:
        print("PROBLEM", p)
    print("RESULT:", "FAIL" if problems else "pass (form only, facts not checked)")
    return bool(problems)


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--clean":
        print(clean(Path(args[1]).read_text(encoding="utf-8")), end="")
    elif len(args) == 1 and Path(args[0]).is_dir():
        sys.exit(check(Path(args[0])))
    else:
        sys.exit(__doc__)
