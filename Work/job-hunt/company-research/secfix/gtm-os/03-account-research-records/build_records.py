"""Builds records.jsonl for slice 3 from the saved fetch results (hand transcribed, quotes kept short).
Hypothetical test cohort: not Secfix customers, prospects or competitors."""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
OBS="2026-12-12"
def f(value, src=None, pub=None, origin="public source", status="supported", conf="medium", quote=None, state=None):
    # state: found | not_found_after_search | not_checked  (ChatGPT review of slice 3, point 4)
    if value in (None,"unknown"):
        return {"value":"unknown","source":None,"source_published":None,"observed":OBS,"data_origin":"public source","evidence_status":"incomplete","confidence":"low","quote":None,"search_state":state or "not_found_after_search"}
    if state is None:
        v=str(value).lower()
        state="not_checked" if (v.startswith("not read") or "not read" in v or v.startswith("careers on an external")) else ("not_found_after_search" if v.startswith("no careers page found") or v.startswith("none captured") or v.startswith("no security") else "found")
    return {"value":value,"source":src,"source_published":pub,"observed":OBS,"data_origin":origin,"evidence_status":status,"confidence":conf,"quote":quote,"search_state":state}
U=f("unknown")
SEG=f("unknown",state="not_checked")

def identity(home,name,dom,country,city):
    """Per-field provenance for the identity fields (ChatGPT review of slices 4 to 6, point 3).
    Name and domain: the company homepage that was read. Country and city: transcribed at slice 3 from the company site or the
    funding article; the exact page and quote were not saved, so the source is named honestly and the evidence is incomplete."""
    def one(value,src,status,conf,note):
        return {"value":value,"source":src if value!="unknown" else None,"evidence_status":status if value!="unknown" else "incomplete",
                "confidence":conf if value!="unknown" else "low","quote":None,"source_note":note}
    loc="transcribed from the company homepage or the funding article cited in the other fields; the exact page and quote were not saved, so this is not independently supported"
    return {"name":one(name,home,"supported","medium","name as shown on the company homepage (page read, no quote saved)"),
            "domain":one(dom,home,"supported","medium","domain of the company homepage that was read"),
            "country":one(country,home,"incomplete","low",loc),
            "hq_city":one(city,home,"incomplete","low",loc)}
R=[]
def add(cid,dom,name,country,city,product,larger,size,cert,fund,roles,fit_note,extra=None):
    R.append({"company_id":cid,"domain":dom,"name":name,"country":country,"hq_city":city,"product":product,
    "sells_to_larger":larger,"size_band":size,"certificate_status":cert,"funding":fund,"open_roles":roles,
    "identity":identity(product["source"],name,dom,country,city),
    "identity_source":product["source"],"identity_source_note":"legacy single source kept for readers of earlier files; the per-field provenance is in the identity object: name and domain rest on the company homepage, country and city on a homepage or funding article reading whose exact page and quote were not saved, so they are marked incomplete at low confidence","why_matches_or_not":fit_note,"why_matches_or_not_origin":"hypothetical assumption (interpretation of the fields above, not an observation)","segment":dict(SEG,data_origin="hypothetical assumption",note="assessment field set in slice 4, not an observation"),"review_status":"pending","internal_event":"company researched","date_checked":OBS,
    "cohort_note":"hypothetical test cohort, not a Secfix prospect"})

add("C-001","atira.ai","Atira","Germany","Munich",
 f("AI agent layer between CRM and ERP for industrial sales","https://atira.ai/de","unknown",quote="KI für den technischen Vertrieb in der Industrie"),
 f("yes","https://atira.ai/de","unknown",quote="Bewährt bei weltweit führenden Industrieunternehmen; logos ABB E-mobility, Samsung, Lenovo"),
 U,
 f("held (company claim, certificate not shown)","https://atira.ai/de/security","unknown",status="supported",conf="medium",quote="nach ISO/IEC 27001:2022 zertifiziert"),
 f("USD 15M seed, led by Accel (about EUR 13M)","https://www.munich-startup.de/news/atira-erhaelt-13-millionen-euro","2026-09-09"),
 f("none captured","https://atira.ai/de/company","unknown",status="incomplete",conf="low"),
 "Sells to large industrial firms and holds the certificate by its own statement: a disqualifier on the profile, and the funding suggests it is past the small profile.")
