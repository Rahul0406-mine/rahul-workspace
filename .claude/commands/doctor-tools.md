---
description: Check every tool the workspace depends on and say what is broken
---

Run the tool doctor by hand. It only reads; it never calls LinkedIn or X and never prints keys.

1. Run `.venv-jobtools/bin/python -I .machine/scripts/doctor.py` from the workspace root.
2. Show Rahul the table as it printed.
3. For each `off` or `warn` row, give the fix line. Anything that needs a login (for example `gh auth login`) is Rahul's to run with `! <command>`.
4. Fix nothing on your own. Installing or changing a tool is a task: plan first.
