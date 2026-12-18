"""Builds signals.jsonl and synthetic-fixtures.jsonl for slice 5 (public timing indicators).
Hypothetical diagnostic on public data. Hand transcribed from fetch and search results of 2026-12-12.
Not Secfix data, no access to any company system. Nothing is sent to anyone."""
import json, os, re
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
OBS = "2026-12-12"
TODAY = date(2026, 12, 12)

# Freshness rules per signal type. Every number is a GUESS with no source.
RULES = {
    "funding": {"days": 365, "basis": "event_date", "text": "funding: fresh for 365 days after the event date (GUESS, no source)"},
    "hiring": {"days": 30, "basis": "observed_date", "text": "hiring: a listed role counts as fresh if the listing page was observed within 30 days (GUESS, no source); posting date is usually unknown"},
    "security_compliance_page_change": {"days": 90, "basis": "event_date", "text": "security or compliance page change: fresh for 90 days after the page change date, only for substantive or unknown kind changes (GUESS, no source)"},
    "technology_change": {"days": 120, "basis": "event_date", "text": "technology change: fresh for 120 days after the event date (GUESS, no source)"},
    "leadership_change": {"days": 180, "basis": "event_date", "text": "leadership change: fresh for 180 days after the event date (GUESS, no source)"},
}
TYPES = list(RULES) + ["other_public_event"]
EVIDENCE = ("supported", "conflicting", "incomplete", "stale", "unverified")
STATES = ("found", "not_found_after_search", "not_checked")
FRESH = ("fresh on a stated event date", "fresh on an assumed event date (article date proxy)",
         "fresh on a page update stamp (content change not verified)", "currently listed at observation",
         "stale on a stated event date", "stale on an assumed event date (article date proxy)",
         "listing observation older than the rule", "no rule")
GROUPS = ("fresh", "listed", "stale", "no rule")
DATE_KINDS = ("stated", "assumed from article date", "page update stamp", "observation date", "none")
def group_of(result):
    if result == "no rule": return "no rule"
    if result == "currently listed at observation": return "listed"
    if result.startswith("fresh"): return "fresh"
    return "stale"
CHANGE = ("baseline", "substantive", "cosmetic", "unknown", "not_applicable")
RELEVANCE = ("hypothesized_relevance", "not_a_timing_indicator", "unclear")
CONF = ("high", "medium", "low")
REQUIRED = ["signal_id", "company_id", "signal_type", "signal_subtype", "change_kind", "value", "event_date", "event_date_basis",
            "publication_date", "observed_date", "source", "source_status", "quote", "quote_origin", "interpretation", "interpretation_origin",
            "purchase_intent_evidence", "data_origin", "evidence_status", "confidence", "relevance", "freshness_rule_applied",
            "freshness_result", "freshness_group", "date_kind", "freshness_note", "review_status", "search_state", "recorded_at", "internal_event"]
BANNED_INTENT = ["will buy", "ready to buy", "buying signal", "in the market", "looking to buy", "likely to buy", "high intent", "hot lead",
                 "needs a compliance", "needs a certificate", "urgent", "about to purchase", "purchase ready", "wants to buy"]
NEGATIVE_WORDS = ["no need", "not interested", "does not need", "unlikely", "cold lead", "not in the market", "will not buy", "no budget"]
DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2}|\d{4}-\d{2}|unknown)$")

def parse(d):
    if d and re.match(r"^\d{4}-\d{2}-\d{2}$", d):
        y, m, dd = map(int, d.split("-")); return date(y, m, dd)
    return None