add("C-002","atmen.co","Atmen","Germany","Munich",
 f("Renewable fuels certification workflow software","http://www.atmen.co/","unknown",quote="Renewable fuels certification, made easy"),
 f("yes","http://www.atmen.co/","unknown",quote="logos Siemens, Linde, Uniper, VNG, Schneider Electric"),
 f("about 11 people","https://www.starting-up.de/news/news-investments/atmen-muenchner-saas-start-up-sichert-sich-5-mio-euro-in-seed-runde.html","unknown",conf="low",quote="bisher elf-köpfige Team"),
 f("held (company claim; trust page unreadable)","http://www.atmen.co/","unknown",status="supported",conf="medium",quote="ISO 27001 certified"),
 f("EUR 5M seed led by Project A; EUR 6.3M total","http://www.atmen.co/","unknown"),
 f("none captured","https://www.atmen.co/careers","unknown",status="incomplete",conf="low"),
 "Small team and enterprise customers match the profile, but the homepage states ISO 27001 certified, so it is a disqualifier by the company's own claim. Trust page could not be read to confirm.")
add("C-003","clarait.com","clarait","Germany","Leipzig",
 f("HR and works council workflow software (HRflows, BRbase)","https://clarait.com/","unknown",quote="Digitale Workflows für eine einfache Zusammenarbeit zwischen HR und BR"),
 f("partial","https://clarait.com/","unknown",conf="low",quote="In größeren Organisationen; customer industries OEM, Pharmazie, Kliniken"),
 U,
 f("unknown"),
 f("over EUR 1.5M seed (news headline said 15; second figure unreconciled)","https://www.startbase.com/news/clarait-sichert-sich-ueber-15-millionen-euro-zur-skalierung-seiner-hr-und-gremienplattform/","2026-02",status="conflicting",conf="low"),
 f("Sales Development Representative; Senior Marketing Manager; Junior Marketing Manager (page says no positions open, then lists three)","https://clarait.com/jobs/","unknown",status="conflicting",conf="low"),
 "Sells to organizations with works councils, German speaking, no public security statement found: certificate status unknown. Funding figure and job page both conflict inside their own sources.")
add("C-004","kickscale.com","Kickscale","Austria","Vienna",
 f("AI revenue platform for sales teams","https://www.kickscale.com/","unknown",quote="Die AI Revenue Plattform für moderne Sales-Teams"),
 f("not stated","https://www.kickscale.com/","unknown",status="incomplete",conf="low"),
 U,
 f("held (trust center lists certificate PDF)","https://www.kickscale.com/trust-center","2026-11-10",conf="medium",quote="ISO27001 zertifiziert; Zuletzt aktualisiert am 10. Nov. 2026"),
 f("EUR 2.1M seed led by aws Gründungsfonds","https://siliconcanals.com/austrias-kickscale-secures-2-1m/","2025-05-14",status="stale"),
 f("Account Executive; Sales Development Representative; Senior Full-Stack Engineer","https://www.kickscale.com/karriere","unknown"),
 "German speaking market, but its trust center states the certificate is held: a disqualifier. Funding news is 19 months old.")
add("C-005","sipfront.com","Sipfront","Austria","Vienna",
 f("Voice testing and monitoring for voice teams","https://sipfront.com/","unknown",quote="Active voice testing for teams that ship voice"),
 f("yes","https://sipfront.com/","unknown",quote="logos Magenta/T-Mobile, Sipgate, Sunrise, Parloa, NFON"),
 U,
 f("unknown"),
 f("EUR 1.8M seed, co-led by tecnet equity and Airbridge Equity Partners","https://www.thesaasnews.com/news/sipfront-raises-1-8m-seed-round/","2026-01-30"),
 f("no careers page found","https://sipfront.com/","unknown",status="incomplete",conf="low"),
 "Sells to telecom and voice companies, German speaking market, only says GDPR-aligned and EU hosted: no public statement found on ISO 27001, so unknown. A fit candidate by the profile.")
add("C-006","reebuild.com","reebuild","Austria","Vienna",
 f("AI back office for construction and real estate (invoice approval, cost management)","https://reebuild.com/","unknown",quote="Das KI-gestützte Backoffice für die Bau- und Immobilienbranche"),
 f("not stated","https://reebuild.com/","unknown",status="incomplete",conf="low",quote="Ab 10 Mitarbeitern, nach oben gibt es keine Grenze (this describes its own customers' size)"),
 U,
 f("unknown"),
 f("EUR 3M seed led by Fortino Ventures","https://startuprise.co.uk/reebuild-raises-e3-mn/","2026-10-13"),
 f("not read (external job board)","https://reebuild.com/","unknown",status="incomplete",conf="low"),
 "Customers are construction firms, not clearly large buyers asking for certificates; only GDPR and GoBD hosting statements found. Unknown certificate status; weak fit signal.")
