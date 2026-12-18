import json, copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_signals as B
S = [json.loads(l) for l in open(os.path.join(HERE, "signals.jsonl"))]
X = [json.loads(l) for l in open(os.path.join(HERE, "synthetic-fixtures.jsonl"))]
RECORDS = os.environ.get("GTM_OS_BASE") and os.path.join(os.environ["GTM_OS_BASE"], "03-account-research-records", "records.jsonl") or os.path.join(HERE, "..", "03-account-research-records", "records.jsonl")
R = [json.loads(l) for l in open(os.path.abspath(RECORDS))]
res = []; ok = True
def t(name, cond):
    global ok; ok &= bool(cond); res.append(("PASS" if cond else "FAIL", name))
def rejected(s): return bool(B.validate(s))
fx = {s["signal_id"]: s for s in X}
real = {s["signal_id"]: s for s in S}

t("every real signal passes validation", all(not B.validate(s) for s in S))
t("every fixture passes validation (fixtures are valid inputs that carry flags)", all(not B.validate(s) for s in X))
t("signal ids are unique across both files", len({s["signal_id"] for s in S + X}) == len(S) + len(X))
t("real signals are all public source and none synthetic", all(s["data_origin"] == "public source" for s in S))
t("every fixture is data origin synthetic, labelled, on a synthetic company", all(s["data_origin"] == "synthetic" and s["synthetic_label"] and s["company_id"] == "SYN-001" and s["cohort_note"].startswith("SYNTHETIC") for s in X))
t("every record has all three dates as separate fields and an observed date", all(k in s for s in S + X for k in ("event_date", "publication_date", "observed_date")) and all(s["observed_date"] != "unknown" for s in S + X))
t("event, publication and observed dates differ in at least one real signal (Atira funding)", any(s["event_date"] != s["publication_date"] != s["observed_date"] and s["event_date"] != "unknown" for s in S))
t("Atira funding keeps event 2026-09-03, publication 2026-09-09, observed 2026-12-12", (lambda s: (s["event_date"], s["publication_date"], s["observed_date"]) == ("2026-09-03", "2026-09-09", "2026-12-12"))(real["SIG-001"]))
t("event date equal to publication date always states its basis (assumed or stated)", all(s["event_date_basis"] != "not stated" for s in S if s["event_date"] == s["publication_date"] and s["event_date"] != "unknown"))
t("evidence and interpretation are separate fields, interpretation labelled hypothetical assumption", all(s["interpretation_origin"].startswith("hypothetical assumption") and s["interpretation"].startswith("Hypothetical assumption") for s in S + X))
# ---- purchase intent
t("no signal reads as purchase intent: no banned phrase in any interpretation", all(b not in s["interpretation"].lower() for s in S + X for b in B.BANNED_INTENT))
t("every signal says it is not evidence of purchase intent and carries purchase intent evidence none by itself", all("not evidence of purchase intent" in s["interpretation"].lower() and s["purchase_intent_evidence"] == "none by itself" for s in S + X))
# ---- unknown never negative
nf = [s for s in S if s["search_state"] != "found"]
t("there are not found and not checked signals in the real file", len(nf) >= 5)
t("every not found or not checked signal is incomplete, has no event date and carries no negative wording", all(s["evidence_status"] == "incomplete" and s["event_date"] == "unknown" and not any(w in s["interpretation"].lower() for w in B.NEGATIVE_WORDS) for s in nf))
t("not found signals say 'unknown, not a negative'", all("not a negative" in s["interpretation"].lower() for s in nf))
t("no found signal is graded stale or no fit by an absence", all(s["freshness_result"] == "no rule" for s in nf))
# ---- real conflicts
t("clarait funding is labelled conflicting", real["SIG-003"]["company_id"] == "C-003" and real["SIG-003"]["evidence_status"] == "conflicting")
t("clarait hiring is labelled conflicting", real["SIG-014"]["company_id"] == "C-003" and real["SIG-014"]["evidence_status"] == "conflicting")
t("Kickscale old funding is stale on an assumed event date and the evidence is stale", real["SIG-004"]["freshness_result"] == "stale on an assumed event date (article date proxy)" and real["SIG-004"]["evidence_status"] == "stale")
t("Kickscale trust page update is fresh only on a page update stamp, kind unknown, content change not verified, recheck kept", real["SIG-025"]["freshness_result"] == "fresh on a page update stamp (content change not verified)" and real["SIG-025"]["change_kind"] == "unknown" and real["SIG-025"]["content_change_verified"] is False and "recheck_flag" in real["SIG-025"])
t("a baseline statement is not read as a change: no rule applied", all(s["freshness_result"] == "no rule" for s in S if s["change_kind"] == "baseline"))
t("pretix unlabelled page date stays unverified and is not used as an event date", real["SIG-031"]["evidence_status"] == "unverified" and real["SIG-031"]["event_date"] == "unknown")
# ---- freshness per type, no blanket
t("freshness rules differ per signal type (not one blanket cutoff)", len({r["days"] for r in B.RULES.values()}) == len(B.RULES))
t("every rule is marked GUESS with no source", all("GUESS" in r["text"] and "no source" in r["text"] for r in B.RULES.values()))
t("hiring statement (not a listed role) has no hiring rule applied", real["SIG-012"]["freshness_result"] == "no rule")
t("freshness_result values are only the named labels", all(s["freshness_result"] in B.FRESH for s in S + X))
t("a company with undated funding gets no rule, not stale (Atmen)", real["SIG-002"]["freshness_result"] == "no rule")
# ---- fixtures handled correctly
seen = set(); out = {}
for s in X: out[s["signal_id"]] = B.flags(s, seen)
for i, s in fx.items():
    t(f"fixture {i} ({s['fixture_description'].split(':')[0]}) gets exactly the expected flags", sorted(out[i]) == sorted(s["expected_flags"]))
