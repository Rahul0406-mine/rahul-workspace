"""GPT-Image fallback engine. Invoked via: python scripts/generate.py <post> --engine gpt

Uses images.edit with mascot refs when available (gpt-image-1 accepts multiple
input images), else plain images.generate. Output is 1024x1536 (2:3, closest
portrait size) — export.py normalizes everything to 4:5.

Requires OPENAI_API_KEY in .env. Optional env: OPENAI_IMAGE_MODEL (default gpt-image-1).
"""

import base64
import os
import sys
import time
from pathlib import Path

MAX_RETRIES = 3
SIZE = "1024x1536"


def generate_gpt(items, out_dir: Path, refs_dir: Path, next_version_path):
    from openai import OpenAI

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        sys.exit("OPENAI_API_KEY missing (copy .env.example to .env and fill it).")
    model = os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-1")
    client = OpenAI(api_key=api_key)

    ref_paths = []
    if refs_dir.is_dir():
        ref_paths = [f for f in sorted(refs_dir.iterdir()) if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}]
    if not ref_paths:
        print("WARNING: mascot/refs/ is empty — no character reference, consistency not guaranteed.")

    for n, prompt in items:
        if ref_paths:
            prompt = "Match the mascot character in the provided reference images exactly.\n" + prompt
        for attempt in range(1, MAX_RETRIES + 1):
            files = []
            try:
                if ref_paths:
                    files = [open(p, "rb") for p in ref_paths]
                    resp = client.images.edit(model=model, image=files, prompt=prompt, size=SIZE)
                else:
                    resp = client.images.generate(model=model, prompt=prompt, size=SIZE)
                out = next_version_path(out_dir, n)
                out.write_bytes(base64.b64decode(resp.data[0].b64_json))
                print(f"slide {n:02d} -> {out.name}")
                break
            except Exception as e:  # noqa: BLE001
                print(f"slide {n:02d} attempt {attempt}/{MAX_RETRIES} failed: {e}")
                if attempt == MAX_RETRIES:
                    print(f"slide {n:02d} SKIPPED")
                else:
                    time.sleep(5 * attempt)
            finally:
                for f in files:
                    f.close()