def freshness(sig):
    """Apply the rule table. Returns (rule text, result, note)."""
    t = sig["signal_type"]
    if t not in RULES:
        return ("none: no rule for this signal type", "no rule", "no freshness rule exists for this type, so it is not counted in the stale share")
    r = RULES[t]
    if sig["search_state"] != "found":
        why = "nothing was read" if sig["search_state"] == "not_checked" else "nothing was found"
        return (r["text"], "no rule", why + ", so there is nothing to age; this is not a negative")
    if t == "hiring" and sig["signal_subtype"] != "open_roles":
        return (r["text"], "no rule", "the hiring rule covers listed open roles only; a stated plan has no rule")
    if sig["change_kind"] in ("baseline", "cosmetic"):
        return (r["text"], "no rule", f"change kind {sig['change_kind']}: no dated substantive change to age")
    if sig["evidence_status"] == "unverified" and sig["event_date"] == "unknown":
        return (r["text"], "no rule", "event date unknown and evidence unverified, rule not applied")
    base = parse(sig[r["basis"]])
    if base is None:
        return (r["text"], "no rule", f"rule exists but {r['basis'].replace('_', ' ')} is unknown or only a month, so it is not applied")
    age = (TODAY - base).days
    fresh = age <= r["days"]
    assumed = str(sig["event_date_basis"]).startswith("assumed")
    extra = ""
    if t == "hiring":
        res = "currently listed at observation" if fresh else "listing observation older than the rule"
        extra = "; this shows the role was listed when the page was read, not that the hiring need is new or urgent, and how long the roles have been open is unknown because no posting date is shown"
    elif t == "security_compliance_page_change":
        res = "fresh on a page update stamp (content change not verified)" if fresh else "stale on a stated event date"
        extra = "; the update stamp is not a verified content change because no earlier copy of the page was kept"
    elif t == "funding" and assumed:
        res = "fresh on an assumed event date (article date proxy)" if fresh else "stale on an assumed event date (article date proxy)"
        extra = "; the event date is the article date and was not verified"
    else:
        res = "fresh on a stated event date" if fresh else "stale on a stated event date"
    return (r["text"], res, f"age {age} days against a {r['days']} day rule measured from the {r['basis'].replace('_', ' ')}{extra}")

def date_kind(s, result):
    if result == "no rule": return "none"
    if s["signal_type"] == "hiring": return "observation date"
    if s["signal_type"] == "security_compliance_page_change": return "page update stamp"
    if str(s["event_date_basis"]).startswith("assumed"): return "assumed from article date"
    return "stated"

def sig(i, cid, typ, sub, value, source, state="found", ev="supported", conf="medium", event="unknown", basis="not stated",
        pub="unknown", quote=None, qorigin="none saved", interp="", change="not_applicable", rel="unclear", status="live on 2026-12-12",
        origin="public source", extra=None, obs=OBS):
    s = {"signal_id": i, "company_id": cid, "signal_type": typ, "signal_subtype": sub, "change_kind": change, "value": value,
         "event_date": event, "event_date_basis": basis, "publication_date": pub, "observed_date": obs, "source": source,
         "source_status": status, "quote": quote, "quote_origin": qorigin,
         "interpretation": interp, "interpretation_origin": "hypothetical assumption (not an observation)",
         "purchase_intent_evidence": "none by itself", "data_origin": origin, "evidence_status": ev, "confidence": conf,
         "relevance": rel, "review_status": "pending", "search_state": state, "recorded_at": OBS, "internal_event": "signal observed",
         "cohort_note": "hypothetical test cohort, not a Secfix prospect"}
    if extra: s.update(extra)
    a, b, c = freshness(s)
    s["freshness_rule_applied"], s["freshness_result"], s["freshness_note"] = a, b, c
    s["freshness_group"] = group_of(b)
    s["date_kind"] = date_kind(s, b)
    if b.startswith("fresh on a page update stamp") or b.startswith("stale") and s["signal_type"] == "security_compliance_page_change":
        s["content_change_verified"] = False
        s["recheck_flag"] = "inspect the page against an earlier copy before treating this as a change"
    return s

NOTE = " This is not evidence of purchase intent by itself. It is potential timing context only."
NF = "Hypothetical assumption: no signal found in the pages read; this is unknown, not a negative, and not evidence of purchase intent either way."
def I(text): return "Hypothetical assumption: " + text.rstrip(". ") + "." + NOTE

S = []
n = [0]
def add(*a, **k):
    n[0] += 1; S.append(sig(f"SIG-{n[0]:03d}", *a, **k))

# ---------- funding ----------
add("C-001", "funding", "funding_round", "USD 15M seed led by Accel, announced 2026-09-03 (about EUR 13M)", "https://www.munich-startup.de/news/atira-erhaelt-13-millionen-euro",
    event="2026-09-03", basis="announcement date from a second source (tech.eu and Fortune, via search result)", pub="2026-09-09",
    quote="closed a $15 million seed round led by Accel", qorigin="search result summary, not read on the page",
    interp=I("a recent round may change what the company has to prove to larger buyers, but the public facts do not show that it does"), rel="hypothesized_relevance",
    extra={"event_date_source": "https://tech.eu/2026/09/03/atira-raises-175m-to-bring-ai-orchestration-to-industrial-sales/", "note": "Sources differ by six days between announcement and the German article; the amount differs by whether the 2.5M pre-seed is counted (17.5M total), not a conflict."})
