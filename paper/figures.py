#!/usr/bin/env python3
"""Trim uniform whitespace from the study's figures before they are placed.

The figure files in delta_test/figures/ are kept exactly as generated (they are
evidence). This module writes cropped copies into paper/_figs/ with a small
margin, so the paper spends its page budget on the plot rather than on blank
canvas. Cropping is a bounding box on non-near-white pixels: it cannot remove
labels or data, only empty border.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = Path(__file__).resolve().parent / "_figs"
PAD_PX = 12
WHITE = 248  # luminance treated as background


def prepare(rel_path: str) -> Path:
    """Return a cropped copy of `rel_path` (repo-relative), creating it if needed."""
    src = ROOT / rel_path
    if not src.exists():
        raise FileNotFoundError(src)
    OUT_DIR.mkdir(exist_ok=True)
    dst = OUT_DIR / src.name
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
        return dst

    from PIL import Image, ImageChops

    im = Image.open(src).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    # threshold the difference so faint anti-aliasing is treated as background
    # content = pixels that differ from white by more than a tolerance
    mask = diff.convert("L").point(lambda v: 255 if v > 8 else 0)
    box = mask.getbbox()
    if box:
        left, top, right, bottom = box
        box = (
            max(0, left - PAD_PX),
            max(0, top - PAD_PX),
            min(im.size[0], right + PAD_PX),
            min(im.size[1], bottom + PAD_PX),
        )
        im = im.crop(box)
    im.save(dst, "PNG")
    return dst


if __name__ == "__main__":
    import sys

    for arg in sys.argv[1:]:
        p = prepare(arg)
        from PIL import Image

        print(p.name, Image.open(p).size)
