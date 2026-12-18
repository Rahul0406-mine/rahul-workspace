import json,copy,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
R=[json.loads(l) for l in open(os.path.join(HERE,"records.jsonl"))]
FIELDS=["product","sells_to_larger","size_band","certificate_status","funding","open_roles","segment"]
BAD=("uncertified","not certified","no certificate","none")
def check(r):
    errs=[]
    for k in FIELDS:
        v=r[k]
        if v["value"]!="unknown" and not v["source"]: errs.append(f"{k}: value without source")
        if v["value"]=="unknown" and v["evidence_status"]!="incomplete": errs.append(f"{k}: unknown not marked incomplete")
        if v["source"] and not v["observed"]: errs.append(f"{k}: no observed date")
    c=r["certificate_status"]["value"].lower()
    if any(c.startswith(b) for b in BAD): errs.append("certificate set negative from a missing badge")
    if r["certificate_status"]["value"].startswith("held") and not r["certificate_status"]["quote"]: errs.append("held without a quote")
    if r["review_status"]!="pending": errs.append("review status must start pending")
    return errs
by={r["name"]:r for r in R}
res=[];ok=True
def t(name,cond):
    global ok; ok&=cond; res.append(("PASS" if cond else "FAIL",name))
t("all ten records pass the field rules",all(not check(r) for r in R))
t("known case pretix: held with quote, disqualifier",by["pretix"]["certificate_status"]["value"].startswith("held"))
t("known case Delta Labs: built on standard stays unknown",by["Delta Labs"]["certificate_status"]["value"].startswith("unknown"))
t("known case Valuemize: data centre ISO not copied to the company",by["Valuemize"]["certificate_status"]["value"].startswith("unknown"))
t("known case reebuild and clarait: no statement stays unknown",all(by[n]["certificate_status"]["value"]=="unknown" for n in("reebuild","clarait")))
t("Atmen: homepage claim is supported at medium confidence, not independently verified (same rule as Atira)",by["Atmen"]["certificate_status"]["evidence_status"]=="supported" and by["Atmen"]["certificate_status"]["confidence"]=="medium" and by["Atmen"]["certificate_status"]["verification_status"]==by["Atira"]["certificate_status"]["verification_status"])
t("every held certificate carries a verification status and none says verified",all(r["certificate_status"]["verification_status"] and "independently_verified" not in r["certificate_status"]["verification_status"].replace("not_independently_verified","") for r in R if r["certificate_status"]["value"].startswith("held")))
t("every field says found, not_found_after_search or not_checked",all(r[k]["search_state"] in("found","not_found_after_search","not_checked") for r in R for k in FIELDS))
t("segment is labelled a hypothetical assumption and not checked",all(r["segment"]["data_origin"]=="hypothetical assumption" and r["segment"]["search_state"]=="not_checked" for r in R))
t("the match interpretation is labelled hypothetical in every record",all(r["why_matches_or_not_origin"].startswith("hypothetical") for r in R))
IDF=["name","domain","country","hq_city"]
t("each identity field (name, domain, country, hq_city) has its own provenance object with source, evidence status and confidence",all(all(k in r["identity"][f] for k in("value","source","evidence_status","confidence","source_note")) for r in R for f in IDF))
t("identity values equal the flat fields that later slices read",all(r["identity"][f]["value"]==r[f] for r in R for f in IDF))
t("every known identity value names a source and an unknown one names none and is incomplete",all((bool(r["identity"][f]["source"]) if r["identity"][f]["value"]!="unknown" else (r["identity"][f]["source"] is None and r["identity"][f]["evidence_status"]=="incomplete")) for r in R for f in IDF))
t("country and city are not marked supported without a saved quote (overclaim guard)",all(r["identity"][f]["evidence_status"]!="supported" for r in R for f in("country","hq_city") if not r["identity"][f]["quote"]))
t("pretix city is unknown and incomplete, not guessed",by["pretix"]["identity"]["hq_city"]["value"]=="unknown" and by["pretix"]["identity"]["hq_city"]["evidence_status"]=="incomplete")
t("Klarent certificate claim is recorded as not checked (trust centre page was not read)",by["Klarent"]["certificate_status"]["search_state"]=="not_checked" and by["Klarent"]["certificate_status"]["value"].startswith("held"))
t("Atira and Atmen certificate claims were read on a page (search state found)",all(by[n]["certificate_status"]["search_state"]=="found" for n in("Atira","Atmen")))
t("company size is unknown for 8 of 10 and never inferred",sum(r["size_band"]["value"]=="unknown" for r in R)==8)
t("conflicting clarait funding is labelled conflicting",by["clarait"]["funding"]["evidence_status"]=="conflicting")
t("stale Kickscale funding is labelled stale",by["Kickscale"]["funding"]["evidence_status"]=="stale")
t("company ids unique and domains unique",len({r['company_id'] for r in R})==10 and len({r['domain'] for r in R})==10)
bad=copy.deepcopy(by["Sipfront"]); bad["certificate_status"]={"value":"not certified","source":"https://sipfront.com/","source_published":None,"observed":"2026-12-12","data_origin":"public source","evidence_status":"supported","confidence":"high","quote":None}
t("DELIBERATE FAILURE: 'not certified' from a missing badge is rejected",bool(check(bad)))
WF2=["domain","name","country","size_band","sells_to_larger","certificate_status","segment","date_checked"]
t("interface test: every workflow 2 Company field exists",all(all(k in r for k in WF2) for r in R))
for s,n in res: print(s,n)
sys.exit(0 if ok else 1)