add("C-002", "funding", "funding_round", "EUR 5M seed led by Project A; EUR 6.3M total", "http://www.atmen.co/",
    interp=I("the amount is known but the date is not, so the age cannot be judged"), rel="unclear",
    extra={"note": "Slice 3 saved the amount from the homepage with no date; no date source was found."})
add("C-003", "funding", "funding_round", "over EUR 1.5M seed; the news headline said 15, the second figure is unreconciled", "https://www.startbase.com/news/clarait-sichert-sich-ueber-15-millionen-euro-zur-skalierung-seiner-hr-und-gremienplattform/",
    ev="conflicting", conf="low", pub="2026-02", interp=I("the amount and exact date are unresolved, so no age or size conclusion is drawn"), rel="unclear",
    extra={"conflict": "headline amount 15 million against 1.5 million in an earlier search; article date only known to the month"})
add("C-004", "funding", "funding_round", "EUR 2.1M seed led by aws Gründungsfonds", "https://siliconcanals.com/austrias-kickscale-secures-2-1m/",
    ev="stale", event="2025-05-14", basis="assumed equal to the article date, not verified", pub="2025-05-14",
    interp=I("the round is old against the funding rule; whether it still matters to anything is not shown"), rel="hypothesized_relevance")
add("C-005", "funding", "funding_round", "EUR 1.8M seed co-led by tecnet equity and Airbridge Equity Partners", "https://www.thesaasnews.com/news/sipfront-raises-1-8m-seed-round/",
    event="2026-01-30", basis="assumed equal to the article date, not verified", pub="2026-01-30", interp=I("a seed round within the last year; nothing in it shows a buying plan"), rel="hypothesized_relevance")
add("C-006", "funding", "funding_round", "EUR 3M seed led by Fortino Ventures", "https://startuprise.co.uk/reebuild-raises-e3-mn/",
    event="2026-10-13", basis="assumed equal to the article date, not verified", pub="2026-10-13", interp=I("a recent seed round; nothing in it shows a buying plan"), rel="hypothesized_relevance")
add("C-007", "funding", "funding_round", "EUR 7.13M seed led by Mosaic Ventures", "https://dealroom.co/news/161121-zurichs-klarent-raises-7-13m-to-scale-agentic-software-testing/",
    event="2026-10-09", basis="assumed equal to the article date, not verified", pub="2026-10-09", interp=I("a recent seed round; the company already states a certificate, so funding does not change the fit label"), rel="hypothesized_relevance")
add("C-008", "funding", "funding_round", "EUR 4.4M seed led by Cusp Capital", "https://vestbee.com/blog/articles/delta-labs-raises-4-4-m",
    event="2026-03-31", basis="assumed equal to the article date, not verified", pub="2026-03-31", interp=I("a seed round about eight months old; it sits inside the guessed rule only"), rel="hypothesized_relevance")
add("C-009", "funding", "funding_round", "seven-figure pre-seed", "https://thesaasnews.com/news/valuemize-raises-seven-figure-pre-seed",
    event="2026-07-28", basis="assumed equal to the article date, not verified", pub="2026-07-28", interp=I("a pre-seed round with an unstated amount; little can be read from it"), rel="hypothesized_relevance")
add("C-010", "funding", "funding_round", "none found", "https://pretix.eu/", state="not_found_after_search", ev="incomplete", conf="low",
    interp=NF, rel="unclear", extra={"note": "slice 3 found no funding source for pretix; absence of a found round is unknown, not a negative."})
# ---------- hiring ----------
add("C-001", "hiring", "open_roles", "no open role rows found: the open roles table shows headers only", "https://atira.ai/de/company",
    state="not_found_after_search", ev="incomplete", conf="low", quote="Abteilung | Stellenbezeichnung | Standort, Art (headers with no rows)", qorigin="page text read 2026-12-12",
    interp=NF, rel="unclear")
