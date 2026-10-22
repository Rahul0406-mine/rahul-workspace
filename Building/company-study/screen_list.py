"""List the 43 sales and marketing tool companies from the company sourcing shortlist."""
import json
import sys
from pathlib import Path

SOURCING = Path(__file__).resolve().parent.parent / "company-sourcing"
sys.path.insert(0, str(SOURCING))
import view  # noqa: E402

SALES_TAGS = {"Sales", "Sales Enablement", "CRM", "Marketing", "Lead Generation", "Revenue Operations"}

companies = json.loads((SOURCING / "companies.json").read_text(encoding="utf-8"))
rows = [c for c in companies if view.shortlisted(c)
        and (c.get("subindustry") in ("Sales", "Marketing") or SALES_TAGS & set(c.get("tags") or []))]
out = Path(__file__).resolve().parent / "raw" / "candidates.json"
out.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(rows))
