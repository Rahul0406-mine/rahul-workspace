"""Build companies.html, a filterable table of companies.json, and sources.html from sources.json.

Views: hiring shortlist (default), active in region, everything. Active in region hides public, acquired,
shut down and out of region companies (unknown location stays in).
Usage: .venv-jobtools\\Scripts\\python.exe -I view.py [--src companies.json] [--out companies.html]
"""
import argparse, html, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUSINESS_TAGS = {"B2B", "SaaS"}


def in_view(c):
    return c["status"] in ("active", "unknown") and c["region"] in ("in", "unknown")


def shortlisted(c):
    """Active, hiring, in region, 10 to 200 people, business software."""
    return (in_view(c) and c.get("hiring") is True and 10 <= (c.get("team_size") or 0) <= 200
            and (c.get("industry") == "B2B" or bool(BUSINESS_TAGS & set(c.get("tags") or []))))


PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Company Radar</title>
<style>
:root{--bg:#fafaf8;--fg:#1d1d1b;--mut:#6b6b66;--line:#e3e2dc;--head:#f0efe9;--acc:#2f6f4f}
@media (prefers-color-scheme:dark){:root{--bg:#161615;--fg:#ecebe6;--mut:#9a9992;--line:#2c2c2a;--head:#1f1f1d;--acc:#7cc39b}}
body{margin:0;padding:16px;background:var(--bg);color:var(--fg);font:14px/1.45 system-ui,sans-serif}
h1{font-size:20px;margin:0 0 4px}p.meta{color:var(--mut);margin:0 0 12px}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
input,select,button{padding:6px 10px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--fg);font:inherit}
input{width:min(320px,100%)}button.on{background:var(--acc);color:var(--bg);border-color:var(--acc)}
.wrap{overflow-x:auto;margin-top:12px}table{border-collapse:collapse;width:100%;min-width:1100px}
th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{background:var(--head);cursor:pointer;position:sticky;top:0;white-space:nowrap}
td.mut{color:var(--mut);font-size:12.5px;max-width:340px}a{color:var(--acc)}
.tag{padding:1px 6px;border-radius:4px;border:1px solid var(--line);white-space:nowrap}
</style></head><body>
<h1>Company radar</h1><p class="meta">__META__</p>
<div class="bar"><button data-v="short" class="on">Hiring shortlist</button><button data-v="view">Active in region</button>
<button data-v="all">Everything</button><select id="ind"><option value="">All industries</option></select>
<input id="q" placeholder="Filter (name, sales, remote, Berlin...)"><span id="n" class="meta"></span></div>
<div class="wrap"><table id="t"><thead><tr><th>Company</th><th>What it does</th><th>Industry</th><th>Team</th>
<th>Hiring</th><th>Remote</th><th>Location</th><th>Backers</th><th>Stage</th><th>Status</th></tr></thead><tbody></tbody></table></div>
<script>
const D=__DATA__,t=document.getElementById('t'),b=t.tBodies[0],q=document.getElementById('q'),ind=document.getElementById('ind'),n=document.getElementById('n');
let v='short',sortI=3,dir=-1;
[...new Set(D.map(c=>c.industry).filter(Boolean))].sort().forEach(i=>ind.add(new Option(i,i)));
const e=s=>String(s??'').replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const key=(c,i)=>[c.name,c.one_liner,c.industry,c.team_size||0,c.hiring?1:0,c.remote,c.location,c.b,c.stage,c.status][i];
function draw(){const s=q.value.toLowerCase();
const rows=D.filter(c=>(v==='all'||(v==='view'?c.view:c.short))&&(!ind.value||c.industry===ind.value)&&(!s||c.text.includes(s)));
rows.sort((x,y)=>{const a=key(x,sortI),c=key(y,sortI);return (typeof a==='number'?a-c:String(a).localeCompare(String(c)))*dir});
n.textContent=rows.length+' companies';
b.innerHTML=rows.map(c=>'<tr><td>'+(c.website?'<a href="'+e(c.website)+'" target="_blank" rel="noopener">'+e(c.name)+'</a>':e(c.name))+
'</td><td class="mut">'+e(c.one_liner)+'</td><td>'+e(c.industry)+(c.subindustry&&c.subindustry!==c.industry?'<br><span class="mut">'+e(c.subindustry)+'</span>':'')+
'</td><td>'+e(c.team_size)+'</td><td>'+(c.hiring?'<span class="tag">hiring</span>':'')+'</td><td>'+e(c.remote)+'</td><td class="mut">'+e(c.location)+
'</td><td>'+c.backers.map(x=>x.link?'<a href="'+e(x.link)+'" target="_blank" rel="noopener">'+e(x.source+' '+x.batch_or_round)+'</a>':e(x.source)).join('<br>')+
'</td><td>'+e(c.stage)+'</td><td>'+e(c.status)+'</td></tr>').join('')}
document.querySelectorAll('button[data-v]').forEach(x=>x.onclick=()=>{v=x.dataset.v;document.querySelectorAll('button[data-v]').forEach(y=>y.classList.toggle('on',y===x));draw()});
q.oninput=ind.onchange=draw;
t.tHead.onclick=ev=>{const th=ev.target.closest('th');if(!th)return;dir=th.cellIndex===sortI?-dir:1;sortI=th.cellIndex;draw()};
draw();
</script></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(HERE / "companies.json"))
    ap.add_argument("--out", default=str(HERE / "companies.html"))
    a = ap.parse_args()
    rows = json.load(open(a.src, encoding="utf-8"))
    data = []
    for c in rows:
        d = {k: c.get(k) for k in ("name", "website", "one_liner", "industry", "subindustry", "team_size", "hiring",
                                   "remote", "location", "stage", "status")}
        d["one_liner"] = c.get("one_liner") or c.get("description") or ""
        d["backers"] = c.get("backers") or []
        d["b"] = ", ".join(x["source"] for x in d["backers"])
        d["view"], d["short"] = in_view(c), shortlisted(c)
        d["text"] = " ".join(str(x) for x in (c.get("name"), d["one_liner"], c.get("industry"), c.get("subindustry"),
                                               " ".join(c.get("tags") or []), c.get("location"), c.get("remote"))).lower()
        data.append(d)
    short = sum(d["short"] for d in data)
    meta = (f"{len(data)} companies, {sum(d['view'] for d in data)} active in region, {short} on the hiring shortlist "
            "(active, hiring, 10 to 200 people, business software). Click a column to sort.")
    out = PAGE.replace("__META__", html.escape(meta)).replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    Path(a.out).write_text(out, encoding="utf-8")
    print(f"{len(data)} companies, {short} shortlisted -> {a.out}")
    build_sources(Path(a.src).with_name("sources.json"), Path(a.out).with_name("sources.html"))


SOURCES_PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Source Radar</title>
<style>__CSS__</style></head><body>
<h1>Accelerators and venture firms</h1><p class="meta">__META__</p>
<div class="bar"><select id="ty"><option value="">All types</option></select>
<input id="q" placeholder="Filter (name, country, fintech...)"><span id="n" class="meta"></span></div>
<div class="wrap"><table id="t"><thead><tr><th>Name</th><th>Type</th><th>Country</th><th>What it does</th>
<th>Portfolio</th><th>Investments</th><th>Companies pulled</th><th>Pull note</th></tr></thead><tbody></tbody></table></div>
<script>
const D=__DATA__,t=document.getElementById('t'),b=t.tBodies[0],q=document.getElementById('q'),ty=document.getElementById('ty'),n=document.getElementById('n');
let sortI=6,dir=-1;
[...new Set(D.map(s=>s.type))].sort().forEach(i=>ty.add(new Option(i,i)));
const e=s=>String(s??'').replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const a=(u,txt)=>u?'<a href="'+e(u)+'" target="_blank" rel="noopener">'+e(txt)+'</a>':'';
const key=(s,i)=>[s.name,s.type,s.countries,s.description,s.portfolio_url,s.investments||0,s.company_count||0,s.pull_note][i];
function draw(){const f=q.value.toLowerCase();
const rows=D.filter(s=>(!ty.value||s.type===ty.value)&&(!f||s.text.includes(f)));
rows.sort((x,y)=>{const p=key(x,sortI),c=key(y,sortI);return (typeof p==='number'?p-c:String(p).localeCompare(String(c)))*dir});
n.textContent=rows.length+' sources';
b.innerHTML=rows.map(s=>'<tr><td>'+a(s.website,s.name)+'</td><td>'+e(s.type)+'</td><td>'+e(s.countries)+'</td><td class="mut">'+e(s.description)+
'</td><td>'+a(s.portfolio_url,'portfolio')+'</td><td>'+e(s.investments)+'</td><td>'+e(s.company_count)+'</td><td class="mut">'+e(s.pull_note)+'</td></tr>').join('')}
q.oninput=ty.onchange=draw;
t.tHead.onclick=ev=>{const th=ev.target.closest('th');if(!th)return;dir=th.cellIndex===sortI?-dir:1;sortI=th.cellIndex;draw()};
draw();
</script></body></html>"""


def build_sources(src, out):
    if not src.exists():
        return
    data = []
    for s in json.load(open(src, encoding="utf-8")):
        d = {k: s.get(k) for k in ("name", "type", "website", "description", "portfolio_url", "investments",
                                   "company_count", "pull_note")}
        d["countries"] = ", ".join(s.get("countries") or [])
        d["text"] = " ".join(str(x) for x in (d["name"], d["type"], d["countries"], d["description"])).lower()
        data.append(d)
    pulled = sum(1 for d in data if d["company_count"])
    described = sum(1 for d in data if d["description"] and not str(d["description"]).startswith("not found"))
    meta = (f"{len(data)} sources, {described} with a description from their own site, {pulled} with companies pulled. "
            "Click a column to sort.")
    css = PAGE.split("<style>")[1].split("</style>")[0]
    page = (SOURCES_PAGE.replace("__CSS__", css).replace("__META__", html.escape(meta))
            .replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
    out.write_text(page, encoding="utf-8")
    print(f"{len(data)} sources -> {out}")


if __name__ == "__main__":
    main()