add("C-001", "hiring", "hiring_statement", "company said it expects about nine more additions; reported 15 employees in September", "https://fortune.com/2026/09/03/exclusive-german-ai-startup-atira-raises-17-5-million-to-unclog-the-paperwork-bottleneck-in-industrial-dealmaking/",
    ev="conflicting", conf="low", event="2026-09-03", basis="article date", pub="2026-09-03",
    quote="started 2026 with four employees, today around 15, expects nine more additions", qorigin="search result summary, not read on the page",
    interp=I("a stated plan to grow the team is not an open role, and a second source (Tracxn, 29 employees on 2026-10-31) does not reconcile with it"), rel="unclear",
    extra={"conflict": "15 employees in September against 29 employees on 2026-10-31 in a data aggregator; unreconciled"})
add("C-002", "hiring", "open_roles", "roles sit on an external Notion page that was not read", "https://www.atmen.co/careers",
    state="not_checked", ev="incomplete", conf="low", quote="View Open Positions (button to an external Notion page)", qorigin="page text read 2026-12-12",
    interp=NF.replace("no signal found in the pages read", "the external page was not read"), rel="unclear")
add("C-003", "hiring", "open_roles", "Sales Development Representative; Senior Marketing Manager; Junior Marketing Manager (page also says no positions are open)", "https://clarait.com/jobs/",
    ev="conflicting", conf="low", quote="Zur zeit sind keine Stellen offen.", qorigin="page text read 2026-12-12",
    interp=I("the page contradicts itself, so whether any role is open is unresolved"), rel="unclear",
    extra={"other_dates": {"junior marketing manager start date stated on the page": "2026-02-01"}, "conflict": "page says no positions are open, then lists three; one lists a start date ten months old"})
add("C-004", "hiring", "open_roles", "Account Executive; Senior Full-Stack Engineer; Sales Development Representative", "https://www.kickscale.com/karriere",
    quote="Offene Stellenangebote (three roles, no dates)", qorigin="page text read 2026-12-12",
    interp=I("three listed roles are shown, two in sales; why they are open is not stated"), rel="hypothesized_relevance")
add("C-005", "hiring", "open_roles", "no careers or jobs section found on the homepage", "https://sipfront.com/",
    state="not_found_after_search", ev="incomplete", conf="low", quote="Careers/jobs: none (homepage read 2026-12-12)", qorigin="fetch summary",
    interp=NF, rel="unclear")
add("C-006", "hiring", "open_roles", "roles sit on an external job board that was not read", "https://reebuild.com/",
    state="not_checked", ev="incomplete", conf="low", quote="Karriere link to join.com/companies/reebuild", qorigin="fetch summary",
    interp=NF.replace("no signal found in the pages read", "the external job board was not read"), rel="unclear")
add("C-007", "hiring", "open_roles", "nine roles: Founding Marketing Manager; Marketing Associate; Software Engineer product; AI Product Analyst; Go-To-Market Intern; Senior Account Executive UK; Senior Account Executive US; Software Engineer infrastructure; Software Engineer ML quality", "https://klarent.ai/careers/",
    quote="nine open roles, all full time, no posting dates", qorigin="fetch summary",
    interp=I("a longer list with several go to market roles; the page does not say why they are open"), rel="hypothesized_relevance")
add("C-008", "hiring", "open_roles", "Senior Full Stack Developer, Zurich, on site", "https://www.delta-labs.ch/careers",
    pub="2026-12-10", quote="Senior Full Stack Developer: Zürich, on-site, full-time", qorigin="fetch summary",
    interp=I("one engineering role; the page was published two days before observation"), rel="not_a_timing_indicator",
    extra={"note": "relevance judged by a guess: engineering only roles are treated as outside the sales and compliance timing hypothesis."})
add("C-009", "hiring", "open_roles", "careers link goes to an external Notion page that was not read", "https://valuemize.io/",
    state="not_checked", ev="incomplete", conf="low", quote="Careers link to valuemize.notion.site", qorigin="fetch summary",
    interp=NF.replace("no signal found in the pages read", "the external page was not read"), rel="unclear")
add("C-010", "hiring", "open_roles", "careers page not fetched in this run", "https://pretix.eu/", state="not_checked", ev="incomplete", conf="low",
    interp=NF.replace("no signal found in the pages read", "no careers page was fetched"), rel="unclear")
# ---------- security or compliance ----------
add("C-001", "security_compliance_page_change", "certificate_statement", "company states ISO/IEC 27001:2022 certification", "https://atira.ai/de/security",
    change="baseline", quote="nach ISO/IEC 27001:2022 zertifiziert", qorigin="page text saved in slice 3",
    interp=I("one observation is a baseline, not a change; a change needs a second dated observation"), rel="not_a_timing_indicator",
    extra={"verification_status": "company_claim_not_independently_verified"})
