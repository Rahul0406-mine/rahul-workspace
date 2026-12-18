import json, copy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_fit as B
HERE = os.path.dirname(os.path.abspath(__file__))
R = B.load()
src = {r["company_id"]: r for r in R}
F = [json.loads(l) for l in open(os.path.join(HERE, "fit.jsonl"))]
by = {f["name"]: f for f in F}
res = []; ok = True
def t(name, cond):
    global ok; ok &= bool(cond); res.append(("PASS" if cond else "FAIL", name))

def validate(f, r):
    """Reject a fit record that disagrees with a fresh run of the rules or that sets a disqualifier without a stated source."""
    errs = []
    fresh = B.assess(r)
    for c in B.CRITERIA:
        if f["criteria"][c]["result"] != fresh["criteria"][c]["result"]: errs.append(f"{c}: result differs from the rule")
    cs = r["certificate_status"]
    if f["criteria"]["certificate_status"]["result"] == "no fit" and not (cs["value"].startswith("held") and cs["quote"] and cs["search_state"] == "found"):
        errs.append("certificate no fit without a stated held certificate, a quote and a page that was read")
    if f["fit_class"] == "fit": errs.append("class named fit is no longer allowed")
    if f["fit_class"] != fresh["fit_class"]: errs.append("class differs from the rule")
    for k, v in (("rule_version", 2), ("internal_event", "fit assessed"), ("review_status", "pending")):
        if f.get(k) != v: errs.append(f"{k} wrong")
    if any(not f["criteria"][c]["record_field"] for c in B.CRITERIA): errs.append("criterion without record field")
    return errs

