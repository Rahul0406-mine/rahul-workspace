"""Build leads.html, a sortable and filterable table of leads.json, newest first.

Usage: .venv-jobtools\\Scripts\\python.exe -I view.py [--src leads.json] [--out leads.html]
"""
import argparse, html, json
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent
ROOT = CODE_DIR.parent.parent
HERE = ROOT / "Work" / "job-hunt" / "job-radar"
COLS = [("found", "Found"), ("posted", "Posted"), ("lead_type", "Type"), ("company", "Company"), ("role", "Role"),
        ("remote", "Remote"), ("pay", "Pay"), ("location", "Location"), ("poster", "Posted by"),
        ("requirements", "Requirements"), ("sources", "Sources"), ("status", "Status")]

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Job Leads</title>
<style>
:root{--bg:#fafaf8;--fg:#1d1d1b;--mut:#6b6b66;--line:#e3e2dc;--head:#f0efe9;--acc:#2f6f4f}
@media (prefers-color-scheme:dark){:root{--bg:#161615;--fg:#ecebe6;--mut:#9a9992;--line:#2c2c2a;--head:#1f1f1d;--acc:#7cc39b}}
body{margin:0;padding:16px;background:var(--bg);color:var(--fg);font:14px/1.45 system-ui,sans-serif}
h1{font-size:20px;margin:0 0 4px}p.meta{color:var(--mut);margin:0 0 12px}
input{padding:6px 10px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--fg);width:min(360px,100%)}
.wrap{overflow-x:auto;margin-top:12px}table{border-collapse:collapse;width:100%;min-width:1100px}
th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{background:var(--head);cursor:pointer;position:sticky;top:0;white-space:nowrap}
td.req{max-width:320px;color:var(--mut);font-size:12.5px}a{color:var(--acc)}
.tag{padding:1px 6px;border-radius:4px;border:1px solid var(--line);white-space:nowrap}
</style></head><body>
<h1>Job leads</h1><p class="meta">__META__</p>
<input id="q" placeholder="Filter (company, role, remote...)">
<div class="wrap"><table id="t"><thead><tr>__HEAD__</tr></thead><tbody>__ROWS__</tbody></table></div>
<script>
const t=document.getElementById('t'),q=document.getElementById('q');
q.oninput=()=>{const v=q.value.toLowerCase();for(const r of t.tBodies[0].rows)r.hidden=!r.textContent.toLowerCase().includes(v)};
t.tHead.onclick=e=>{const th=e.target.closest('th');if(!th)return;const i=th.cellIndex,b=t.tBodies[0],
d=th.dataset.d=th.dataset.d==='a'?'d':'a';[...b.rows].sort((x,y)=>{const a=x.cells[i].textContent,c=y.cells[i].textContent;
return d==='a'?a.localeCompare(c):c.localeCompare(a)}).forEach(r=>b.appendChild(r))};
</script></body></html>"""


def cell(lead, key):
    v = lead.get(key, "")
    if key == "sources": v = ", ".join(v)
    s = html.escape(str(v))
    if key == "role" and lead.get("link", "").startswith("http"):
        s = f'<a href="{html.escape(lead["link"])}" target="_blank" rel="noopener">{s}</a>'
    if key in ("remote", "lead_type", "status"): s = f'<span class="tag">{s}</span>'
    return f'<td class="req">{s}</td>' if key == "requirements" else f"<td>{s}</td>"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(HERE / "leads.json"))
    ap.add_argument("--out", default=str(HERE / "leads.html"))
    a = ap.parse_args()
    db = json.load(open(a.src, encoding="utf-8"))
    leads = sorted(db["leads"], key=lambda l: (l["found"], l["posted"]), reverse=True)
    head = "".join(f"<th>{h}</th>" for _, h in COLS)
    rows = "".join("<tr>" + "".join(cell(l, k) for k, _ in COLS) + "</tr>" for l in leads)
    meta = f"{len(leads)} leads. Last run {db.get('last_run', 'never')}. Click a column to sort."
    Path(a.out).write_text(PAGE.replace("__META__", html.escape(meta)).replace("__HEAD__", head).replace("__ROWS__", rows), encoding="utf-8")
    print(f"{len(leads)} leads -> {a.out}")


if __name__ == "__main__":
    main()
