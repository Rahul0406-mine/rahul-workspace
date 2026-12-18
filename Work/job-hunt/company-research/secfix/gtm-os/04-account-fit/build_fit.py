"""Slice 4: account fit assessment, rule version 2 (hypothetical, drafts only).
Reads the slice 3 records from the sibling folder (or GTM_OS_BASE) and writes fit.jsonl next to this file."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get("GTM_OS_BASE") or os.path.dirname(HERE)
RECORDS = os.path.join(BASE, "03-account-research-records", "records.jsonl")
OUT = os.path.join(HERE, "fit.jsonl")
RULE_VERSION = 2
NKO = "no known objection"
UNVERIFIED = "unverified certificate claim, needs review"
DACH = {"germany", "austria", "switzerland"}
EUROPE = DACH | {"france", "netherlands", "belgium", "luxembourg", "liechtenstein", "italy", "spain", "portugal",
                 "ireland", "united kingdom", "denmark", "sweden", "norway", "finland", "poland", "czechia",
                 "estonia", "lithuania", "latvia", "greece", "romania", "hungary", "croatia", "slovenia"}
SMALL_LIMIT = 50      # guess
MID_LIMIT = 500       # guess
CRITERIA = ["region", "size_band", "sells_to_larger", "certificate_status", "segment"]
SOURCE_FIELD = {"region": "country", "size_band": "size_band", "sells_to_larger": "sells_to_larger",
                "certificate_status": "certificate_status", "segment": "segment"}
RANK = {NKO: 0, "partial": 1, "cannot assess": 2, UNVERIFIED: 3, "no fit": 4}


def raw_value(r, c):
    v = r[SOURCE_FIELD[c]]
    return v["value"] if isinstance(v, dict) else v


def judge(c, r):
    """Return (result, reason). Criterion results: fit, partial, no fit, unverified claim or unknown. The saved class is named separately."""
    v = str(raw_value(r, c)).strip().lower()
    if c == "region":
        if v in DACH: return "fit", f"Headquarters in {raw_value(r, c)}, a German speaking country."
        if v in EUROPE: return "partial", f"Headquarters in {raw_value(r, c)}: Europe but not German speaking."
        if v in ("", "unknown"): return "unknown", "Country not recorded."
        return "no fit", f"Headquarters in {raw_value(r, c)}, outside Europe."
    if c == "size_band":
        if v in ("", "unknown"): return "unknown", "No headcount found in public sources."
        if re.search(r"or more|more than|over|at least|\+", v):
            return "unknown", f"Only a lower bound is stated ({raw_value(r, c)}), so the band cannot be placed."
        m = re.search(r"\d+", v)
        if not m: return "unknown", "Headcount text has no number."
        n = int(m.group())
        if n < SMALL_LIMIT: return "fit", f"About {n} people, under {SMALL_LIMIT}: the small company profile."
        if n <= MID_LIMIT: return "partial", f"About {n} people: mid-sized profile, which comes later."
        return "no fit", f"About {n} people, over {MID_LIMIT}."
    if c == "sells_to_larger":
        if v == "yes": return "fit", "Public pages show larger customers (logos or wording)."
        if v == "partial": return "partial", "Pages hint at larger organisations but do not show clear enterprise customers."
        return "unknown", "Public pages do not state who the customers are."
    if c == "certificate_status":
        if v.startswith("held"):
            if r["certificate_status"]["search_state"] != "found":
                return "unverified claim", "A held certificate is claimed, but the source page was not read (search state not checked): not a disqualifier until a person checks it."
            return "no fit", "The company itself states it holds the certificate: disqualifier on the profile."
        if v.startswith("in progress"): return "partial", "Certificate stated as in progress."
        return "unknown", "No public statement found; a missing badge is unknown, never a disqualifier."
    if c == "segment":
        if v in ("", "unknown"): return "unknown", "Segment not yet set from research."
        if v == "a": return "fit", "Segment A: small company blocked by a missing certificate."
        if v in ("b", "c"): return "partial", f"Segment {v.upper()}: later or parked profile."
        return "unknown", "Segment value not recognised."
    raise ValueError(c)


def weak(c, r):
    """Weak evidence: a known result resting on incomplete, conflicting, stale, unverified or low confidence evidence."""
    if c == "region":
        f = r["identity"]["country"]
        return f["evidence_status"] != "supported" or f["confidence"] == "low"
    f = r[SOURCE_FIELD[c]]
    return f["evidence_status"] != "supported" or f["confidence"] == "low"


def classify(results):
    if "no fit" in results.values(): return "no fit"
    if results["certificate_status"] == "unverified claim": return UNVERIFIED
    if results["region"] == "unknown" or (results["sells_to_larger"] == "unknown" and results["certificate_status"] == "unknown"):
        return "cannot assess"
    known = [x for x in results.values() if x not in ("unknown", "unverified claim")]
    return NKO if all(x == "fit" for x in known) else "partial"


def provisional_note(r, result):
    """A no fit on the certificate is provisional: the claim is the company's own and renewal is unknown."""
    if result != "no fit": return None
    vs = r["certificate_status"].get("verification_status", "")
    base = "provisional no fit under this draft profile: the company's own claim, renewal or a further framework unknown"
    if "not_inspected" in vs: base += "; the certificate document was not opened"
    return base


