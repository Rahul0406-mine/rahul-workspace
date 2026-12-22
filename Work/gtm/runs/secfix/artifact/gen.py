import html
e=html.escape
# Each item: (text, label, source with ledger ids). Labels: claim = company or vendor said it, buyer = a buyer or user account (company fit often unknown),
# practitioner = consultant or adviser with a commercial interest, observed = fact seen on a dated public page, inference = reasoning from sources,
# hypothesis = idea with no evidence. Order of pains = judgment, most important first; gains are unranked.
S=[
dict(k="A",name="Small company blocked by a missing certificate",
who="Under about 50 staff, German-speaking software or service company selling to larger firms, no certificate yet. Excludes: already certified, no enterprise customers, outside Europe.",
ev="Pilot scope chosen by Rahul (small, German-speaking first), not selected by evidence. Hypothesis: the only support is vendor-picked stories (27 of 37 name a buyer request, three vendors pooled, size and language not checked; L01). The research's own challenge favours regulated and mid-market buyers over the cheapest small buyer (L13).",
jobs=[("Get ISO 27001 so an enterprise deal can close","claim","profile 1; L02"),("Pass without a dedicated compliance team","buyer","six G2 entries; company fit unknown; L08"),("Stay ready for the next audit, after certification","buyer","profile 4; six readable G2 entries; company fit unknown")],
pains=[("A deal waits because the certificate is missing. Closest to revenue.","claim","CEO quote, customer stories; L02"),
("Evidence, policies and reviews still take staff or expert time, even with software. Best-supported, but weak: one Reddit thread counts once, one source is a consultant.","practitioner","Reddit threads, consultant post; L05"),
("Doing it alone takes 12 to 18 months. Compounds with the two above: longer wait, stretched staff.","claim","company page, 'used to take'; L03"),
("Some category buyers and advisers describe price and renewal cost as concerns. No public Secfix list price was recorded in the inspected pages. Does not show buyers find Secfix pricing unclear.","buyer","L06 (mixed sources, one buyer under 30 staff chose a cheaper rival), L07 (public observation)"),
("Onboarding takes effort. Minor.","buyer","small G2 sample, dated, company fit unknown; L09")],
gains=[("The blocked deal closes","claim","customer stories; L02"),("An expert does or guides the work","buyer","six G2 entries; company fit unknown; L08"),("Certificate in weeks, not months (fastest claimed four weeks)","claim","company; L04")],
vp="Unvalidated hypothesis: guided certification support may help a small company answer an enterprise buyer's security requirement. No segment fit or willingness to pay has been established.",
magnet="Hypothesis to test: a buyer-request reply kit that helps a company interpret a security or certification request and prepare a human-reviewed response. Not built. No demand evidence. Not a Secfix recommendation.",
micro="Proposed free clause-decoder concept. Not built. Signup, storage, privacy and security behaviour are undefined and untested.",
tag="Assumption. Risks to resolve before a test: wrong framework interpretation, confidential buyer text, data retention, access control, human review."),
dict(k="B",name="Mid-sized firms whose deals stall on security reviews (unproven situation)",
who="Possibly about 50 to 500 staff, already certified, selling to enterprises. The size is a guess: nothing ties this pain to company size, so this may be a situation, not a size.",
ev="Unproven. Secfix positioning describes security reviews as friction (L10a). One customer story reports less questionnaire time (L10b). Size link: no source. Not shown: that reviews stalled a deal, the revenue effect, or any company size.",
jobs=[("Answer customer security reviews without stalling deals","claim","mid-market page, stories; L11"),("Keep certificates current, once certified","buyer","profile 4; six readable G2 entries; company fit unknown")],
pains=[("Secfix positions security reviews and questionnaires as friction. One customer story reports less questionnaire time. Not shown: that reviews stalled a deal, the revenue effect, or a company size.","claim","mid-market page; stories (Aumico, Converve); L10a, L10b"),
("Evidence and review work still takes staff time","practitioner","category finding, not Secfix only; L05")],
gains=[("Less questionnaire time (over 50 percent in one story)","claim","one company-published story; customer size unknown; L10b")],
vp="Not written for this segment. Needs proof that the situation exists at this size before any claim.",
magnet="Idea only: a method for building a reusable answer library from the certificate evidence a company already holds. Not built.",
micro="None yet.",
tag="Assumption. Replaces a worksheet and a time estimator that the audit rejected."),
dict(k="C",name="Regulated firms needing NIS2 or DORA proof (parked)",
who="Banks, energy and their suppliers. Small regulated suppliers fit A as well, so they are unclassified, also parked. Banks, energy firms and small suppliers may differ a lot in duties, buying process and in-house ability.",
ev="Parked: no source says buyers purchase for this reason, no sign of spending (L12). The research challenge points here (L13), so it deserves real investigation, not dismissal.",
jobs=[],pains=[],gains=[],vp="None. No evidence.",magnet="None.",micro="None.",tag="Left empty on purpose.")]
def li(i):
    t,l,s=i; return f'<li>{e(t)} <span class="lb {l}">{ {"claim":"company claim","buyer":"buyer account","practitioner":"interested practitioner","observed":"public observation","inference":"inference","hypothesis":"hypothesis","assumption":"assumption"}[l]}</span> <small>{e(s)}</small></li>'
