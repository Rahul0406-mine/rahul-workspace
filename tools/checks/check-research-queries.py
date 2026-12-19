#!/usr/bin/env python3
"""Gate for the fixed research query library.

Usage: check-research-queries.py <company> [--file F] [--library L] [--md] [--list]

Reads .claude/checklists/research-queries.yaml and
Work/job-hunt/company-research/<company>/research-links.yaml and fails when
the agent used the wrong query for a slot, skipped or reordered backups,
stopped early, or left a slot without a result. Exit 0 = pass, 1 = fail.
"""
import argparse, itertools, pathlib, re, sys
from urllib.parse import urlparse
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIBRARY = ROOT / ".claude/checklists/research-queries.yaml"
COMPANIES = ROOT / "Work/job-hunt/company-research"
PLACEHOLDER = re.compile(r"\[([a-z_]+)\]")
RETRIEVAL = {"opened and read", "snippet only", "inaccessible", "not attempted"}
USEFUL = {"yes", "partly", "no"}
STATUS = {"found", "partly found", "not found"}
MAX_CUSTOM = 2
CONVERSATION_SOURCES = 3


def load(path):
    with open(path) as f:
        return yaml.safe_load(f) or {}


def expand(template, values):
    """All strings the template can become. None when a placeholder has no value."""
    names = PLACEHOLDER.findall(template)
    pools = []
    for n in names:
        v = values.get(n)
        if v in (None, "", []):
            return None
        pools.append([str(x) for x in v] if isinstance(v, list) else [str(v)])
    out = set()
    for combo in itertools.product(*pools):
        text = template
        for n, val in zip(names, combo):
            text = text.replace("[%s]" % n, val, 1)
        out.add(text)
    return out


def domain(url):
    return urlparse(url).netloc.lower().removeprefix("www.")


def parse_id(qid):
    m = re.fullmatch(r"(.+)\.(main|backup|custom)-(\d+)", str(qid))
    return (m.group(1), m.group(2), int(m.group(3))) if m else None


