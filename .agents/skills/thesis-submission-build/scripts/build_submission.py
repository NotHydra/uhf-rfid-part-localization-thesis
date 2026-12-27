#!/usr/bin/env python3
"""End-to-end orchestrator for Final TA submission deliverables (DOCX, PDF, Cover TA, Merged PDF, QA PNGs)."""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[3]
VERIFY_SCRIPT = REPO_ROOT / ".agents" / "skills" / "manuscript-drafting-ops" / "scripts" / "verify_manuscript.py"
ROOT_COVER_PATH = REPO_ROOT / "thesis" / "submissions" / "final-report" / "Cover TA.pdf"

DOCX_FILENAME = "11231089_Tugas Akhir_Skema Proyek.docx"
PDF_FILENAME = "11231089_Tugas Akhir_Skema Proyek.pdf"
COVER_FILENAME = "Cover TA.pdf"
MERGED_FILENAME = "Draft Laporan TA_Rizky Irswanda Ramadhana_11231089.pdf"


def run_step(label, cmd):
    print(f"\n==> {label}")
    res = subprocess.run(cmd, cwd=str(REPO_ROOT))
    if res.returncode != 0:
        raise RuntimeError(f"Step failed ({res.returncode}): {label}")


def convert_docx_to_pdf(docx_path, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target_pdf = out_dir / (Path(docx_path).stem + ".pdf")
    # Convert inside a clean temp directory (avoids LibreOffice 0x11b overwrite failures on existing/open PDFs)
    with tempfile.TemporaryDirectory(prefix="lo_prof_") as prof, tempfile.TemporaryDirectory(prefix="lo_out_") as lo_out:
        proc = subprocess.run(
            [
                "soffice",
                f"-env:UserInstallation=file://{prof}",
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                lo_out,
                str(docx_path),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        if proc.stdout:
            print(proc.stdout.strip())
        if proc.stderr:
            print(proc.stderr.strip(), file=sys.stderr)
        if "impl_store" in (proc.stdout + proc.stderr) or "Error: Please verify input parameters" in (proc.stdout + proc.stderr):
            raise RuntimeError(f"LibreOffice PDF export error:\n{proc.stdout}\n{proc.stderr}")
        tmp_pdf = Path(lo_out) / (Path(docx_path).stem + ".pdf")
        if not tmp_pdf.is_file() or tmp_pdf.stat().st_size < 1024:
            raise RuntimeError(f"LibreOffice did not emit expected PDF at {tmp_pdf}")
        shutil.copy2(tmp_pdf, target_pdf)
    return target_pdf


def main():
    ap = argparse.ArgumentParser(description="Build complete Final TA submission bundle.")
    ap.add_argument("--out-dir", required=True, help="Output directory for DOCX, PDF, Cover TA, and Merged PDF")
    ap.add_argument("--seed-docx", default=None, help="Optional explicit seed DOCX (defaults to latest tracked)")
    ap.add_argument("--seed-cover", default=str(ROOT_COVER_PATH), help="Seed Cover TA.pdf for ITK banners + photo")
    ap.add_argument("--photo", default=None, help="Optional replacement author photo for Riwayat Penulis")
    ap.add_argument("--signature", default=None, help="Optional transparent PNG signature image for front-matter signing blocks (omit for unsigned public builds)")
    ap.add_argument("--year", default="2026", help="Cover year (default: 2026)")
    ap.add_argument("--skip-preflight", action="store_true", help="Skip verify_manuscript.py pre-flight")
    ap.add_argument("--sync-manuscript", action="store_true", help="Sync measured page numbers into DAFTAR_ISI/GAMBAR/TABEL.md")
    ap.add_argument("--update-root-cover", action="store_true", help="Also copy built Cover TA.pdf to thesis/submissions/final-report/Cover TA.pdf")
    ap.add_argument("--render-qa-dir", default=None, help="Optional directory to render 150 DPI PNGs of merged PDF for visual QA")
    ap.add_argument("--max-passes", type=int, default=3, help="Max convergence passes for page_map parity (default: 3)")
    args = ap.parse_args()

    if args.signature:
        sig_path = Path(args.signature).resolve()
        if not sig_path.is_file():
            raise FileNotFoundError(f"Signature image not found: {sig_path}")
    else:
        sig_path = None

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    if not args.skip_preflight:
        run_step("Pre-flight: verify_manuscript.py", [sys.executable, str(VERIFY_SCRIPT)])

    final_docx = out_dir / DOCX_FILENAME
    final_pdf = out_dir / PDF_FILENAME
    final_cover = out_dir / COVER_FILENAME
    final_merged = out_dir / MERGED_FILENAME

    with tempfile.TemporaryDirectory(prefix="ta_build_") as tmp:
        tmp_dir = Path(tmp)
        prev_map = None
        converged = False

        for p_idx in range(1, args.max_passes + 1):
            is_first = p_idx == 1
            work_docx = tmp_dir / f"pass{p_idx}.docx" if is_first else final_docx
            cmd_docx = [sys.executable, str(SCRIPT_DIR / "build_docx.py"), "--output", str(work_docx)]
            if args.seed_docx:
                cmd_docx += ["--source", args.seed_docx]
            if sig_path:
                cmd_docx += ["--signature", str(sig_path)]
            if prev_map:
                cmd_docx += ["--page-map", str(prev_map)]
            run_step(f"Pass {p_idx}: build_docx.py", cmd_docx)

            print(f"\n==> Pass {p_idx}: LibreOffice Writer PDF conversion")
            pdf_dir = tmp_dir if is_first else out_dir
            work_pdf = convert_docx_to_pdf(work_docx, pdf_dir)

            cur_map = tmp_dir / f"page_map_pass{p_idx}.json"
            cmd_ext = [
                sys.executable,
                str(SCRIPT_DIR / "extract_page_map.py"),
                "--pdf",
                str(work_pdf),
                "--output-json",
                str(cur_map),
            ]
            if prev_map:
                cmd_ext += ["--verify-parity", str(prev_map)]
            print(f"\n==> Pass {p_idx}: extract_page_map.py")
            res = subprocess.run(cmd_ext, cwd=str(REPO_ROOT))
            if res.returncode == 0 and prev_map is not None:
                converged = True
                prev_map = cur_map
                break
            elif res.returncode == 0 and prev_map is None:
                prev_map = cur_map
            elif res.returncode == 3 and p_idx < args.max_passes:
                print(f"Page numbers shifted on Pass {p_idx}; retrying Pass {p_idx + 1} with refreshed map...")
                prev_map = cur_map
            else:
                raise RuntimeError(f"extract_page_map.py failed with code {res.returncode} on Pass {p_idx}")

        if not converged:
            raise RuntimeError(f"Page map did not converge within {args.max_passes} passes")

        shutil.copy2(prev_map, out_dir / "page_map.json")

        if args.sync_manuscript:
            run_step(
                "Sync measured page numbers into thesis/manuscript/DAFTAR_*.md",
                [
                    sys.executable,
                    str(SCRIPT_DIR / "extract_page_map.py"),
                    "--pdf",
                    str(final_pdf),
                    "--output-json",
                    str(out_dir / "page_map.json"),
                    "--verify-parity",
                    str(out_dir / "page_map.json"),
                    "--sync-manuscript",
                ],
            )

    cmd_cover = [
        sys.executable,
        str(SCRIPT_DIR / "build_cover.py"),
        "--output",
        str(final_cover),
        "--seed-cover",
        args.seed_cover,
        "--year",
        args.year,
    ]
    if args.photo:
        cmd_cover += ["--photo", args.photo]
    run_step("Build 3-page Cover TA.pdf", cmd_cover)

    if args.update_root_cover and final_cover.resolve() != ROOT_COVER_PATH.resolve():
        shutil.copy2(final_cover, ROOT_COVER_PATH)
        print(f"Updated root cover: {ROOT_COVER_PATH}")

    run_step(
        "Merge Cover TA + Report PDF via Ghostscript /prepress",
        [
            sys.executable,
            str(SCRIPT_DIR / "merge_submission_pdf.py"),
            "--cover",
            str(final_cover),
            "--report",
            str(final_pdf),
            "--output",
            str(final_merged),
        ],
    )

    if args.render_qa_dir:
        qa_dir = Path(args.render_qa_dir).resolve()
        qa_dir.mkdir(parents=True, exist_ok=True)
        run_step(
            f"Render 150 DPI QA PNGs to {qa_dir}",
            ["pdftoppm", "-png", "-r", "150", str(final_merged), str(qa_dir / "page")],
        )

    print("\n" + "=" * 60)
    print(f"SUBMISSION BUILD COMPLETE: {out_dir}")
    for f in (final_docx, final_pdf, final_cover, final_merged):
        print(f"  - {f.name}: {f.stat().st_size:,} bytes")
    print("=" * 60)


if __name__ == "__main__":
    main()