def ul(l): return "<ul>"+"".join(li(i) for i in l)+"</ul>" if l else "<p><i>None</i></p>"
def pl(l): return "<ol>"+"".join(li(i) for i in l)+"</ol>" if l else "<p><i>None</i></p>"
def card(s):
    return f'''<div class="card"><div class="badge">Segment {s['k']}</div><h3>{e(s['name'])}</h3><p class="who">{e(s['who'])}</p><p class="ev">Evidence: {e(s['ev'])}</p>
<div class="cols"><div><h4>Jobs</h4>{ul(s['jobs'])}</div><div><h4>Pains, most important first</h4>{pl(s['pains'])}</div><div><h4>Gains (unranked, impact unknown)</h4>{ul(s['gains'])}</div></div>
<div class="vp"><h4>Value proposition</h4>{e(s['vp'])}</div><div class="mg"><h4>Lead magnet</h4>{e(s['magnet'])}<h4>Free tool</h4>{e(s['micro'])}<p class="tag">{e(s['tag'])}</p></div></div>'''
def flow(s):
    b=lambda t,c,x: f'<div class="box {c}"><b>{t}</b>{x}</div>'
    return f'<div class="row">{b("Segment "+s["k"],"seg",e(s["name"])+"<br><small>"+e(s["ev"])+"</small>")}<span class="arr">→</span>{b("Jobs","seg",ul(s["jobs"]))}<span class="arr">→</span>{b("Pains, most important first","pain",pl(s["pains"]))}<span class="arr">→</span>{b("Gains (unranked)","vpb",ul(s["gains"]))}<span class="arr">→</span>{b("Value proposition","vpb",e(s["vp"]))}<span class="arr">→</span>{b("Lead magnet and free tool","lm",e(s["magnet"])+"<br><i>Free tool: "+e(s["micro"])+"</i><br><small>"+e(s["tag"])+"</small>")}</div>'
def tr(label,key,kind=None):
    f=(lambda s: ul(s[key])) if kind=="ul" else (lambda s: pl(s[key])) if kind=="ol" else (lambda s: e(s[key]))
    return f"<tr><th>{label}</th>"+"".join("<td>"+f(s)+"</td>" for s in S)+"</tr>"
