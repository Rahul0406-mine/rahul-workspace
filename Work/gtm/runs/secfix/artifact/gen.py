import html
e=html.escape
# Each item: (text, label, source). Labels: claim = company or vendor said it, independent = a non-vendor source,
# inference = Claude's reasoning from sources, assumption = no source. Order = importance, most important first.
S=[
dict(k="A",name="Small company blocked by a missing certificate",
who="Under about 50 staff, German-speaking software or service company selling to larger firms, no certificate yet. Excludes: already certified, no enterprise customers, outside Europe.",
ev="Lead segment because Rahul chose small and German first. Provisional: the only support is vendor stories (27 of 37 name a buyer request, three vendors pooled, size and language not checked). The research's own challenge favours regulated and mid-market buyers over the cheapest small buyer.",
jobs=[("Get ISO 27001 so an enterprise deal can close","claim","profile 1"),("Pass without a dedicated compliance team","independent","six G2 entries"),("Stay ready for the next audit, after certification","claim","profile 4")],
pains=[("A deal waits because the certificate is missing. Closest to revenue.","claim","CEO quote, customer stories"),
("Evidence, policies and reviews still take staff or expert time, even with software. Best independent evidence.","independent","Reddit threads, consultant post"),
("Doing it alone takes 12 to 18 months. Compounds with the two above: longer wait, stretched staff.","claim","company page, 'used to take'"),
("Price and renewal cost are hard to forecast, Secfix publishes none. Could weaken the decision to buy.","independent","buyer under 30 staff chose a rival after price and sales problems"),
("Onboarding takes effort. Minor.","independent","small G2 sample, dated")],
gains=[("The blocked deal closes","claim","customer stories"),("An expert does or guides the work","independent","six G2 entries"),("Certificate in weeks, not months (fastest claimed four weeks)","claim","company")],
vp="A guided route to the certificate with experts, so a small team can show a buyer proof without hiring for compliance. (Draft, assumption.)",
magnet="Buyer-request reply kit (German and English): paste the clause from the buyer, get which certificate it means, questions to ask back, a draft reply and a dated plan with owners. Not built, no demand seen.",
micro="Part of the kit: the decoder that reads the clause. Free, no signup, nothing stored.",
tag="Assumption. Risks: wrong advice, confidential text pasted in."),
dict(k="B",name="Mid-sized firms whose deals stall on security reviews (unproven situation)",
who="Possibly about 50 to 500 staff, already certified, selling to enterprises. The size is a guess: nothing ties this pain to company size, so this may be a situation, not a size.",
ev="Unproven. The pain appears in a company page and questionnaire stories. Size link: no source. The 50 percent time saving is one company-published story, size of that customer unknown.",
jobs=[("Answer customer security reviews without stalling deals","claim","mid-market page, stories"),("Keep certificates current, once certified","claim","profile 4")],
pains=[("Security questionnaires stall deals. Revenue effect unknown.","claim","stories (Aumico, Converve)"),
("Evidence and review work still takes staff time","independent","category finding, not Secfix only")],
gains=[("Less questionnaire time (over 50 percent in one story)","claim","one company-published story")],
vp="Not written for this segment. Needs proof that the situation exists at this size before any claim.",
magnet="Idea only: a method for building a reusable answer library from the certificate evidence a company already holds. Not built.",
micro="None yet.",
tag="Assumption. Replaces a worksheet and a time estimator that the audit rejected."),
dict(k="C",name="Regulated firms needing NIS2 or DORA proof (parked)",
who="Banks, energy and their suppliers. Small regulated suppliers fit A as well, so they are a separate audience, also parked.",
ev="Parked: no source says buyers purchase for this reason, no sign of spending. Note the research challenge points here, so it deserves a real source first.",
jobs=[],pains=[],gains=[],vp="None. No evidence.",magnet="None.",micro="None.",tag="Left empty on purpose.")]
def li(i):
    t,l,s=i; return f'<li>{e(t)} <span class="lb {l}">{ {"claim":"company claim","independent":"independent","inference":"inference","assumption":"assumption"}[l]}</span> <small>{e(s)}</small></li>'
def ul(l): return "<ul>"+"".join(li(i) for i in l)+"</ul>" if l else "<p><i>None</i></p>"
def pl(l): return "<ol>"+"".join(li(i) for i in l)+"</ol>" if l else "<p><i>None</i></p>"
def card(s):
    return f'''<div class="card"><div class="badge">Segment {s['k']}</div><h3>{e(s['name'])}</h3><p class="who">{e(s['who'])}</p><p class="ev">Evidence: {e(s['ev'])}</p>
<div class="cols"><div><h4>Jobs</h4>{ul(s['jobs'])}</div><div><h4>Pains, most important first</h4>{pl(s['pains'])}</div><div><h4>Gains</h4>{ul(s['gains'])}</div></div>
<div class="vp"><h4>Value proposition</h4>{e(s['vp'])}</div><div class="mg"><h4>Lead magnet</h4>{e(s['magnet'])}<h4>Free tool</h4>{e(s['micro'])}<p class="tag">{e(s['tag'])}</p></div></div>'''
def flow(s):
    b=lambda t,c,x: f'<div class="box {c}"><b>{t}</b>{x}</div>'
    return f'<div class="row">{b("Segment "+s["k"],"seg",e(s["name"]))}<span class="arr">→</span>{b("Pains","pain",pl(s["pains"]))}<span class="arr">→</span>{b("Value proposition","vpb",e(s["vp"]))}<span class="arr">→</span>{b("Lead magnet","lm",e(s["magnet"])+"<br><i>Free tool: "+e(s["micro"])+"</i>")}</div>'
