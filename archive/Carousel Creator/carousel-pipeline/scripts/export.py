"""Export the latest version of each slide to platform formats.

Usage:
    python scripts/export.py posts/<slug>

Outputs under posts/<slug>/export/:
    instagram/NN.jpg      1080x1350 (4:5)
    square/NN.jpg         1080x1080 center-crop
    linkedin/carousel.pdf one page per slide (4:5)
"""

import re
import sys
from pathlib import Path

from PIL import Image

IG_SIZE = (1080, 1350)
SQ_SIZE = (1080, 1080)


def latest_slides(output_dir: Path) -> dict[int, Path]:
    best: dict[int, tuple[int, Path]] = {}
    for f in output_dir.glob("*.png"):
        m = re.match(r"(\d+)_v(\d+)$", f.stem)
        if not m:
            continue
        n, v = int(m.group(1)), int(m.group(2))
        if n not in best or v > best[n][0]:
            best[n] = (v, f)
    return {n: p for n, (_, p) in sorted(best.items())}


def cover_crop(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    tw, th = size
    scale = max(tw / img.width, th / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    left = (img.width - tw) // 2
    top = (img.height - th) // 2
    return img.crop((left, top, left + tw, top + th))


def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python scripts/export.py posts/<slug>")
    root = Path(__file__).resolve().parent.parent
    post_dir = Path(sys.argv[1])
    if not post_dir.is_absolute():
        post_dir = root / post_dir
    output_dir = post_dir / "output"
    slides = latest_slides(output_dir)
    if not slides:
        sys.exit(f"No NN_vK.png slides in {output_dir}")

    ig_dir = post_dir / "export" / "instagram"
    sq_dir = post_dir / "export" / "square"
    li_dir = post_dir / "export" / "linkedin"
    for d in (ig_dir, sq_dir, li_dir):
        d.mkdir(parents=True, exist_ok=True)

    ig_paths = []
    for n, path in slides.items():
        img = Image.open(path).convert("RGB")
        ig = cover_crop(img, IG_SIZE)
        ig_path = ig_dir / f"{n:02d}.jpg"
        ig.save(ig_path, quality=95)
        ig_paths.append(ig_path)
        cover_crop(img, SQ_SIZE).save(sq_dir / f"{n:02d}.jpg", quality=95)
        print(f"slide {n:02d}: instagram + square")

    import img2pdf

    pdf_path = li_dir / "carousel.pdf"
    pdf_path.write_bytes(img2pdf.convert([str(p) for p in ig_paths]))
    print(f"linkedin -> {pdf_path}")


if __name__ == "__main__":
    main()
