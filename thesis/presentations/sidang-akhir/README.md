# Presentasi Sidang Akhir Tugas Akhir

Paket presentasi **16 slide (durasi 15 menit)** bergaya *Academic Minimalist* berbasis Marp Markdown untuk Sidang Akhir Tugas Akhir Program Studi Informatika, Institut Teknologi Kalimantan.

## Daftar Berkas

- `presentasi-sidang-akhir.md` — sumber tunggal Marp Markdown (16 slide, merujuk gambar resmi pada `../../assets/images/` dan aset presentasi pada `assets/`)
- `academic-minimalist.css` — tema CSS kustom (`16:9`, latar putih bersih, aksen biru dongker & *slate*)
- `Presentasi Sidang Akhir_Rizky Irswanda Ramadhana_11231089.html` — versi HTML interaktif untuk peramban
- `Presentasi Sidang Akhir_Rizky Irswanda Ramadhana_11231089.pdf` — ekspor PDF 16 halaman siap tampil
- `Presentasi Sidang Akhir_Rizky Irswanda Ramadhana_11231089.pptx` — ekspor PowerPoint *pixel-perfect* (tampilan identik PDF)
- `Presentasi Sidang Akhir_Rizky Irswanda Ramadhana_11231089_editable.pptx` — ekspor PowerPoint *editable* natif (kotak teks, tabel, dan gambar asli yang dapat diedit di PowerPoint/Google Slides)
- `build_editable_pptx.py` — generator Python (`python-pptx`) untuk membangun ulang berkas `_editable.pptx`

## Perintah Bangun Ulang (*Rebuild*)

Jalankan dari direktori root repositori (`<home>/Downloads/uhf-rfid-part-localization-thesis`):

```bash
MARP="CHROME_PATH=/usr/bin/google-chrome npx -y @marp-team/marp-cli"
SRC="thesis/presentations/sidang-akhir/presentasi-sidang-akhir.md"
CSS="thesis/presentations/sidang-akhir/academic-minimalist.css"
OUT="thesis/presentations/sidang-akhir/Presentasi Sidang Akhir_Rizky Irswanda Ramadhana_11231089"

eval $MARP "\"$SRC\"" --theme-set "\"$CSS\"" --allow-local-files --html -o "\"${OUT}.html\""
eval $MARP "\"$SRC\"" --theme-set "\"$CSS\"" --allow-local-files --html --pdf -o "\"${OUT}.pdf\""
eval $MARP "\"$SRC\"" --theme-set "\"$CSS\"" --allow-local-files --html --pptx -o "\"${OUT}.pptx\""
uv run --with python-pptx --with pillow python3 thesis/presentations/sidang-akhir/build_editable_pptx.py
```
