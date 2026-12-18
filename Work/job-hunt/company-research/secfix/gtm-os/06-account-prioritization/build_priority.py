"""Slice 6: account prioritization, rule version 2 (hypothetical, drafts only, nothing sent).
Reads the saved fit, timing and record files by relative path, joins them by company id and
writes priority.jsonl and priority-table.md next to this file. No rank is typed by hand and no numeric score exists.
The output is a triage view of a ten company test cohort, not evidence of prospect quality.
Only the opportunity group (no known objection, partial, cannot assess) gets a triage rank. The unverified certificate claim
group is shown for review before any outreach, and the no fit group is shown as a disposition with recheck flags and no rank."""
import json, os, re, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
# Default is the sibling folders (the live position gtm-os/06-account-prioritization). GTM_OS_BASE lets the build copy read other inputs.
BASE = os.environ.get("GTM_OS_BASE") or os.path.join(HERE, "..")
FIT = os.path.join(BASE, "04-account-fit", "fit.jsonl")
SIGNALS = os.path.join(BASE, "05-timing-indicators", "signals.jsonl")
FIXTURES = os.path.join(BASE, "05-timing-indicators", "synthetic-fixtures.jsonl")
RECORDS = os.path.join(BASE, "03-account-research-records", "records.jsonl")
OUT = os.path.join(HERE, "priority.jsonl")
TABLE = os.path.join(HERE, "priority-table.md")
RULE_VERSION = 2

NKO = "no known objection"
UNV = "unverified certificate claim, needs review"
CLASS_RANK = {NKO: 0, "partial": 1, "cannot assess": 2, UNV: 3, "no fit": 4}
GROUP_OF = {NKO: "opportunity triage", "partial": "opportunity triage", "cannot assess": "opportunity triage",
            UNV: "review before any outreach", "no fit": "disposition"}
GROUP_ORDER = ["opportunity triage", "review before any outreach", "disposition"]
CRIT_NAMES = {"region": "region", "size_band": "size", "sells_to_larger": "larger buyers", "certificate_status": "certificate", "segment": "segment"}
TIMING_LABEL = {0: "fresh public signal with hypothesized relevance", 1: "fresh or listed public signal with a caveat", 2: "no fresh public signal known"}

# The default rule set. Every number and order below is a GUESS with no source.
DEFAULT_RULES = {
    "order": ["class", "unknown", "weak", "timing", "id"],      # sort keys in this order
    "relevance_counted": ["hypothesized_relevance", "unclear"],  # not_a_timing_indicator is flagged, never counted
    "window_days": {},                                          # per type override of the slice 5 window, for example {"funding": 200}
    "timing_applies_to_no_fit": False,                          # no written rule lets timing move a no fit company
    "recheck_security_change_types": ["substantive", "unknown"],
}
NEGATIVE_WORDS = ["no need", "not interested", "does not need", "unlikely", "cold lead", "not in the market", "will not buy",
                  "no budget", "low timing", "poor timing", "dead"]
BANNED_INTENT = ["will buy", "ready to buy", "buying signal", "in the market", "high intent", "hot lead", "likely to buy",
                 "fresh supported candidate"]


def read(path):
    return [json.loads(l) for l in open(path) if l.strip()]


def parse(d):
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", str(d))
    return date(int(m[1]), int(m[2]), int(m[3])) if m else None


def freshness(sig, rules):
    """Saved freshness group (fresh, listed, stale, no rule), unless this rule set changes the window for the type.
    Only event date based signals are recomputed; listings and page stamps keep their saved group unless a window is given."""
    saved = sig["freshness_group"]
    days = rules["window_days"].get(sig["signal_type"])
    if days is None or saved in ("no rule", "listed"):
        return saved
    ev, ob = parse(sig["event_date"]), parse(sig["observed_date"])
    if ev is None or ob is None:
        return saved
    return "fresh" if (ob - ev).days <= days else "stale"


