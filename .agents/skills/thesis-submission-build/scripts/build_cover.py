#!/usr/bin/env python3
"""Generate 3-page A4 Cover TA.pdf (Sampul Luar, Sampul Dalam, Riwayat Penulis) via Headless Chrome."""

import argparse
import html
import re
import subprocess
import tempfile
from pathlib import Path
from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[3]
DEFAULT_SEED_COVER = REPO_ROOT / "thesis" / "submissions" / "final-report" / "Cover TA.pdf"
DEFAULT_RIWAYAT_MD = REPO_ROOT / "thesis" / "manuscript" / "RIWAYAT_PENULIS.md"

DEFAULT_TITLE_HTML = (
    "RANCANG BANGUN SISTEM LOKALISASI <i>PART</i> ALAT BERAT BERBASIS UHF RFID "
    "MENGGUNAKAN TRILATERASI DAN MODEL <i>LOG-DISTANCE PATH LOSS</i> PADA AREA "
    "<i>PRE-MACHINING</i> PT KOMATSU REMANUFACTURING ASIA"
)


def _inline_md_to_html(text):
    """Convert plain Markdown italics (*...*) into safe HTML while escaping raw characters."""
    parts = re.split(r"(\*[^*\n]+?\*)", text)
    out = []
    for part in parts:
        if part.startswith("*") and part.endswith("*") and len(part) > 2:
            out.append(f"<i>{html.escape(part[1:-1])}</i>")
        else:
            out.append(html.escape(part))
    return "".join(out)


def parse_riwayat_paragraphs(md_path):
    lines = Path(md_path).read_text(encoding="utf-8").splitlines()
    paras = []
    buf = []
    for line in lines:
        s = line.strip()
        if not s:
            if buf:
                paras.append(" ".join(buf))
                buf = []
            continue
        if s.startswith("#"):
            continue
        buf.append(s)
    if buf:
        paras.append(" ".join(buf))
    if not paras:
        raise RuntimeError(f"No biography paragraphs found in {md_path}")
    return [_inline_md_to_html(p) for p in paras]


def extract_seed_images(seed_cover_pdf, work_dir):
    """Extract the 3 ITK page backgrounds and author photo from an existing Cover TA.pdf."""
    prefix = work_dir / "extracted"
    subprocess.run(
        ["pdfimages", "-png", str(seed_cover_pdf), str(prefix)],
        check=True,
    )
    imgs = sorted(work_dir.glob("extracted-*.png"))
    if len(imgs) < 4:
        raise RuntimeError(f"Expected >= 4 embedded images in {seed_cover_pdf}, found {len(imgs)}")
    return imgs[0], imgs[1], imgs[2], imgs[3]


def prepare_author_photo(photo_path, out_jpg):
    """Center-crop photo to exact 3:4 portrait ratio (900x1200) and save optimized JPEG."""
    im = Image.open(photo_path).convert("RGB")
    w, h = im.size
    target_ratio = 3.0 / 4.0
    cur_ratio = w / h
    if abs(cur_ratio - target_ratio) > 0.01:
        if cur_ratio > target_ratio:
            new_w = int(round(h * target_ratio))
            left = (w - new_w) // 2
            im = im.crop((left, 0, left + new_w, h))
        else:
            new_h = int(round(w / target_ratio))
            top = (h - new_h) // 2
            im = im.crop((0, top, w, top + new_h))
    im = im.resize((900, 1200), Image.Resampling.LANCZOS)
    im.save(out_jpg, quality=94, optimize=True)
    return out_jpg


