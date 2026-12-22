import html
e=html.escape
# Each item: (text, label, source with ledger ids). Labels: claim = company or vendor said it, buyer = a buyer or user account (company fit often unknown),
# practitioner = consultant or adviser with a commercial interest, observed = fact seen on a dated public page, inference = reasoning from sources,
# hypothesis = idea with no evidence. Order of pains = judgment, most important first; gains are unranked.
S=[
dict(k="A",name="Certificate missing: enterprise deal waits",
who="Sells to enterprise buyers and does not yet hold the certificate. The certificate means the one the buyer asks for (ISO 27001 in most saved stories; some requests concern TISAX). Excludes: already certified, no enterprise buyers, has a NIS2 or DORA duty. Rahul's pilot filter for the later list is small and German-speaking, but size and language are unproven descriptors, not part of the boundary.",
ev="The situation tested first, not selected by evidence. Rahul's pilot filter for the later list is small and German-speaking. Hypothesis (grade E1, weak). The link between a missing certificate and a waiting deal rests only on vendor-picked stories (27 of 37 stated triggers name a buyer request; 27 of all 54 accounts, about half, on the harsher count; three vendors pooled, size and language not checked; L01, L02). Two other pains have buyer accounts at E2 (L05a, L06a), about the category, not this segment. Also: consultants say the work remains (L05b), interested sources publish and compare prices (L06b, L06c), and no public Secfix price was found, though retrieval failed in two tools (L07). The research's own challenge favours regulated and mid-market buyers over the cheapest small buyer (L13).",
jobs=[("Get the certificate the buyer asks for (usually ISO 27001)","claim","profile 1; L02, L16"),("Pass without a dedicated compliance team","buyer","six G2 entries; company fit unknown; L17")],
pains=[("A deal waits because the certificate is missing. Closest to revenue.","claim","customer stories; L02"),
("Evidence, policies and reviews still take staff or expert time, even with software. Buyers describe it in two Reddit threads, about the category not Secfix. One of the two best-supported pains (with the price pain, L06a).","buyer","L05a (buyers, E2 limited)"),
("Doing it alone used to take 12 to 18 months, by the company's account.","claim","company page, 'used to take'; L03"),
("Buyers report high cost or price concerns: one 17-person company reports about 33 thousand dollars a year all in, one calls a platform too expensive, one under-30-person buyer chose ComplyJet after a high Vanta quote and a rising Sprinto price. About the category, not Secfix.","buyer","L06a (three buyer accounts, E2 limited)"),
("Onboarding takes effort. Minor.","buyer","small G2 sample, dated, company fit unknown; L09")],
gains=[("Certification enables enterprise sales","claim","customer stories; L16"),("An expert does or guides the work","buyer","six G2 entries; company fit unknown; L08"),("Certificate in weeks, not months (fastest claimed four weeks)","claim","company; L04")],
vp="Unvalidated hypothesis: guided certification support may help a small company answer an enterprise buyer's security requirement. No segment fit or willingness to pay has been established.",
magnet="Hypothesis to test: a buyer-request reply kit that helps a company interpret a security or certification request and prepare a human-reviewed response. Not built. No demand evidence. Not a Secfix recommendation.",
micro="Proposed free clause-decoder concept. Not built. Signup, storage, privacy and security behaviour are undefined and untested.",
tag="Assumption. Risks to resolve before a test: wrong framework interpretation, confidential buyer text, data retention, access control, human review."),
dict(k="B",name="Certificate held: security reviews may stall deals (unproven situation)",
who="Sells to enterprise buyers and already holds the certificate. The certificate means the one the buyer asks for (ISO 27001 in most saved stories; some requests concern TISAX). Excludes: no certificate yet, no enterprise buyers, has a NIS2 or DORA duty. Company size is not part of the boundary: nothing ties this pain to size.",
ev="Unproven (grade E1, weak). Secfix positioning describes security reviews as friction (L10a). One customer story reports less questionnaire time (L10b, company-published, 201 to 500 staff). Company-type link: no source. Not shown: that reviews stalled a deal, the revenue effect, or any company size.",
jobs=[("Answer customer security reviews without stalling deals","claim","mid-market page; L11"),("Prepare for ongoing audits and repeat certification cycles","buyer","M line 66; six G2 entries; company fit unknown; L15")],
pains=[("Secfix positions security reviews and questionnaires as friction. Not shown: that reviews stalled a deal, the revenue effect, or a company type.","claim","mid-market page; L10a")],
gains=[("Less questionnaire time (over 50 percent in one story)","claim","one company-published story (Brand Leadership Management, 201 to 500 staff); L10b")],
vp="Not written for this segment. Needs proof that the situation exists before any claim.",
magnet="Idea only: a method for building a reusable answer library from the certificate evidence a company already holds. Not built.",
micro="None yet.",
tag="Assumption. No demand evidence."),
dict(k="C",name="Regulated overlap audience: suppliers fitting A or B (parked)",
who="Companies with a legal duty (NIS2 or DORA) that also fit A or B. Under Rahul's overlap rule they leave both and become their own segment, parked until a real source appears. Banks and energy firms with their own duties are parked separately, not merged here: their duties, buying process and in-house ability may differ a lot from small suppliers.",
ev="Parked, as is the separate banks and energy firms audience: no source says buyers purchase for this reason, no sign of spending (L12). The research challenge points here (L13), so it deserves real investigation, not dismissal.",
jobs=[],pains=[],gains=[],vp="None. No evidence.",magnet="None.",micro="None.",tag="Left empty on purpose.")]
import re
def lk(s):
    return re.sub(r'\b(L\d{2}[abc]?)\b',lambda m:f'<a href="../01-understand/evidence-ledger.md">{m.group(1)}</a>',e(s))
