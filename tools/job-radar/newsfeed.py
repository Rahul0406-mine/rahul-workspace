"""Funding news without Exa.
  - RSS feeds that answer plain requests (free, no browser).
  - Pages that 403 plain requests, read once a day through the gated browser (gates.run_browser_page).
Returns a list of rounds: dicts with name, headline, url, date, src.
"""
import datetime as dt, re, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))  # -I drops the script dir
from gates import GateClosed, run_browser_page, start_site

FEEDS = {  # all verified answering 200 on 2026-10-06
    "techcrunch": "https://techcrunch.com/category/venture/feed/",
    "crunchbase news": "https://news.crunchbase.com/feed/",
    "tech.eu": "https://tech.eu/feed/",
    "sifted": "https://sifted.eu/feed",
}
UA = {"User-Agent": "Mozilla/5.0 job-radar"}  # no personal contact details in headers
VERB = r"(?:raises|raised|secures|lands|closes|bags|nabs|grabs|snags|picks up|announces|gets)"


def company_from_headline(title):
    t = (title or "").strip()
    m = (re.search(rf"\b(?:as|after|while)\s+([A-Z][\w.&-]*(?:\s+[A-Z][\w.&-]*)?)\s+{VERB}\b", t)  # "... as Procuros raises"
         or re.match(rf"^(?:Exclusive:\s*)?(.+?)\s+{VERB}\b", t, re.I))
    if not m or not re.search(r"\$|€|£|million|\bm\b|seed|series|round|funding", t, re.I): return None
    name = m.group(1)
    name = re.sub(r"^[\w-]+[’'`]s\s+", "", name)                       # "Hamburg's Procuros"
    name = re.sub(r"^(?:[A-Z][\w-]*\s+)?(?:[\w-]+-based|based)\s+", "", name)  # "Texas-Based UpSmith"
    name = re.sub(r"^(?:(?:German|French|Italian|British|UK|US|Indian|Dutch|Spanish|Swedish|Danish|Irish|Paris|London|Berlin)\s+)?"
                  r"(?:(?:AI|Voice AI|Fintech|Healthtech|Insurtech|Proptech|Legal ?tech|SaaS|B2B|Defense|Climate|Robotics)\s+)*"
                  r"(?:startup|company|platform|scaleup)\s+", "", name, flags=re.I)
    name = re.sub(r"^.*?[\w-]+-backed\s+", "", name)                     # "N26 founder-backed Finmid"
    name = re.sub(r"^(?:German|French|Italian|British|Indian|Dutch|Spanish|Swedish|Danish|Irish|Finnish|Polish|Swiss)\s+", "", name)
    name = name.strip(" ,:-")
    if "," in name or re.search(r"founder", name, re.I): return None
    if re.fullmatch(r"(?:they|it|she|he|we|this|that|who|which|startup|company|firm)", name, re.I): return None
    if re.search(r"backed\b", name, re.I): return None  # "Sauce-Backed EDT"
    return name if 1 <= len(name.split()) <= 3 and not re.search(r"\b(?:how|why|what|this|the week)\b", name, re.I) else None


def _rss(src, url, cutoff):
    out = []
    try:
        root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25).read())
    except Exception as e:
        return out, f"{src}: failed ({e})"
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        try:
            when = parsedate_to_datetime(it.findtext("pubDate"))
        except Exception:
            continue
        if when < cutoff: continue
        name = company_from_headline(title)
        if name:
            out.append(dict(name=name, headline=title, url=it.findtext("link") or url, date=when.strftime("%Y-%m-%d"), src=src))
    return out, f"{src}: {len(out)} rounds"


def _page_rounds(key, text):
    """Pull '[Headline](url)' pairs that read like funding headlines out of extracted markdown."""
    out, seen = [], set()
    for title, url in re.findall(r"\[([^\]\[]{20,200})\]\((https?://[^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
        name = company_from_headline(title)
        if name and name.lower() not in seen:
            seen.add(name.lower())
            out.append(dict(name=name, headline=title, url=url, date="", src=key))
    return out


def _yc_launches(text):
    """YC Launches: companies that launched in the last ~24h ('N hours ago')."""
    out = []
    for m in re.finditer(r"\[([^\]]+)\]\((/companies/[a-z0-9-]+)\)\s*\n+\s*(?:about )?(\d+ hours?|\d+ minutes?|an hour) ago", text):
        out.append(dict(name=m.group(1), headline=f"YC launch: {m.group(1)}", url="https://www.ycombinator.com" + m.group(2), date="", src="yc-launches"))
    return out


def funding_news(hours=24, browser=True):
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours)
    rounds, notes = [], []
    for src, url in FEEDS.items():
        got, note = _rss(src, url, cutoff)
        rounds += got; notes.append(note)
    if browser:
        try:
            start_site("web")
            for key in ("eu-startups", "finsmes", "yc-launches"):
                text = run_browser_page(key)
                got = _yc_launches(text) if key == "yc-launches" else _page_rounds(key, text)
                rounds += got; notes.append(f"{key}: {len(got)}")
        except GateClosed as e:
            notes.append(f"web pages: SKIPPED. {e}")
    return rounds, notes


if __name__ == "__main__":
    r, n = funding_news(browser="--browser" in _sys.argv)
    print("\n".join(n))
    for x in r: print(x["src"], "|", x["name"], "|", x["headline"][:90])