def summarize(sigs, rules):
    """Timing summary for one company. Counts only signals this rule set counts; the rest are shown as flagged."""
    counted = [s for s in sigs if s["relevance"] in rules["relevance_counted"]]
    flagged = [s for s in sigs if s["relevance"] not in rules["relevance_counted"]]
    fr = [(s, freshness(s, rules)) for s in counted]
    t = {"signals_counted": len(counted),
         "fresh": sum(1 for _, f in fr if f == "fresh"),
         "listed": sum(1 for _, f in fr if f == "listed"),
         "stale": sum(1 for _, f in fr if f == "stale"),
         "no_rule": sum(1 for _, f in fr if f == "no rule"),
         "conflicting": sum(1 for s in counted if s["evidence_status"] == "conflicting"),
         "unverified": sum(1 for s in counted if s["evidence_status"] == "unverified"),
         "not_checked": sum(1 for s in counted if s["search_state"] == "not_checked"),
         "not_found": sum(1 for s in counted if s["search_state"] == "not_found_after_search"),
         "flagged_not_counted": len(flagged)}
    if any(f == "fresh" and s["evidence_status"] == "supported" and s["relevance"] == "hypothesized_relevance" for s, f in fr):
        level = 0
    elif t["fresh"] > 0 or t["listed"] > 0:
        level = 1
    else:
        level = 2
    return t, level, fr


def evidence_gaps(fit, sigs):
    gaps = []
    for c, v in fit["criteria"].items():
        if v["result"] == "unknown":
            gaps.append(f"fit: {CRIT_NAMES[c]} unknown ({v['reason'].rstrip('.')})")
        elif v["result"] == "unverified claim":
            gaps.append(f"fit: {CRIT_NAMES[c]} claimed by the company but the source page was not read")
        elif v["weak_evidence"]:
            gaps.append(f"fit: {CRIT_NAMES[c]} known but on weak evidence")
        if v.get("provisional"):
            gaps.append(f"fit: {CRIT_NAMES[c]} result is {v['provisional']}")
    for s in sigs:
        who = s["signal_type"].replace("_", " ")
        if s["search_state"] == "not_checked": gaps.append(f"timing: {who} not checked")
        elif s["search_state"] == "not_found_after_search": gaps.append(f"timing: {who} searched, nothing found")
        if s["evidence_status"] == "conflicting": gaps.append(f"timing: {who} evidence conflicting")
        if s["evidence_status"] == "unverified": gaps.append(f"timing: {who} evidence unverified")
        if s.get("content_change_verified") is False:
            gaps.append(f"timing: {who} update stamp seen, content change not verified")
        if s["freshness_group"] == "no rule" and s["search_state"] == "found" and s["relevance"] != "not_a_timing_indicator" \
                and s["evidence_status"] == "supported":
            gaps.append(f"timing: {who} found but no freshness rule applies (date unknown or no rule)")
    return gaps


def recheck_flags(fit, sigs, fr, rules):
    """Flags on a no fit company. They ask a person to recheck the disqualifier; they never move the company."""
    flags = []
    if fit["fit_class"] != "no fit":
        return flags
    cert = fit["criteria"]["certificate_status"]
    if cert.get("provisional"):
        flags.append(cert["provisional"])
    if cert["result"] == "no fit" and cert["weak_evidence"]:
        flags.append("the disqualifier rests on weak evidence: recheck the certificate statement")
    for s, f in fr:
        if s["signal_type"] == "security_compliance_page_change" and f == "fresh" and s["change_kind"] in rules["recheck_security_change_types"]:
            flags.append(f"page update stamp {s['event_date']} on a security or compliance page; the content change is not verified: compare with an earlier copy and check whether the certificate statement changed")
    return flags


def next_step(cls):
    return {NKO: "Read the evidence gaps first. A draft is possible later only for claims that have a saved source.",
            "partial": "Read the evidence gaps first. The partial criterion decides whether this is worth a draft.",
            "cannot assess": "Research the unknown criteria before this position means anything. Do not draft.",
            UNV: "A person opens the source page and checks the certificate claim before anything else. Do not draft, and do not use the claim as a hook.",
            "no fit": "Do not draft under this profile. Recheck the disqualifier only through the recheck flags shown."}[cls]


def sort_key(row, rules):
    cls = row["fit_class"]
    no_timing = cls in ("no fit", UNV) and not rules["timing_applies_to_no_fit"]
    parts = {"class": CLASS_RANK[cls], "unknown": row["unknown_count"], "weak": row["weak_evidence_count"],
             "timing": 0 if no_timing else row["_timing_level"], "id": row["company_id"]}
    # the group always comes first, so no rule order can lift a review or disposition company above the opportunity group
    return (GROUP_ORDER.index(row["group"]),) + tuple(parts[k] for k in rules["order"])