add("C-002", "security_compliance_page_change", "certificate_statement", "homepage states ISO 27001 certified; trust page unreadable", "http://www.atmen.co/",
    change="baseline", quote="ISO 27001 certified", qorigin="page text saved in slice 3",
    interp=I("a single undated statement is a baseline, not a change"), rel="not_a_timing_indicator",
    extra={"verification_status": "company_claim_not_independently_verified"})
add("C-003", "security_compliance_page_change", "certificate_statement", "no public security statement found", "https://clarait.com/",
    state="not_found_after_search", ev="incomplete", conf="low", interp=NF, rel="unclear")
add("C-004", "security_compliance_page_change", "trust_page_update", "trust center updated 2026-11-10; lists an ISO 27001 certificate; review stamp November 2026", "https://www.kickscale.com/trust-center",
    change="unknown", event="2026-11-10", basis="update stamp on the page", pub="2026-11-10",
    quote="Zuletzt aktualisiert am 10. Nov. 2026", qorigin="page text read 2026-12-12",
    interp=I("the page was updated recently, but what changed is not known because no earlier copy was kept; the certificate was already listed in slice 3"), rel="unclear")
add("C-005", "security_compliance_page_change", "certificate_statement", "no certification stated; only GDPR aligned and EU hosted", "https://sipfront.com/",
    state="not_found_after_search", ev="incomplete", conf="low", quote="EU-hosted; GDPR-aligned", qorigin="fetch summary", interp=NF, rel="unclear")
add("C-006", "security_compliance_page_change", "certificate_statement", "no third party certification named; self reported hosting and audit trail claims only", "https://reebuild.com/",
    state="not_found_after_search", ev="incomplete", conf="low", quote="reebuild ist hosted in Germany, vollständig DSGVO-konform", qorigin="fetch summary", interp=NF, rel="unclear")
add("C-007", "security_compliance_page_change", "certificate_statement", "states ISO 27001 certified and SOC 2 compliant; trust center not read", "https://klarent.ai/trust/",
    change="baseline", quote="ISO 27001 certified and SOC 2 compliant", qorigin="page text saved in slice 3",
    interp=I("an undated statement; a baseline, not a change"), rel="not_a_timing_indicator",
    extra={"verification_status": "company_claim_not_independently_verified", "note": "a search for a recent certification announcement returned only other companies' press releases"})
add("C-008", "security_compliance_page_change", "security_page_published", "security page published 2026-12-10; programme built on the ISO/IEC 27001 standard and SOC 2 criteria; status on request", "https://www.delta-labs.ch/security",
    change="baseline", pub="2026-12-10", quote="Our security programme is built on the ISO/IEC 27001 standard and the SOC 2 Trust Services Criteria.", qorigin="fetch summary",
    interp=I("a page published two days ago is the first observation, so it is a baseline; being built on a standard is not a certificate"), rel="unclear")
add("C-009", "security_compliance_page_change", "certificate_statement", "only data centres are ISO 27001; no company certification claimed", "https://valuemize.io/",
    change="baseline", quote="We only work with EU data centers that comply with ISO 27001", qorigin="fetch summary",
    interp=I("a data centre statement is not a company certificate; undated, so a baseline"), rel="not_a_timing_indicator")
add("C-010", "security_compliance_page_change", "documentation_page_date", "documentation page on the information security management system shows December 11, 2026 without a label", "https://docs.pretix.eu/de/trust/security/isms/",
    ev="unverified", conf="low", change="unknown", pub="2026-12-11", quote="December 11, 2026 (near the bottom, not labelled as last updated)", qorigin="fetch summary",
    interp=I("the date may be the page build date, not a content change, so it cannot be treated as a change date"), rel="unclear",
    extra={"note": "the pretix security page links a certificate download; it shows no issue or validity date and the file was not opened"})
# ---------- other public events (no freshness rule) ----------
add("C-005", "other_public_event", "webinar", "webinar listed for 2026-11-26 16:00 CET, still on the homepage after the date", "https://sipfront.com/",
    event="2026-11-26", basis="date printed on the page", quote="November 26, 2026 · 16:00 CET", qorigin="fetch summary",
    interp=I("a real event, but it says nothing about security, hiring or buying; it also shows the page was not updated after the date"), rel="not_a_timing_indicator")
