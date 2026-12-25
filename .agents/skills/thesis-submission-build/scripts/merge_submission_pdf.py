#!/usr/bin/env python3
"""Merge Cover TA.pdf (pages 1-2 + page 3) with main report PDF using Ghostscript prepress settings."""

import argparse
import re
import subprocess
import tempfile
from pathlib import Path

DEFAULT_TITLE = "Draft Laporan TA - Rizky Irswanda Ramadhana - 11231089"
DEFAULT_AUTHOR = "Rizky Irswanda Ramadhana"
DEFAULT_SUBJECT = (
    "Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID "
    "Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area "
    "Pre-Machining PT Komatsu Remanufacturing Asia"
)


def _pdf_page_count(pdf_path):
    info = subprocess.check_output(["pdfinfo", str(pdf_path)], text=True)
    m = re.search(r"Pages:\s*(\d+)", info)
    if not m:
        raise RuntimeError(f"Unable to read page count from {pdf_path}")
    return int(m.group(1))


def _ps_escape(s):
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def merge_submission_pdf(
    cover_pdf,
    report_pdf,
    output_pdf,
    title=DEFAULT_TITLE,
    author=DEFAULT_AUTHOR,
    subject=DEFAULT_SUBJECT,
):
    cover_pdf = Path(cover_pdf).resolve()
    report_pdf = Path(report_pdf).resolve()
    output_pdf = Path(output_pdf).resolve()
    output_pdf.parent.mkdir(parents=True, exist_ok=True)

    cover_pages = _pdf_page_count(cover_pdf)
    report_pages = _pdf_page_count(report_pdf)
    if cover_pages != 3:
        raise RuntimeError(f"Expected 3-page Cover TA.pdf, got {cover_pages} pages")

    with tempfile.TemporaryDirectory(prefix="ta_merge_") as tmp:
        work_dir = Path(tmp)
        subprocess.run(
            ["pdfseparate", str(cover_pdf), str(work_dir / "part-%d.pdf")],
            check=True,
        )
        meta_ps = work_dir / "meta.ps"
        meta_ps.write_text(
            f"[ /Title ({_ps_escape(title)})\n"
            f"  /Author ({_ps_escape(author)})\n"
            f"  /Subject ({_ps_escape(subject)})\n"
            f"  /DOCINFO pdfmark\n",
            encoding="utf-8",
        )
        subprocess.run(
            [
                "gs",
                "-dBATCH",
                "-dNOPAUSE",
                "-q",
                "-sDEVICE=pdfwrite",
                "-dPDFSETTINGS=/prepress",
                "-dDetectDuplicateImages=true",
                f"-sOutputFile={output_pdf}",
                str(work_dir / "part-1.pdf"),
                str(work_dir / "part-2.pdf"),
                str(report_pdf),
                str(work_dir / "part-3.pdf"),
                str(meta_ps),
            ],
            check=True,
        )

    merged_pages = _pdf_page_count(output_pdf)
    expected_pages = report_pages + 3
    if merged_pages != expected_pages:
        raise RuntimeError(f"Merged page count mismatch: expected {expected_pages}, got {merged_pages}")

    tail_txt = subprocess.check_output(
        ["pdftotext", "-f", str(merged_pages), "-l", str(merged_pages), str(output_pdf), "-"],
        text=True,
    )
    if "RIWAYAT PENULIS" not in tail_txt:
        raise RuntimeError("Final page of merged PDF does not contain RIWAYAT PENULIS")

    print(
        f"Merged {output_pdf} ({merged_pages} pages = 2 cover + {report_pages} report + 1 riwayat, "
        f"{output_pdf.stat().st_size:,} bytes)"
    )


def main():
    ap = argparse.ArgumentParser(description="Merge Cover TA.pdf and compiled report PDF with Ghostscript /prepress.")
    ap.add_argument("--cover", required=True, help="3-page Cover TA.pdf")
    ap.add_argument("--report", required=True, help="Compiled report PDF")
    ap.add_argument("--output", required=True, help="Merged Draft Laporan TA PDF output path")
    ap.add_argument("--title", default=DEFAULT_TITLE)
    ap.add_argument("--author", default=DEFAULT_AUTHOR)
    ap.add_argument("--subject", default=DEFAULT_SUBJECT)
    args = ap.parse_args()

    merge_submission_pdf(args.cover, args.report, args.output, title=args.title, author=args.author, subject=args.subject)


if __name__ == "__main__":
    main()
