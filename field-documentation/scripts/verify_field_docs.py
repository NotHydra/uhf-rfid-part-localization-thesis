#!/usr/bin/env python3
"""Zero-dependency integrity verifier for uhf-rfid-part-localization-thesis/field-documentation."""

from __future__ import annotations

import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+)$", re.MULTILINE)
ANCHOR_ID_RE = re.compile(r'<a\s+id="([^"]+)"')
STALE_LEGACY_RE = re.compile(
    "|".join(
        [
            r"RANCANGAN-SETUP-REVISI-PROPOSED",
            r"RINGKASAN-ASISTENSI-DOSEN",
            r"sop-pengukuran-setup-proposed",
            r"evaluasi-2d-diagnostik",
            r"validasi-tahap1-setup-proposed",
            r"reports/antena-[123]",
            r"01-statistik-segmen",
            r"02-regresi-ols-final-dan-evaluasi",
            r"03-varian-model-pembanding",
            r"01-diagnostik-port-dan-tag04",
            r"02-eksekusi-9-titik-3x3-dan-audit-db",
            r"03-evaluasi-lls-vs-ruang-bebas-offline",
            r"01-diagnostik-tripod-tag04",
            r"02-eksekusi-part-logam-tag05-dan-tahan-5-menit",
            r"03-evaluasi-lls-offline-vs-ruang-bebas",
            r"01-survei-laser-segitiga-dan-diagnostik-rf-cek2",
            r"02-terobosan-part-baja-dan-validasi-tahap1",
            r"03-katalog-ilustrasi-langkah-uji",
            r"field-documentation/(?:datasets|charts|reports|photos)(?:/|\b)",
        ]
    )
)

AGENTS_MAX_BYTES = 24_000
DOC_MAX_BYTES = 26_624  # 26 KiB


def github_slug(heading: str) -> str:
    s = re.sub(r"`([^`]*)`", r"\1", heading)
    s = re.sub(r"\*+([^*]*)\*+", r"\1", s)
    s = s.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    return re.sub(r"\s+", "-", s)


def get_slugs(md_path: Path, cache: dict[Path, set[str]]) -> set[str]:
    if md_path not in cache:
        text = md_path.read_text(encoding="utf-8")
        slugs = set(ANCHOR_ID_RE.findall(text))
        counts: dict[str, int] = {}
        for heading in HEADING_RE.findall(text):
            base = github_slug(heading)
            if base in counts:
                counts[base] += 1
                slugs.add(f"{base}-{counts[base]}")
            else:
                counts[base] = 0
                slugs.add(base)
        cache[md_path] = slugs
    return cache[md_path]


def extract_local_links(md_path: Path) -> list[tuple[str, str]]:
    text = md_path.read_text(encoding="utf-8")
    targets: list[tuple[str, str]] = []
    for match in LINK_RE.finditer(text):
        raw = match.group(1).strip()
        if not raw or raw.startswith(("http://", "https://", "mailto:")):
            continue
        if "#" in raw:
            path_part, frag = raw.split("#", 1)
        else:
            path_part, frag = raw, ""
        targets.append((path_part.strip(), frag.strip()))
    return targets