def check(lib, data):
    errors, report = [], []
    slots = {s["id"]: s for s in lib["slots"]}
    values = data.get("placeholders") or {}
    rows = data.get("links") or []
    results = {r.get("slot"): r for r in (data.get("slot_results") or [])}
    by_slot = {sid: [] for sid in slots}

    # Conditional ticker/parent queries cannot be executed with invented placeholders.
    # A skip is explicit, evidence-linked, and never counted as a performed query.
    skip_by_slot = {sid: set() for sid in slots}
    for skip in data.get("query_skips", []):
        parsed = parse_id(skip.get("query_id"))
        if not parsed:
            errors.append("Conditional skip has invalid query_id"); continue
        sid, kind, n = parsed
        if sid not in slots or kind != "backup" or not 1 <= n <= len(slots[sid]["backups"]):
            errors.append("Only existing conditional backup queries may be skipped"); continue
        template = slots[sid]["backups"][n - 1]
        missing = {name for name in PLACEHOLDER.findall(template) if values.get(name) in (None, "", [])}
        if not missing or not missing <= {"ticker", "parent_company"} or set(skip.get("missing_placeholders", [])) != missing:
            errors.append("Conditional skip must name only actually unavailable ticker or parent_company inputs"); continue
        evidence = skip.get("evidence_urls", [])
        if not skip.get("reason") or not evidence or any(not any(row.get("url") == url and row.get("retrieval") == "opened and read" for row in rows) for url in evidence):
            errors.append("Conditional skip needs a reason and opened owning evidence in the research log"); continue
        if skip["query_id"] in skip_by_slot[sid]:
            errors.append("Duplicate conditional skip"); continue
        skip_by_slot[sid].add(skip["query_id"])

    for i, r in enumerate(rows, 1):
        where = "row %d" % i
        sid = r.get("slot")
        if sid not in slots:
            errors.append("%s: slot '%s' is not in the library" % (where, sid))
            continue
        parsed = parse_id(r.get("query_id"))
        if not parsed:
            errors.append("%s: query_id '%s' is not <slot>.main-N, backup-N or custom-N" % (where, r.get("query_id")))
            continue
        qslot, kind, n = parsed
        if qslot != sid:
            errors.append("%s: query '%s' belongs to slot '%s' but is logged under slot '%s'" % (where, r["query_id"], qslot, sid))
            continue
        slot = slots[sid]
        pool = slot["main"] if kind == "main" else slot["backups"] if kind == "backup" else None
        if kind != "custom":
            if n < 1 or n > len(pool):
                errors.append("%s: %s does not exist (slot has %d %s queries)" % (where, r["query_id"], len(pool), kind))
                continue
            allowed = expand(pool[n - 1], values)
            if allowed is None:
                errors.append("%s: %s has a placeholder with no value in placeholders" % (where, r["query_id"]))
                continue
            if r.get("query_text") not in allowed:
                errors.append("%s: query_text for %s differs from the library text (placeholders filled)" % (where, r["query_id"]))
                continue
        else:
            if n > MAX_CUSTOM:
                errors.append("%s: custom-%d exceeds the limit of %d custom queries" % (where, n, MAX_CUSTOM))
                continue
            if not r.get("query_text"):
                errors.append("%s: custom query has no query_text" % where)
                continue
        if r.get("useful") not in USEFUL:
            errors.append("%s: useful must be yes, partly or no" % where)
        if r.get("retrieval") not in RETRIEVAL:
            errors.append("%s: retrieval must be one of %s" % (where, ", ".join(sorted(RETRIEVAL))))
        if r.get("useful") == "yes" and r.get("retrieval") != "opened and read":
            errors.append("%s: useful yes needs a page opened and read, not '%s'" % (where, r.get("retrieval")))
        if r.get("useful") in ("yes", "partly") and not r.get("url"):
            errors.append("%s: a useful row needs a url" % where)
        r["_kind"], r["_n"] = kind, n
        by_slot[sid].append(r)

    for sid, slot in slots.items():
        rs = by_slot[sid]
        mains = ["%s.main-%d" % (sid, i + 1) for i in range(len(slot["main"]))]
        backups = ["%s.backup-%d" % (sid, i + 1) for i in range(len(slot["backups"]))]
        library_ids = mains + backups
        attempted = []
        for r in rs:
            if r["query_id"] not in attempted:
                attempted.append(r["query_id"])
        if any(q in attempted for q in skip_by_slot[sid]): errors.append("%s: query both executed and conditionally skipped" % sid)
        res = results.get(sid)
        tag = "slot %d %s" % (slot["number"], sid)

        # order: mains, then backups ascending without gaps, then customs
        seen_main, seen_backup, seen_custom, useful_domains = set(), 0, 0, set()
        best_yes = False
        order_ok = True
        for qid in attempted:
            _, kind, n = parse_id(qid)
            if kind == "main":
                if seen_backup or seen_custom:
                    errors.append("%s: main query %s run after a backup" % (tag, qid)); order_ok = False
                seen_main.add(n)
            elif kind == "backup":
                if seen_custom:
                    errors.append("%s: backup %s run after a custom query" % (tag, qid)); order_ok = False
                if len(seen_main) < len(mains):
                    errors.append("%s: backup %s run before every main query was tried" % (tag, qid)); order_ok = False
                if n != seen_backup + 1 and not all("%s.backup-%d" % (sid, gap) in skip_by_slot[sid] for gap in range(seen_backup + 1, n)):
                    errors.append("%s: backup %s run out of order (expected backup-%d)" % (tag, qid, seen_backup + 1)); order_ok = False
                stop_here = best_yes if slot["type"] != "conversation" else len(useful_domains) >= CONVERSATION_SOURCES
                if stop_here:
                    errors.append("%s: backup %s run although the slot already had a useful result" % (tag, qid)); order_ok = False
                seen_backup = max(seen_backup, n)
            else:
                if len(seen_main) < len(mains) or not all(q in attempted or q in skip_by_slot[sid] for q in backups):
                    errors.append("%s: custom query run before the library queries were used up" % tag); order_ok = False
                seen_custom += 1
            for r in rs:
                if r["query_id"] == qid:
                    if r.get("useful") == "yes":
                        best_yes = True
                    if r.get("useful") in ("yes", "partly") and r.get("url"):
                        useful_domains.add(domain(r["url"]))

        all_library_run = all(q in attempted or q in skip_by_slot[sid] for q in library_ids)
        n_yes = sum(1 for r in rs if r.get("useful") == "yes")
        n_partly = sum(1 for r in rs if r.get("useful") == "partly")
        if res is None:
            errors.append("%s: no slot_results row%s" % (tag, "" if rs else " and no queries run"))
            report.append((slot["number"], sid, "MISSING"))
            continue
        st = res.get("status")
        if st not in STATUS:
            errors.append("%s: status must be found, partly found or not found" % tag)
            continue
        if st != "found" and not res.get("stop_reason"):
            errors.append("%s: status '%s' needs a stop_reason" % (tag, st))
        if st == "found":
            if slot["type"] == "conversation":
                if len(useful_domains) < CONVERSATION_SOURCES and not all_library_run:
                    errors.append("%s: conversation slot marked found with only %d source(s); needs %d or every backup used" % (tag, len(useful_domains), CONVERSATION_SOURCES))
            elif n_yes < 1:
                errors.append("%s: marked found but no row is useful yes" % tag)
        else:
            if not all_library_run:
                missing = [q for q in library_ids if q not in attempted and q not in skip_by_slot[sid]]
                errors.append("%s: stopped as '%s' before using every library query (not run: %s)" % (tag, st, ", ".join(q.split(".", 1)[1] for q in missing)))
            if len(attempted) < 2:
                errors.append("%s: '%s' needs at least two logged searches" % (tag, st))
            if st == "not found" and (n_yes or n_partly):
                errors.append("%s: marked not found but rows are useful" % tag)
            if st == "partly found" and not (n_yes or n_partly):
                errors.append("%s: marked partly found but no row is useful" % tag)
        report.append((slot["number"], sid, st if order_ok else st + " (order errors)"))
    extra = set(results) - set(slots)
    for e in sorted(extra):
        errors.append("slot_results names unknown slot '%s'" % e)
    return errors, report


