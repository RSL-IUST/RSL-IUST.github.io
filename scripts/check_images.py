"""Fail if a committed raster image exceeds the size limits in PLAN.md section 7.

Limits: 2 MB per file, 3000 px on the long edge. Requires Pillow.
Usage:  python scripts/check_images.py
"""
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_BYTES = 2 * 1024 * 1024
MAX_EDGE = 3000
EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif"}

bad = []
for p in sorted(list((ROOT / "content").rglob("*")) + list((ROOT / "static").rglob("*")) + list((ROOT / "assets").rglob("*"))):
    if p.suffix.lower() not in EXT:
        continue
    size = p.stat().st_size
    with Image.open(p) as im:
        edge = max(im.size)
    if size > MAX_BYTES or edge > MAX_EDGE:
        bad.append(f"{p.relative_to(ROOT)}: {size / 1048576:.1f} MB, {edge} px")

if bad:
    print("Images over the limit (2 MB, 3000 px long edge):")
    print("\n".join("  " + b for b in bad))
    sys.exit(1)
print("Images OK")
