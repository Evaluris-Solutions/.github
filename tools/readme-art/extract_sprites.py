#!/usr/bin/env python3
"""Prepare the raster inputs for build.py from Evaluris brand sources.

Reads (never modifies) the Evaluris Arena operator portraits and the
Evaluris logos, and writes small, optimised copies into ./data:

  data/operators-sheet.png   7 x 4 grid of 120x160 portrait tiles
                             rows: ECCF men, ECCF women, EQCF men, EQCF women
                             cols: skin tones t1..t6, then the masked operator
  data/logo-wordmark.png     Evaluris "Z | Evaluris Solutions" wordmark, 600 px wide
  data/logo-mark.png         Evaluris Z mark, 96 x 96

Usage:
  python extract_sprites.py <operator_dir> <web_public_dir>

The operator portraits keep their own dark backdrop and glow: they are shown
as framed cards, so no background removal is needed.
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"

TILE_W, TILE_H = 120, 160
CROP = (8, 14, 248, 334)          # 240 x 320 window around the figure (3:4)
COLORS = 128
COURSES = ["eccf", "eqcp"]       # eqcp files carry the EQCF course art
GENDERS = ["m", "w"]
VARIANTS = ["-t1", "-t2", "-t3", "-t4", "-t5", "-t6", ""]  # "" = masked


def build_sheet(op_dir: Path) -> Image.Image:
    sheet = Image.new("RGB", (TILE_W * len(VARIANTS), TILE_H * 4), (12, 11, 12))
    row = 0
    for course in COURSES:
        for g in GENDERS:
            for col, v in enumerate(VARIANTS):
                src = op_dir / f"{course}-1-{g}{v}.png"
                im = Image.open(src).convert("RGB").crop(CROP)
                im = im.resize((TILE_W, TILE_H), Image.LANCZOS)
                sheet.paste(im, (col * TILE_W, row * TILE_H))
            row += 1
    return sheet.quantize(COLORS, method=Image.Quantize.MEDIANCUT,
                          dither=Image.Dither.NONE)


def build_logos(web_public: Path):
    word = Image.open(web_public / "Evaluris_Hero_Logo.png").convert("RGBA")
    word = word.crop(word.getbbox())
    w = 600
    word = word.resize((w, round(word.height * w / word.width)), Image.LANCZOS)
    mark = Image.open(web_public / "Evaluris_Logo.png").convert("RGBA")
    mark = mark.crop(mark.getbbox())
    side = max(mark.size)
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    sq.paste(mark, ((side - mark.width) // 2, (side - mark.height) // 2))
    mark = sq.resize((96, 96), Image.LANCZOS)
    return word, mark


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    op_dir, web_public = Path(sys.argv[1]), Path(sys.argv[2])
    DATA.mkdir(exist_ok=True)
    build_sheet(op_dir).save(DATA / "operators-sheet.png", optimize=True)
    word, mark = build_logos(web_public)
    word.save(DATA / "logo-wordmark.png", optimize=True)
    mark.save(DATA / "logo-mark.png", optimize=True)
    for p in sorted(DATA.glob("*.png")):
        print(f"{p.name:24s} {p.stat().st_size / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
