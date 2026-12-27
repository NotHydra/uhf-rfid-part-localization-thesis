# Eksperimen Optimasi *Offline* Deterministik Lokalisasi UHF RFID
### Pengujian Komprehensif `1.138` Kombinasi Tanpa *Machine Learning* & Nol *Data Leakage* pada Dataset Final Setup v2

Direktori ini merupakan **domain eksperimen terisolasi** di bawah `field-documentation/` untuk mengevaluasi seluruh kombinasi peningkatan akurasi (`MAE`, `RMSE`, `max e_k`), presisi pengulangan ($s_x, s_y, s_{xy}$), serta ketersediaan jendela (`TERKINI %`) secara *offline* menggunakan **dataset mentah imutabel final `campaigns/02-revised-v2/datasets/`** (Hari-1 `4 Des 2026` dan Hari-2 `7 Des 2026`) **tanpa mengubah satu pun berkas pengujian awal, naskah `thesis/manuscript/`, maupun kode *runtime* `traceability-inference-server`**.

> [!IMPORTANT]
> **Invarian Nol *Data Leakage* & Deterministik Murni**: Seluruh parameter kalibrasi (eksponen $n_i$, $\text{RSSI}_{0,i}$ pra-uji pada `T05_RELOC 13:30:20–13:31:59 WITA`, dan *offset* panjang listrik kabel koaksial untuk `FD-PDoA`) diturunkan **eksklusif dari jendela pra-evaluasi sebelum grid `U01–U09` (`14:33–15:28 WITA`)**. Tidak ada *Machine Learning*, tidak ada *tag referensi* pasif, dan tidak ada data dari `office-experiments/` maupun `01-baseline-v1/datasets/`.

---

## 1. Ringkasan Pemenang *Before vs. After* (Seluruh `9/9` Titik `U01–U09`)