def li(i):
    t,l,s=i; return f'<li>{e(t)} <span class="lb {l}">{ {"claim":"company claim","buyer":"buyer account","practitioner":"interested practitioner","observed":"public observation","inference":"inference","hypothesis":"hypothesis","assumption":"assumption"}[l]}</span> <small>{lk(s)}</small></li>'
def ul(l): return "<ul>"+"".join(li(i) for i in l)+"</ul>" if l else "<p><i>None</i></p>"
def pl(l): return "<ol>"+"".join(li(i) for i in l)+"</ol>" if l else "<p><i>None</i></p>"
def card(s):
    return f'''<div class="card"><div class="badge">Segment {s['k']}</div><h3>{e(s['name'])}</h3><p class="who">{e(s['who'])}</p><p class="ev">Evidence: {lk(s['ev'])}</p>
<div class="cols"><div><h4>Jobs</h4>{ul(s['jobs'])}</div><div><h4>Pains, judged most important first</h4>{pl(s['pains'])}</div><div><h4>Gains (unranked, impact unknown)</h4>{ul(s['gains'])}</div></div>
<div class="mg"><h4>Parked offer ideas, not approved</h4><p><b>Value proposition:</b> {e(s['vp'])}</p><p><b>Lead magnet:</b> {e(s['magnet'])}</p><p><b>Free tool:</b> {e(s['micro'])}</p><p class="tag">{e(s['tag'])}</p></div></div>'''
def flow(s):
    b=lambda t,c,x: f'<div class="box {c}"><b>{t}</b>{x}</div>'
    return f'<div class="row">{b("Segment "+s["k"],"seg",e(s["name"])+"<br><small>"+e(s["who"])+"</small><br><small>"+lk(s["ev"])+"</small>")}<span class="arr">→</span>{b("Jobs","seg",ul(s["jobs"]))}<span class="arr">→</span>{b("Pains, judged most important first","pain",pl(s["pains"]))}<span class="arr">→</span>{b("Gains (unranked)","vpb",ul(s["gains"]))}<span class="arr">→</span>{b("Parked offer ideas, not approved","lm","<b>Value proposition:</b> "+e(s["vp"])+"<br><b>Lead magnet:</b> "+e(s["magnet"])+"<br><b>Free tool:</b> "+e(s["micro"])+"<br><small>"+e(s["tag"])+"</small>")}</div>'
def tr(label,key,kind=None):
    f=(lambda s: ul(s[key])) if kind=="ul" else (lambda s: pl(s[key])) if kind=="ol" else (lambda s: lk(s[key])) if kind=="lk" else (lambda s: e(s[key]))
    return f"<tr><th>{label}</th>"+"".join("<td>"+f(s)+"</td>" for s in S)+"</tr>"