def build(fits, signals, rules=None, fixtures=(), allow_synthetic=False):
    """Join fit and timing by company id and order. Raises on orphans, on a rule that would lift a no fit company,
    and on a row without a reason. Synthetic signals are dropped before the join unless allow_synthetic is set,
    which only the unit tests use with synthetic fit records."""
    rules = {**DEFAULT_RULES, **(rules or {})}
    if rules["timing_applies_to_no_fit"]:
        raise ValueError("no written rule lets timing move a no fit company; refusing to build")
    if "id" != rules["order"][-1] or sorted(rules["order"]) != sorted(DEFAULT_RULES["order"]):
        raise ValueError("order must contain class, unknown, weak, timing and end with id")
    real = [s for s in list(signals) + list(fixtures) if allow_synthetic or s.get("data_origin") != "synthetic"]
    fit_ids = {f["company_id"] for f in fits}
    orphans = {s["company_id"] for s in real} - fit_ids
    if orphans: raise ValueError(f"signals with no fit record: {sorted(orphans)}")
    prev = {f["company_id"]: i for i, f in enumerate(fits, 1)}   # slice 4 file order
    rows = []
    for f in fits:
        sigs = [s for s in real if s["company_id"] == f["company_id"]]
        t, level, fr = summarize(sigs, rules)
        cls = f["fit_class"]
        rows.append({"company_id": f["company_id"], "name": f["name"], "fit_class": cls, "group": GROUP_OF[cls],
                     "criteria_known": 5 - f["open_questions"], "criteria_total": 5, "known_summary": f["known_summary"],
                     "unknown_count": f["open_questions"], "weak_evidence_count": f["weak_evidence_count"],
                     "unknown_criteria": [CRIT_NAMES[c] for c, v in f["criteria"].items() if v["result"] in ("unknown", "unverified claim")],
                     "timing_summary": t, "timing_level": TIMING_LABEL[level],
                     "recheck_flags": recheck_flags(f, sigs, fr, rules),
                     "evidence_gaps": evidence_gaps(f, sigs), "next_step": next_step(cls),
                     "outreach": f.get("outreach", "not stated"),
                     "slice4_position": prev[f["company_id"]],
                     "fit_review_status": f["review_status"],
                     "signals_review_pending": sum(1 for s in sigs if s["review_status"] == "pending"),
                     "signals_total": len(sigs),
                     "_timing_level": level, "_fit": f, "_sigs": sigs, "_fr": fr})
    rows.sort(key=lambda r: sort_key(r, rules))
    n_tri = sum(1 for r in rows if r["group"] == "opportunity triage")
    k = 0
    for i, r in enumerate(rows, 1):
        r["display_position"] = i
        if r["group"] == "opportunity triage":
            k += 1; r["triage_rank"] = k
        else:
            r["triage_rank"] = None
        key = sort_key(r, rules)[:-1]
        r["tied_with"] = [o["name"] for o in rows if o is not r and o["group"] == r["group"] and sort_key(o, rules)[:-1] == key]
        r["position_change_vs_slice4"] = r["slice4_position"] - i
        r["rank_reason"] = reason(r, n_tri, len(rows), rules)
    return rows


def timing_sentence(r):
    t = r["timing_summary"]
    if t["signals_counted"] == 0:
        return "Timing: no signal could be counted."
    bits = [f"{t['fresh']} fresh", f"{t['listed']} currently listed at observation", f"{t['stale']} stale", f"{t['no_rule']} with no rule"]
    extra = [f"{t[k]} {w}" for k, w in (("conflicting", "conflicting"), ("not_checked", "not checked"), ("not_found", "searched with nothing found"), ("unverified", "unverified")) if t[k]]
    s = f"Timing, potential context only: {r['timing_level']} ({', '.join(bits)}" + (f"; also {', '.join(extra)}" if extra else "") + ")."
    if t["flagged_not_counted"]: s += f" Flagged as not a timing indicator and not counted: {t['flagged_not_counted']}."
    return s


