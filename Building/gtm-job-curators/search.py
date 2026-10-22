"""Run one round of queries on Brave and DuckDuckGo through OpenCLI, one at a time with random waits.

Saves every result to raw/<round>-results.jsonl and a deduplicated list to raw/<round>-unique.json.
Usage: python -I search.py round_one
"""
import json, random, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OPENCLI = "opencli.cmd"
ENGINES = ("brave", "duckduckgo")


def load_queries(name):
    """Read the round's queries from queries.yaml (simple list format, no yaml library needed)."""
    out, on = [], False
    for line in (HERE / "queries.yaml").read_text(encoding="utf-8").splitlines():
        if re.match(r"^\S", line):
            on = line.strip() == f"{name}:"
            continue
        m = re.match(r"^\s+- '(.*)'\s*$", line)
        if on and m:
            out.append(m.group(1).replace("''", "'"))
    return out


def search(engine, q):
    p = subprocess.run([OPENCLI, engine, "search", q, "-f", "json"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=120)
    text = p.stdout.strip() or p.stderr.strip()
    i = text.find("[")
    try:
        return json.loads(text[i:text.rindex("]") + 1]) if i >= 0 else [], None
    except ValueError:
        return [], text[:300]


def main():
    name = sys.argv[1]
    queries = load_queries(name)
    raw = HERE / "raw"
    log = open(raw / f"{name}-results.jsonl", "a", encoding="utf-8")
    seen = {}
    for n, q in enumerate(queries, 1):
        for engine in ENGINES:
            rows, err = search(engine, q)
            log.write(json.dumps({"engine": engine, "query": q, "error": err, "results": rows}, ensure_ascii=False) + "\n")
            log.flush()
            print(f"{n}/{len(queries)} {engine}: {len(rows)} results{' ERROR ' + err[:80] if err else ''}", flush=True)
            for r in rows:
                url = (r.get("url") or "").split("#")[0].rstrip("/")
                if url and url not in seen:
                    seen[url] = {"url": url, "title": r.get("title"), "snippet": r.get("snippet"), "query": q, "engine": engine}
            time.sleep(random.uniform(8, 20))
    (raw / f"{name}-unique.json").write_text(json.dumps(list(seen.values()), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"done: {len(seen)} unique urls", flush=True)


if __name__ == "__main__":
    main()
