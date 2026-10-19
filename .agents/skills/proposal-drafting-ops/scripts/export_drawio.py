#!/usr/bin/env python3
"""
export_drawio.py - Headless Draw.io to PNG Exporter using Google Chrome and PIL.

Renders a .drawio XML diagram using the official diagrams.net static viewer in headless
Google Chrome and crops excess white margins to produce clean publication-grade PNG images.

Usage:
    python3 export_drawio.py <input.drawio> <output.png> [--padding 25] [--window-width 1600] [--window-height 1600]
"""

import argparse
import html
import json
import os
import subprocess
import sys
import tempfile
from PIL import Image, ImageChops


def generate_viewer_html(drawio_xml_path):
    with open(drawio_xml_path, "r", encoding="utf-8") as f:
        xml_content = f.read()

    config = {
        "highlight": "#0000ff",
        "nav": False,
        "resize": True,
        "toolbar": "",
        "edit": "",
        "xml": xml_content,
        "target": "blank",
    }

    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Draw.io Headless Render</title>
    <style>
        body {{
            margin: 0;
            padding: 10px;
            background-color: #ffffff;
        }}
        .mxgraph {{
            background-color: #ffffff;
        }}
    </style>
</head>
<body>
    <div class="mxgraph" style="max-width:100%;border:none;" data-mxgraph="{html.escape(json.dumps(config))}"></div>
    <script type="text/javascript" src="https://viewer.diagrams.net/js/viewer-static.min.js"></script>
</body>
</html>"""


def render_with_chrome(html_path, raw_png_path, width=1600, height=1600):
    cmd = [
        "google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--virtual-time-budget=5000",
        f"--window-size={width},{height}",
        f"--screenshot={raw_png_path}",
        f"file://{os.path.abspath(html_path)}",
    ]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode != 0:
        print(f"Error executing google-chrome: {result.stderr}", file=sys.stderr)
        sys.exit(result.returncode)


def autocrop_png(raw_png_path, output_png_path, padding=25):
    im = Image.open(raw_png_path)
    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[3])
        im = bg
    else:
        im = im.convert("RGB")

    inv = ImageChops.invert(im)
    bbox = inv.getbbox()
    if bbox:
        left = max(0, bbox[0] - padding)
        top = max(0, bbox[1] - padding)
        right = min(im.width, bbox[2] + padding)
        bottom = min(im.height, bbox[3] + padding)
        cropped = im.crop((left, top, right, bottom))
        os.makedirs(os.path.dirname(os.path.abspath(output_png_path)), exist_ok=True)
        cropped.save(output_png_path, quality=95)
        print(f"Exported successfully: {output_png_path} ({cropped.width}x{cropped.height} px)")
    else:
        im.save(output_png_path)
        print(f"Exported image without crop: {output_png_path}")


def main():
    parser = argparse.ArgumentParser(description="Export Draw.io diagrams to cropped PNG")
    parser.add_argument("input", help="Path to input .drawio file")
    parser.add_argument("output", help="Path to output .png file")
    parser.add_argument("--padding", type=int, default=25, help="Padding in pixels around diagram (default: 25)")
    parser.add_argument("--window-width", type=int, default=1600, help="Initial browser width (default: 1600)")
    parser.add_argument("--window-height", type=int, default=1600, help="Initial browser height (default: 1600)")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found.", file=sys.stderr)
        sys.exit(1)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_html = os.path.join(tmpdir, "render.html")
        tmp_png = os.path.join(tmpdir, "raw.png")

        html_content = generate_viewer_html(args.input)
        with open(tmp_html, "w", encoding="utf-8") as f:
            f.write(html_content)

        render_with_chrome(tmp_html, tmp_png, width=args.window_width, height=args.window_height)
        autocrop_png(tmp_png, args.output, padding=args.padding)


if __name__ == "__main__":
    main()