def reason(r, n_tri, n, rules):
    cls = r["fit_class"]
    known = f"{r['criteria_known']} of 5 criteria known"
    if cls == NKO:
        head = f"Class no known objection, with {known}; known results on weak evidence: {r['weak_evidence_count']}. This is not a confirmed fit."
    elif cls == "partial":
        head = f"Class partial: one known criterion is only partly met; {known}; known results on weak evidence: {r['weak_evidence_count']}."
    elif cls == "cannot assess":
        head = f"Class cannot assess: the record says too little ({known}). This is not a mismatch, so it stays in the opportunity group."
    elif cls == UNV:
        head = (f"Class unverified certificate claim, needs review ({known}). The company states a held certificate but the source page was not read, "
                "so it is neither a fit nor a confirmed disqualified account. A person must open the source before anything else. No draft is made for it.")
    else:
        head = f"Class no fit under this draft profile ({known}). Shown as a disposition, not prioritized. Timing cannot lift it."
    if r["triage_rank"]:
        pos = f"Triage rank {r['triage_rank']} of {n_tri} in the opportunity group (a triage view of this test cohort, not a measure of prospect quality)."
    elif cls == UNV:
        pos = "Group: review before any outreach. No triage rank."
    else:
        pos = "Group: disposition. No rank."
    s = f"{pos} {head} {timing_sentence(r)}"
    if r["tied_with"]:
        s += f" Tied with {', '.join(r['tied_with'])} on every ordering key; the company id breaks the tie, which carries no meaning."
    if cls in ("no fit", UNV) and (r["timing_summary"]["fresh"] or r["timing_summary"]["listed"]):
        s += " Fresh or listed signals are shown but have no effect on the position."
    if r["recheck_flags"]:
        s += " Recheck: " + "; ".join(r["recheck_flags"]) + "."
    return s


def public(r):
    return {k: v for k, v in r.items() if not k.startswith("_")} | {
        "rule_version": RULE_VERSION, "internal_event": "account triaged", "data_origin": "hypothetical assumption",
        "review_status": "pending", "ranked_on": "2026-12-12",
        "view_note": "triage view of a ten company test cohort, not evidence of prospect quality",
        "cohort_note": "hypothetical test cohort, not a Secfix prospect"}


def validate_row(r):
    """Reject a row that has no reason, uses a negative or intent word, or breaks the fixed rules."""
    e = []
    if not r.get("rank_reason") or len(str(r["rank_reason"]).strip()) < 40: e.append("rank without a reason")
    low = str(r.get("rank_reason", "")).lower()
    for w in NEGATIVE_WORDS:
        if w in low: e.append(f"negative wording: {w}")
    for w in BANNED_INTENT:
        if w in low: e.append(f"purchase intent wording: {w}")
    if any(isinstance(v, float) for v in r.values()): e.append("numeric score field")
    if r.get("review_status") != "pending": e.append("review status must stay pending")
    for k in ("fit_class", "group", "timing_summary", "unknown_count", "weak_evidence_count", "evidence_gaps", "display_position"):
        if k not in r: e.append(f"missing field {k}")
    if r.get("group") == "opportunity triage" and not isinstance(r.get("triage_rank"), int): e.append("opportunity row without a triage rank")
    if r.get("group") != "opportunity triage" and r.get("triage_rank") is not None: e.append("only the opportunity group may carry a triage rank")
    return e


def validate_order(rows):
    """Groups must appear in the order opportunity, review, disposition; classes inside the opportunity group in class order."""
    e = []
    rs = sorted(rows, key=lambda x: x["display_position"])
    idx = [GROUP_ORDER.index(r["group"]) for r in rs]
    if idx != sorted(idx): e.append("a review or disposition company appears above an opportunity company without a written override rule")
    opp = [CLASS_RANK[r["fit_class"]] for r in rs if r["group"] == "opportunity triage"]
    if opp != sorted(opp): e.append("opportunity classes are out of order")
    return e