table="<table><tr><th></th>"+"".join(f"<th>{e(s['k']+': '+s['name'])}</th>" for s in S)+"</tr>"+tr("Who","who")+tr("Evidence","ev","lk")+tr("Jobs","jobs","ul")+tr("Pains, judged most important first","pains","ol")+tr("Gains (unranked, impact unknown)","gains","ul")+tr("Parked: value proposition (not approved)","vp")+tr("Parked: lead magnet (not approved)","magnet")+tr("Parked: free tool (not approved)","micro")+tr("Risks and limits","tag")+"</table>"
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Secfix customer segmentation, pilot run v2 (internal test)</title><meta name="claude:search" content="Customer segmentation page with three layouts: a flow chart, a comparison table and cards. Shows customer segments, jobs, pains ordered by importance, gains, value propositions and lead magnets for a compliance software company, each evidence line tagged by source type. Tabs switch the layout."><style>
body{{font:15px/1.45 system-ui,sans-serif;margin:0;background:#faf8f3;color:#1d1d1b}}header{{padding:20px 28px}}h1{{margin:0 0 4px;font-size:22px}}.sub{{color:#555;margin:0}}
nav{{padding:0 28px;display:flex;gap:8px}}nav button{{border:1px solid #1d1d1b;background:#fff;padding:8px 14px;border-radius:6px;cursor:pointer;font:inherit}}nav button.on{{background:#1d1d1b;color:#fff}}
main{{padding:20px 28px}}.v{{display:none}}.v.on{{display:block}}ul,ol{{margin:4px 0;padding-left:20px}}li{{margin-bottom:4px}}h4{{margin:10px 0 2px;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:#666}}small{{color:#777}}
.lb{{font-size:11px;border-radius:4px;padding:0 5px;white-space:nowrap}}.claim{{background:#fde2c8}}.inference{{background:#dde3f5}}.assumption{{background:#eee}}.buyer{{background:#d4ecd0}}.practitioner{{background:#e8e0f5}}.observed{{background:#d9eef2}}.hypothesis{{background:#fbe0ef}}
.row{{display:flex;align-items:stretch;gap:8px;margin-bottom:16px;flex-wrap:wrap}}.arr{{align-self:center;font-size:24px}}.box{{flex:1;min-width:220px;border:2px solid #1d1d1b;border-radius:10px;padding:10px;background:#fff;font-size:13.5px}}.box b{{display:block;margin-bottom:4px}}
.seg{{background:#e8f0ff}}.pain{{background:#ffe9e4}}.vpb{{background:#e9f7e6}}.lm{{background:#fff4cf}}
table{{border-collapse:collapse;width:100%;background:#fff}}th,td{{border:1px solid #ccc;padding:8px;vertical-align:top;text-align:left;font-size:13.5px}}th{{background:#f0ece2}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:16px}}.card{{background:#fff;border:2px solid #1d1d1b;border-radius:12px;padding:14px}}.card h3{{margin:4px 0}}.badge{{display:inline-block;background:#1d1d1b;color:#fff;border-radius:4px;padding:1px 8px;font-size:12px}}
.who,.ev{{margin:2px 0;font-size:13px;color:#444}}.cols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px;font-size:13px}}.vp{{background:#e9f7e6;border-radius:8px;padding:8px;margin-top:8px}}.mg{{background:#fff4cf;border-radius:8px;padding:8px;margin-top:8px}}.tag{{font-size:12px;color:#7a5b00}}
.note{{background:#fff4cf;border:1px solid #d6b84a;padding:8px 12px;border-radius:8px;margin:0 28px 12px;font-size:13px}}
</style></head><body><header><h1>Secfix customer segmentation and value proposition (v2, after audit)</h1><p class="sub">Pilot run, internal test. Built only from saved public research. Not Secfix data, nothing sent. Not ready for founders or hiring managers.</p></header>
<div class="note"><b>Status:</b> segment step run, stopped at its gate. Nothing is selected because no unit has E2 or better on job, pain, gain and relationship. A is the situation tested first, B is an unproven situation, and the regulated overlap audience is parked. A and B are exclusive by certificate status. This is a method-only dry run and phase 1 approval is still open. Lists, phase 3 and phase 4 have not run. Pains are listed by importance, not equal counts. Revenue impact cannot be ranked: win rates and loss reasons are unknown, so the order is judgment from the evidence. Tags: <span class="lb claim">company claim</span> <span class="lb buyer">buyer account</span> <span class="lb practitioner">interested practitioner</span> <span class="lb observed">public observation</span> <span class="lb inference">inference</span> <span class="lb assumption">assumption</span> <span class="lb hypothesis">hypothesis</span>. IDs such as L02 link to the evidence ledger. Grades are Rahul\'s scale: E1 weak (one indirect or vendor source), E2 limited (several sources, limited independence), E3 corroborated (two independent origins), E4 direct. Pains are ordered by judgment (closest to revenue, then best supported, then compounding, minor last); the order is not measured. Value propositions, lead magnets and free tools are hypotheses, not evidence. Flow, table and cards show the same fields. Gains are unranked.</div>
<nav><button class="on" data-v="1">1 Flow</button><button data-v="2">2 Table</button><button data-v="3">3 Cards</button></nav><main>
<div class="v on" id="v1">{"".join(flow(s) for s in S)}</div><div class="v" id="v2">{table}</div><div class="v" id="v3"><div class="cards">{"".join(card(s) for s in S)}</div></div></main>
<script>document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('nav button,.v').forEach(x=>x.classList.remove('on'));b.classList.add('on');document.getElementById('v'+b.dataset.v).classList.add('on')}})</script></body></html>'''
from pathlib import Path
Path(__file__).resolve().with_name("index.html").write_text(page,encoding="utf-8")