def tr(label,key,kind=None):
    f=(lambda s: ul(s[key])) if kind=="ul" else (lambda s: pl(s[key])) if kind=="ol" else (lambda s: e(s[key]))
    return f"<tr><th>{label}</th>"+"".join("<td>"+f(s)+"</td>" for s in S)+"</tr>"
table="<table><tr><th></th>"+"".join(f"<th>{e(s['k']+': '+s['name'])}</th>" for s in S)+"</tr>"+tr("Who","who")+tr("Evidence","ev")+tr("Jobs","jobs","ul")+tr("Pains, most important first","pains","ol")+tr("Gains","gains","ul")+tr("Value proposition","vp")+tr("Lead magnet","magnet")+tr("Free tool","micro")+"</table>"
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Secfix customer segmentation, pilot run v2 (internal test)</title><meta name="claude:search" content="Customer segmentation page with three layouts: a flow chart, a comparison table and cards. Shows customer segments, jobs, pains ordered by importance, gains, value propositions and lead magnets for a compliance software company, each line tagged by evidence type. Tabs switch the layout."><style>
body{{font:15px/1.45 system-ui,sans-serif;margin:0;background:#faf8f3;color:#1d1d1b}}header{{padding:20px 28px}}h1{{margin:0 0 4px;font-size:22px}}.sub{{color:#555;margin:0}}
nav{{padding:0 28px;display:flex;gap:8px}}nav button{{border:1px solid #1d1d1b;background:#fff;padding:8px 14px;border-radius:6px;cursor:pointer;font:inherit}}nav button.on{{background:#1d1d1b;color:#fff}}
main{{padding:20px 28px}}.v{{display:none}}.v.on{{display:block}}ul,ol{{margin:4px 0;padding-left:20px}}li{{margin-bottom:4px}}h4{{margin:10px 0 2px;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:#666}}small{{color:#777}}
.lb{{font-size:11px;border-radius:4px;padding:0 5px;white-space:nowrap}}.claim{{background:#fde2c8}}.independent{{background:#d4ecd0}}.inference{{background:#dde3f5}}.assumption{{background:#eee}}
.row{{display:flex;align-items:stretch;gap:8px;margin-bottom:16px;flex-wrap:wrap}}.arr{{align-self:center;font-size:24px}}.box{{flex:1;min-width:220px;border:2px solid #1d1d1b;border-radius:10px;padding:10px;background:#fff;font-size:13.5px}}.box b{{display:block;margin-bottom:4px}}
.seg{{background:#e8f0ff}}.pain{{background:#ffe9e4}}.vpb{{background:#e9f7e6}}.lm{{background:#fff4cf}}
table{{border-collapse:collapse;width:100%;background:#fff}}th,td{{border:1px solid #ccc;padding:8px;vertical-align:top;text-align:left;font-size:13.5px}}th{{background:#f0ece2}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:16px}}.card{{background:#fff;border:2px solid #1d1d1b;border-radius:12px;padding:14px}}.card h3{{margin:4px 0}}.badge{{display:inline-block;background:#1d1d1b;color:#fff;border-radius:4px;padding:1px 8px;font-size:12px}}
.who,.ev{{margin:2px 0;font-size:13px;color:#444}}.cols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px;font-size:13px}}.vp{{background:#e9f7e6;border-radius:8px;padding:8px;margin-top:8px}}.mg{{background:#fff4cf;border-radius:8px;padding:8px;margin-top:8px}}.tag{{font-size:12px;color:#7a5b00}}
.note{{background:#fff4cf;border:1px solid #d6b84a;padding:8px 12px;border-radius:8px;margin:0 28px 12px;font-size:13px}}
</style></head><body><header><h1>Secfix customer segmentation and value proposition (v2, after audit)</h1><p class="sub">Pilot run, internal test. Built only from saved public research. Not Secfix data, nothing sent. Not ready for founders or hiring managers.</p></header>
<div class="note"><b>Status:</b> segment step run, stopped at its gate. No segment has two independent sources yet, so A and B are provisional and C is parked. Lists, phase 3 and phase 4 have not run. Pains are listed by importance, not equal counts. Revenue impact cannot be ranked: win rates and loss reasons are unknown, so the order is judgment from the evidence. Tags: <span class="lb claim">company claim</span> <span class="lb independent">independent</span> <span class="lb inference">inference</span> <span class="lb assumption">assumption</span>. Same content in all three views.</div>
<nav><button class="on" data-v="1">1 Flow</button><button data-v="2">2 Table</button><button data-v="3">3 Cards</button></nav><main>
<div class="v on" id="v1">{"".join(flow(s) for s in S)}</div><div class="v" id="v2">{table}</div><div class="v" id="v3"><div class="cards">{"".join(card(s) for s in S)}</div></div></main>
<script>document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('nav button,.v').forEach(x=>x.classList.remove('on'));b.classList.add('on');document.getElementById('v'+b.dataset.v).classList.add('on')}})</script></body></html>'''
open("index.html","w").write(page)