t("one fit record per company, ten in all", len(F) == 10 and {f["company_id"] for f in F} == set(src))
t("all fit records pass validation against the rules", all(not validate(f, src[f["company_id"]]) for f in F))
t("known good Delta Labs lands no known objection or partial", by["Delta Labs"]["fit_class"] in (B.NKO, "partial"))
t("known good Valuemize lands no known objection or partial", by["Valuemize"]["fit_class"] in (B.NKO, "partial"))
t("known bad pretix lands no fit", by["pretix"]["fit_class"] == "no fit")
t("known bad Atira lands no fit", by["Atira"]["fit_class"] == "no fit")
t("unknown certificate never produces a no fit on that criterion", all(f["criteria"]["certificate_status"]["result"] != "no fit" for f in F if str(src[f["company_id"]]["certificate_status"]["value"]).startswith("unknown")))
t("Valuemize lower bound '10 or more' stays unknown size", by["Valuemize"]["criteria"]["size_band"]["result"] == "unknown")
t("reebuild (not stated, unknown certificate) is cannot assess, not no fit", by["reebuild"]["fit_class"] == "cannot assess")
t("Atmen disqualifier is a company claim at medium confidence: not weak, same class as Atira, both provisional", by["Atmen"]["fit_class"] == "no fit" and not by["Atmen"]["criteria"]["certificate_status"]["weak_evidence"] and by["Atira"]["fit_class"] == "no fit" and "provisional" in by["Atmen"]["criteria"]["certificate_status"] and "provisional" in by["Atira"]["criteria"]["certificate_status"])
t("size unknown stays unknown for Sipfront and reebuild: no small company fit awarded", all(by[n]["criteria"]["size_band"]["result"] == "unknown" for n in ("Sipfront", "reebuild")))
# rule edge cases
mk = lambda **kw: {**copy.deepcopy(src["C-005"]), **kw}
t("outside Europe gives no fit", B.assess(mk(country="United States"))["fit_class"] == "no fit")
t("other European country gives partial region", B.assess(mk(country="France"))["criteria"]["region"]["result"] == "partial")
t("unknown country gives cannot assess", B.assess(mk(country="unknown"))["fit_class"] == "cannot assess")
big = mk(); big["size_band"] = {**big["size_band"], "value": "about 200 people"}
t("200 people is partial size", B.assess(big)["criteria"]["size_band"]["result"] == "partial")
# order
ordered = B.order(F)
t("fit file order equals rule order", [f["company_id"] for f in F] == [f["company_id"] for f in ordered])
t("classes appear in order no known objection, partial, cannot assess, unverified certificate claim, no fit", [RANK for RANK in [B.RANK[f["fit_class"]] for f in F]] == sorted(B.RANK[f["fit_class"]] for f in F))
# fix 4 to 6 round: naming, certificate gate, region provenance
mk1 = lambda **kw: {**copy.deepcopy(src["C-001"]), **kw}
t("no saved class is named fit", all(f["fit_class"] != "fit" for f in F) and set(B.RANK) == {"no known objection", "partial", "cannot assess", B.UNVERIFIED, "no fit"})
t("class order documented: unverified certificate claim sits between cannot assess and no fit", B.RANK["cannot assess"] < B.RANK[B.UNVERIFIED] < B.RANK["no fit"])
t("Klarent (held claim, source page not read) is unverified certificate claim, not no fit", by["Klarent"]["fit_class"] == B.UNVERIFIED and by["Klarent"]["criteria"]["certificate_status"]["result"] == "unverified claim")
t("Klarent is kept out of outreach", by["Klarent"]["outreach"] == "not eligible")
t("gate: held claim with search state not checked gives unverified, never no fit", B.assess(mk1(certificate_status={**src["C-001"]["certificate_status"], "search_state": "not_checked"}))["fit_class"] == B.UNVERIFIED)
t("gate: held claim with page read gives no fit", B.assess(mk1(certificate_status={**src["C-001"]["certificate_status"], "search_state": "found"}))["fit_class"] == "no fit")
t("unverified claim counts as unresolved in known summary", by["Klarent"]["known_summary"] == "2 of 5 known; 3 unknown")
t("no fit sets only on a read page: all no fit records have search state found", all(f["criteria"]["certificate_status"]["search_state"] == "found" for f in F if f["fit_class"] == "no fit"))
t("Kickscale and pretix no fit are provisional and say the certificate document was not opened", all("provisional" in by[n]["criteria"]["certificate_status"] and "not opened" in by[n]["criteria"]["certificate_status"]["provisional"] for n in ("Kickscale", "pretix")))
t("Atira and Atmen no fit are provisional without the not opened remark", all("provisional" in by[n]["criteria"]["certificate_status"] and "not opened" not in by[n]["criteria"]["certificate_status"]["provisional"] for n in ("Atira", "Atmen")))
t("region reads identity provenance: weak for all ten (country incomplete, low confidence)", all(f["criteria"]["region"]["weak_evidence"] for f in F if f["criteria"]["region"]["result"] != "unknown"))
good_region = copy.deepcopy(src["C-005"]); good_region["identity"]["country"].update(evidence_status="supported", confidence="high")
t("region is not weak when the identity country is supported at high confidence", not B.assess(good_region)["criteria"]["region"]["weak_evidence"])
t("known summary on every record, certificate status named first among critical unknowns", all(f["known_summary"].endswith("unknown") for f in F) and all(f["critical_unknowns"][0] == "certificate status" for f in F if "certificate status" in f["critical_unknowns"]))
t("Sipfront shows 2 of 5 known and names certificate status", by["Sipfront"]["known_summary"] == "2 of 5 known; 3 unknown" and "certificate status" in by["Sipfront"]["critical_unknowns"])
t("outreach is never authorized by class: no record says eligible", all("never authorizes" in f["outreach"] or f["outreach"] == "not eligible" for f in F))
# deliberate failure
bad = copy.deepcopy(by["Sipfront"]); bad["criteria"]["certificate_status"]["result"] = "no fit"; bad["fit_class"] = "no fit"
t("DELIBERATE FAILURE: unknown certificate forced to no fit is rejected", bool(validate(bad, src["C-005"])))
# interface
bad2 = copy.deepcopy(by["Klarent"]); bad2["criteria"]["certificate_status"]["result"] = "no fit"; bad2["fit_class"] = "no fit"
t("DELIBERATE FAILURE: unread-page certificate claim forced to no fit is rejected", bool(validate(bad2, src["C-007"])))
t("interface test: fit.jsonl joins records.jsonl by company id, no orphans either way", {f["company_id"] for f in F} == {r["company_id"] for r in R})
t("interface test: every record_field exists in the joined record", all(f["criteria"][c]["record_field"] in src[f["company_id"]] for f in F for c in B.CRITERIA))
t("interface test: record_value copied equals the joined record value", all(f["criteria"][c]["record_value"] == B.raw_value(src[f["company_id"]], c) for f in F for c in B.CRITERIA))
for s, n in res: print(s, n)
print(f"{sum(s=='PASS' for s,_ in res)} of {len(res)} passed")
sys.exit(0 if ok else 1)
