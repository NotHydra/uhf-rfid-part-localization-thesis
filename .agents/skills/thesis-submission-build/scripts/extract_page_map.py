#!/usr/bin/env python3
"""Extract exact Roman/Arabic page numbers from LibreOffice PDF output and optionally sync DAFTAR_*.md."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import build_docx as bd  # noqa: E402

REPO_ROOT = SCRIPT_DIR.parents[3]
DEFAULT_MS_DIR = REPO_ROOT / "thesis" / "manuscript"

FRONT_TITLES = [
    ("PERNYATAAN ORISINALITAS TUGAS AKHIR", "PERNYATAAN ORISINALITAS"),
    ("PERNYATAAN PERSETUJUAN PUBLIKASI TUGAS AKHIR UNTUK KEPENTINGAN AKADEMIS", "PERSETUJUAN PUBLIKASI"),
    ("LEMBAR PENGESAHAN", "LEMBAR PENGESAHAN"),
    ("KATA PENGANTAR", "KATA PENGANTAR"),
    ("ABSTRAK", "ABSTRAK"),
    ("ABSTRACT", "ABSTRACT"),
    ("DAFTAR ISI", "DAFTAR ISI"),
    ("DAFTAR GAMBAR", "DAFTAR GAMBAR"),
    ("DAFTAR TABEL", "DAFTAR TABEL"),
    ("DAFTAR NOTASI", "DAFTAR NOTASI"),
]


def parse_dot_leader_pages(page_slice):
    lines = []
    for p in page_slice:
        plines = [l.strip() for l in p.splitlines() if l.strip()]
        if plines and re.fullmatch(r"[ivxlcdm]+|\d+", plines[-1]):
            plines = plines[:-1]
        for l in plines:
            if l in ("DAFTAR ISI", "DAFTAR GAMBAR", "DAFTAR TABEL"):
                continue
            lines.append(l)
    entries = []
    buf = []
    for l in lines:
        buf.append(l)
        m = re.search(r"\.{2,}\s*([ivxlcdm]+|\d+|—)$", l)
        if m:
            pg = m.group(1)
            entries.append((" ".join(buf), pg))
            buf = []
    if buf:
        raise RuntimeError(f"Unclosed dot-leader buffer in PDF index pages: {buf}")
    return entries


def collect_expected_keys(ms_dir):
    ms_dir = Path(ms_dir)
    toc_headings = []
    fig_labels = []
    tbl_labels = []

    def _collect(blocks):
        for btype, val in blocks:
            if btype in ("h1", "h2", "h3"):
                toc_headings.append(val)
            elif btype == "fig_cap":
                fig_labels.append(val[0])
            elif btype == "tbl_cap":
                tbl_labels.append(val[0])

    for _chap_num, idx_name in bd.iter_chapter_indices(ms_dir):
        idx_lines = (ms_dir / idx_name).read_text(encoding="utf-8").splitlines()
        intro_lines = []
        sub_links = []
        in_list = False
        for line in idx_lines:
            if line.strip() == "## Daftar Subbab":
                in_list = True
                continue
            if not in_list:
                intro_lines.append(line)
            else:
                m = re.match(r"^\s*-\s+\[[^\]]+\]\(([^)]+)\)", line)
                if m:
                    sub_links.append(m.group(1))
        _collect(bd.parse_md_lines(intro_lines))
        for rel_file in sub_links:
            _collect(bd.parse_md_blocks(ms_dir / rel_file))

    toc_headings.append("DAFTAR PUSTAKA")
    _collect(bd.parse_md_blocks(ms_dir / "LAMPIRAN.md"))
    has_riwayat = (ms_dir / "RIWAYAT_PENULIS.md").is_file()
    return toc_headings, fig_labels, tbl_labels, has_riwayat


def detect_sparse_pages(pdf_pages):
    """Detect blank or near-blank pages (only a page number or < 15 non-whitespace chars)."""
    sparse = []
    for idx, ptxt in enumerate(pdf_pages, 1):
        lines = [l.strip() for l in ptxt.splitlines() if l.strip()]
        non_footer = lines[:-1] if (lines and re.fullmatch(r"[ivxlcdm]+|\d+", lines[-1])) else lines
        joined = "".join(non_footer)
        if len(joined) < 15:
            sparse.append((idx, lines[:3]))
    return sparse


def extract_page_map(pdf_path, ms_dir=DEFAULT_MS_DIR):
    pdf_path = Path(pdf_path)
    txt = subprocess.check_output(["pdftotext", str(pdf_path), "-"], text=True)
    pdf_pages = txt.split("\f")
    if pdf_pages and not pdf_pages[-1].strip():
        pdf_pages.pop()

    # 1. Front-matter Roman footers
    front_map = {}
    body_start_idx = None
    for idx, ptxt in enumerate(pdf_pages):
        lines = [l.strip() for l in ptxt.splitlines() if l.strip()]
        if not lines:
            continue
        if lines[0].startswith("BAB 1"):
            body_start_idx = idx
            break
        footer = lines[-1]
        blob = " ".join(lines).upper()
        for full_title, marker in FRONT_TITLES:
            if full_title not in front_map:
                if marker == "ABSTRAK" and "ABSTRACT" in lines[0:4]:
                    continue
                if marker in lines[0].upper() or (marker in ("ABSTRAK", "ABSTRACT") and marker in blob):
                    front_map[full_title] = footer

    if body_start_idx is None:
        raise RuntimeError("Could not find 'BAB 1' start page in PDF text")
    missing_front = set(t for t, _ in FRONT_TITLES) - set(front_map)
    if missing_front:
        raise RuntimeError(f"Missing front-matter titles in PDF: {sorted(missing_front)}")

    # 2. Extract dot-leader entries from DAFTAR ISI / GAMBAR / TABEL
    toc_start = next(i for i, p in enumerate(pdf_pages) if p.lstrip().startswith("DAFTAR ISI"))
    lof_start = next(i for i, p in enumerate(pdf_pages) if p.lstrip().startswith("DAFTAR GAMBAR"))
    lot_start = next(i for i, p in enumerate(pdf_pages) if p.lstrip().startswith("DAFTAR TABEL"))
    not_start = next(i for i, p in enumerate(pdf_pages) if p.lstrip().startswith("DAFTAR NOTASI"))

    toc_pdf_entries = parse_dot_leader_pages(pdf_pages[toc_start:lof_start])
    lof_pdf_entries = parse_dot_leader_pages(pdf_pages[lof_start:lot_start])
    lot_pdf_entries = parse_dot_leader_pages(pdf_pages[lot_start:not_start])

    toc_headings, fig_labels, tbl_labels, has_riwayat = collect_expected_keys(ms_dir)
    body_toc_pdf_entries = toc_pdf_entries[len(FRONT_TITLES):]
    if has_riwayat and body_toc_pdf_entries and body_toc_pdf_entries[-1][0].upper().startswith("RIWAYAT PENULIS"):
        body_toc_pdf_entries = body_toc_pdf_entries[:-1]

    if len(toc_headings) != len(body_toc_pdf_entries):
        raise RuntimeError(f"TOC count mismatch: manuscript={len(toc_headings)} vs PDF={len(body_toc_pdf_entries)}")
    if len(fig_labels) != len(lof_pdf_entries):
        raise RuntimeError(f"LOF count mismatch: manuscript={len(fig_labels)} vs PDF={len(lof_pdf_entries)}")
    if len(tbl_labels) != len(lot_pdf_entries):
        raise RuntimeError(f"LOT count mismatch: manuscript={len(tbl_labels)} vs PDF={len(lot_pdf_entries)}")

    headings_map = {}
    for key, (pdf_line, pg) in zip(toc_headings, body_toc_pdf_entries):
        k_norm = re.sub(r"[*`]", "", key).split()[0]
        if not pdf_line.startswith(k_norm):
            raise RuntimeError(f"Heading mismatch: {key!r} vs {pdf_line!r}")
        headings_map[key] = pg

    figures_map = {}
    for lbl, (pdf_line, pg) in zip(fig_labels, lof_pdf_entries):
        if not pdf_line.startswith(lbl):
            raise RuntimeError(f"Figure mismatch: {lbl!r} vs {pdf_line!r}")
        figures_map[lbl] = pg

    tables_map = {}
    for lbl, (pdf_line, pg) in zip(tbl_labels, lot_pdf_entries):
        if not pdf_line.startswith(lbl):
            raise RuntimeError(f"Table mismatch: {lbl!r} vs {pdf_line!r}")
        tables_map[lbl] = pg

    # Verify strict monotonic Arabic page ordering
    for name, mp, keys in (
        ("headings", headings_map, toc_headings),
        ("figures", figures_map, fig_labels),
        ("tables", tables_map, tbl_labels),
    ):
        nums = [int(mp[k]) for k in keys]
        for a, b, ka, kb in zip(nums, nums[1:], keys, keys[1:]):
            if a > b:
                raise RuntimeError(f"Non-monotonic page numbers in {name}: {ka}={a} > {kb}={b}")

    # Measure last Arabic body page from final page of PDF
    last_page_lines = [l.strip() for l in pdf_pages[-1].splitlines() if l.strip()]
    last_arabic = int(last_page_lines[-1]) if (last_page_lines and last_page_lines[-1].isdigit()) else (len(pdf_pages) - body_start_idx)
    back_map = {}
    if has_riwayat:
        back_map["RIWAYAT PENULIS"] = str(last_arabic + 1)

    sparse = detect_sparse_pages(pdf_pages)
    meta = {
        "total_pdf_pages": len(pdf_pages),
        "front_pages": body_start_idx,
        "body_pages": last_arabic,
        "sparse_pages": sparse,
    }
    return {
        "front": front_map,
        "headings": headings_map,
        "figures": figures_map,
        "tables": tables_map,
        "back": back_map,
        "_meta": meta,
    }


def _norm_key(s):
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).strip()


def sync_manuscript_indices(page_map, ms_dir=DEFAULT_MS_DIR):
    """Synchronize measured Roman/Arabic page numbers back into DAFTAR_ISI/GAMBAR/TABEL.md."""
    ms_dir = Path(ms_dir)
    # 1. DAFTAR_ISI.md
    front_lookup = {_norm_key(k).upper(): v for k, v in page_map["front"].items()}
    head_lookup = {_norm_key(k): v for k, v in page_map["headings"].items()}
    back_lookup = {_norm_key(k).upper(): v for k, v in page_map.get("back", {}).items()}

    isi_path = ms_dir / "DAFTAR_ISI.md"
    new_isi = []
    for line in isi_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\|\s*\[([^\]]+)\]\([^)]+\)\s*\|\s*)(\*{0,2})([^|*]+?)(\*{0,2})(\s*\|)$", line)
        if m:
            prefix, label, b1, _old_pg, b2, suffix = m.groups()
            norm = _norm_key(label)
            if norm.upper() in front_lookup:
                pg = front_lookup[norm.upper()]
            elif norm.upper() in back_lookup:
                pg = back_lookup[norm.upper()]
            elif norm in head_lookup:
                pg = head_lookup[norm]
            else:
                raise RuntimeError(f"Unmatched DAFTAR_ISI.md row: {label!r}")
            new_isi.append(f"{prefix}{b1}{pg}{b2}{suffix}")
        else:
            new_isi.append(line)
    isi_path.write_text("\n".join(new_isi) + "\n", encoding="utf-8")

    # 2. DAFTAR_GAMBAR.md & DAFTAR_TABEL.md
    for fname, mp_key in (("DAFTAR_GAMBAR.md", "figures"), ("DAFTAR_TABEL.md", "tables")):
        fpath = ms_dir / fname
        mp = page_map[mp_key]
        out_lines = []
        matched = 0
        for line in fpath.read_text(encoding="utf-8").splitlines():
            m = re.match(
                r"^(\|\s*(?:\*\*|\[)((?:Gambar|Tabel)\s+\d+\.\d+\.)(?:\*\*|\]\([^)]+\))\s*\|[^|]+\|\s*)([^|]+?)(\s*\|)$",
                line,
            )
            if m:
                prefix, lbl, _old_pg, suffix = m.groups()
                if lbl not in mp:
                    raise RuntimeError(f"Unmatched {fname} entry: {lbl!r}")
                out_lines.append(f"{prefix}{mp[lbl]}{suffix}")
                matched += 1
            else:
                out_lines.append(line)
        if matched != len(mp):
            raise RuntimeError(f"{fname} sync mismatch: updated {matched} rows, expected {len(mp)}")
        fpath.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"Synced DAFTAR_ISI.md, DAFTAR_GAMBAR.md, and DAFTAR_TABEL.md in {ms_dir}")


def strip_meta(pm):
    return {k: v for k, v in pm.items() if k != "_meta"}


def main():
    ap = argparse.ArgumentParser(description="Extract exact page map from LibreOffice PDF and verify parity.")
    ap.add_argument("--pdf", required=True, help="LibreOffice-rendered report PDF")
    ap.add_argument("--output-json", required=True, help="Output page_map JSON path")
    ap.add_argument("--manuscript-dir", default=str(DEFAULT_MS_DIR), help="Path to thesis/manuscript directory")
    ap.add_argument("--verify-parity", default=None, help="Compare against expected page_map JSON and fail on drift")
    ap.add_argument("--sync-manuscript", action="store_true", help="Write measured pages into DAFTAR_ISI/GAMBAR/TABEL.md")
    ap.add_argument("--allow-sparse", action="store_true", help="Do not fail if sparse pages are detected")
    args = ap.parse_args()

    pm = extract_page_map(args.pdf, ms_dir=args.manuscript_dir)
    out_path = Path(args.output_json)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(pm, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    meta = pm["_meta"]
    print(
        f"Extracted {out_path} | Total PDF pages: {meta['total_pdf_pages']} "
        f"(front={meta['front_pages']}, body=1..{meta['body_pages']}) | "
        f"Headings={len(pm['headings'])}, Figures={len(pm['figures'])}, Tables={len(pm['tables'])}, "
        f"Sparse={meta['sparse_pages']}"
    )

    if meta["sparse_pages"] and not args.allow_sparse:
        print(f"ERROR: Blank/sparse pages detected: {meta['sparse_pages']}", file=sys.stderr)
        sys.exit(2)

    if args.verify_parity:
        expected = json.loads(Path(args.verify_parity).read_text(encoding="utf-8"))
        exact = strip_meta(pm) == strip_meta(expected)
        print(f"Exact page_map parity: {exact}")
        if not exact:
            for section in ("front", "headings", "figures", "tables", "back"):
                a = expected.get(section, {})
                b = pm.get(section, {})
                for k in sorted(set(a) | set(b)):
                    if a.get(k) != b.get(k):
                        print(f"  DRIFT [{section}] {k}: {a.get(k)!r} -> {b.get(k)!r}", file=sys.stderr)
            sys.exit(3)

    if args.sync_manuscript:
        sync_manuscript_indices(pm, ms_dir=args.manuscript_dir)


if __name__ == "__main__":
    main()
