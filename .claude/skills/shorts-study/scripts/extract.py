# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = ["faster-whisper", "av<17", "demucs", "torch", "torchaudio", "numpy", "pillow"]
# [[tool.uv.index]]
# name = "pytorch-cpu"
# url = "https://download.pytorch.org/whl/cpu"
# explicit = true
# [tool.uv.sources]
# torch = { index = "pytorch-cpu" }
# torchaudio = { index = "pytorch-cpu" }
# ///
"""Download short videos and extract script, cuts, frames and audio measurements.

  uv run extract.py URL [URL ...]          (run from anywhere; --root overrides output)
Writes <root>/<platform>/<id>/: video.mp4, video.info.json, metrics.json, transcript.txt,
words.json, sheet_*.jpg. No browser cookies are ever used.
"""
import argparse, json, re, subprocess as sp, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4] / "Work/content-creation/references/shorts"
SR = 44100


def run(*a, **k):
    return sp.run([str(x) for x in a], capture_output=True, **k)


def locate(url, root):
    if "instagram.com" in url:
        return root / "instagram" / re.search(r"/(?:reel|reels|p)/([\w-]+)", url)[1]
    return root / "youtube" / re.search(r"(?:shorts/|v=|youtu\.be/)([\w-]{11})", url)[1]


def download(url, d):
    if (d / "video.mp4").exists():
        return True
    d.mkdir(parents=True, exist_ok=True)
    r = run("yt-dlp", "--ignore-config", "--no-playlist", "--js-runtimes", "node",
            "-S", "res:1080,vcodec:h264", "-f", "bv*+ba/b", "--merge-output-format", "mp4",
            "--write-info-json", "-o", d / "video.%(ext)s", url)
    (d / "dl.log").write_bytes(r.stdout + r.stderr)
    return (d / "video.mp4").exists()


def duration(v):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", v).stdout)


def cuts(v, thr=0.25):
    r = run("ffmpeg", "-i", v, "-an", "-vf", f"select='gt(scene,{thr})',showinfo", "-f", "null", "-")
    out = []
    for t in map(float, re.findall(r"pts_time:([\d.]+)", r.stderr.decode(errors="ignore"))):
        if t > 0.2 and (not out or t - out[-1] > 0.25):
            out.append(round(t, 2))
    return out