def render_cover_html(
    bg1,
    bg2,
    bg3,
    photo_jpg,
    riwayat_paras_html,
    doc_type="LAPORAN",
    title_html=DEFAULT_TITLE_HTML,
    author="RIZKY IRSWANDA RAMADHANA",
    nim="11231089",
    advisor1="BOBY MUGI PRATAMA, S.Si., M.Han.",
    advisor2="ADI MAHMUD JAYA MARINDRA, S.T., M.Eng., Ph.D.",
    year="2026",
):
    bio_html = "\n        ".join(f"<p>{p}</p>" for p in riwayat_paras_html)
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>Cover TA</title>
<style>
  @page {{
    size: 596pt 842pt;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  html, body {{
    width: 596pt;
    background: #ffffff;
    font-family: Arial, "Liberation Sans", sans-serif;
    color: #000000;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  .page {{
    position: relative;
    width: 596pt;
    height: 842pt;
    overflow: hidden;
    page-break-after: always;
  }}
  .page:last-child {{
    page-break-after: auto;
  }}
  .bg {{
    position: absolute;
    top: 0;
    left: 0;
    width: 596pt;
    height: 842pt;
    z-index: 0;
  }}
  .content {{
    position: relative;
    z-index: 1;
    width: 100%;
    height: 100%;
  }}
  .center {{
    text-align: center;
  }}
  .f16b {{
    font-size: 16pt;
    font-weight: 700;
    line-height: 18.4pt;
  }}
  .f12 {{
    font-size: 12pt;
    font-weight: 400;
    line-height: 13.8pt;
  }}
  .f12b {{
    font-size: 12pt;
    font-weight: 700;
    line-height: 13.8pt;
  }}
  .p1-doc {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 215pt;
  }}
  .p1-doc .line2 {{
    margin-top: 14pt;
  }}
  .p1-title {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 280pt;
  }}
  .p1-author {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 414pt;
  }}
  .p1-nim {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 442pt;
  }}
  .p1-inst {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 636pt;
  }}
  .p1-inst div + div {{
    margin-top: 14pt;
  }}
  .p2-doc {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 227pt;
  }}
  .p2-doc .line2 {{
    margin-top: 14pt;
  }}
  .p2-title {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 291.5pt;
  }}
  .p2-purpose {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 430pt;
  }}
  .p2-author {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 499.5pt;
  }}
  .p2-adv {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 569pt;
  }}
  .p2-adv .names {{
    margin-top: 14pt;
  }}
  .p2-inst {{
    position: absolute;
    left: 86pt;
    right: 86pt;
    top: 693.5pt;
  }}
  .p3-content {{
    position: relative;
    z-index: 1;
    width: 100%;
    height: 100%;
    padding: 136pt 80pt 48pt 80pt;
    font-family: "Times New Roman", "Liberation Serif", serif;
    color: #000000;
  }}
  .p3-heading {{
    text-align: center;
    font-size: 13pt;
    font-weight: 700;
    letter-spacing: 0.2pt;
    margin-bottom: 16pt;
  }}
  .p3-bio {{
    font-size: 10.5pt;
    line-height: 1.45;
    text-align: justify;
  }}
  .p3-bio p {{
    margin-bottom: 8pt;
  }}
  .p3-bio p:last-child {{
    margin-bottom: 0;
  }}
  .p3-photo {{
    float: left;
    width: 112pt;
    height: 149.3pt;
    margin: 3pt 14pt 4pt 0;
    object-fit: cover;
    display: block;
  }}
</style>
</head>
<body>
  <section class="page">
    <img class="bg" src="{bg1.name}" alt="">
    <div class="content center">
      <div class="p1-doc f16b">
        <div>{html.escape(doc_type)}</div>
        <div class="line2">TUGAS AKHIR PROYEK</div>
      </div>

      <div class="p1-title f16b">
        {title_html}
      </div>

      <div class="p1-author f12b">{html.escape(author)}</div>
      <div class="p1-nim f12">NIM. {html.escape(nim)}</div>

      <div class="p1-inst f12">
        <div>PROGRAM STUDI INFORMATIKA</div>
        <div>Jurusan Teknik Elektro, Informatika, dan Bisnis</div>
        <div>Fakultas Sains dan Teknologi Informasi</div>
        <div>Institut Teknologi Kalimantan</div>
        <div>Balikpapan, {html.escape(year)}</div>
      </div>
    </div>
  </section>

  <section class="page">
    <img class="bg" src="{bg2.name}" alt="">
    <div class="content center">
      <div class="p2-doc f16b">
        <div>{html.escape(doc_type)}</div>
        <div class="line2">TUGAS AKHIR PROYEK</div>
      </div>

      <div class="p2-title f16b">
        {title_html}
      </div>

      <div class="p2-purpose f12">
        <div>Disusun untuk memenuhi salah satu syarat kelulusan</div>
        <div>memperoleh Gelar Sarjana Komputer</div>
      </div>

      <div class="p2-author">
        <div class="f12b">{html.escape(author)}</div>
        <div class="f12">NIM. {html.escape(nim)}</div>
      </div>

      <div class="p2-adv">
        <div class="f12">Dosen Pembimbing</div>
        <div class="names f12b">
          <div>{html.escape(advisor1)}</div>
          <div>{html.escape(advisor2)}</div>
        </div>
      </div>

      <div class="p2-inst f12">
        <div>PROGRAM STUDI INFORMATIKA</div>
        <div>Jurusan Teknik Elektro, Informatika, dan Bisnis</div>
        <div>Fakultas Sains dan Teknologi Informasi</div>
        <div>Institut Teknologi Kalimantan</div>
        <div>Balikpapan, {html.escape(year)}</div>
      </div>
    </div>
  </section>

  <section class="page">
    <img class="bg" src="{bg3.name}" alt="">
    <div class="p3-content">
      <div class="p3-heading">RIWAYAT PENULIS</div>
      <div class="p3-bio">
        <img class="p3-photo" src="{photo_jpg.name}" alt="Foto Penulis">
        {bio_html}
      </div>
    </div>
  </section>
