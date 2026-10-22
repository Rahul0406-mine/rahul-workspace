"""Tests for the title check in leads.py (decision 122: GTM Engineer and Founding GTM Engineer only).

Run from E:\\Workspace:
  .venv-jobtools\\Scripts\\python.exe -I Work/job-radar/test_leads.py
Prints "ok <n> cases" on pass; an assert failure names the case.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for up in HERE.parents:  # from a build folder, gates.py is only in the live folder
    if (up / "Work" / "job-radar" / "gates.py").exists():
        sys.path.insert(0, str(up / "Work" / "job-radar"))
        break
sys.path.insert(0, str(HERE))  # this folder first, so its leads.py is the one tested
import leads

ACCEPT = ["GTM Engineer", "Founding GTM Engineer", "GTM Engineer (Remote)", "Go-to-Market Engineer",
          "GTM Engineering at Acme", "We're hiring a founding GTM engineer"]
REJECT = ["Senior GTM Engineer", "Sr. GTM Engineer", "Lead GTM Engineer", "Staff GTM Engineer", "Head of GTM",
          "GTM Lead", "Forward Deployed GTM Engineer", "GTM Engineering Manager", "Director, GTM Engineering",
          "Founding GTM", "Account Executive"]
count = 0

for t in ACCEPT:
    assert leads.title_ok(t), f"should accept: {t}"
    count += 1
for t in REJECT:
    assert leads.title_ok(t) is None, f"should reject: {t}"
    count += 1


def job(title):
    return dict(src="test", kind="job", url="https://example.com/job/1", date="2026-10-20", poster="", text="",
                title=title, company="Acme", location="Remote", pay="")


assert leads.classify(job("Senior GTM Engineer")) is None, "classify: senior job row dropped"
count += 1
got = leads.classify(job("GTM Engineer"))
assert got and got["role"] == "GTM Engineer", "classify: GTM Engineer job row kept with role"
count += 1
assert leads.TITLES == ["GTM Engineer", "Founding GTM Engineer"], "TITLES"
count += 1
print(f"ok {count} cases")
