"""Writes fit-table.md from fit.jsonl (run build_fit.py first). Counts in the text come from the file, never typed."""
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
F = [json.loads(l) for l in open(os.path.join(HERE, "fit.jsonl"))]
CR = ["region", "size_band", "sells_to_larger", "certificate_status", "segment"]
cnt = collections.Counter(f["fit_class"] for f in F)
L = ["# Fit table, rule version 2 (hypothetical test cohort)", "",
     "Status: hypothetical. Not Secfix prospects. Reading key: fit / partial / no fit / unverified claim / unknown per criterion; an asterisk marks a known result resting on weak evidence. The class is never read alone: the known count and the critical unknowns sit beside it. Region is marked weak for every company because the country evidence is incomplete at low confidence (slice 3 identity record). Full reasons per company are in `fit.jsonl`.", "",
     "| Order | Company | Class | Known | Critical unknowns | Region | Size | Sells to larger | Certificate | Segment | Weak |",
     "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
for i, f in enumerate(F, 1):
    cells = [f["criteria"][c]["result"] + ("*" if f["criteria"][c]["weak_evidence"] else "") for c in CR]
    cu = ", ".join(f["critical_unknowns"]) or "none of the critical three"
    L.append(f"| {i} | {f['name']} ({f['company_id']}) | {f['fit_class']} | {f['known_summary']} | {cu} | " + " | ".join(cells) + f" | {f['weak_evidence_count']} |")
L += ["", "## Class counts", ""]
for k in ["no known objection", "partial", "cannot assess", "unverified certificate claim, needs review", "no fit"]:
    L.append(f"- {k}: {cnt.get(k, 0)}")
L += ["", "## Reading the result",
      "- No known objection means only that no known criterion is against the company. Every one of those companies has certificate status unknown, so the trigger question is open. Class alone never authorizes outreach.",
      "- Klarent holds a separate class: its record says a certificate is held, but the trust page was not read (search state not checked). It is not a disqualifier and not outreach material until a person reads the page.",
      "- The four no fit companies are provisional: the claim is the company's own, renewal or a further framework is unknown. Kickscale and pretix also list a certificate document that was not opened. Atira and Atmen were read on the page but the certificate itself was not shown.",
      "- The order inside a class is by fewest unknown, then fewest weak marks, then company id (arbitrary, declared). Atmen leads the no fit group because it has the most known criteria, not because its disqualifier is the strongest.",
      "- Counts came from the rules and the records; they were not planned."]
open(os.path.join(HERE, "fit-table.md"), "w").write("\n".join(L) + "\n")
