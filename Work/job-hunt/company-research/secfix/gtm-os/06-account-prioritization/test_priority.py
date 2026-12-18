import json, copy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_priority as B
HERE = os.path.dirname(os.path.abspath(__file__))
FITS, SIGS, FX = B.load()
RECS = B.read(B.RECORDS)
rows = B.build(FITS, SIGS, fixtures=FX)
by = {r["name"]: r for r in rows}
names = [r["name"] for r in rows]
NOFIT = ("Atmen", "Atira", "Klarent", "pretix", "Kickscale")
DISP = ("Atmen", "Atira", "pretix", "Kickscale")
OPP = ("Sipfront", "Delta Labs", "Valuemize", "clarait", "reebuild")
res = []; ok = True
def t(name, cond):
    global ok; ok &= bool(cond); res.append(("PASS" if cond else "FAIL", name))
def expect_error(fn):
    try: fn()
    except Exception: return True
    return False

t("ten rows, one per fit record", len(rows) == 10 and {r["company_id"] for r in rows} == {f["company_id"] for f in FITS})
t("display positions are the whole positions 1 to 10, each once", sorted(r["display_position"] for r in rows) == list(range(1, 11)))
t("only the five opportunity companies carry a triage rank, 1 to 5, each once", sorted(r["triage_rank"] for r in rows if r["triage_rank"]) == [1, 2, 3, 4, 5] and all(by[n]["triage_rank"] is None for n in NOFIT))
t("no opportunity rank 6 to 10 exists in the rows or the saved file", all((r["triage_rank"] or 0) <= 5 for r in rows) and "rank 6" not in open(B.TABLE).read().lower() and "triage rank 6" not in open(B.TABLE).read().lower())
t("groups: opportunity triage holds the three no known objection, partial and cannot assess; Klarent is review; four are disposition", [by[n]["group"] for n in OPP] == ["opportunity triage"] * 5 and by["Klarent"]["group"] == "review before any outreach" and all(by[n]["group"] == "disposition" for n in DISP))
t("no row without a reason: every row passes row validation", all(not B.validate_row(B.public(r)) for r in rows))
t("no numeric score field anywhere in the saved rows", all(not any(isinstance(v, float) for v in B.public(r).values()) and "score" not in " ".join(B.public(r)) for r in rows))
t("every row shows fit class and timing summary side by side with the counts", all({"fresh", "listed", "stale", "no_rule", "conflicting", "not_checked"} <= set(r["timing_summary"]) and r["fit_class"] for r in rows))
t("every row lists evidence gaps, unknown count and weak count", all("evidence_gaps" in r and "unknown_count" in r and "weak_evidence_count" in r for r in rows))
t("every row keeps review status pending", all(B.public(r)["review_status"] == "pending" and r["fit_review_status"] == "pending" for r in rows))
t("fit class on each row equals the saved fit class (priority never rewrites fit)", all(r["fit_class"] == {f["company_id"]: f["fit_class"] for f in FITS}[r["company_id"]] for r in rows))
t("class names are the slice 4 version 2 names, none is called fit", {r["fit_class"] for r in rows} == {B.NKO, "partial", "cannot assess", B.UNV, "no fit"} and set(B.CLASS_RANK) == {B.NKO, "partial", "cannot assess", B.UNV, "no fit"})
tbl = open(B.TABLE).read()
t("the table says plainly that the ranking is a triage view and not evidence of prospect quality", "triage view" in tbl and "not evidence of prospect quality" in tbl and all(B.public(r)["view_note"].startswith("triage view") for r in rows))
t("the table has three separate groups and the no fit group says no rank", "## Opportunity triage" in tbl and "## Review before any outreach" in tbl and "## Disposition: no fit" in tbl and "no rank" in tbl)
# groups and gates
t("Klarent sits in the review group, has no triage rank, is not eligible for outreach and is not drafted for", by["Klarent"]["triage_rank"] is None and by["Klarent"]["outreach"] == "not eligible" and "No draft is made" in by["Klarent"]["rank_reason"] and "Do not draft" in by["Klarent"]["next_step"])
t("Klarent has fresh signals and still stays in the review group below every opportunity company", by["Klarent"]["timing_summary"]["fresh"] >= 1 and by["Klarent"]["display_position"] > max(by[n]["display_position"] for n in OPP))
t("no fit disposition companies have recheck flags and no rank, in the table and the file", all(by[n]["recheck_flags"] and by[n]["triage_rank"] is None for n in DISP))
t("every disposition flag names the provisional certificate basis (company claim, renewal unknown)", all(any("provisional" in g for g in by[n]["recheck_flags"]) for n in DISP))
t("Kickscale flag says the update stamp is not a verified content change and asks for a comparison with an earlier copy", any("content change is not verified" in g and "earlier copy" in g for g in by["Kickscale"]["recheck_flags"]))
t("order groups are valid and a tampered order is rejected", not B.validate_order(rows))
tam = copy.deepcopy(rows)
for r in tam:
    if r["name"] == "Kickscale": r["display_position"] = 0
