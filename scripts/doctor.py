"""Tool doctor: checks every tool this workspace depends on.

Run by hand (/doctor-tools):
    .venv-jobtools\Scripts\python.exe -I scripts\doctor.py

Read-only. Never calls LinkedIn or X. Never prints keys or full MCP URLs.
Each tool gets ok, warn or off, plus how to fix it.
"""
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlparse


def find_root() -> Path:
    for p in [Path(__file__).resolve(), *Path(__file__).resolve().parents]:
        if (p / "workspace.yaml").exists():
            return p
    return Path.cwd()


ROOT = find_root()
VENV_PY = ROOT / ".venv-jobtools" / "Scripts" / "python.exe"
GH_FALLBACK = Path(r"C:\Program Files\GitHub CLI\gh.exe")
ES_PACKAGES = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"


def run(cmd, timeout=30):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                           encoding="utf-8", errors="replace")
        return r.returncode, (r.stdout + r.stderr).strip()
    except FileNotFoundError:
        return None, "not found"
    except subprocess.TimeoutExpired:
        return -1, f"timed out after {timeout}s"


def first_line(text):
    return text.splitlines()[0] if text else ""


def check_opencli():
    exe = shutil.which("opencli")
    if not exe:
        return "off", "not on PATH", "Reinstall OpenCLI and its Browser Bridge extension (github.com/jackwener/opencli)"
    code, out = run([exe, "doctor"], timeout=60)
    if code == 0:
        return "ok", "opencli doctor passed", ""
    return "warn", first_line(out) or "opencli doctor failed", "Open Chrome with the Browser Bridge extension, then rerun"


def check_gh():
    exe = shutil.which("gh") or (str(GH_FALLBACK) if GH_FALLBACK.exists() else None)
    if not exe:
        return "off", "not installed", "winget install --id GitHub.cli -e"
    code, out = run([exe, "--version"])
    version = first_line(out)
    code, out = run([exe, "auth", "status"])
    if code == 0:
        return "ok", f"{version}, logged in", ""
    return "warn", f"{version}, not logged in (public repos still work)", "Rahul runs: ! gh auth login"


def check_everything():
    exe = shutil.which("es") or next((str(p) for p in ES_PACKAGES.glob("voidtools.Everything.Cli_*/es.exe")), None)
    if not exe:
        return "off", "es not installed", "winget install --id voidtools.Everything -e; winget install --id voidtools.Everything.Cli -e"
    code, out = run([exe, "-get-everything-version"], timeout=15)
    if code != 0:
        return "warn", first_line(out) or "Everything not answering", r'Start Everything: "C:\Program Files\Everything\Everything.exe" -startup'
    return "ok", f"Everything {out}", ""


def check_ytdlp():
    code, out = run([str(VENV_PY), "-I", "-m", "yt_dlp", "--version"])
    if code != 0:
        return "off", "not in .venv-jobtools", r".venv-jobtools\Scripts\python.exe -m pip install yt-dlp"
    if not (shutil.which("node") or shutil.which("deno")):
        return "warn", f"yt-dlp {out}, no JS runtime on PATH (YouTube needs one)", "Add Node.js to PATH or install deno"
    return "ok", f"yt-dlp {out}", ""


def check_feedparser():
    code, out = run([str(VENV_PY), "-I", "-c", "import feedparser; print(feedparser.__version__)"])
    if code != 0:
        return "off", "not in .venv-jobtools", r".venv-jobtools\Scripts\python.exe -m pip install feedparser"
    return "ok", f"feedparser {out}", ""


def check_jina():
    req = urllib.request.Request("https://r.jina.ai/https://example.com",
                                 headers={"User-Agent": UA, "Accept": "text/plain"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read(4096).decode("utf-8", "replace")
        if "Example Domain" in body:
            return "ok", "r.jina.ai returns Markdown", ""
        return "warn", "r.jina.ai answered but content looked wrong", "Retry later; may be rate limited"
    except Exception as e:
        return "off", f"r.jina.ai unreachable: {type(e).__name__}", "Check internet; free tier is rate limited"


def check_venv():
    if not VENV_PY.exists():
        return "off", ".venv-jobtools missing", "Recreate the venv (see .claude/tools/tools.yaml)"
    code, out = run([str(VENV_PY), "-I", "-c", "import jobspy, yaml; print('jobspy, yaml')"])
    if code != 0:
        return "warn", "venv exists, jobspy or yaml missing", r".venv-jobtools\Scripts\python.exe -m pip install python-jobspy pyyaml"
    return "ok", f"imports {out}", ""


def check_mcps():
    rows = []
    cfg = ROOT / ".mcp.json"
    if not cfg.exists():
        return [("mcp", "off", ".mcp.json missing", "")]
    servers = json.loads(cfg.read_text(encoding="utf-8")).get("mcpServers", {})
    for name, s in servers.items():
        label = f"mcp:{name}"
        if s.get("url"):
            host = urlparse(s["url"]).netloc
            try:
                req = urllib.request.Request(f"https://{host}/", headers={"User-Agent": UA})
                urllib.request.urlopen(req, timeout=15)
                rows.append((label, "ok", f"{host} reachable (key not tested)", ""))
            except urllib.error.HTTPError:
                rows.append((label, "ok", f"{host} reachable (key not tested)", ""))
            except Exception as e:
                rows.append((label, "off", f"{host} unreachable: {type(e).__name__}", "Check internet or the server URL"))
        elif s.get("command"):
            exists = Path(s["command"]).exists() or shutil.which(s["command"])
            if exists:
                rows.append((label, "ok", "launcher found", ""))
            else:
                rows.append((label, "off", "launcher missing", "Fix the command path in .mcp.json"))
    rows.append(("mcp (all)", "warn", "doctor checks reach only", "In Claude Code run /mcp for real status"))
    return rows


def main():
    rows = []
    for name, fn in [("opencli", check_opencli), ("gh", check_gh), ("everything", check_everything), ("yt-dlp", check_ytdlp),
                     ("feedparser", check_feedparser), ("jina", check_jina), ("venv", check_venv)]:
        rows.append((name, *fn()))
    rows.extend(check_mcps())

    print(f"{'tool':<22} {'status':<6} detail")
    print("-" * 70)
    for name, status, detail, fix in rows:
        print(f"{name:<22} {status:<6} {detail}")
        if fix:
            print(f"{'':<29}fix: {fix}")
    bad = [r for r in rows if r[1] == "off"]
    print("-" * 70)
    print(f"{len(rows) - len(bad)} of {len(rows)} usable, {len(bad)} off")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
