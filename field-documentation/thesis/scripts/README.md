# Panduan Modul Generator Paket Data Skripsi (`scripts/`)

Direktori ini memuat generator deterministik (`stdlib` + `numpy` + `matplotlib`, tanpa `pandas` dan tanpa `scipy`) untuk membangun serta mengaudit seluruh tabel CSV (`results/`), grafik PNG (`charts/`), dan laporan (`reports/`) di [`field-documentation/thesis/`](../README.md).

Skrip utama [`generate_thesis_package.py`](generate_thesis_package.py) berperan sebagai titik masuk CLI tipis dan *facade* kompatibel-mundur, sedangkan seluruh logika dipecah secara granular berdasarkan domain di dalam paket `thesis_package/`.

---

## 1. Peta Konsep Tugas Akhir ke Lokasi Kode

| Konsep / Metode pada Naskah TA | Modul Python | Fungsi / Konstanta Utama |
| :--- | :--- | :--- |
| Konstanta fisik Setup v2 (`ANCHORS_2D`, $\Delta h$, `EPS_MAX = 2,26 m`, `M_MIN = 5`, *window* kalibrasi & `U01–U09`) | `thesis_package/config.py` | `ANCHORS_2D`, `DH_DAY1`, `DH_DAY2`, `EPS_MAX`, `A1_DAY1_WINDOWS`..`A3_DAY2_WINDOWS`, `U_GRID` |
| Format angka Indonesia, parser waktu WITA, dan baca/tulis CSV | `thesis_package/io_utils.py` | `fmt_id`, `fmt_int_id`, `parse_ts`, `load_csv_rows`, `write_csv` |
| Prapemrosesan *Truncated Mean* (`TM20`, $\alpha = 0{,}20$) | `thesis_package/signal_processing.py` | `truncated_mean` |
| Kalibrasi 1D 3D-LDPL berbasis OLS (`RAW_POOLED_OLS` & `TM20_POINT_OLS`) | `thesis_package/ldpl.py` | `fit_raw_pooled_ldpl`, `fit_tm20_point_ldpl` |
| Inversi 3D-LDPL ke jarak bidang $d_{xy}$, *clamping* ($d_{3\text{D}} < \Delta h \Rightarrow d_{xy} = 0$), & model Friis *backscatter* dua arah ($1/d^4$) | `thesis_package/ldpl.py` | `invert_3d_ldpl`, `compute_friis_two_way_backscatter_dbm`, `ldpl_eq_str`, `ldpl_eq_tex` |
| Pencarian kombinatorial `2.065` subset titik kalibrasi ($n_i > 0$, $\text{df} = k - 2 \ge 2$, Opsi A) | `thesis_package/combination_search.py` | `run_combination_search_for_antenna` |
| Trilaterasi tertutup `LLS_2D` ($\mathbf{A}\mathbf{p} = \mathbf{b}$) & residu geometris $\chi^2$ | `thesis_package/trilateration.py` | `solve_2d_lls`, `geom_residual_2d` |
| Ekstraksi *window* 1D, CSV `01`–`03`, audit $d_{3\text{D}}$ vs. $d_{xy}$, & galat jarak radial 1D | `thesis_package/evaluation_1d.py` | `extract_calibration_windows`, `run_all_antenna_combination_searches`, `build_selected_models_dxy_audit`, `build_model_registry`, `evaluate_1d_radial_accuracy` |
| Evaluasi 2D `U01–U09` (*settled* CSV `04` & *sliding window* `2,5 s`/`3,0 s` CSV `05`, `TERKINI`/`TERTAHAN`, $s_{xy}$) | `thesis_package/evaluation_2d.py` | `extract_grid_observations`, `evaluate_2d_settled`, `evaluate_2d_sliding_window` |
| Orkestrasi alur komputasi utama & penulisan 5 berkas CSV | `thesis_package/pipeline.py` | `compute_all`, `write_all_csvs` |
| Konfigurasi gaya Matplotlib, grid `2+1` berpusat, & peta dasar zona aktif `3,00 m x 3,00 m` | `thesis_package/charts/common.py` | `configure_mpl`, `create_2plus1_figure`, `id_comma_formatter`, `draw_active_zone_base` |
| `6` grafik *timeline* kronologis RSSI mentah (`charts/timelines/01..06`) | `thesis_package/charts/timelines.py` | `plot_calibration_timeline`, `plot_grid2d_timeline` |
| `8` grafik utama 1D `2+1` berlabel `(a)–(c)` (`charts/ldpl-1d/01..08`) + `15` aset modular per antena (`charts/ldpl-1d/per-antenna/`) | `thesis_package/charts/ldpl_1d.py` | `plot_1d_ldpl_single_antenna`, `plot_combination_landscape`, `plot_1d_full_calibration_curves`, `plot_1d_best_calibration_curves`, `plot_1d_friis_backscatter_curves`, `plot_1d_three_model_comparison`, `plot_1d_per_antenna_assets` |
| `6` grafik utama evaluasi 2D (`charts/grid-2d-summary/01..06`) + `3` peta vektor modular per model (`charts/grid-2d-summary/per-model/`) | `thesis_package/charts/grid_2d.py` | `plot_2d_summary_vector_maps`, `plot_2d_per_model_vector_maps`, `plot_2d_error_per_point`, `plot_2d_zone_comparison`, `plot_2d_terkini_3_models`, `plot_2d_precision_per_point_best`, `plot_2d_status_distribution_best` |
| Orkestrator pembangkit seluruh `38` grafik PNG (`20` utama + `18` modular) | `thesis_package/charts/__init__.py` | `generate_all_charts` |
| Verifikasi 5 CSV tersimpan & audit angka/higiene laporan Markdown | `thesis_package/audit.py` | `verify_persisted_csvs`, `audit_markdown_reports` |
| Cetak ringkasan hasil 1D/2D ke konsol | `thesis_package/reporting.py` | `print_summary` |

---

## 2. Perintah Eksekusi & Pengujian Otomatis

Seluruh perintah dijalankan dari direktori akar repositori `<home>/Downloads/uhf-rfid-part-localization-thesis`:

### Audit Tanpa Menulis Berkas (*Zero-Write Verification*)

```bash
<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B \
  field-documentation/thesis/scripts/generate_thesis_package.py \
  --verify-stats --audit-reports
```

### Regenerasi CSV dan Seluruh `38` Grafik PNG

```bash
<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B \
  field-documentation/thesis/scripts/generate_thesis_package.py --audit-reports
```

### Menjalankan Rangkaian Uji Regresi (`tests/`)

Rangkaian uji di `tests/` memverifikasi unit matematika (`TM20`, OLS, inversi/*clamping*, Friis $1/d^4$, `LLS_2D`, pencarian subset), paritas byte-per-byte ke-5 CSV, audit laporan Markdown, struktur paket, serta regresi piksel ke-38 grafik PNG (`20` utama + `18` modular) di dalam `tmp_path` tanpa mengubah berkas hasil yang sudah ada:

```bash
<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B \
  -m pytest field-documentation/thesis/scripts/tests -v
```

---
Kembali ke: [Paket Data Skripsi](../README.md) | [Kontrak DOX Paket Skripsi](../AGENTS.md)