t("a tampered order with Kickscale placed above the opportunity companies is rejected", bool(B.validate_order(tam)))
tam2 = copy.deepcopy(rows)
for r in tam2:
    if r["name"] == "Klarent": r["display_position"] = 0
t("a tampered order with Klarent placed above the opportunity companies is rejected", bool(B.validate_order(tam2)))
# timing never lifts a no fit
no_signals = B.build(FITS, [], fixtures=[])
t("disposition order is identical with all signals removed (timing has no effect inside no fit)", [r["name"] for r in rows if r["group"] == "disposition"] == [r["name"] for r in no_signals if r["group"] == "disposition"])
t("a rule set that lets timing move no fit companies is refused", expect_error(lambda: B.build(FITS, SIGS, {"timing_applies_to_no_fit": True})))
t("timing never lifts a no fit: with timing placed first in the key order, every no fit and review company still sits below every opportunity company", (lambda a: all(a.index(n) > max(a.index(o) for o in OPP) for n in NOFIT))([r["name"] for r in B.build(FITS, SIGS, {"order": ["timing", "class", "unknown", "weak", "id"]})]))
t("recheck flags do not move anyone: positions equal the slice 4 position", all(by[n]["display_position"] == by[n]["slice4_position"] for n in DISP))
# unknown is not negative
t("reebuild stays cannot assess, inside the opportunity group", by["reebuild"]["fit_class"] == "cannot assess" and by["reebuild"]["group"] == "opportunity triage" and by["reebuild"]["display_position"] < by["Klarent"]["display_position"])
t("no rank reason contains negative or purchase intent wording", all(not any(w in r["rank_reason"].lower() for w in B.NEGATIVE_WORDS + B.BANNED_INTENT) for r in rows))
fitrow = copy.deepcopy(by["Sipfront"]); fitrow_sigs = [dict(s, search_state="not_found_after_search", freshness_group="no rule", evidence_status="incomplete") for s in fitrow["_sigs"]]
stale_sigs = [dict(s, freshness_group="stale") for s in fitrow["_sigs"] if s["freshness_group"] == "fresh"] or []
_, lvl_nf, _ = B.summarize(fitrow_sigs, B.DEFAULT_RULES)
_, lvl_st, _ = B.summarize(stale_sigs, B.DEFAULT_RULES)
t("not found and not checked signals give the same timing level as stale (unknown is never ranked below known old)", lvl_nf == lvl_st == 2)
t("timing labels use the new wording and never the old overstated label or purchase intent", set(B.TIMING_LABEL.values()) == {"fresh public signal with hypothesized relevance", "fresh or listed public signal with a caveat", "no fresh public signal known"} and "fresh supported candidate" not in tbl and "purchase intent" not in " ".join(B.TIMING_LABEL.values()))
t("not checked and not found counts are shown, not hidden (Valuemize hiring not checked, Sipfront two not found)", by["Valuemize"]["timing_summary"]["not_checked"] == 1 and by["Sipfront"]["timing_summary"]["not_found"] == 2)
t("a listed role is counted as listed, not fresh (Kickscale hiring)", by["Kickscale"]["timing_summary"]["listed"] == 1)
# fixtures
with_fx = B.build(FITS, SIGS + FX, fixtures=FX)
t("synthetic fixtures never enter the real ranking: output identical with fixtures added", [B.public(r) for r in with_fx] == [B.public(r) for r in rows])
t("fixtures are on synthetic companies and the real signal file holds none", all(s["data_origin"] == "synthetic" for s in FX) and all(s["data_origin"] != "synthetic" for s in SIGS) and not ({s["company_id"] for s in FX} & {f["company_id"] for f in FITS}))
t("signals not counted as a timing indicator are flagged, not counted (Sipfront 1, Valuemize 2)", by["Sipfront"]["timing_summary"]["flagged_not_counted"] == 1 and by["Valuemize"]["timing_summary"]["flagged_not_counted"] == 2)
t("counted plus flagged equals all real signals per company, and fresh plus listed plus stale plus no rule equals counted", all(r["timing_summary"]["signals_counted"] + r["timing_summary"]["flagged_not_counted"] == r["signals_total"] and sum(r["timing_summary"][k] for k in ("fresh", "listed", "stale", "no_rule")) == r["timing_summary"]["signals_counted"] for r in rows))
t("stale is counted only where a rule applied: Kickscale funding is the one stale signal in the cohort", sum(r["timing_summary"]["stale"] for r in rows) == 1 and by["Kickscale"]["timing_summary"]["stale"] == 1)
# the default timing tie-break, on synthetic fit assessments
base_fit = copy.deepcopy(next(f for f in FITS if f["name"] == "Sipfront"))
def syn(cid, name): return dict(copy.deepcopy(base_fit), company_id=cid, name=name)
fa, fb = syn("SYN-A", "Synthetic A (unit test only)"), syn("SYN-B", "Synthetic B (unit test only)")
fresh_src = next(s for s in SIGS if s["company_id"] == "C-005" and s["signal_type"] == "funding")
quiet_src = next(s for s in SIGS if s["company_id"] == "C-005" and s["signal_type"] == "hiring")
sa = dict(copy.deepcopy(quiet_src), company_id="SYN-A", data_origin="synthetic", signal_id="SYN-SIG-A")
sb = dict(copy.deepcopy(fresh_src), company_id="SYN-B", data_origin="synthetic", signal_id="SYN-SIG-B")
t("synthetic setup: the two fit assessments are identical on class, unknown count, weak count and criteria", fa["fit_class"] == fb["fit_class"] and fa["open_questions"] == fb["open_questions"] and fa["weak_evidence_count"] == fb["weak_evidence_count"] and fa["criteria"] == fb["criteria"])
t("synthetic setup: the timing levels differ (A has no fresh signal, B has a fresh signal with hypothesized relevance)", B.summarize([sa], B.DEFAULT_RULES)[1] == 2 and B.summarize([sb], B.DEFAULT_RULES)[1] == 0)
ctl = B.build([fa, fb], [], fixtures=[])
tie = B.build([fa, fb], [sa, sb], fixtures=[], allow_synthetic=True)
t("control: with no signals, the company id decides and A comes first", [r["company_id"] for r in ctl] == ["SYN-A", "SYN-B"])
t("DEFAULT TIMING TIE-BREAK: with a fresh signal on B only, B moves above A under the default rules", [r["company_id"] for r in tie] == ["SYN-B", "SYN-A"] and tie[0]["triage_rank"] == 1 and tie[1]["triage_rank"] == 2)
t("without allow_synthetic the synthetic signals are dropped, so the real build never uses them", [r["company_id"] for r in B.build([fa, fb], [sa, sb], fixtures=[])] == ["SYN-A", "SYN-B"])
# changed rule changes ranking
alt = B.build(FITS, SIGS, {"order": ["class", "timing", "unknown", "weak", "id"], "window_days": {"funding": 200}})
d_order = names; a_order = [r["name"] for r in alt]
t("a changed rule visibly changes the ranking (timing first and funding window 200 days: Valuemize moves above Sipfront and Delta Labs)", a_order != d_order and a_order.index("Valuemize") < a_order.index("Sipfront") < a_order.index("Delta Labs"))
alt_window_only = B.build(FITS, SIGS, {"window_days": {"funding": 200}})
t("with timing only as a tie-break, the same shorter window changes timing labels but not the order (declared weakness)", [r["name"] for r in alt_window_only] == d_order and by["Sipfront"]["timing_level"] != {r["name"]: r for r in alt_window_only}["Sipfront"]["timing_level"])
alt_rel = B.build(FITS, SIGS, {"relevance_counted": ["hypothesized_relevance"]})
t("a changed relevance rule changes counts and is shown (clarait loses its listed signal)", {r["name"]: r for r in alt_rel}["clarait"]["timing_level"] == "no fresh public signal known" and by["clarait"]["timing_level"] == "fresh or listed public signal with a caveat")
t("a rule set with an order that drops a key is refused", expect_error(lambda: B.build(FITS, SIGS, {"order": ["class", "id"]})))
# recheck against slice 4
slice4 = [f["company_id"] for f in FITS]
t("the ten rechecked after slice 5: default order equals the slice 4 order, no position changed", [r["company_id"] for r in rows] == slice4 and all(r["position_change_vs_slice4"] == 0 for r in rows))
# on disk
disk = B.read(B.OUT) if os.path.exists(B.OUT) else []
t("priority.jsonl on disk equals a fresh build from the inputs (nothing typed by hand)", disk == json.loads(json.dumps([B.public(r) for r in rows])))
# deliberate failures
bad = B.public(copy.deepcopy(by["Sipfront"])); bad["rank_reason"] = ""
t("DELIBERATE FAILURE: a row with no reason is rejected", "rank without a reason" in B.validate_row(bad))
bad2 = B.public(copy.deepcopy(by["Sipfront"])); bad2.pop("rank_reason")
t("DELIBERATE FAILURE: a row with the reason field missing is rejected", "rank without a reason" in B.validate_row(bad2))
bad3 = B.public(copy.deepcopy(by["Atira"])); bad3["rank_reason"] = "Atira is unlikely to buy and has low timing, so it is last on the list."
t("DELIBERATE FAILURE: a reason that turns unknown into a negative is rejected", bool(B.validate_row(bad3)))
bad4 = B.public(copy.deepcopy(by["Atira"])); bad4["triage_rank"] = 6
t("DELIBERATE FAILURE: a triage rank on a no fit company is rejected", bool(B.validate_row(bad4)))
bad5 = B.public(copy.deepcopy(by["Sipfront"])); bad5["rank_reason"] = bad5["rank_reason"] + " This is a fresh supported candidate signal."
t("DELIBERATE FAILURE: the old overstated label in a reason is rejected", bool(B.validate_row(bad5)))
orph = dict(copy.deepcopy(SIGS[0]), company_id="C-999")
t("DELIBERATE FAILURE: a signal with no fit record (orphan) stops the build", expect_error(lambda: B.build(FITS, SIGS + [orph], fixtures=[])))
# interface
rec_ids = {r["company_id"] for r in RECS}; fit_ids = {f["company_id"] for f in FITS}; sig_ids = {s["company_id"] for s in SIGS}
t("interface test: fit.jsonl, signals.jsonl and records.jsonl join by company id with no orphans", fit_ids == rec_ids and sig_ids <= rec_ids and {r["company_id"] for r in rows} == rec_ids)
t("interface test: every company has at least one signal record and the counts match signals.jsonl", all(r["signals_total"] == sum(1 for s in SIGS if s["company_id"] == r["company_id"]) > 0 for r in rows))
t("interface test: names agree across the three files", all(r["name"] == next(x["name"] for x in RECS if x["company_id"] == r["company_id"]) == next(f["name"] for f in FITS if f["company_id"] == r["company_id"]) for r in rows))
t("event and version fields: account triaged, rule version 2, hypothetical", all(B.public(r)["internal_event"] == "account triaged" and B.public(r)["rule_version"] == 2 and B.public(r)["data_origin"] == "hypothetical assumption" for r in rows))
abl = {c for n, c, a, b in B.ablation() if a != b}
t("overfit check input: the criteria that change a class when left out are exactly the ones named in overfit-check.md", abl == {"region", "sells_to_larger", "certificate_status"})
for s, n in res: print(s, n)
print(f"{sum(s=='PASS' for s,_ in res)} of {len(res)} passed")
print("Order default :", " > ".join(d_order))
print("Order changed :", " > ".join(a_order))
print("Timing labels with funding window 200 days, timing as tie-break only:", {r["name"]: r["timing_level"] for r in alt_window_only if r["group"] == "opportunity triage"})
open(os.path.join(HERE, "test-results.txt"), "w").write("\n".join(f"{s} {n}" for s, n in res) + f"\n{sum(s=='PASS' for s,_ in res)} of {len(res)} passed\n")
sys.exit(0 if ok else 1)