add("C-009", "other_public_event", "trade_show_attendance", "attending a machinery trade summit in Berlin on 10 and 11 November, booth listed", "https://valuemize.io/",
    event="2026-11-10", basis="first day printed on the page, year taken from the event link", quote="Deutschen Maschinenbau-Gipfel in Berlin", qorigin="fetch summary",
    interp=I("a real event, but not a timing indicator for this hypothesis"), rel="not_a_timing_indicator", ev="supported", conf="low")

# ---------- synthetic fixtures ----------
FX = []
def fx(i, name, desc, expected_flags, expected_outcome, typ, sub, value, **k):
    s = sig(i, "SYN-001", typ, sub, value, "https://example.invalid/synthetic", origin="synthetic",
            quote=None, qorigin="synthetic fixture, no real page", **k)
    s["company_name"] = name
    s["fixture_description"] = desc
    s["expected_flags"] = expected_flags
    s["expected_outcome"] = expected_outcome
    s["cohort_note"] = "SYNTHETIC test fixture: no real company, no real source"
    s["synthetic_label"] = "synthetic fixture for testing only; never counted in any result about real companies"
    FX.append(s)
fx("FX-01", "Synthetic Co One", "irrelevant hiring: a facilities manager role", ["irrelevant"], "accepted_with_flags", "hiring", "open_roles", "Facilities Manager", ev="supported",
   interp=I("a facilities role has no link to the sales, security or compliance timing hypothesis"), rel="not_a_timing_indicator")
fx("FX-02", "Synthetic Co Two", "old funding: a round three years old", ["stale"], "accepted_with_flags", "funding", "funding_round", "EUR 2M seed", ev="stale",
   event="2023-01-10", basis="synthetic date", pub="2023-01-10", interp=I("a round this old is outside the funding rule"), rel="hypothesized_relevance")
fx("FX-03", "Synthetic Co Three", "conflicting dates: two sources give different event dates", ["conflicting"], "accepted_with_flags", "funding", "funding_round", "EUR 3M seed", ev="conflicting", conf="low",
   event="unknown", pub="2026-09-04", interp=I("the event date cannot be fixed because two sources disagree"), rel="hypothesized_relevance",
   extra={"conflicting_dates": [{"source": "synthetic source one", "event_date": "2026-09-03"}, {"source": "synthetic source two", "event_date": "2026-11-20"}]})
fx("FX-04a", "Synthetic Co Four", "duplicate pair, first copy", [], "accepted", "funding", "funding_round", "EUR 1M pre-seed",
   event="2026-10-01", basis="synthetic date", pub="2026-10-01", interp=I("a recent small round"), rel="hypothesized_relevance")
fx("FX-04b", "Synthetic Co Four", "duplicate pair, second copy of the same event and source", ["duplicate"], "accepted_with_flags", "funding", "funding_round", "EUR 1M pre-seed",
   event="2026-10-01", basis="synthetic date", pub="2026-10-01", interp=I("a recent small round"), rel="hypothesized_relevance", extra={"duplicate_of": "FX-04a"})
fx("FX-05", "Synthetic Co Five", "vanished source: the page returned not found when checked again", ["vanished_source"], "accepted_with_flags", "hiring", "open_roles", "Account Executive",
   ev="unverified", conf="low", status="not found (HTTP 404) on re-check", interp=I("the role cannot be confirmed because the page is gone"), rel="hypothesized_relevance")
fx("FX-06", "Synthetic Co Six", "real but irrelevant: an office move announced", ["irrelevant"], "accepted_with_flags", "other_public_event", "office_move", "moved to a larger office", 
   event="2026-11-15", basis="synthetic date", interp=I("a true event with no link to the timing hypothesis"), rel="not_a_timing_indicator")
fx("FX-07", "Synthetic Co Seven", "misleading: a security page edit that only changed the footer year", ["cosmetic", "irrelevant"], "accepted_with_flags", "security_compliance_page_change", "trust_page_update", "footer year changed from 2025 to 2026",
   change="cosmetic", event="2026-12-01", basis="synthetic date", pub="2026-12-01", interp=I("a page edit with no change to any certificate or control statement"), rel="not_a_timing_indicator")

