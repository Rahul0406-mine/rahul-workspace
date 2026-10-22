"""Probe for the Foreman git window fix: runs git the way Foreman does, with or without the patch.

Run with pythonw.exe (no console), the same as the shadow worker. Argument "patched" applies the
same CREATE_NO_WINDOW default that worker.py adds; no argument runs plain subprocess (the control).
"""

import os
import subprocess
import sys

if len(sys.argv) > 1 and sys.argv[1] == "patched" and os.name == "nt":
    _NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    _popen_init = subprocess.Popen.__init__

    def _popen_init_no_window(self, *args, **kwargs):
        kwargs["creationflags"] = (kwargs.get("creationflags") or 0) | _NO_WINDOW
        _popen_init(self, *args, **kwargs)

    subprocess.Popen.__init__ = _popen_init_no_window

for _ in range(10):
    subprocess.run(["git", "-C", "E:\\Workspace", "status", "--short"], capture_output=True)