| Kategori / Konfigurasi Pemenang | Ruang Lingkup | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | `Clamping` / `ANOM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline Awal: `Per-Jangkar` (Mix H1+H2) + `LLS 2D`** | RSSI-Only (Awal) | `1,454` | `1,505` | `2,284` | `1 / 9` | `7/27` (`25,9%`) |
| **Baseline Awal: `A2Cal` (`6-pt`, H1) + `LLS 2D`** | RSSI-Only (Awal) | `1,288` | `1,358` | `1,907` | `1 / 9` | `3/27` (`11,1%`) · `ANOM 20,8%` |
| **Tingkat 1 (Kanonis LLS): `Per-Jangkar Uncensored + T05 H2` + `LLS 2D`** | **RSSI-Only (`Profile A`)** | **`1,265`** | **`1,342`** | `2,315` | **`4 / 9`** | **`0/27` (`0,0%`)** |
| **Tingkat 1 (RSSI Terbaik): `Backscatter γ=4,0 + T05 H2` + `DRSS-ML`** | **RSSI-Only (Berbatas)** | **`1,205`** | **`1,294`** | `1,669` | `1 / 9` | **`0/27` (`0,0%`)** |
| **Tingkat 1 (Presisi & *Availability*): `A2 5-pt T05` + `3D-NLS` (`3,0 s`, `M≥5`, `Kalman`)** | **Jendela Cepat (`3,0 s`)** | `1,467` | `1,596`\* | — | — | **`ANOM 0,0%` · `TERKINI 86,3%` · $s_{xy} = 0{,}108\text{ m}$** |
| **Tingkat 1 (Presisi & *Availability* Terbaik): `Backscatter T05` + `3D-NLS` (`3,0 s`, `M≥3`, `Kalman`)** | **Jendela Cepat (`3,0 s`)** | `1,236` | `1,283`\* | — | — | **`ANOM 0,0%` · `TERKINI 91,2%` · $s_{xy} = 0{,}054\text{ m}$** |
| **Tingkat 2 (*Gate* Ketat): `Hybrid LDPL + FD-PDoA` (`BW ≥ 10–15 MHz`, `PH1_RS05`, `3D-NLS`)** | **Hibrida Statis** | **`0,857`** | **`0,996`** | `2,060` | **`7 / 9`** | **`0/27` · `-33,5%` MAE** |
| **Tingkat 2 (Pemenang 1D Dasar): `Hybrid LDPL + FD-PDoA` (`BW ≥ 8,0 MHz`, `PH1_RS025`, `3D-NLS`)** | **Hibrida 1D Statis** | **`0,672`** | **`0,724`** | `1,273` | **`8 / 9`** | `0/27` · `-47,8%` MAE |
| **Tingkat 2B (Trilaterasi Robust): `Huber Bias-NLS` (`SAFE`) / `L2 Bias-NLS` (`FULL_BAY`)** | **100% Literal Trilaterasi** | **`0,639`** (`0,681` BAY) | **`0,699`** (`0,749` BAY) | **`1,205`** | **`8 / 9`** (`8/9` BAY) | `0` *wall hit* `FULL_BAY` · `-50,4%` MAE |
| **Tingkat 3 (Pemenang Utama): `Joint 2D (2D-MFP + 2D-FD-TDoA) + 3D-LDPL` (`reg=0,03`)** | **Holografi 2D + LDPL** | **`0,558`** (`0,625` BAY) | **`0,642`** (`0,736` BAY) | **`1,224`** | **`8 / 9`** (`5/9 < 0,5 m`) | **`-56,7%` MAE · `60 dtk < 1 m` · `120 dtk 9/9`** |

*\*Catatan metrik `RMSE` jendela geser (`win_rmse_m`): dihitung sebagai akar rata-rata MSE spasial-temporal berbobot titik setara $\sqrt{\frac{1}{9}\sum_{p=1}^{9} \overline{e_p^2}}$ agar sebanding langsung dengan `RMSE` jendela *settled* lintas 9 titik (`pooled_win_rmse_m` juga tersimpan pada CSV `03`).*

---

## 2. Navigasi Laporan Modular (`reports/`)

1. [**Subbab 1 — Optimasi Tingkat 1: Kalibrasi 1D, Matriks RSSI `336` Kombinasi, & *Sliding Window* `216` Kombinasi**](reports/01-tier1-ldpl-rssi-optimization.md)  
   Eksklusi *left-censoring* `A2` (`R² 0,8346 → 0,9691`, `n₂ 1,021 → 1,276`), penyelarasan *offset* lintas-hari `T05_RELOC`, matriks penuh Kalibrasi × Agregator × *Solver*, serta lonjakan ketersediaan jendela `TERKINI` (`63,7% → 91,2%`) dan presisi $s_{xy}$ (`0,144 → 0,054 m`).
2. [**Subbab 2 — Optimasi Tingkat 2: Hibrida Deterministik `3D-LDPL + FD-PDoA` (`450` Kombinasi)**](reports/02-tier2-hybrid-ldpl-fdpdoa.md)  
   Pemanfaatan kolom `phase_angle` (`99,95%`) dan `frequency_mhz` (`50` kanal FHSS) melalui *matched filter* `mod π`, kalibrasi *offset* kabel pra-uji, pemotongan galat ke **`MAE = 0,672 m` (`8/9 < 1,00 m`)**, dan kurva konvergensi *dwell time* (`3 dtk → Penuh`).
3. [**Subbab 3 — Papan Peringkat Gabungan, Analisis *Convex Hull*, & Rekomendasi Bab IV/V**](reports/03-leaderboard-and-recommendations.md)  
   Sintesis perbandingan lintas tingkat (`1.138` kombinasi), pemetaan rekomendasi konkret untuk naskah utama *Profile A* (`LDPL + LLS`), *pipeline* operasional, serta bahan diskusi bimbingan dosen pembimbing.
4. [**Subbab 4 — Tingkat 2B Robust Trilaterasi (`64`), Tingkat 3 Holografi Koheren 2D (`72`), & Kepatuhan Judul Skripsi**](reports/04-tier3-coherent-holography-and-title-compliance.md)
   Kompensasi bias resonansi *tag* `Huber/Bias-NLS` (`0,639 m SAFE` / `0,681 m FULL_BAY`), fusi koheren `Joint 2D + 3D-LDPL` (`0,558 m SAFE` / `0,625 m FULL_BAY`, `5/9 < 0,5 m`), kurva *dwell* 3-lapis (`60 dtk → 0,850 m`, `120 dtk → 0,519 m / 9/9`), batas fisika Rayleigh–Oracle, **Matriks Kepatuhan Judul Skripsi**, dan **Peta Perombakan Bab I–III (`thesis/manuscript/`)**.
5. [**Subbab 5 — Ablasi Kalibrasi 3D-LDPL Tanpa *Pre-Processing* RSSI (`Raw-Pooled` & `Raw-Mean` vs. `TM20`)**](reports/05-raw-rssi-ldpl-calibration-ablation.md)
   Verifikasi empiris masukan pembimbing (Pak Adi): `21` model kalibrasi 1D (`A1/A2/A3`), `48` evaluasi 2D *settled*, dan `96` evaluasi *sliding window* (`2,5–3,0 s`) yang membuktikan penghapusan `TM20` di tahap kalibrasi justru meluluskan `A2_6PT` (`n₂ 1,021 → 1,162 / 1,306`), menurunkan `MAE` `A2Cal LLS` (`1,288 → 1,256 m`) dan $s_{xy}$ (`0,144 → 0,097 m`, `-32,7%`), sementara `TM20` tetap efektif melindungi presisi titik dinamis (`U05`/`U08`) pada inferensi jendela pendek.
6. [**Subbab 6 — Verifikasi Pra-Laporan Pak Adi: LDPL Sampel Mentah Penuh, Diagnostik Polinomial, & Evaluasi Kanonis `LLS_2D`**](reports/06-pak-adi-raw-ldpl-lls-verification.md)
   Paket verifikasi pra-Bab IV sesuai `DIR-001`, `DIR-002`, dan `DIR-004` (`HOLD`, khusus **`LLS_2D` kanonis**): `72` model 1D (persamaan logaritmik eksplisit, polinomial diagnostik Deg-2/3, uji kewarasan $d_{3\text{D}}$ vs. $d_{xy}$, & kontrol durasi diam seragam `60 dtk`), `40` evaluasi 2D *settled* (termasuk pembuktian nol-eksklusi `PERANC_ALL_RAW` `MAE = 8,680 m` serta rekor kanonis `PERANC_UNCENS_T05H2 + RAW_POOLED_EQ60S` `MAE = 1,220 m`, `4/9 < 1,0 m`), dan `64` evaluasi jendela `2,5–3,0 s`.

---

## 3. Katalog Aset Reproduksibel

### 3.1 Skrip Eksperimen (`scripts/`)
- [`scripts/run_offline_optimization.py`](scripts/run_offline_optimization.py) — generator deterministik (`csv`, `numpy`, `scipy`, `matplotlib`; nol `pandas`) untuk mereproduksi `10` varian kalibrasi 1D, `1.138` kombinasi lokalisasi 2D, 6 berkas CSV hasil, 8 grafik PNG, serta audit otomatis CSV↔Markdown (`--audit-reports`):
  ```bash
  <external-workspace>/repository/traceability-inference-server/.venv/bin/python -B \
    <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/optimization-experiments/scripts/run_offline_optimization.py --verify-stats --audit-reports
  ```
- [`scripts/run_raw_ldpl_calibration_ablation.py`](scripts/run_raw_ldpl_calibration_ablation.py) — skrip ablasi terisolasi (`21` model 1D + `48` *settled* + `96` *sliding-window* = `144` evaluasi 2D, 3 CSV `06–08`, 2 grafik `09–10`, `--audit-reports`) yang membandingkan kalibrasi 3D-LDPL tanpa *pre-processing* (`RAW_POOLED_OLS` & `RAW_MEAN_OLS`) terhadap baseline `TM20_OLS`:
  ```bash
  <external-workspace>/repository/traceability-inference-server/.venv/bin/python -B \
    <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/optimization-experiments/scripts/run_raw_ldpl_calibration_ablation.py --verify-stats --audit-reports
  ```
- [`scripts/run_pak_adi_raw_ldpl_lls_experiment.py`](scripts/run_pak_adi_raw_ldpl_lls_experiment.py) — skrip verifikasi pra-Bab IV Pak Adi khusus **`LLS_2D` kanonis** (`72` model 1D logaritmik vs. polinomial & $d_{3\text{D}}$/$d_{xy}$ + kontrol `60 dtk`, `40` *settled* termasuk `PERANC_ALL_RAW`, `64` *sliding-window*, 3 CSV `09–11`, 4 grafik `11–14`, `--audit-reports`):
  ```bash
  <external-workspace>/repository/traceability-inference-server/.venv/bin/python -B \
    <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/optimization-experiments/scripts/run_pak_adi_raw_ldpl_lls_experiment.py --verify-stats --audit-reports
  ```

### 3.2 Tabel Hasil Terstruktur (`results/`)
- [`results/01_calibration_1d_matrix.csv`](results/01_calibration_1d_matrix.csv) — `10` varian regresi kalibrasi 1D `A1`, `A2`, dan `A3` (*OLS*, eksklusi *left-censoring*, dan *WLS*).
- [`results/02_tier1_rssi_settled_matrix.csv`](results/02_tier1_rssi_settled_matrix.csv) — `336` kombinasi Tingkat 1 RSSI-Only (`8` kalibrasi × `7` agregator × `6` *solver*) pada *settled window* `U01–U09`.
- [`results/03_tier1_sliding_window_matrix.csv`](results/03_tier1_sliding_window_matrix.csv) — `216` kombinasi evaluasi jendela geser (`6` pasangan kalibrasi/*solver* × `3` durasi `2,5 / 3,0 / 5,0 s` × `2` ambang `M_min 5 / 3` × `6` *filter* temporal kausal).
- [`results/04_tier2_hybrid_pdoa_matrix.csv`](results/04_tier2_hybrid_pdoa_matrix.csv) — `450` kombinasi Tingkat 2 Hibrida `3D-LDPL + FD-PDoA` (`3` metode fase × `2` *fallback* RSSI × `5` *gate* BW × `3` *gate* koherensi × `[4 bobot 3D-NLS + 1 LLS seragam]`).
- [`results/04b_tier2_robust_bias_trilateration_matrix.csv`](results/04b_tier2_robust_bias_trilateration_matrix.csv) — `64` kombinasi Tingkat 2B Trilaterasi 3-Jangkar Robust `Huber/L2` + kompensasi bias resonansi *tag* $\delta d_0$ lintas `SAFE_BOX` dan `FULL_BAY`.
- [`results/05_tier3_joint2d_holography_matrix.csv`](results/05_tier3_joint2d_holography_matrix.csv) — `72` kombinasi Tingkat 3 `Joint 2D Coherent Holography (2D-MFP + 2D-FD-TDoA)` + regularisasi `3D-LDPL` lintas `SAFE_BOX` dan `FULL_BAY`.
- [`results/06_raw_vs_tm20_calibration_1d.csv`](results/06_raw_vs_tm20_calibration_1d.csv) — `21` model kalibrasi 1D (`7` cakupan `A1/A2/A3` × `3` metode: `TM20_OLS`, `RAW_MEAN_OLS`, `RAW_POOLED_OLS`) lengkap dengan metrik tingkat titik ($R^2_{\text{pt}}$) dan tingkat sampel mentah ($\sigma_{\text{sample}}$).
- [`results/07_raw_cal_2d_settled_matrix.csv`](results/07_raw_cal_2d_settled_matrix.csv) — `48` evaluasi 2D *settled* `U01–U09` (`4` konfigurasi kalibrasi × `3` metode × `2` inferensi `TM20`/`RAW_MEAN` × `2` *solver* `LLS_2D`/`NLS_3D_BOUNDED`).
- [`results/08_raw_cal_2d_sliding_window_matrix.csv`](results/08_raw_cal_2d_sliding_window_matrix.csv) — `96` evaluasi *sliding window* waktu nyata (`2,5 s` & `3,0 s`, $M_{\min} = 5$, `NONE` vs. `KALMAN_1D`) lintas Rezim A/B/C termasuk presisi titik dinamis `U05` dan `U08`.
- [`results/09_pak_adi_1d_raw_log_vs_poly_and_dxy.csv`](results/09_pak_adi_1d_raw_log_vs_poly_and_dxy.csv) — `72` model diagnostik 1D (`6` cakupan × `2` metrik jarak $d_{3\text{D}}$/$d_{xy}$ × `6` famili model: `TM20`, `RAW_MEAN`, `RAW_POOLED`, `RAW_POOLED_EQ60S`, `POLY_DEG2_RAW`, `POLY_DEG3_RAW`) beserta persamaan eksplisit & uji kemonotonan.
- [`results/10_pak_adi_2d_lls_settled_matrix.csv`](results/10_pak_adi_2d_lls_settled_matrix.csv) — `40` evaluasi 2D *settled* `U01–U09` **khusus `LLS_2D` kanonis** (`5` konfigurasi termasuk nol-eksklusi `PERANC_ALL_RAW` × `4` metode kalibrasi × `2` agregator inferensi).
- [`results/11_pak_adi_2d_lls_sliding_window_matrix.csv`](results/11_pak_adi_2d_lls_sliding_window_matrix.csv) — `64` evaluasi *sliding window* waktu nyata (`2,5 s` & `3,0 s`, $M_{\min} = 5$, `NONE`) **khusus `LLS_2D` kanonis**.

### 3.3 Grafik Perbandingan *Before vs. After* (`charts/`)
- [`charts/01_cal1d_a2_left_censoring_and_t05_offset.png`](charts/01_cal1d_a2_left_censoring_and_t05_offset.png) — Perbaikan kurva 1D `A2` pasca-eksklusi *left-censoring* & pergeseran *offset* `T05` Hari-1 vs Hari-2.
- [`charts/02_tier1_rssi_matrix_heatmap.png`](charts/02_tier1_rssi_matrix_heatmap.png) — Peta panas (*heatmap*) `MAE` & *clamping* matriks Tingkat 1 (Kalibrasi × *Solver*).
- [`charts/03_tier1_window_availability_and_precision.png`](charts/03_tier1_window_availability_and_precision.png) — Lonjakan ketersediaan `TERKINI %`, eliminasi `ANOMALOUS_GEOMETRY`, dan peningkatan presisi $s_{xy}$.
- [`charts/04_tier2_hybrid_before_after_2d_map.png`](charts/04_tier2_hybrid_before_after_2d_map.png) — Peta vektor galat 2D berdampingan: Baseline `A2Cal LLS` vs Tingkat 1 `Per-Jangkar T05` vs Tingkat 2 `Hybrid LDPL + FD-PDoA`.
- [`charts/05_tier2_per_point_error_and_dwell_curve.png`](charts/05_tier2_per_point_error_and_dwell_curve.png) — Perbandingan galat per-titik `U01–U09` dan kurva konvergensi *dwell time* (`3 dtk → Penuh`).
- [`charts/06_grand_pareto_accuracy_vs_precision.png`](charts/06_grand_pareto_accuracy_vs_precision.png) — Ringkasan akhir `MAE`, `RMSE`, dan galat maksimum lintas `7` tonggak (Baseline hingga Tingkat 3).
- [`charts/07_tier3_joint2d_holography_2d_map_and_surface.png`](charts/07_tier3_joint2d_holography_2d_map_and_surface.png) — Permukaan koherensi 2D `Joint 2D` pada titik *Outside Hull* `U08` (`0,163 m`) & peta vektor galat 9 titik Tingkat 2B vs Tingkat 3 (`SAFE_BOX` & `FULL_BAY`).
- [`charts/08_tier3_dwell_convergence_and_physical_floor.png`](charts/08_tier3_dwell_convergence_and_physical_floor.png) — Kurva konvergensi *dwell time* 3-lapis (`60 dtk < 1 m`, `120 dtk 9/9 < 1 m`) & perbandingan MAE empiris terhadap batas *Oracle* diagnostik.
- [`charts/09_raw_vs_tm20_1d_ldpl_scatter_and_curves.png`](charts/09_raw_vs_tm20_1d_ldpl_scatter_and_curves.png) — Awan *scatter* seluruh sampel RSSI mentah valid & perbandingan kurva logaritmik 3D-LDPL (`RAW_POOLED_OLS`, `RAW_MEAN_OLS`, `TM20_OLS`) terhadap jarak miring linear $d_{3\text{D}}$ pada `A1`, `A2`, dan `A3`.
- [`charts/10_raw_vs_tm20_2d_accuracy_and_window_precision.png`](charts/10_raw_vs_tm20_2d_accuracy_and_window_precision.png) — Perbandingan `MAE` 2D *settled* `U01–U09` & dispersi presisi jendela waktu nyata ($s_{xy}$ agregat, `U05`, `U08`) lintas Rezim A (Baseline `TM20`), Rezim B (Hibrida Kalibrasi Raw + Inferensi `TM20`), dan Rezim C (`100% Raw`).
- [`charts/11_pak_adi_1d_all_points_raw_scatter_log_vs_poly.png`](charts/11_pak_adi_1d_all_points_raw_scatter_log_vs_poly.png) — Grid `2×3` seluruh awan *scatter* RSSI mentah + *error bar* (`mean ± 1 SD`) + persamaan eksplisit `RAW_POOLED_LDPL` vs. diagnostik `POLY_DEG2`/`POLY_DEG3` untuk cakupan nol-eksklusi (`A1_11PT`, `A2_6PT`, `A3_6PT_FULL`) dan zona bersih.
- [`charts/12_pak_adi_1d_d3d_vs_dxy_and_equal_dwell_audit.png`](charts/12_pak_adi_1d_d3d_vs_dxy_and_equal_dwell_audit.png) — Audit sensitivitas 1D: jarak miring kanonis $d_{3\text{D}}$ vs. $d_{xy}$ serta kontrol durasi diam seragam `60 dtk` (`RAW_POOLED_EQ60S`) untuk bobot sampel `A1`.
- [`charts/13_pak_adi_2d_lls_before_after_vector_maps_and_per_point.png`](charts/13_pak_adi_2d_lls_before_after_vector_maps_and_per_point.png) — Peta vektor galat 2D berdampingan & grafik batang per-titik `U01–U09` khusus **`LLS_2D` kanonis** (`PERANC_MIX` baseline vs. nol-eksklusi `PERANC_ALL_RAW` vs. `A2CAL_6PT_H1` & `PERANC_UNCENS_T05H2 RAW_POOLED_EQ60S`).
- [`charts/14_pak_adi_1d_pure_raw_scatter_ldpl_curve.png`](charts/14_pak_adi_1d_pure_raw_scatter_ldpl_curve.png) — Tampilan bersih 1D LDPL pada sumbu jarak horizontal dari dasar *stand* antena ($d_{xy}$) dimulai dari `0,0 m` dengan perpanjangan kurva logaritmik 2D-LDPL hingga `0,15 m`: **murni awan *scatter* seluruh sampel RSSI mentah valid** + **1 kurva `RAW_POOLED_LDPL`** + titik referensi $d_0 = 1{,}00\text{ m}$ + persamaan eksplisit & $R^2_{\text{smp}}$.

---

### 3.4 Tautan Sumber Data Imutabel (Hanya-Baca)
- Dataset Hari-1 (`4 Des 2026`): [`raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv`](../campaigns/02-revised-v2/datasets/raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv)
- Dataset Hari-2 (`7 Des 2026`): [`raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv`](../campaigns/02-revised-v2/datasets/raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv)
- Indeks utama dokumentasi lapangan: [`field-documentation/README.md`](../README.md) | Pengujian Setup v2: [`campaigns/02-revised-v2/README.md`](../campaigns/02-revised-v2/README.md)