t("fixture irrelevant hiring is not a timing candidate", fx["FX-01"]["relevance"] == "not_a_timing_indicator")
t("fixture old funding is graded stale on a stated event date by the rule", fx["FX-02"]["freshness_result"] == "stale on a stated event date")
t("fixture conflicting dates is conflicting, has no single event date and lists both dates", fx["FX-03"]["event_date"] == "unknown" and len(fx["FX-03"]["conflicting_dates"]) == 2 and fx["FX-03"]["freshness_result"] == "no rule")
t("fixture duplicate: second copy is flagged duplicate, first is not, real file has no duplicates", "duplicate" in out["FX-04b"] and "duplicate" not in out["FX-04a"] and not any("duplicate" in B.flags(s, set()) for s in S) and (lambda ss: [("duplicate" in B.flags(s, ss)) for s in S].count(True) == 0)(set()))
t("fixture vanished source is unverified at low confidence", fx["FX-05"]["evidence_status"] == "unverified" and fx["FX-05"]["confidence"] == "low")
t("fixture real but irrelevant signal has no freshness rule and is not a candidate", fx["FX-06"]["freshness_result"] == "no rule" and fx["FX-06"]["relevance"] == "not_a_timing_indicator")
t("fixture cosmetic security edit is flagged cosmetic and gets no freshness rule despite a recent date", fx["FX-07"]["change_kind"] == "cosmetic" and fx["FX-07"]["freshness_result"] == "no rule")
t("duplicate detection finds no duplicate among real signals", all("duplicate" not in f for f in [B.flags(s, set()) for s in S]) and len({(s["company_id"], s["signal_type"], s["event_date"], s["source"], s["value"]) for s in S}) == len(S))
# ---- deliberate failures: bad signals are rejected
good = copy.deepcopy(real["SIG-001"])
def bad(mod): c = copy.deepcopy(good); mod(c); return c
t("DELIBERATE FAILURE: purchase intent wording is rejected", rejected(bad(lambda c: c.update(interpretation="Hypothetical assumption: the company is ready to buy a compliance tool. This is not evidence of purchase intent by itself."))))
t("DELIBERATE FAILURE: missing purchase intent caveat is rejected", rejected(bad(lambda c: c.update(interpretation="Hypothetical assumption: a recent round."))))
t("DELIBERATE FAILURE: observed date missing is rejected", rejected(bad(lambda c: c.pop("observed_date"))))
t("DELIBERATE FAILURE: event date after the observed date is rejected", rejected(bad(lambda c: c.update(event_date="2027-01-05"))))
t("DELIBERATE FAILURE: not found written as a negative is rejected", rejected(bad(lambda c: c.update(search_state="not_found_after_search", evidence_status="incomplete", event_date="unknown", freshness_result="no rule", interpretation="Hypothetical assumption: the company does not need this. This is not evidence of purchase intent by itself."))))
t("DELIBERATE FAILURE: not found graded supported is rejected", rejected(bad(lambda c: c.update(search_state="not_found_after_search", event_date="unknown"))))
t("DELIBERATE FAILURE: conflicting dates stored as supported is rejected", rejected(bad(lambda c: c.update(conflicting_dates=[{"event_date": "2026-09-03"}, {"event_date": "2026-11-20"}]))))
t("DELIBERATE FAILURE: freshness result that differs from the rule is rejected", rejected(bad(lambda c: c.update(freshness_result="stale"))))
t("DELIBERATE FAILURE: cosmetic edit marked as a timing candidate is rejected", rejected(bad(lambda c: c.update(change_kind="cosmetic", relevance="hypothesized_relevance"))))
t("DELIBERATE FAILURE: review status accepted at creation is rejected", rejected(bad(lambda c: c.update(review_status="accepted"))))
t("DELIBERATE FAILURE: interpretation not labelled hypothetical is rejected", rejected(bad(lambda c: c.update(interpretation="The company is growing. This is not evidence of purchase intent by itself."))))
t("DELIBERATE FAILURE: unknown signal type is rejected", rejected(bad(lambda c: c.update(signal_type="buying_intent"))))
# ---- review fix round: labels that do not overstate
hir = [s for s in S if s["signal_type"] == "hiring" and s["freshness_group"] != "no rule"]
t("every applied hiring result reads currently listed at observation, never fresh", hir and all(s["freshness_result"] == "currently listed at observation" and s["freshness_group"] == "listed" and s["date_kind"] == "observation date" for s in hir))
fund = [s for s in S if s["signal_type"] == "funding" and s["freshness_group"] != "no rule"]
t("funding results split stated from assumed event dates", {s["freshness_result"] for s in fund} == {"fresh on a stated event date", "fresh on an assumed event date (article date proxy)", "stale on an assumed event date (article date proxy)"})
t("only the Atira round has a stated event date; the other six dated rounds are assumed from the article date", [s["company_id"] for s in fund if s["date_kind"] == "stated"] == ["C-001"] and sum(1 for s in fund if s["date_kind"] == "assumed from article date") == 6)
t("freshness group agrees with the result on every record", all(s["freshness_group"] == B.group_of(s["freshness_result"]) for s in S + X))
t("relevance value hypothesized_relevance replaces candidate everywhere", all(s["relevance"] != "candidate" for s in S + X) and any(s["relevance"] == "hypothesized_relevance" for s in S))
t("no file text uses the overstated label fresh supported candidate signal", not any("fresh supported candidate" in json.dumps(s).lower() for s in S + X))
t("interpretations of found signals read potential timing context only", all("potential timing context only" in s["interpretation"] for s in S + X if s["search_state"] == "found"))
t("no interpretation has a missing full stop (no lower case word run into This is)", all(" does This is" not in s["interpretation"] and ". This is" in s["interpretation"] for s in S + X if s["search_state"] == "found"))
t("DELIBERATE FAILURE: hiring result called fresh is rejected", rejected(bad(lambda c: c.update(signal_type="hiring", signal_subtype="open_roles", freshness_result="fresh on a stated event date", freshness_group="fresh"))))
t("DELIBERATE FAILURE: page update stamp that claims a verified content change is rejected", rejected((lambda c: (c.update(content_change_verified=True), c)[1])(copy.deepcopy(real["SIG-025"]))))
t("DELIBERATE FAILURE: the old label fresh supported candidate signal in a record is rejected", rejected(bad(lambda c: c.update(note="fresh supported candidate signal"))))
# ---- interface with records
ids = {r["company_id"] for r in R}
t("interface test: every real signal joins records.jsonl by company id (no orphan signals)", {s["company_id"] for s in S} <= ids)
t("interface test: every company in records.jsonl has at least one signal (no orphan records)", {s["company_id"] for s in S} == ids and len(ids) == 10)
t("interface test: no fixture joins a real record", not ({s["company_id"] for s in X} & ids))
rb = {r["company_id"]: r for r in R}
t("interface test: every funding signal with a date matches the record's funding source date when the record has one", all(s["publication_date"] == rb[s["company_id"]]["funding"]["source_published"] for s in S if s["signal_type"] == "funding" and s["search_state"] == "found" and rb[s["company_id"]]["funding"]["source_published"] not in (None, "unknown") and s["signal_id"] != "SIG-001") and real["SIG-001"]["publication_date"] == rb["C-001"]["funding"]["source_published"])
t("interface test: the clarait record and the clarait signals agree it is conflicting", rb["C-003"]["funding"]["evidence_status"] == "conflicting" and rb["C-003"]["open_roles"]["evidence_status"] == "conflicting")
t("interface test: signals do not change fit (no fit field in any signal)", not any("fit" in k for s in S for k in s))
t("interface test: a record with no funding found has a not found signal (pretix)", rb["C-010"]["funding"]["search_state"] == "not_found_after_search" and real["SIG-010"]["search_state"] == "not_found_after_search")
t("review status is pending on every record", all(s["review_status"] == "pending" for s in S + X))
passed = sum(1 for r in res if r[0] == "PASS")
out_txt = "\n".join(f"{a} {b}" for a, b in res) + f"\n{passed} of {len(res)} passed\n"
open(os.path.join(HERE, "test-results.txt"), "w").write(out_txt)
print(out_txt)
sys.exit(0 if ok else 1)