def main() -> int:
    field_root = Path(__file__).resolve().parent.parent
    repo_root = field_root.parent
    kra_root = repo_root.parent / "kra-traceability-workspace"
    info_root = kra_root / "information"

    errors: list[str] = []
    referenced_files: set[Path] = set()
    slug_cache: dict[Path, set[str]] = {}

    # 1, 2, 5, 6, 7. Check all Markdown files in field-documentation/
    md_files = sorted(field_root.rglob("*.md"))
    for md in md_files:
        rel = md.relative_to(field_root)
        size = md.stat().st_size
        limit = AGENTS_MAX_BYTES if md.name == "AGENTS.md" else DOC_MAX_BYTES
        if size >= limit:
            errors.append(f"[SIZE] {rel}: {size} B >= {limit} B limit")

        text = md.read_text(encoding="utf-8")
        for idx, line in enumerate(text.splitlines(), 1):
            stale = STALE_LEGACY_RE.search(line)
            if stale:
                errors.append(f"[STALE LEGACY REF] {rel}:{idx} -> {stale.group(0)}")

        for path_part, frag in extract_local_links(md):
            resolved = md.resolve() if not path_part else (md.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"[BROKEN LINK] {rel} -> {path_part}#{frag}" if frag else f"[BROKEN LINK] {rel} -> {path_part}")
                continue
            referenced_files.add(resolved)

            if frag and resolved.is_file() and resolved.suffix == ".md":
                if frag not in get_slugs(resolved, slug_cache):
                    errors.append(f"[BROKEN ANCHOR] {rel} -> {path_part}#{frag}")

            if rel.parts[0] in ("campaigns", "briefings", "optimization-experiments", "thesis"):
                office_dir = (field_root / "office-experiments").resolve()
                if resolved == office_dir or office_dir in resolved.parents:
                    errors.append(f"[QUARANTINE LEAK] {rel} -> {path_part}")

            if (len(rel.parts) >= 2 and rel.parts[0] == "campaigns" and rel.parts[1] == "02-revised-v2") or rel.parts[0] in ("optimization-experiments", "thesis"):
                v1_datasets = (field_root / "campaigns" / "01-baseline-v1" / "datasets").resolve()
                if resolved == v1_datasets or v1_datasets in resolved.parents:
                    errors.append(f"[CROSS-CAMPAIGN DATASET LEAK] {rel} -> {path_part}")

    # Check cross-links and stale references from ../kra-traceability-workspace/information/*.md
    info_links_checked = 0
    if info_root.exists():
        for md in sorted(info_root.rglob("*.md")):
            rel = f"../kra-traceability-workspace/{md.relative_to(kra_root)}"
            text = md.read_text(encoding="utf-8")
            for idx, line in enumerate(text.splitlines(), 1):
                stale = STALE_LEGACY_RE.search(line)
                if stale:
                    errors.append(f"[STALE LEGACY REF] {rel}:{idx} -> {stale.group(0)}")
            for path_part, frag in extract_local_links(md):
                if "field-documentation" not in path_part:
                    continue
                info_links_checked += 1
                resolved = (md.parent / path_part).resolve()
                if not resolved.exists():
                    errors.append(f"[BROKEN INFO LINK] {rel} -> {path_part}")
                else:
                    referenced_files.add(resolved)
                    if frag and resolved.is_file() and resolved.suffix == ".md":
                        if frag not in get_slugs(resolved, slug_cache):
                            errors.append(f"[BROKEN INFO ANCHOR] {rel} -> {path_part}#{frag}")

    # 3. Dataset catalog coverage: every CSV must be referenced in its owning README.md
    csv_files = sorted(field_root.rglob("*.csv"))
    for csv in csv_files:
        owner_readme = csv.parent.parent / "README.md"
        if not owner_readme.exists():
            errors.append(f"[MISSING OWNER README] {csv.relative_to(field_root)}")
            continue
        owner_refs = {(owner_readme.parent / p).resolve() for p, _ in extract_local_links(owner_readme) if p}
        if csv.resolve() not in owner_refs:
            errors.append(
                f"[UNCATALOGED CSV] {csv.relative_to(field_root)} not linked in {owner_readme.relative_to(field_root)}"
            )

    # 4. Chart & photo coverage: every PNG and JPG must be referenced in at least one Markdown doc
    png_files = sorted(field_root.rglob("*.png"))
    for png in png_files:
        if png.resolve() not in referenced_files:
            errors.append(f"[ORPHAN PNG] {png.relative_to(field_root)}")

    jpg_files = sorted(field_root.rglob("*.jpg"))
    for jpg in jpg_files:
        if jpg.resolve() not in referenced_files:
            errors.append(f"[ORPHAN JPG] {jpg.relative_to(field_root)}")

    print(
        f"Checked {len(md_files)} field-doc MDs, {info_links_checked} information/ cross-links, "
        f"{len(csv_files)} CSVs, {len(png_files)} PNGs, {len(jpg_files)} JPGs."
    )
    if errors:
        print(f"FAILED with {len(errors)} issue(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        "OK: 0 broken links/anchors, 0 stale legacy refs, 0 byte-limit violations, "
        "0 orphan assets, 0 isolation leaks."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