table="<table><tr><th></th>"+"".join(f"<th>{e(s['k']+': '+s['name'])}</th>" for s in S)+"</tr>"+tr("Who","who")+tr("Evidence","ev")+tr("Jobs","jobs","ul")+tr("Pains, most important first","pains","ol")+tr("Gains (unranked, impact unknown)","gains","ul")+tr("Value proposition","vp")+tr("Lead magnet","magnet")+tr("Free tool","micro")+tr("Risks and limits","tag")+"</table>"
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Secfix customer segmentation, pilot run v2 (internal test)</title><meta name="claude:search" content="Customer segmentation page with three layouts: a flow chart, a comparison table and cards. Shows customer segments, jobs, pains ordered by importance, gains, value propositions and lead magnets for a compliance software company, each evidence line tagged by source type. Tabs switch the layout."><style>
body{{font:15px/1.45 system-ui,sans-serif;margin:0;background:#faf8f3;color:#1d1d1b}}header{{padding:20px 28px}}h1{{margin:0 0 4px;font-size:22px}}.sub{{color:#555;margin:0}}
nav{{padding:0 28px;display:flex;gap:8px}}nav button{{border:1px solid #1d1d1b;background:#fff;padding:8px 14px;border-radius:6px;cursor:pointer;font:inherit}}nav button.on{{background:#1d1d1b;color:#fff}}
main{{padding:20px 28px}}.v{{display:none}}.v.on{{display:block}}ul,ol{{margin:4px 0;padding-left:20px}}li{{margin-bottom:4px}}h4{{margin:10px 0 2px;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:#666}}small{{color:#777}}
.lb{{font-size:11px;border-radius:4px;padding:0 5px;white-space:nowrap}}.claim{{background:#fde2c8}}.independent{{background:#d4ecd0}}.inference{{background:#dde3f5}}.assumption{{background:#eee}}.buyer{{background:#d4ecd0}}.practitioner{{background:#e8e0f5}}.observed{{background:#d9eef2}}.hypothesis{{background:#fbe0ef}}
.row{{display:flex;align-items:stretch;gap:8px;margin-bottom:16px;flex-wrap:wrap}}.arr{{align-self:center;font-size:24px}}.box{{flex:1;min-width:220px;border:2px solid #1d1d1b;border-radius:10px;padding:10px;background:#fff;font-size:13.5px}}.box b{{display:block;margin-bottom:4px}}
.seg{{background:#e8f0ff}}.pain{{background:#ffe9e4}}.vpb{{background:#e9f7e6}}.lm{{background:#fff4cf}}
table{{border-collapse:collapse;width:100%;background:#fff}}th,td{{border:1px solid #ccc;padding:8px;vertical-align:top;text-align:left;font-size:13.5px}}th{{background:#f0ece2}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:16px}}.card{{background:#fff;border:2px solid #1d1d1b;border-radius:12px;padding:14px}}.card h3{{margin:4px 0}}.badge{{display:inline-block;background:#1d1d1b;color:#fff;border-radius:4px;padding:1px 8px;font-size:12px}}
.who,.ev{{margin:2px 0;font-size:13px;color:#444}}.cols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px;font-size:13px}}.vp{{background:#e9f7e6;border-radius:8px;padding:8px;margin-top:8px}}.mg{{background:#fff4cf;border-radius:8px;padding:8px;margin-top:8px}}.tag{{font-size:12px;color:#7a5b00}}
.note{{background:#fff4cf;border:1px solid #d6b84a;padding:8px 12px;border-radius:8px;margin:0 28px 12px;font-size:13px}}
</style></head><body><header><h1>Secfix customer segmentation and value proposition (v2, after audit)</h1><p class="sub">Pilot run, internal test. Built only from saved public research. Not Secfix data, nothing sent. Not ready for founders or hiring managers.</p></header>
<div class="note"><b>Status:</b> segment step run, stopped at its gate. No segment has two independent sources yet, so nothing is selected: A is the pilot scope Rahul chose, B is an unproven situation, C is parked, and the groups overlap. This is a method-only dry run, phase 1 approval is still open. Lists, phase 3 and phase 4 have not run. Pains are listed by importance, not equal counts. Revenue impact cannot be ranked: win rates and loss reasons are unknown, so the order is judgment from the evidence. Tags: <span class="lb claim">company claim</span> <span class="lb buyer">buyer account</span> <span class="lb practitioner">interested practitioner</span> <span class="lb observed">public observation</span> <span class="lb inference">inference</span> <span class="lb assumption">assumption</span> <span class="lb hypothesis">hypothesis</span>. IDs such as L02 point to rows in the evidence ledger. Value propositions, lead magnets and free tools are hypotheses, not evidence. Flow, table and cards show the same fields. Gains are unranked.</div>
<nav><button class="on" data-v="1">1 Flow</button><button data-v="2">2 Table</button><button data-v="3">3 Cards</button></nav><main>
<div class="v on" id="v1">{"".join(flow(s) for s in S)}</div><div class="v" id="v2">{table}</div><div class="v" id="v3"><div class="cards">{"".join(card(s) for s in S)}</div></div></main>
<script>document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('nav button,.v').forEach(x=>x.classList.remove('on'));b.classList.add('on');document.getElementById('v'+b.dataset.v).classList.add('on')}})</script></body></html>'''
from pathlib import Path
Path(__file__).resolve().with_name("index.html").write_text(page,encoding="utf-8")