def validate(s):
    """Return a list of errors. An empty list means the signal may be stored (flags are separate)."""
    e = []
    for k in REQUIRED:
        if k not in s: e.append(f"missing field {k}")
    if e: return e
    if s["signal_type"] not in TYPES: e.append("unknown signal type")
    if s["evidence_status"] not in EVIDENCE: e.append("bad evidence status")
    if s["search_state"] not in STATES: e.append("bad search state")
    if s["freshness_result"] not in FRESH: e.append("bad freshness result")
    if s["change_kind"] not in CHANGE: e.append("bad change kind")
    if s["relevance"] not in RELEVANCE: e.append("bad relevance")
    if s["confidence"] not in CONF: e.append("bad confidence")
    if s["review_status"] != "pending": e.append("review status must start pending")
    for k in ("event_date", "publication_date", "observed_date"):
        if not DATE_RE.match(str(s[k])): e.append(f"{k} not a date or unknown")
    if s["observed_date"] == "unknown": e.append("observed date is required")
    for k in ("event_date", "publication_date", "observed_date"):
        d = parse(s[k])
        if d and d > TODAY: e.append(f"{k} is in the future")
    if s["data_origin"] not in ("public source", "synthetic"): e.append("bad data origin")
    if s["data_origin"] == "public source" and s["search_state"] == "found" and not s["source"]: e.append("found signal without a source")
    if s["data_origin"] == "synthetic" and not str(s.get("synthetic_label", "")): e.append("synthetic record without label")
    low = s["interpretation"].lower()
    if not low.startswith("hypothetical assumption"): e.append("interpretation not labelled hypothetical assumption")
    if "not evidence of purchase intent" not in low: e.append("interpretation lacks the purchase intent caveat")
    for b in BANNED_INTENT:
        if b in low: e.append(f"interpretation reads as purchase intent: '{b}'")
    if s["purchase_intent_evidence"] != "none by itself": e.append("purchase intent evidence must be none by itself")
    if s["search_state"] != "found":
        if s["evidence_status"] != "incomplete": e.append("not found or not checked must be incomplete")
        if s["event_date"] != "unknown": e.append("no signal found but an event date is set")
        for b in NEGATIVE_WORDS:
            if b in low: e.append(f"unknown written as negative: '{b}'")
    if s.get("conflicting_dates") and s["evidence_status"] != "conflicting": e.append("conflicting dates need evidence status conflicting")
    if s["source_status"].startswith("not found") and s["evidence_status"] not in ("unverified", "stale"): e.append("vanished source must be unverified or stale")
    if s["change_kind"] == "cosmetic" and s["relevance"] != "not_a_timing_indicator": e.append("cosmetic change cannot carry hypothesized relevance")
    if s["event_date"] == "unknown" and s["evidence_status"] == "stale": e.append("stale needs a known event date")
    a, b, c = freshness(s)
    if s["freshness_result"] != b: e.append("freshness result differs from the rule")
    if s["freshness_group"] != group_of(s["freshness_result"]): e.append("freshness group differs from the result")
    if s["date_kind"] not in DATE_KINDS: e.append("bad date kind")
    if s["freshness_result"].startswith("fresh on a page update stamp") and s.get("content_change_verified") is not False: e.append("page update stamp must say the content change is not verified")
    if "fresh" in s["freshness_result"] and s["signal_type"] == "hiring": e.append("hiring must say currently listed at observation, not fresh")
    if re.search(r"fresh supported candidate|buying signal", json.dumps(s).lower()): e.append("old overstated label")
    return e

def flags(s, seen=None):
    f = []
    if s["freshness_group"] == "stale": f.append("stale")
    if s["evidence_status"] == "conflicting": f.append("conflicting")
    if s["source_status"].startswith("not found"): f.append("vanished_source")
    if s["change_kind"] == "cosmetic": f.append("cosmetic")
    if s["relevance"] == "not_a_timing_indicator": f.append("irrelevant")
    if seen is not None:
        key = (s["company_id"], s["signal_type"], s["event_date"], s["source"], s["value"])
        if key in seen: f.append("duplicate")
        seen.add(key)
    return f

def write(path, rows):
    with open(os.path.join(HERE, path), "w") as fh:
        for r in rows: fh.write(json.dumps(r, ensure_ascii=False) + "\n")

if __name__ == "__main__":
    write("signals.jsonl", S); write("synthetic-fixtures.jsonl", FX)
    print(len(S), "signals,", len(FX), "fixtures")
