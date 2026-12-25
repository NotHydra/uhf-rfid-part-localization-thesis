"""Pixel-level visual regression test for all 38 generated thesis PNG charts (20 primary + 18 modular)."""

from __future__ import annotations

from pathlib import Path

import matplotlib.image as mpimg
import numpy as np
import pytest

import generate_thesis_package as gtp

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
        "ldpl-1d/05_ldpl_3d_kalibrasi_penuh_per_antena.png",
        "ldpl-1d/06_ldpl_3d_kalibrasi_terbaik_per_antena.png",
        "ldpl-1d/07_ldpl_3d_perbandingan_tiga_model_dan_friis.png",
        "ldpl-1d/08_ldpl_3d_model_teoretis_friis_per_antena.png",
        "ldpl-1d/per-antenna/friis_a1.png",
        "ldpl-1d/per-antenna/friis_a2.png",
        "ldpl-1d/per-antenna/friis_a3.png",
        "ldpl-1d/per-antenna/kalibrasi_penuh_a1.png",
        "ldpl-1d/per-antenna/kalibrasi_penuh_a2.png",
        "ldpl-1d/per-antenna/kalibrasi_penuh_a3.png",
        "ldpl-1d/per-antenna/kombinasi_titik_a1.png",
        "ldpl-1d/per-antenna/kombinasi_titik_a2.png",
        "ldpl-1d/per-antenna/kombinasi_titik_a3.png",
        "ldpl-1d/per-antenna/kalibrasi_terbaik_a1.png",
        "ldpl-1d/per-antenna/kalibrasi_terbaik_a2.png",
        "ldpl-1d/per-antenna/kalibrasi_terbaik_a3.png",
        "ldpl-1d/per-antenna/perbandingan_3_model_a1.png",
        "ldpl-1d/per-antenna/perbandingan_3_model_a2.png",
        "ldpl-1d/per-antenna/perbandingan_3_model_a3.png",
        "grid-2d-summary/01_grid_2d_peta_vektor_ringkasan.png",
        "grid-2d-summary/02_grid_2d_galat_per_titik.png",
        "grid-2d-summary/03_grid_2d_galat_per_zona.png",
        "grid-2d-summary/04_grid_2d_status_terkini_3_model.png",
        "grid-2d-summary/05_grid_2d_presisi_per_titik_best_raw.png",
        "grid-2d-summary/06_grid_2d_distribusi_status_best_raw.png",
        "grid-2d-summary/per-model/peta_vektor_friis.png",
        "grid-2d-summary/per-model/peta_vektor_kalibrasi_penuh.png",
        "grid-2d-summary/per-model/peta_vektor_kalibrasi_terbaik.png",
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
        assert np.array_equal(gen_img, ref_img), (
            f"Pixel mismatch in {rel_str}: max_abs_diff={float(np.max(np.abs(gen_img - ref_img))):.6f}"
        )
