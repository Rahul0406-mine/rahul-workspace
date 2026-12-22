S=[
dict(k="A",name="Small company blocked by a missing certificate",who="Under about 50 staff, German-speaking software or service company selling to larger firms",ev="Provisional Category 1, evidence insufficient: every part is vendor-sourced (E1, floor is E2). 27 of 37 published accounts name a buyer request",
jobs=["Get ISO 27001 so an enterprise deal can close","Pass without a compliance team","Stay ready for the next audit"],
pains=["A deal waits for the certificate","Doing it alone takes 12 to 18 months (company claim)","Evidence and policies still eat staff time"],
gains=["The blocked deal closes","An expert guides the work","Certificate in weeks, not months (company claim)"],
vp="Platform plus experts that get a small team certified without a compliance hire, so the waiting deal can close.",
magnet="Will your next enterprise buyer ask for a certificate? Five-question self-check, then a plain map from buyer requests to ISO 27001, SOC 2 and TISAX.",
micro="Free buyer-request decoder: paste the security clause from a customer email, get which certificate it means and the rough steps.",
tag="Assumption: both are ideas, not built, no demand observed"),
dict(k="B",name="Mid-sized company whose deals stall on security reviews",who="About 50 to 500 staff, already selling to enterprises, questionnaires pile up",ev="Provisional, evidence insufficient: size link to the pain has no source (E0)",
jobs=["Answer customer security reviews fast","Keep several certificates current","Show proof before the buyer asks"],
pains=["Questionnaires stall deals","Review work lands on one security or sales person","Renewal cost is hard to forecast, no public price"],
gains=["Over 50 percent less questionnaire time (company-published story)","One source of proof for every buyer","Clear scope and renewal cost"],
vp="One place for evidence and answers, so security reviews stop slowing the sales cycle.",
magnet="Effort worksheet: who does which hours on each route (software, consultant, in-house), with hours marked as estimates.",
micro="Free questionnaire time estimator: enter questionnaires per quarter and people involved, get hours lost. Estimates, labelled.",
tag="Assumption: ideas only"),
dict(k="C",name="Regulated firms needing NIS2 or DORA proof",who="Banks, energy, suppliers to them",ev="PARKED: no action evidence, no pain source. Review after a real source appears",
jobs=["Show regulator-ready controls","Prove supplier security to regulated customers","Track new rules"],
pains=["Pain unknown, not evidenced","Deadlines (to check)","Unknown buyer"],
gains=["Unknown","Unknown","Unknown"],
vp="Not written. Needs evidence before any claim.",
magnet="None yet. Would be a rule applicability checklist, only after a source proves the pain.",
micro="None yet.",
tag="Shown on purpose: this is where the pilot has no evidence")]
import html
e=html.escape
def ul(l): return "<ul>"+"".join(f"<li>{e(x)}</li>" for x in l)+"</ul>"
def card(s):
    return f'''<div class="card c{s['k']}"><div class="badge">Segment {s['k']}</div><h3>{e(s['name'])}</h3><p class="who">{e(s['who'])}</p><p class="ev">Evidence: {e(s['ev'])}</p>
<div class="cols"><div><h4>Jobs</h4>{ul(s['jobs'])}</div><div><h4>Pains</h4>{ul(s['pains'])}</div><div><h4>Gains</h4>{ul(s['gains'])}</div></div>
<div class="vp"><h4>Value proposition</h4>{e(s['vp'])}</div><div class="mg"><h4>Lead magnet</h4>{e(s['magnet'])}<h4>Microservice</h4>{e(s['micro'])}<p class="tag">{e(s['tag'])}</p></div></div>'''
def flow(s):
    b=lambda t,c,x: f'<div class="box {c}"><b>{t}</b>{x}</div>'
    return f'''<div class="row">{b("Segment "+s['k'],"seg",e(s['name']))}<span class="arr">→</span>{b("Pains","pain",ul(s['pains']))}<span class="arr">→</span>{b("Value proposition","vpb",e(s['vp']))}<span class="arr">→</span>{b("Lead magnet","lm",e(s['magnet'])+"<br><i>Microservice: "+e(s['micro'])+"</i>")}</div>'''