def sheets(v, d, dur, cs, per_s=4):
    """One frame just after each cut plus per_s per second, 36 to a sheet, labelled.
    Returns how often something visibly changes on screen (catches animation that is not a cut)."""
    W, H, FPS = 300, 534, 20   # 20 so quarter-second sample times land on real frames
    raw = run("ffmpeg", "-i", v, "-an", "-vf",
              f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:-1:-1",
              "-f", "rawvideo", "-pix_fmt", "rgb24", "-").stdout
    fr = np.frombuffer(raw, np.uint8)
    fr = fr[:len(fr) // (W * H * 3) * W * H * 3].reshape(-1, H, W, 3)
    g = fr[::2, ::4, ::4].mean(3)   # change detection stays at 10 frames per second
    # share of pixels that differ from 0.4 s earlier; a new element changes more than 3% of the screen
    diff = (np.abs(g[4:] - g[:-4]) > 25).mean((1, 2))
    mfps = FPS // 2
    events = []
    for i, x in enumerate(diff):
        if x > 0.03 and (not events or i / mfps - events[-1] > 0.6):
            events.append(i / mfps)
    motion = {"visual_changes": len(events), "seconds_per_visual_change": round(dur / max(len(events), 1), 2),
              "time_in_motion_pct": round(float((diff > 0.005).mean() * 100))}
    ts = {0.0: False}
    for c in cs:
        ts[round(min(c + 0.08, dur - 0.1), 2)] = True
    after_cut = [t for t, is_cut in ts.items() if is_cut]
    for k in range(int((dur - 0.1) * per_s) + 1):
        t = round(k / per_s, 2)
        if all(abs(t - x) >= 0.45 / per_s for x in after_cut):
            ts.setdefault(t, False)
    font = ImageFont.load_default(size=26)
    tiles = []
    for t, is_cut in sorted(ts.items()):
        im = Image.fromarray(fr[min(int(t * FPS), len(fr) - 1)])
        g = ImageDraw.Draw(im)
        g.rectangle((0, 0, 118, 32), fill="red" if is_cut else "black")
        g.text((4, 2), f"{t:.2f}s", fill="white", font=font)
        tiles.append(im)
    for old in d.glob("sheet_*.jpg"):
        old.unlink()
    for n in range(0, len(tiles), 36):
        part = tiles[n:n + 36]
        s = Image.new("RGB", (1800, 534 * -(-len(part) // 6)), "white")
        for i, im in enumerate(part):
            s.paste(im, (i % 6 * 300, i // 6 * 534))
        s.save(d / f"sheet_{n // 36 + 1}.jpg", quality=82)
    return motion


def resheet(root, per_s, jobs):
    """Redraw the frame sheets of already studied videos from their stored cut times. metrics.json is not written."""
    dirs = sorted(p.parent for p in root.glob("*/*/metrics.json") if (p.parent / "video.mp4").exists())

    def one(d):
        try:
            v, old = d / "video.mp4", json.loads((d / "metrics.json").read_text())["pacing"]
            new = sheets(v, d, duration(v), old["cut_times"], per_s)
            drift = {k: (old.get(k), x) for k, x in new.items() if old.get(k) != x}
            print("frames", d.name, len(list(d.glob("sheet_*.jpg"))), "sheets", drift or "", flush=True)
        except Exception as e:
            print("FAIL", d.name, repr(e), flush=True)
            return d.name

    with ThreadPoolExecutor(jobs) as pool:
        failed = [n for n in pool.map(one, dirs) if n]
    print("DONE", len(dirs), "failed:", failed)
    sys.exit(1 if failed else 0)


def pacing(dur, cs):
    edges = [0, *cs, dur]
    shots = [b - a for a, b in zip(edges, edges[1:])]
    third = dur / 3
    return {"duration_s": round(dur, 1), "cuts": len(cs), "cuts_per_min": round(len(cs) / dur * 60, 1),
            "avg_shot_s": round(dur / len(shots), 2), "median_shot_s": round(float(np.median(shots)), 2),
            "longest_shot_s": round(max(shots), 2),
            "cuts_by_third": [sum(i * third <= c < (i + 1) * third for c in cs) for i in range(3)],
            "cut_times": cs}


def transcribe(v, d, model):
    segs, info = model.transcribe(str(v), word_timestamps=True, vad_filter=False,
                                  condition_on_previous_text=False)
    lines, words = [], []
    for s in segs:
        lines.append(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}")
        words += [(round(w.start, 2), round(w.end, 2), w.word.strip()) for w in s.words or []]
    (d / "transcript.txt").write_text("\n".join(lines) + "\n")
    (d / "words.json").write_text(json.dumps(words))
    hook = " ".join(w for a, _, w in words if a < 3)
    dur = duration(v)
    gaps = [round(b[0] - a[1], 2) for a, b in zip(words, words[1:]) if b[0] - a[1] > 0.4]
    sents = [s for s in re.split(r"(?<=[.?!])\s+", " ".join(w for *_, w in words)) if s]
    return {"language": info.language, "words": len(words), "words_per_min": round(len(words) / dur * 60),
            "sentences": len(sents),
            "words_per_sentence": round(len(words) / max(len(sents), 1), 1),
            "pauses_over_0.4s": len(gaps), "hook_first_3s": hook}


def db(x):
    return round(float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)), 1)


def audio(v, cs, demucs):
    import torch
    from demucs.apply import apply_model
    raw = run("ffmpeg", "-i", v, "-f", "f32le", "-ac", "2", "-ar", SR, "-").stdout
    mix = torch.from_numpy(np.frombuffer(raw, np.float32).reshape(-1, 2).T.copy())
    mean, std = mix.mean(), mix.std() + 1e-8
    with torch.no_grad():
        stems = apply_model(demucs, ((mix - mean) / std)[None], split=True, overlap=0.1)[0] * std + mean
    st = {n: stems[i].mean(0).numpy() for i, n in enumerate(demucs.sources)}
    voice = st["vocals"]
    bed = st["drums"] + st["bass"] + st["other"]
    hop = SR // 10
    lv = lambda x: np.array([db(x[i:i + hop]) for i in range(0, len(x) - hop, hop)])
    b, vo = lv(bed), lv(voice)
    speaking = vo > -35
    # sudden rises in the non-voice track: candidate sound effects
    med = np.array([np.median(b[max(0, i - 10):i + 1]) for i in range(len(b))])
    hits = []
    for i in range(1, len(b)):
        if b[i] - med[i - 1] > 9 and b[i] > -35 and (not hits or i / 10 - hits[-1] > 0.3):
            hits.append(i / 10)
    on_cut = sum(any(abs(h - c) <= 0.25 for h in hits) for c in cs)
    e = run("ffmpeg", "-i", v, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr.decode(errors="ignore")
    tail = e[e.rfind("Summary:"):]
    num = lambda p: float(m[1]) if (m := re.search(p, tail)) else None
    return {"lufs": num(r"I:\s+(-?[\d.]+)"), "loudness_range_lu": num(r"LRA:\s+([\d.]+)"),
            "true_peak_dbfs": num(r"Peak:\s+(-?[\d.]+)"),
            "voice_db": db(voice), "nonvoice_db": db(bed),
            "voice_minus_nonvoice_db": round(db(voice) - db(bed), 1),
            "nonvoice_present_pct": round(float((b > -45).mean() * 100)),
            "voice_active_pct": round(float(speaking.mean() * 100)),
            "sfx_like_hits": [round(h, 1) for h in hits], "cuts_with_hit": on_cut}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--fps", type=int, default=4, help="frames per second on the sheets")
    ap.add_argument("--sheets-only", action="store_true", help="redraw sheets for every studied video, nothing else")
    ap.add_argument("--jobs", type=int, default=4, help="videos in parallel for --sheets-only")
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--whisper", default="large-v3-turbo")
    ap.add_argument("--redo", action="store_true")
    a = ap.parse_args()
    if a.sheets_only:
        resheet(a.root, a.fps, a.jobs)
    if not a.urls:
        ap.error("give video URLs, or --sheets-only")
    jobs, failed = [], []
    for u in a.urls:
        d = locate(u, a.root)
        (jobs if download(u, d) else failed).append((u, d))
    # fast visual pass first, so frames can be read while the audio models run
    for u, d in jobs:
        if a.redo or not (d / "metrics.json").exists() or "visual_changes" not in (d / "metrics.json").read_text():
            v = d / "video.mp4"
            dur, cs = duration(v), cuts(v)
            motion = sheets(v, d, dur, cs, a.fps)
            i = json.loads((d / "video.info.json").read_text())
            meta = {k: i.get(k) for k in ("id", "title", "channel", "uploader", "uploader_id", "description",
                                          "track", "artists", "upload_date", "view_count", "like_count",
                                          "width", "height")}
            meta["url"] = u
            (d / "metrics.json").write_text(json.dumps({"meta": meta, "pacing": {**pacing(dur, cs), **motion}}, indent=1))
        print("frames", d.name, flush=True)

    def stage(key, fn):
        for _, d in jobs:
            m = json.loads((d / "metrics.json").read_text())
            if key in m and not a.redo:
                continue
            try:
                m[key] = fn(d, m)
                (d / "metrics.json").write_text(json.dumps(m, indent=1, ensure_ascii=False))
                print(key, d.name, flush=True)
            except Exception as e:
                failed.append((key, d))
                print("FAIL", key, d.name, repr(e), flush=True)

    from faster_whisper import WhisperModel
    wm = WhisperModel(a.whisper, device="cpu", compute_type="int8", cpu_threads=6)
    stage("speech", lambda d, m: transcribe(d / "video.mp4", d, wm))
    del wm
    import torch
    from demucs.pretrained import get_model
    torch.set_num_threads(6)
    dm = get_model("htdemucs").models[0].eval()
    stage("audio", lambda d, m: audio(d / "video.mp4", m["pacing"]["cut_times"], dm))
    print("DONE", len(jobs), "failed:", [(str(x), d.name) for x, d in failed])
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
