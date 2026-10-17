#!/usr/bin/env python3
"""Build a self-contained board-of-advisers HTML report.

Pure offline templating — NO network calls, no external assets. Each adviser is
shown with a clean coloured initials monogram (we deliberately do not fetch or
embed photos: it was unreliable across environments). The output is one
standalone HTML file that renders anywhere, including a no-internet sandbox.

Usage:
    python3 build_report.py session.json [output.html]

session.json schema:
{
  "title": "Short framing of the question",
  "question": "the user's question, plain text",
  "advisers": [
    {
      "name": "Alex Hormozi",
      "lens": "Offers & monetisation",   # optional one-liner under the name
      "take_html": "<p>...</p>"           # the adviser's answer as simple HTML
    }
  ],
  "synthesis_html": "<p><strong>Where they agree:</strong> ...</p>..."
}
"""

import html
import json
import sys

# Distinct avatar background colours for the initials monograms.
PALETTE = ["#2563EB", "#7C3AED", "#059669", "#DB2777", "#EA580C",
           "#0891B2", "#CA8A04", "#4F46E5", "#BE123C", "#15803D"]


def initials(name):
    parts = [p for p in name.replace("-", " ").split() if p[:1].isalpha()]
    if not parts:
        return "?"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def avatar_html(adviser, idx):
    name = adviser.get("name", "Adviser")
    colour = PALETTE[idx % len(PALETTE)]
    return (f'<div class="avatar" style="background:{colour}">'
            f'{html.escape(initials(name))}</div>')


def build(session):
    title = html.escape(session.get("title", "Board of Advisers"))
    question = html.escape(session.get("question", ""))
    advisers = session.get("advisers", [])
    synthesis = session.get("synthesis_html", "")

    cards = []
    for i, a in enumerate(advisers):
        name = html.escape(a.get("name", "Adviser"))
        lens = html.escape(a.get("lens", ""))
        take = a.get("take_html", "")
        lens_html = f'<div class="lens">{lens}</div>' if lens else ""
        cards.append(f"""
        <article class="card">
          <header class="card-head">
            {avatar_html(a, i)}
            <div class="who"><h2>{name}</h2>{lens_html}</div>
          </header>
          <div class="take">{take}</div>
        </article>""")

    names_line = html.escape(", ".join(a.get("name", "") for a in advisers))

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{ --ink:#0F172A; --muted:#64748B; --line:#E2E8F0; --bg:#F8FAFC;
           --accent:#2563EB; --gold:#CA8A04; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink);
         font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
         line-height:1.55; }}
  .wrap {{ max-width:820px; margin:0 auto; padding:40px 22px 80px; }}
  .eyebrow {{ letter-spacing:.14em; text-transform:uppercase; font-size:12px;
             font-weight:700; color:var(--accent); margin:0 0 10px; }}
  h1 {{ font-size:30px; line-height:1.2; margin:0 0 18px; letter-spacing:-.01em; }}
  .question {{ background:#fff; border:1px solid var(--line); border-left:4px solid var(--accent);
              border-radius:12px; padding:16px 18px; font-size:18px; margin-bottom:34px; }}
  .question span {{ display:block; font-size:12px; font-weight:700; color:var(--muted);
                   text-transform:uppercase; letter-spacing:.1em; margin-bottom:6px; }}
  .card {{ background:#fff; border:1px solid var(--line); border-radius:16px;
          padding:22px 24px; margin-bottom:18px; box-shadow:0 1px 2px rgba(15,23,42,.04); }}
  .card-head {{ display:flex; align-items:center; gap:14px; margin-bottom:12px; }}
  .avatar {{ width:60px; height:60px; border-radius:50%; flex:0 0 60px;
            display:flex; align-items:center; justify-content:center; color:#fff;
            font-weight:700; font-size:22px; letter-spacing:.02em;
            border:2px solid #fff; box-shadow:0 0 0 1px var(--line); }}
  .who h2 {{ margin:0; font-size:20px; }}
  .lens {{ color:var(--muted); font-size:13px; font-weight:600; margin-top:2px; }}
  .take {{ font-size:16px; }}
  .take p {{ margin:0 0 12px; }} .take p:last-child {{ margin-bottom:0; }}
  .take ul {{ margin:0 0 12px; padding-left:20px; }}
  .synth {{ background:#0F172A; color:#E2E8F0; border-radius:16px; padding:26px 26px 22px;
           margin-top:30px; }}
  .synth h2 {{ margin:0 0 12px; color:#fff; font-size:22px; }}
  .synth .badge {{ display:inline-block; background:var(--gold); color:#1a1206; font-weight:700;
                  font-size:12px; letter-spacing:.1em; text-transform:uppercase; padding:4px 10px;
                  border-radius:999px; margin-bottom:14px; }}
  .synth p {{ margin:0 0 12px; }} .synth strong {{ color:#fff; }}
  .synth ul {{ padding-left:20px; }}
  footer {{ color:var(--muted); font-size:13px; margin-top:30px; text-align:center; }}
</style></head>
<body><div class="wrap">
  <p class="eyebrow">Board of Advisers</p>
  <h1>{title}</h1>
  <div class="question"><span>The question on the table</span>{question}</div>
  {''.join(cards)}
  <section class="synth">
    <span class="badge">Chairman's verdict</span>
    {synthesis}
  </section>
  <footer>Convened: {names_line}</footer>
</div></body></html>"""


def main():
    if len(sys.argv) < 2:
        print("usage: build_report.py session.json [output.html]", file=sys.stderr)
        sys.exit(1)
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        session = json.load(f)
    out = sys.argv[2] if len(sys.argv) > 2 else "board-report.html"
    with open(out, "w", encoding="utf-8") as f:
        f.write(build(session))
    print(out)


if __name__ == "__main__":
    main()