add("C-007","klarent.ai","Klarent","Switzerland","Zurich",
 f("Autonomous QA testing for iOS, Android and web","https://klarent.ai/","unknown",quote="Autonomous QA for iOS, Android and Web"),
 f("yes","https://klarent.ai/about/","unknown",quote="built for enterprise engineering and QA teams"),
 U,
 f("held (company statement; trust center not read)","https://klarent.ai/trust/","unknown",conf="medium",quote="ISO 27001 certified and SOC 2 compliant"),
 f("EUR 7.13M seed led by Mosaic Ventures","https://dealroom.co/news/161121-zurichs-klarent-raises-7-13m-to-scale-agentic-software-testing/","2026-10-09"),
 f("Senior Account Executive UK; Senior Account Executive US; Go-To-Market Intern; others (9 listed)","https://klarent.ai/careers/","unknown"),
 "Enterprise buyers and the certificate is stated: a disqualifier. Outside the German speaking first region priority (Zurich is German speaking).")
add("C-008","delta-labs.ch","Delta Labs","Switzerland","Zurich",
 f("Customer behaviour simulation platform (Elaiia)","https://www.delta-labs.ch/","2026-12-10",quote="Simulate any customer decision before you make it"),
 f("yes","https://www.delta-labs.ch/","2026-12-10",quote="Built for enterprise; testimonials Triumph, Fleurop-Interflora"),
 U,
 f("unknown (program built on the standard; status on request)","https://www.delta-labs.ch/security","2026-12-10",status="incomplete",conf="medium",quote="built on the ISO/IEC 27001 standard ... certification and audit status are available on request"),
 f("EUR 4.4M seed led by Cusp Capital","https://vestbee.com/blog/articles/delta-labs-raises-4-4-m","2026-03-31"),
 f("no security, sales or compliance role seen; careers page not read","https://www.delta-labs.ch/about","2026-12-10",status="incomplete",conf="low"),
 "Enterprise buyers, German speaking market, and its own page says it builds on the standard but does not state a certificate: the closest match to the trigger situation. Status unknown, never uncertified.")
add("C-009","valuemize.io","Valuemize","Switzerland","Zurich",
 f("Product lifecycle costing platform for industrial companies","https://valuemize.io/","unknown",quote="product lifecycle costing platform"),
 f("yes","https://valuemize.io/","unknown",conf="low",quote="Built for and with the Manufacturing industry; logo strip"),
 f("10 or more","https://valuemize.io/en/about","unknown",conf="low",quote="Our international team of 10+ experts"),
 f("unknown (only data centres are ISO 27001)","https://valuemize.io/","unknown",status="incomplete",conf="medium",quote="We only work with EU data centers that comply with ISO 27001"),
 f("seven-figure pre-seed","https://thesaasnews.com/news/valuemize-raises-seven-figure-pre-seed","2026-07-28"),
 f("careers on an external page, not read","https://valuemize.io/","unknown",status="incomplete",conf="low"),
 "Small team and manufacturing buyers match the profile. The ISO wording refers to hosting, not the company, so the certificate status is unknown. Strong candidate.")
add("C-010","pretix.eu","pretix","Germany","unknown",
 f("Ticketing software for events","https://pretix.eu/","unknown",quote="Ticketing software that cares about your event"),
 f("partial","https://pretix.eu/","unknown",conf="low",quote="Over 3,000 customers; logo strip including Messe Berlin"),
 U,
 f("held (certificate download offered; PDF not opened)","https://docs.pretix.eu/de/trust/security/isms/","2026-12-11",conf="medium",quote="Our compliance with the ISO 27001 standard is validated through yearly internal and external audits"),
 U,
 f("not read","https://pretix.eu/","unknown",status="incomplete",conf="low"),
 "Known disqualifier case: states an ISO 27001 compliant management system with a downloadable certificate. Used to test that the disqualifier rule fires.")
VER={"Atira":"company_claim_not_independently_verified","Atmen":"company_claim_not_independently_verified","Klarent":"company_claim_not_independently_verified",
 "Kickscale":"trust_centre_listing_certificate_not_inspected","pretix":"certificate_download_offered_not_inspected"}
for r in R:
    r["certificate_status"]["verification_status"]=VER.get(r["name"],"not_applicable_status_unknown")
with open(os.path.join(HERE,"records.jsonl"),"w") as fh:
    for r in R: fh.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(R),"records")
