"""Batch-generate carousel slides via Gemini image API (Nano Banana Pro).

Usage:
    python scripts/generate.py posts/<slug>              # all prompts
    python scripts/generate.py posts/<slug> --slides 3,7 # only these slide numbers
    python scripts/generate.py posts/<slug> --engine gpt # delegate to generate_gpt.py

Reads posts/<slug>/prompts/NN.txt, attaches every image in mascot/refs/ as a
character reference, writes posts/<slug>/output/NN_vK.png (K auto-increments so
old versions are never overwritten).

Requires .env with GEMINI_API_KEY. Optional env: GEMINI_IMAGE_MODEL
(default: gemini-3-pro-image-preview).
"""

import argparse
import os
import re
import sys
import time
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
REFS_DIR = ROOT / "mascot" / "refs"
ASPECT_RATIO = "4:5"
MAX_RETRIES = 3


def parse_args():
    p = argparse.ArgumentParser(description="Generate carousel slides")
    p.add_argument("post_dir", help="e.g. posts/my-post")
    p.add_argument("--slides", help="comma-separated slide numbers, e.g. 3,7")
    p.add_argument("--engine", choices=["gemini", "gpt"], default="gemini")
    return p.parse_args()


def load_prompts(post_dir: Path, only: set[int] | None):
    prompts_dir = post_dir / "prompts"
    if not prompts_dir.is_dir():
        sys.exit(f"No prompts dir: {prompts_dir}")
    items = []
    for f in sorted(prompts_dir.glob("*.txt")):
        m = re.match(r"(\d+)", f.stem)
        if not m:
            continue
        n = int(m.group(1))
        if only and n not in only:
            continue
        items.append((n, f.read_text(encoding="utf-8").strip()))
    if not items:
        sys.exit("No matching prompt files.")
    return items


def next_version_path(out_dir: Path, n: int) -> Path:
    existing = list(out_dir.glob(f"{n:02d}_v*.png"))
    versions = [int(m.group(1)) for f in existing if (m := re.search(r"_v(\d+)$", f.stem))]
    return out_dir / f"{n:02d}_v{max(versions, default=0) + 1}.png"


def load_refs():
    from PIL import Image

    refs = []
    if REFS_DIR.is_dir():
        for f in sorted(REFS_DIR.iterdir()):
            if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
                refs.append(Image.open(f))
    return refs


def generate_gemini(items, out_dir: Path):
    from google import genai
    from google.genai import types

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        sys.exit("GEMINI_API_KEY missing (copy .env.example to .env and fill it).")
    model = os.getenv("GEMINI_IMAGE_MODEL", "gemini-3-pro-image-preview")
    client = genai.Client(api_key=api_key)
    refs = load_refs()
    if not refs:
        print("WARNING: mascot/refs/ is empty — no character reference, consistency not guaranteed.")

    for n, prompt in items:
        contents = [*refs, prompt]
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                resp = client.models.generate_content(
                    model=model,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        response_modalities=["TEXT", "IMAGE"],
                        image_config=types.ImageConfig(aspect_ratio=ASPECT_RATIO),
                    ),
                )
                image_bytes = None
                for part in resp.candidates[0].content.parts:
                    if getattr(part, "inline_data", None) and part.inline_data.data:
                        image_bytes = part.inline_data.data
                        break
                if image_bytes is None:
                    raise RuntimeError("no image in response")
                out = next_version_path(out_dir, n)
                out.write_bytes(image_bytes)
                print(f"slide {n:02d} -> {out.name}")
                break
            except Exception as e:  # noqa: BLE001
                print(f"slide {n:02d} attempt {attempt}/{MAX_RETRIES} failed: {e}")
                if attempt == MAX_RETRIES:
                    print(f"slide {n:02d} SKIPPED")
                else:
                    time.sleep(5 * attempt)


def main():
    load_dotenv(ROOT / ".env")
    args = parse_args()
    post_dir = (ROOT / args.post_dir).resolve() if not Path(args.post_dir).is_absolute() else Path(args.post_dir)
    if not post_dir.is_dir():
        sys.exit(f"No such post dir: {post_dir}")
    only = {int(s) for s in args.slides.split(",")} if args.slides else None
    items = load_prompts(post_dir, only)
    out_dir = post_dir / "output"
    out_dir.mkdir(exist_ok=True)

    if args.engine == "gpt":
        from generate_gpt import generate_gpt

        generate_gpt(items, out_dir, REFS_DIR, next_version_path)
    else:
        generate_gemini(items, out_dir)


if __name__ == "__main__":
    main()