def render_md(lib, data, company):
    slots = lib["slots"]
    rows = data.get("links") or []
    results = {r.get("slot"): r for r in (data.get("slot_results") or [])}
    lines = ["# Research links: %s" % company, "",
             "Generated from research-links.yaml. Click a link to read the source yourself. Do not edit; edit the yaml.", ""]
    for s in slots:
        res = results.get(s["id"], {})
        lines.append("## %d. %s" % (s["number"], s["name"]))
        lines.append("Status: %s%s" % (res.get("status", "not run"), (" . " + res["stop_reason"]) if res.get("stop_reason") else ""))
        lines.append("")
        for r in rows:
            if r.get("slot") != s["id"] or not r.get("url"):
                continue
            who = (", speaker: %s" % r["speaker"]) if r.get("speaker") else ""
            lines.append("- [%s](%s) . %s . %s . useful: %s%s . %s" % (
                r.get("label") or r["url"], r["url"], r.get("kind", ""), r.get("retrieval", ""), r.get("useful", ""), who, r.get("note", "")))
        lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("company", nargs="?")
    ap.add_argument("--file")
    ap.add_argument("--library", default=str(LIBRARY))
    ap.add_argument("--md", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    lib = load(a.library)
    if a.list:
        for s in lib["slots"]:
            print("%2d  %-42s layer %d  %-17s main %d  backups %d" % (s["number"], s["id"], s["layer"], s["type"], len(s["main"]), len(s["backups"])))
        return 0
    if not a.company and not a.file:
        ap.error("company or --file required")
    path = pathlib.Path(a.file) if a.file else COMPANIES / a.company / "research-links.yaml"
    if not path.exists():
        print("FAIL: %s does not exist; the research has not logged any links" % path)
        return 1
    data = load(path)
    errors, report = check(lib, data)
    for num, sid, st in report:
        print("%2d  %-42s %s" % (num, sid, st))
    if a.md:
        out = path.with_name("research-links.md")
        out.write_text(render_md(lib, data, a.company or path.parent.name))
        print("wrote", out)
    if errors:
        print("\nFAIL: %d problem(s)" % len(errors))
        for e in errors:
            print(" -", e)
        return 1
    print("\nPASS: all %d slots have a valid result" % len(lib["slots"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