</body>
</html>
"""


def build_cover_pdf(
    output_pdf,
    seed_cover=DEFAULT_SEED_COVER,
    riwayat_md=DEFAULT_RIWAYAT_MD,
    photo_override=None,
    doc_type="LAPORAN",
    year="2026",
):
    output_pdf = Path(output_pdf).resolve()
    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    riwayat_paras = parse_riwayat_paragraphs(riwayat_md)

    with tempfile.TemporaryDirectory(prefix="ta_cover_") as tmp:
        work_dir = Path(tmp)
        bg1, bg2, bg3, seed_photo = extract_seed_images(seed_cover, work_dir)
        photo_jpg = prepare_author_photo(photo_override or seed_photo, work_dir / "author_3x4.jpg")
        html_path = work_dir / "cover.html"
        html_path.write_text(
            render_cover_html(bg1, bg2, bg3, photo_jpg, riwayat_paras, doc_type=doc_type, year=year),
            encoding="utf-8",
        )
        subprocess.run(
            [
                "google-chrome",
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={output_pdf}",
                str(html_path),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    info = subprocess.check_output(["pdfinfo", str(output_pdf)], text=True)
    m_pg = re.search(r"Pages:\s*(\d+)", info)
    pages = int(m_pg.group(1)) if m_pg else 0
    if pages != 3:
        raise RuntimeError(f"Expected 3-page Cover TA.pdf, got {pages} pages")
    p3_txt = subprocess.check_output(["pdftotext", "-f", "3", "-l", "3", str(output_pdf), "-"], text=True)
    if "RIWAYAT PENULIS" not in p3_txt or "Rizky Irswanda Ramadhana" not in p3_txt:
        raise RuntimeError("Cover TA.pdf Page 3 failed text sanity check")
    print(f"Wrote {output_pdf} (3 pages A4, {output_pdf.stat().st_size:,} bytes)")


def main():
    ap = argparse.ArgumentParser(description="Render 3-page A4 Cover TA.pdf from RIWAYAT_PENULIS.md and tracked seed Cover.")
    ap.add_argument("--output", required=True, help="Output Cover TA.pdf path")
    ap.add_argument("--seed-cover", default=str(DEFAULT_SEED_COVER), help="Tracked seed Cover TA.pdf for ITK banners + photo")
    ap.add_argument("--riwayat-md", default=str(DEFAULT_RIWAYAT_MD), help="Path to RIWAYAT_PENULIS.md")
    ap.add_argument("--photo", default=None, help="Optional replacement portrait photo (auto-cropped 3:4)")
    ap.add_argument("--doc-type", default="LAPORAN", choices=["LAPORAN", "PROPOSAL"])
    ap.add_argument("--year", default="2026")
    args = ap.parse_args()

    build_cover_pdf(
        args.output,
        seed_cover=args.seed_cover,
        riwayat_md=args.riwayat_md,
        photo_override=args.photo,
        doc_type=args.doc_type,
        year=args.year,
    )


if __name__ == "__main__":
    main()
