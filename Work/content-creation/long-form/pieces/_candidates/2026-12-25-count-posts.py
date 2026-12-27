"""Count skills named in core GTM engineer posts. In: role_tier core, description over 300 letters that is the employer's own full text, not marked suspect, one per identical text. Out: SQL used for a lead stage, and the job board's own list of other jobs under a post."""
import json, re, sys
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
d, seen = [], set()
for x in rows:
    t = re.split(r"Referrals increase your chances|Similar jobs\b|People also viewed|[^\n]*\d[\d,]* open jobs", x["description"] or "")[0]
    key = re.sub(r"\W", "", t.lower())[:1500]
    if x["role_tier"] == "core" and len(t) > 300 and not x["verdict"].startswith("suspect") and key not in seen \
            and not x["description_completeness"].startswith(("partial", "not", "careers", "employer")):
        seen.add(key); d.append(t)
sql = lambda t: any(not re.search(r"MQL|SAL|SQO|pportunit|qualified", t[max(0, m.start()-30):m.end()+25]) for m in re.finditer(r"\bSQL\b", t))
code = lambda t: sql(t) or bool(re.search(r"\b(Python|Java[Ss]cript|Type[Ss]cript)\b", t))
has = lambda p: (lambda t: bool(re.search(p, t)))
clay = has(r"\bClay\b")
n = len(d); print("posts", n)
for name, f in {"code": code, "API": has(r"\bAPIs?\b"), "CRM": has(r"\b(Hub[Ss]pot|Salesforce)\b"), "Clay": clay, "Clay and code": lambda t: clay(t) and code(t), "code, no Clay": lambda t: code(t) and not clay(t), "Clay, no code": lambda t: clay(t) and not code(t), "neither": lambda t: not clay(t) and not code(t), "cold email": has(r"(?i)cold e-?mail")}.items():
    c = sum(map(f, d)); print(name, c, round(100*c/n))