def write(rows):
    with open(OUT, "w") as fh:
        for r in rows: fh.write(json.dumps(public(r), ensure_ascii=False) + "\n")
    tri = [r for r in rows if r["group"] == "opportunity triage"]
    rev = [r for r in rows if r["group"] == "review before any outreach"]
    dis = [r for r in rows if r["group"] == "disposition"]
    hdr = "| Company | Class | Known | Weak | Timing level | Fresh | Listed | Stale | No rule | Conflicting | Not checked | Not found | Recheck |"
    sep = "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"
    def line(r, lead):
        ts = r["timing_summary"]
        return (f"| {lead}{r['name']} ({r['company_id']}) | {r['fit_class']} | {r['criteria_known']} of 5 | {r['weak_evidence_count']} | {r['timing_level']} | {ts['fresh']} | {ts['listed']} | {ts['stale']} | {ts['no_rule']} | "
                f"{ts['conflicting']} | {ts['not_checked']} | {ts['not_found']} | {'yes' if r['recheck_flags'] else 'no'} |")
    t = ["# Priority table, rule version 2 (hypothetical test cohort)", "",
         "Status: hypothetical. Not Secfix prospects. Built by `build_priority.py` from `fit.jsonl`, `signals.jsonl` and `records.jsonl`; nothing here was typed by hand and no numeric score exists. Review status is pending on every row.", "",
         f"This is a triage view of a ten company test cohort, not evidence of prospect quality. Only the {len(tri)} companies in the opportunity group carry a triage rank. Companies with an unverified certificate claim are shown for review before any outreach, and companies classed no fit are shown as a disposition with recheck flags and no rank. Fit and timing are separate columns on purpose: neither is turned into the other, and timing is potential context only.", "",
         "Reading key. Class no known objection is not a confirmed fit; read the known count beside it. Weak is the number of known fit results resting on weak evidence. Timing counts only signals that carry a freshness rule and a relevance mark that counts; windows are guesses. Listed means a role was listed on the day the page was read. Conflicting, not checked and not found are parts of the other counts, so the columns do not add up. Gaps are listed in full below the tables.", "",
         f"## Opportunity triage ({len(tri)} companies)", "", hdr.replace("| Company", "| Triage rank | Company", 1), sep.replace("| ---", "| --- | ---", 1)]
    for r in tri: t.append(line(r, f"{r['triage_rank']} | "))
    t += ["", f"## Review before any outreach ({len(rev)} company)", "",
          "An unverified certificate claim is not a fit and not a confirmed disqualification. A person opens the source page first. No draft is made.", "", hdr, sep]
    for r in rev: t.append(line(r, ""))
    t += ["", f"## Disposition: no fit under this draft profile ({len(dis)} companies, no rank)", "",
          "Each disqualifier rests on the company's own claim and is provisional. Recheck flags say what a person should look at; they never move a company.", "", hdr, sep]
    for r in dis: t.append(line(r, ""))
    t += ["", "## Reason and gaps per row", ""]
    for r in rows:
        label = f"triage rank {r['triage_rank']}" if r["triage_rank"] else r["group"]
        t.append(f"### {r['name']} ({r['company_id']}), {label}")
        t.append(r["rank_reason"])
        t.append(f"- Next step: {r['next_step']}")
        t.append(f"- Review status: fit {r['fit_review_status']}; {r['signals_review_pending']} of {r['signals_total']} signals pending; this view pending.")
        if r["recheck_flags"]:
            t.append("- Recheck flags:")
            t += [f"  - {g}" for g in r["recheck_flags"]]
        if r["evidence_gaps"]:
            t.append("- Evidence gaps:")
            t += [f"  - {g}" for g in r["evidence_gaps"]]
        else:
            t.append("- Evidence gaps: none listed.")
        t.append("")
    changed = [r for r in rows if r["position_change_vs_slice4"]]
    t += ["## Recheck of the ten against slice 4", "",
          ("No position changed against the slice 4 order. Slice 5 timing only breaks ties among companies equal on class, unknown count and weak evidence, and the two tied companies are equal on timing too. The default tie-break is shown working on synthetic records in the tests, not on this cohort." if not changed
           else "Position changes against slice 4: " + "; ".join(f"{r['name']} moved from {r['slice4_position']} to {r['display_position']}" for r in changed) + "."), "",
          "Rule version 2 is written in `prioritization-rules.md`. Marked guesses: the order of the keys, timing as a tie-break only, what counts as a fresh public signal with hypothesized relevance, treating unknown timing as equal to stale.", ""]
    open(TABLE, "w").write("\n".join(t))


def load():
    return read(FIT), read(SIGNALS), read(FIXTURES)


def ablation():
    """Leave one fit criterion out (force it to unknown, apply the slice 4 class rule) and report who changes class."""
    sys.path.insert(0, os.path.join(BASE, "04-account-fit"))
    import build_fit as BF
    out = []
    for f in read(FIT):
        res = {c: v["result"] for c, v in f["criteria"].items()}
        for c in res:
            alt = {**res, c: "unknown"}
            out.append((f["name"], c, f["fit_class"], BF.classify(alt)))
    return out


if __name__ == "__main__":
    fits, sigs, fx = load()
    rows = build(fits, sigs, fixtures=fx)
    errs = [(r["name"], validate_row(public(r))) for r in rows]
    errs = [x for x in errs if x[1]] + [("order", validate_order(rows))] * bool(validate_order(rows))
    if errs: print("REFUSED:", errs); sys.exit(1)
    write(rows)
    for r in rows: print(r["display_position"], r["triage_rank"], r["company_id"], r["name"], r["fit_class"], r["criteria_known"], r["weak_evidence_count"], r["timing_level"])
    if "--ablation" in sys.argv:
        for x in ablation():
            if x[2] != x[3]: print("ablation", *x)
