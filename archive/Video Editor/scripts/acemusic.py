"""Generate a music track with the ACE Music cloud API (ACE-Step 1.5).

Usage:
  python acemusic.py "lofi chill beat, soft piano" --duration 60 --out ../remotion-app/public/music/bg.mp3
  python acemusic.py "indie pop anthem" --lyrics lyrics.txt --duration 90 --out song.mp3

Instrumental by default; pass --lyrics <file> for vocals.
Reads ACEMUSIC_API_KEY and ACEMUSIC_API_URL from the workspace .env.
Cloud API only supports chat-completions mode (/release_task returns 404).
"""
import argparse
import base64
import json
import pathlib
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
MODEL = "acemusic/acestep-v1.5-turbo"


def load_env():
    env = {}
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def main():
    p = argparse.ArgumentParser()
    p.add_argument("prompt", help="style / mood description")
    p.add_argument("--lyrics", help="path to a lyrics text file (omit for instrumental)")
    p.add_argument("--duration", type=float, default=60)
    p.add_argument("--bpm", type=int)
    p.add_argument("--seed", type=int)
    p.add_argument("--out", default="acemusic_out.mp3")
    a = p.parse_args()

    env = load_env()
    key = env["ACEMUSIC_API_KEY"]
    base = env.get("ACEMUSIC_API_URL", "https://api.acemusic.ai")

    content = a.prompt
    if a.lyrics:
        content += "\n\nLyrics:\n" + pathlib.Path(a.lyrics).read_text(encoding="utf-8")
    else:
        # the instrumental flag alone is ignored by the cloud API; say it in the prompt too
        content += ", instrumental only, no vocals, no singing\n\nLyrics:\n[Instrumental]"

    audio_config = {"format": "mp3", "duration": a.duration, "instrumental": not a.lyrics}
    if a.bpm:
        audio_config["bpm"] = a.bpm
    body = {"model": MODEL, "messages": [{"role": "user", "content": content}],
            "stream": False, "audio_config": audio_config}
    if a.seed is not None:
        body["seed"] = a.seed

    req = urllib.request.Request(f"{base}/v1/chat/completions", data=json.dumps(body).encode(), method="POST")
    req.add_header("Authorization", f"Bearer {key}")
    req.add_header("Content-Type", "application/json; charset=utf-8")
    req.add_header("User-Agent", "acemusic-cli/1.0")

    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            res = json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}")

    msg = res["choices"][0]["message"]
    audios = msg.get("audio") or []
    if not audios:
        sys.exit(f"No audio in response: {json.dumps(res)[:500]}")
    data_url = audios[0]["audio_url"]["url"]
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(base64.b64decode(data_url.split(",", 1)[1]))
    print(f"saved {out} ({out.stat().st_size // 1024} KB) in {time.time() - t0:.0f}s")
    if msg.get("content"):
        print("model notes:", msg["content"][:300])


if __name__ == "__main__":
    main()