def tr(label,key,lst=False):
    return f"<tr><th>{label}</th>"+"".join("<td>"+(ul(s[key]) if lst else e(s[key]))+"</td>" for s in S)+"</tr>"
table="<table><tr><th></th>"+"".join(f"<th>{e(s['k']+': '+s['name'])}</th>" for s in S)+"</tr>"+tr("Who","who")+tr("Evidence","ev")+tr("Jobs","jobs",1)+tr("Pains","pains",1)+tr("Gains","gains",1)+tr("Value proposition","vp")+tr("Lead magnet","magnet")+tr("Microservice","micro")+"</table>"
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Secfix customer segmentation, pilot run (internal test)</title><style>
body{{font:15px/1.45 system-ui,sans-serif;margin:0;background:#faf8f3;color:#1d1d1b}}header{{padding:20px 28px}}h1{{margin:0 0 4px;font-size:22px}}.sub{{color:#555;margin:0}}
nav{{padding:0 28px;display:flex;gap:8px}}nav button{{border:1px solid #1d1d1b;background:#fff;padding:8px 14px;border-radius:6px;cursor:pointer;font:inherit}}nav button.on{{background:#1d1d1b;color:#fff}}
main{{padding:20px 28px}}.v{{display:none}}.v.on{{display:block}}ul{{margin:4px 0;padding-left:18px}}h4{{margin:10px 0 2px;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:#666}}
.row{{display:flex;align-items:stretch;gap:8px;margin-bottom:16px;flex-wrap:wrap}}.arr{{align-self:center;font-size:24px}}.box{{flex:1;min-width:200px;border:2px solid #1d1d1b;border-radius:10px;padding:10px;background:#fff;font-size:13.5px}}.box b{{display:block;margin-bottom:4px}}
.seg{{background:#e8f0ff}}.pain{{background:#ffe9e4}}.vpb{{background:#e9f7e6}}.lm{{background:#fff4cf}}
table{{border-collapse:collapse;width:100%;background:#fff}}th,td{{border:1px solid #ccc;padding:8px;vertical-align:top;text-align:left;font-size:13.5px}}th{{background:#f0ece2}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px}}.card{{background:#fff;border:2px solid #1d1d1b;border-radius:12px;padding:14px}}.card h3{{margin:4px 0}}.badge{{display:inline-block;background:#1d1d1b;color:#fff;border-radius:4px;padding:1px 8px;font-size:12px}}
.who,.ev{{margin:2px 0;font-size:13px;color:#444}}.cols{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;font-size:13px}}.vp{{background:#e9f7e6;border-radius:8px;padding:8px;margin-top:8px}}.mg{{background:#fff4cf;border-radius:8px;padding:8px;margin-top:8px}}.tag{{font-size:12px;color:#7a5b00}}
.note{{background:#fff4cf;border:1px solid #d6b84a;padding:8px 12px;border-radius:8px;margin:0 28px 12px;font-size:13px}}
</style></head><body><header><h1>Secfix customer segmentation and value proposition</h1><p class="sub">Pilot run, internal test. Built only from saved public research. Not Secfix data, nothing sent.</p></header>
<div class="note">Pipeline status: phase 1 done, phase 2 segment step run and stopped at its gate. No unit reaches the evidence floor (E2), so segments A and B are provisional and C is parked. Lists, phase 3 and phase 4 have not run. Every offer is an assumption. Same content in all three views, only the layout changes.</div>
<nav><button class="on" data-v="1">1 Flow</button><button data-v="2">2 Table</button><button data-v="3">3 Cards</button></nav><main>
<div class="v on" id="v1">{"".join(flow(s) for s in S)}</div><div class="v" id="v2">{table}</div><div class="v" id="v3"><div class="cards">{"".join(card(s) for s in S)}</div></div></main>
<script>document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('nav button,.v').forEach(x=>x.classList.remove('on'));b.classList.add('on');document.getElementById('v'+b.dataset.v).classList.add('on')}})</script></body></html>'''
open("index.html","w").write(page)
