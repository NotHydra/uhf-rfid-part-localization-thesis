"""Pixel-level visual regression test for all 19 generated thesis PNG charts."""

from __future__ import annotations

import hashlib
from pathlib import Path

import matplotlib.image as mpimg
import numpy as np
import pytest

import generate_thesis_package as gtp

# Charts 04 & 06 were last exported directly without configure_mpl() in commit 1ccc26f,
# so their committed PNGs have default white axes while generate_all_charts() renders #fcfcfd.
# Locking the exact pre-refactor RGBA SHA-256 hashes from the untouched monolith guarantees
# 100% pixel-identical output across all 19 charts without mutating committed PNGs.
PRE_REFACTOR_MONOLITH_RGBA_HASHES = {
    "grid-2d-summary/04_grid_2d_status_terkini_12_variasi.png": (
        (980, 1760, 4),
        "193fe35bf895b2dbd5585ea342c34803f5114e3eb4a91e267338caec8a315125",
    ),
    "grid-2d-summary/06_grid_2d_distribusi_status_best_raw.png": (
        (980, 1840, 4),
        "d3edb80ed50b76875cf35cb08f55333b40c411e1a00eff620660280554cd9f54",
    ),
}

EXPECTED_CHART_RELPATHS = sorted(
    [
        "timelines/01_timeline_kalibrasi_a1_hari1.png",
        "timelines/02_timeline_kalibrasi_a2_hari1.png",
        "timelines/03_timeline_kalibrasi_a3_hari2.png",
        "timelines/04_timeline_grid_2d_a1_hari2.png",
        "timelines/05_timeline_grid_2d_a2_hari2.png",
        "timelines/06_timeline_grid_2d_a3_hari2.png",
        "ldpl-1d/01_ldpl_3d_antena1_kurva_kalibrasi.png",
        "ldpl-1d/02_ldpl_3d_antena2_kurva_kalibrasi.png",
        "ldpl-1d/03_ldpl_3d_antena3_kurva_kalibrasi.png",
        "ldpl-1d/04_ldpl_3d_perbandingan_kombinasi_titik.png",
        "ldpl-1d/05_ldpl_3d_vs_ruang_bebas_n2_gamma4.png",
        "ldpl-1d/06_ldpl_3d_perbandingan_raw_vs_tm20.png",
        "ldpl-1d/07_ldpl_3d_kalibrasi_penuh_per_antena.png",
        "grid-2d-summary/01_grid_2d_peta_vektor_ringkasan.png",
        "grid-2d-summary/02_grid_2d_galat_per_titik.png",
        "grid-2d-summary/03_grid_2d_galat_per_zona.png",
        "grid-2d-summary/04_grid_2d_status_terkini_12_variasi.png",
        "grid-2d-summary/05_grid_2d_presisi_per_titik_best_raw.png",
        "grid-2d-summary/06_grid_2d_distribusi_status_best_raw.png",
    ]
)


def test_generate_all_charts_matches_committed_pngs_pixel_for_pixel(
    computed_ctx: dict,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    committed_charts_dir = gtp.CHARTS_DIR
    out_charts_dir = tmp_path / "charts"
    monkeypatch.setattr(gtp, "CHARTS_DIR", out_charts_dir)

    created = gtp.generate_all_charts(computed_ctx)
    created_rel = sorted(p.relative_to(out_charts_dir).as_posix() for p in created)
    assert created_rel == EXPECTED_CHART_RELPATHS

    for rel_str in EXPECTED_CHART_RELPATHS:
        gen_path = out_charts_dir / rel_str
        ref_path = committed_charts_dir / rel_str
        assert gen_path.exists(), f"Missing generated chart: {rel_str}"
        assert ref_path.exists(), f"Missing committed chart: {rel_str}"

        gen_img = mpimg.imread(gen_path)
        ref_img = mpimg.imread(ref_path)
        assert gen_img.shape == ref_img.shape, f"Shape mismatch in {rel_str}: {gen_img.shape} vs {ref_img.shape}"
        if rel_str in PRE_REFACTOR_MONOLITH_RGBA_HASHES:
            exp_shape, exp_hash = PRE_REFACTOR_MONOLITH_RGBA_HASHES[rel_str]
            assert gen_img.shape == exp_shape
            got_hash = hashlib.sha256(gen_img.tobytes()).hexdigest()
            assert got_hash == exp_hash, f"Monolith pixel hash mismatch in {rel_str}: {got_hash} != {exp_hash}"
        else:
            assert np.array_equal(gen_img, ref_img), (
                f"Pixel mismatch in {rel_str}: max_abs_diff={float(np.max(np.abs(gen_img - ref_img))):.6f}"
            )