def critical_unknowns(res):
    out = []
    if res["certificate_status"] in ("unknown", "unverified claim"): out.append("certificate status")
    if res["sells_to_larger"] == "unknown": out.append("larger buyers")
    if res["region"] == "unknown": out.append("region")
    return out


def assess(r):
    crit, res = {}, {}
    for c in CRITERIA:
        result, reason = judge(c, r)
        res[c] = result
        is_weak = result not in ("unknown", "unverified claim") and weak(c, r)
        crit[c] = {"result": result, "record_field": SOURCE_FIELD[c], "record_value": raw_value(r, c),
                   "weak_evidence": is_weak, "reason": reason}
        if c == "region":
            g = r["identity"]["country"]
            crit[c]["evidence_basis"] = "identity.country: " + g["evidence_status"] + ", " + g["confidence"] + " confidence"
        if c == "certificate_status":
            crit[c]["evidence_basis"] = r["certificate_status"].get("verification_status", "")
            crit[c]["search_state"] = r["certificate_status"]["search_state"]
            note = provisional_note(r, result)
            if note: crit[c]["provisional"] = note
    cls = classify(res)
    opens = sum(1 for x in res.values() if x in ("unknown", "unverified claim"))
    weaks = sum(1 for c in crit.values() if c["weak_evidence"])
    outreach = ("not eligible" if cls in ("no fit", UNVERIFIED, "cannot assess")
                else "needs human review first; class alone never authorizes outreach")
    return {"company_id": r["company_id"], "name": r["name"], "fit_class": cls,
            "known_summary": f"{len(CRITERIA) - opens} of {len(CRITERIA)} known; {opens} unknown",
            "critical_unknowns": critical_unknowns(res), "outreach": outreach,
            "criteria": crit, "open_questions": opens, "weak_evidence_count": weaks,
            "reasons": [f"{c.replace('_', ' ')}: {crit[c]['reason']}" for c in CRITERIA],
            "rule_version": RULE_VERSION, "internal_event": "fit assessed",
            "data_origin": "hypothetical assumption", "review_status": "pending",
            "assessed_on": "2026-12-12", "cohort_note": "hypothetical test cohort, not a Secfix prospect"}


def order(fits):
    return sorted(fits, key=lambda f: (RANK[f["fit_class"]], f["open_questions"], f["weak_evidence_count"], f["company_id"]))


def load():
    return [json.loads(l) for l in open(RECORDS)]


if __name__ == "__main__":
    fits = order([assess(r) for r in load()])
    with open(OUT, "w") as fh:
        for f in fits: fh.write(json.dumps(f, ensure_ascii=False) + "\n")
    for i, f in enumerate(fits, 1):
        print(i, f["company_id"], f["name"], f["fit_class"], f["open_questions"], f["weak_evidence_count"])
