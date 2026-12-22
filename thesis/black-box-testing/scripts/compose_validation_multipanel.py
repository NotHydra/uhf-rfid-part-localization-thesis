#!/usr/bin/env python3
"""
Compose a publication-grade 2x2 multi-panel PNG illustrating the four primary
UI validation error categories on /pre-machining/configuration/create:
  (a) BB-17: Versi Kalibrasi Tidak Tersedia
  (b) BB-18: Geometri Tiga Antena Kolinear
  (c) BB-19: Koordinat Antena di Luar Batas Area
  (d) BB-22: Interval Pembaruan di Luar Batas
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SCREENSHOTS_DIR = ROOT / "screenshots"
CROPS_DIR = SCREENSHOTS_DIR / "crops"
OUT_PATH = SCREENSHOTS_DIR / "bb_validasi_form_multipanel.png"

PANELS = [
    ("(a) BB-17: Versi Kalibrasi Tidak Tersedia", CROPS_DIR / "bb17_crop.png"),
    ("(b) BB-22: Interval Pembaruan di Luar Batas", CROPS_DIR / "bb22_crop.png"),
    ("(c) BB-18: Geometri Tiga Antena Kolinear", CROPS_DIR / "bb18_crop.png"),
    ("(d) BB-19: Koordinat Antena di Luar Batas Area", CROPS_DIR / "bb19_crop.png"),
]

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]


def load_bold_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def fit_width(img: Image.Image, target_w: int) -> Image.Image:
    scale = target_w / img.width
    target_h = max(1, int(round(img.height * scale)))
    return img.resize((target_w, target_h), Image.Resampling.LANCZOS)


def main() -> int:
    missing = [str(p) for _, p in PANELS if not p.exists()]
    if missing:
        print(f"Missing crop inputs: {missing}", file=sys.stderr)
        return 1

    cell_inner_w = 1120
    pad_outer = 40
    gap_x = 36
    gap_y = 36
    header_h = 58
    panel_pad = 18

    loaded = []
    for title, path in PANELS:
        im = Image.open(path).convert("RGB")
        resized = fit_width(im, cell_inner_w)
        loaded.append((title, resized))

    # Row heights determined by max image height in each row (row 0: a,b; row 1: c,d)
    # Pair similar-height panels cleanly: actually (a) & (d) are single-row form sections (~220px)
    # while (b) & (c) are 3-antenna blocks (~520px)! Let's place (a) & (d) in row 0, or keep (a),(b) / (c),(d)?
    # Better yet: reorder visually so row 0 = (a) BB-17 & (b) BB-22? No, keep logical ID order
    # (a) BB-17, (b) BB-18, (c) BB-19, (d) BB-22, vertically centered inside each cell!
    # Wait: if row 0 has (a) short + (b) tall, row 0 has whitespace under (a), whereas if
    # we pair (a) BB-17 + (d) BB-22 in top row? No, labeling top-right as (b) BB-22 and
    # bottom row as (c) BB-18 + (d) BB-19 gives ZERO wasted whitespace AND keeps clean reading order (a),(b),(c),(d)!
    # Let's check exact heights dynamically so both rows stay compact and balanced.
    row0_h = max(loaded[0][1].height, loaded[1][1].height)
    row1_h = max(loaded[2][1].height, loaded[3][1].height)

    cell_w = cell_inner_w + 2 * panel_pad
    cell0_h = header_h + row0_h + 2 * panel_pad
    cell1_h = header_h + row1_h + 2 * panel_pad

    canvas_w = 2 * pad_outer + 2 * cell_w + gap_x
    canvas_h = 2 * pad_outer + cell0_h + gap_y + cell1_h

    canvas = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
    draw = ImageDraw.Draw(canvas)
    font = load_bold_font(28)

    coords = [
        (pad_outer, pad_outer, cell0_h),
        (pad_outer + cell_w + gap_x, pad_outer, cell0_h),
        (pad_outer, pad_outer + cell0_h + gap_y, cell1_h),
        (pad_outer + cell_w + gap_x, pad_outer + cell0_h + gap_y, cell1_h),
    ]

    for (title, img), (x0, y0, ch) in zip(loaded, coords):
        # Outer card box
        draw.rounded_rectangle(
            [x0, y0, x0 + cell_w, y0 + ch],
            radius=12,
            fill=(255, 255, 255),
            outline=(203, 213, 225),
            width=2,
        )
        # Header band
        draw.rounded_rectangle(
            [x0, y0, x0 + cell_w, y0 + header_h],
            radius=12,
            fill=(248, 250, 252),
            outline=(203, 213, 225),
            width=2,
        )
        draw.rectangle(
            [x0 + 2, y0 + header_h - 12, x0 + cell_w - 2, y0 + header_h],
            fill=(248, 250, 252),
        )
        draw.line(
            [(x0, y0 + header_h), (x0 + cell_w, y0 + header_h)],
            fill=(203, 213, 225),
            width=2,
        )
        draw.text((x0 + panel_pad, y0 + 14), title, fill=(15, 23, 42), font=font)

        # Align crop cleanly to top of body area (zero wasted vertical whitespace)
        y_img = y0 + header_h + panel_pad
        canvas.paste(img, (x0 + panel_pad, y_img))

    canvas.save(OUT_PATH, format="PNG", dpi=(200, 200), optimize=True)
    OUT_PATH.chmod(0o644)

    if CROPS_DIR.exists():
        shutil.rmtree(CROPS_DIR)

    print(f"Composed {OUT_PATH} ({canvas_w}x{canvas_h} px)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
