#!/usr/bin/env python3
"""Generate a native, fully editable 15-slide 16:9 Academic Minimalist PPTX
from the verified thesis/manuscript/ content and thesis/assets/images/ figures.

Run via:
  uv run --with python-pptx --with pillow python3 thesis/presentations/sidang-akhir/build_editable_pptx.py
"""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

REPO_ROOT = Path(__file__).resolve().parents[3]
IMG_DIR = REPO_ROOT / "thesis" / "assets" / "images"
PRES_ASSETS_DIR = REPO_ROOT / "thesis" / "presentations" / "sidang-akhir" / "assets"
OUT_PATH = (
    REPO_ROOT
    / "thesis"
    / "presentations"
    / "sidang-akhir"
    / "Presentasi Sidang Akhir_Rizky Irswanda Ramadhana_11231089_editable.pptx"
)

# Academic Minimalist Light Palette
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SURFACE = RGBColor(0xF8, 0xFA, 0xFC)
SURFACE_ALT = RGBColor(0xF1, 0xF5, 0xF9)
BORDER = RGBColor(0xE2, 0xE8, 0xF0)
BORDER_STRONG = RGBColor(0xCB, 0xD5, 0xE1)
NAVY = RGBColor(0x0F, 0x29, 0x4A)
NAVY_MID = RGBColor(0x1D, 0x4E, 0x89)
NAVY_SOFT = RGBColor(0xEF, 0xF6, 0xFF)
NAVY_BORDER = RGBColor(0xBF, 0xDB, 0xFE)
TEXT = RGBColor(0x0F, 0x17, 0x2A)
TEXT_MUTED = RGBColor(0x47, 0x55, 0x69)
TEXT_SUBTLE = RGBColor(0x64, 0x74, 0x8B)
OK_BG = RGBColor(0xEC, 0xFD, 0xF5)
OK_BORDER = RGBColor(0xA7, 0xF3, 0xD0)
OK_TEXT = RGBColor(0x16, 0x65, 0x34)
ERR_BG = RGBColor(0xFE, 0xF2, 0xF2)
ERR_TEXT = RGBColor(0x99, 0x1B, 0x1B)

FONT = "DejaVu Sans"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def new_prs() -> Presentation:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def blank_slide(prs: Presentation):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = WHITE
    return slide


def add_rect(slide, x, y, w, h, fill=None, line=None, line_pt=0.75, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        shp.adjustments[0] = 0.04
    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    else:
        shp.fill.background()
    if line is not None:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()
    return shp


def add_runs(p, segments, size=11, color=TEXT, font=FONT):
    """Add rich runs: each segment is (text, bold, italic, optional_color)."""
    for seg in segments:
        txt = seg[0]
        bold = seg[1] if len(seg) > 1 else False
        italic = seg[2] if len(seg) > 2 else False
        col = seg[3] if len(seg) > 3 and seg[3] is not None else color
        r = p.add_run()
        r.text = txt
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = col


def add_textbox(slide, x, y, w, h, segments=None, size=11, color=TEXT, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    if segments is not None:
        p = tf.paragraphs[0]
        p.alignment = align
        add_runs(p, segments, size=size, color=color)
    return tb


def _break_leading_title(segs):
    """If the first bold segment ends with ': ', put its content on a new line."""
    if segs and len(segs) > 1 and segs[0][1] and segs[0][0].endswith(": "):
        head = segs[0]
        title_txt = head[0][:-2]
        italic = head[2] if len(head) > 2 else False
        return [(title_txt, True, italic, NAVY), ("\n", False, False, TEXT)] + list(segs[1:])
    return list(segs)


def add_bullets(slide, x, y, w, h, items, size=10.5, space_after=5, color=TEXT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, segs in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.16
        add_runs(p, [("•  ", True, False, NAVY_MID)] + _break_leading_title(segs), size=size, color=color)
    return tb


def add_numbered_list(slide, x, y, w, h, items, size=8.6, space_after=4, color=TEXT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, segs in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.15
        add_runs(p, [(f"{idx + 1}. ", True, False, NAVY)] + segs, size=size, color=color)
    return tb


def add_chrome(slide, eyebrow, title_segs, page_num):
    add_rect(slide, 0, 0, 13.333, 0.06, fill=NAVY)
    add_textbox(slide, 0.48, 0.16, 12.37, 0.22, [(eyebrow.upper(), True, False, NAVY_MID)], size=8.5)
    add_textbox(slide, 0.48, 0.36, 12.37, 0.42, title_segs, size=18, color=NAVY)
    add_rect(slide, 0.48, 0.84, 12.37, 0.015, fill=BORDER)
    # Clean page number only (no footer text)
    add_textbox(
        slide,
        11.6,
        7.12,
        1.25,
        0.26,
        [(f"{page_num}", True, False, TEXT_SUBTLE)],
        size=9,
        align=PP_ALIGN.RIGHT,
    )


def add_figure_card(slide, x, y, w, h, img_name, pad=0.08):
    add_rect(slide, x, y, w, h, fill=WHITE, line=BORDER, line_pt=0.85, rounded=True)
    img_path = img_name if isinstance(img_name, Path) else (IMG_DIR / img_name)
    with Image.open(img_path) as im:
        iw, ih = im.size
    box_w = w - 2 * pad
    box_h = h - 2 * pad
    scale = min(box_w / iw, box_h / ih)
    dw = iw * scale
    dh = ih * scale
    dx = x + (w - dw) / 2
    dy = y + (h - dh) / 2
    slide.shapes.add_picture(str(img_path), Inches(dx), Inches(dy), Inches(dw), Inches(dh))


def add_kpi_box(slide, x, y, w, h, val, lbl_segs, style="default"):
    if style == "navy":
        fill, border, top, vcol, lcol = NAVY, NAVY, NAVY_MID, WHITE, RGBColor(0xCB, 0xD5, 0xE1)
    elif style == "ok":
        fill, border, top, vcol, lcol = OK_BG, OK_BORDER, OK_TEXT, OK_TEXT, OK_TEXT
    else:
        fill, border, top, vcol, lcol = SURFACE, BORDER, NAVY, NAVY, TEXT_MUTED
    add_rect(slide, x, y, w, h, fill=fill, line=border, line_pt=0.8, rounded=True)
    add_rect(slide, x + 0.04, y, w - 0.08, 0.045, fill=top)
    add_textbox(slide, x + 0.1, y + 0.1, w - 0.2, 0.38, [(val, True, False, vcol)], size=17)
    add_textbox(slide, x + 0.1, y + 0.47, w - 0.2, h - 0.52, lbl_segs, size=8.6, color=lcol)


def add_accent_note(slide, x, y, w, h, segs, size=9.2):
    add_rect(slide, x, y, w, h, fill=NAVY_SOFT, line=NAVY_BORDER, line_pt=0.75, rounded=True)
    add_rect(slide, x, y + 0.03, 0.06, h - 0.06, fill=NAVY)
    add_textbox(slide, x + 0.12, y + 0.05, w - 0.18, h - 0.10, _break_leading_title(segs), size=size, color=TEXT, valign=MSO_ANCHOR.MIDDLE)


def add_table(slide, x, y, w, h, headers, rows, col_widths=None, hl_rows=None, warn_rows=None, font_size=8.6):
    hl_rows = set(hl_rows or [])
    warn_rows = set(warn_rows or [])
    tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = tbl_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)
    for c, htxt in enumerate(headers):
        cell = tbl.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER
        add_runs(p, [(htxt, True, False, WHITE)], size=font_size)
    for r_idx, row in enumerate(rows):
        is_hl = r_idx in hl_rows
        is_warn = r_idx in warn_rows
        bg = NAVY_SOFT if is_hl else (ERR_BG if is_warn else (WHITE if r_idx % 2 == 0 else SURFACE))
        fg = NAVY if is_hl else (ERR_TEXT if is_warn else TEXT)
        for c, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER
            add_runs(p, [(val, is_hl, False, fg)], size=font_size)
    return tbl_shape


def build():
    prs = new_prs()

    # ===== SLIDE 1: COVER =====
    s = blank_slide(prs)
    add_rect(s, 0, 0, 13.333, 0.11, fill=NAVY)
    add_rect(s, 0.58, 0.44, 2.35, 0.34, fill=NAVY_SOFT, line=NAVY_BORDER, line_pt=0.75, rounded=True)
    add_textbox(
        s, 0.64, 0.46, 2.23, 0.30,
        [("SIDANG TUGAS AKHIR", True, False, NAVY)],
        size=8.8, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_textbox(s, 9.8, 0.46, 2.95, 0.30, [("15 Desember 2026", True, False, TEXT_MUTED)], size=10.5, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 0.58, 0.90, 12.17, 0.015, fill=BORDER)

    add_textbox(
        s, 0.58, 1.15, 12.17, 1.75,
        [
            ("Rancang Bangun Sistem Lokalisasi ", True, False, NAVY),
            ("Part", True, True, NAVY),
            (" Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model ", True, False, NAVY),
            ("Log-Distance Path Loss", True, True, NAVY),
            (" pada Area ", True, False, NAVY),
            ("Pre-Machining", True, True, NAVY),
            (" PT Komatsu Remanufacturing Asia", True, False, NAVY),
        ],
        size=22.5,
    )

    add_rect(s, 0.58, 3.05, 12.17, 0.78, fill=NAVY, rounded=True)
    add_textbox(s, 0.78, 3.22, 6.2, 0.45, [("Rizky Irswanda Ramadhana · NIM 11231089", True, False, WHITE)], size=14, valign=MSO_ANCHOR.MIDDLE)
    add_textbox(
        s, 6.9, 3.22, 5.65, 0.45,
        [("Informatika - Institut Teknologi Kalimantan", False, False, RGBColor(0xCB, 0xD5, 0xE1))],
        size=10.8, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE,
    )

    add_rect(s, 0.58, 4.10, 6.35, 2.85, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_textbox(s, 0.78, 4.22, 5.95, 0.26, [("TIM PEMBIMBING", True, False, NAVY_MID)], size=9)
    add_rect(s, 0.78, 4.50, 5.95, 0.012, fill=BORDER)
    mentors = [
        ("Pembimbing Lapangan — PT Komatsu Remanufacturing Asia", "PT Komatsu Remanufacturing Asia"),
        ("Pembimbing I", "Boby Mugi Pratama, S.Si., M.Han."),
        ("Pembimbing II", "Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D."),
    ]
    for i, (role, name) in enumerate(mentors):
        yy = 4.62 + i * 0.73
        add_textbox(s, 0.78, yy, 5.95, 0.24, [(role, True, False, TEXT_SUBTLE)], size=8.8)
        add_textbox(s, 0.78, yy + 0.23, 5.95, 0.34, [(name, True, False, TEXT)], size=11.8)

    add_rect(s, 7.18, 4.10, 5.57, 2.85, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_textbox(s, 7.38, 4.22, 5.17, 0.26, [("TIM PENGUJI", True, False, NAVY_MID)], size=9)
    add_rect(s, 7.38, 4.50, 5.17, 0.012, fill=BORDER)
    examiners = [
        ("Penguji I", "Aninditya Anggari Nuryono, S.T., M.Eng."),
        ("Penguji II", "Bima Prihasto, S.Si., M.Si., Ph.D."),
    ]
    for i, (role, name) in enumerate(examiners):
        yy = 4.62 + i * 0.73
        add_textbox(s, 7.38, yy, 5.17, 0.24, [(role, True, False, TEXT_SUBTLE)], size=8.8)
        add_textbox(s, 7.38, yy + 0.23, 5.17, 0.34, [(name, True, False, TEXT)], size=11.8)

    # ===== SLIDE 2: LATAR BELAKANG, PERMASALAHAN & PROFIL MITRA =====
    s = blank_slide(prs)
    add_chrome(
        s, "Pendahuluan",
        [("Latar Belakang, Permasalahan & Profil Mitra", True, False, NAVY)],
        2,
    )
    # Left section: Facility photo + Profil Mitra
    add_figure_card(s, 0.48, 0.98, 5.85, 2.95, "gambar-1.1-fasilitas-pt-komatsu-remanufacturing-asia.jpg")
    add_rect(s, 0.48, 4.07, 5.85, 2.95, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_rect(s, 0.52, 4.07, 5.77, 0.05, fill=NAVY)
    add_textbox(s, 0.64, 4.18, 5.52, 0.28, [("Profil Mitra — PT Komatsu Remanufacturing Asia (KRA)", True, False, NAVY)], size=10.6)
    add_bullets(
        s, 0.64, 4.48, 5.52, 2.46,
        [
            [("Identitas: ", True), ("Joint venture", False, True), (" PT Komatsu Indonesia & PT United Tractors Tbk (berdiri 1996, beroperasi 1997) pada jaringan global ", False), ("Komatsu Remanufacturing", False, True), (".", False)],
            [("Lokasi: ", True), ("Jl. Pulau Balang KM. 13, Kelurahan Karang Joang, Balikpapan Utara.", False)],
            [("Bisnis: ", True), ("Fokus rekondisi, ", False), ("overhaul", False, True), (", dan remanufaktur komponen utama alat berat.", False)],
            [("Peran Mitra: ", True), ("Penyedia lokasi studi kasus area ", False), ("pre-machining", False, True), (" serta sampel ", False), ("part", False, True), (" baja dan palet.", False)],
        ],
        size=8.6, space_after=4,
    )

    # Right section: Visual Latar Belakang & Permasalahan (modeled after Seminar Proposal visual cards)
    add_rect(s, 6.50, 0.98, 6.35, 6.04, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_rect(s, 6.54, 0.98, 6.27, 0.05, fill=NAVY_MID)
    add_textbox(s, 6.66, 1.09, 6.02, 0.28, [("Latar Belakang & Permasalahan Area ", True, False, NAVY), ("Pre-Machining", True, True, NAVY)], size=11.0)

    visual_cards = [
        (
            6.66,
            PRES_ASSETS_DIR / "ilustrasi-pencarian-part-grid.png",
            [("Keberadaan ", True, False, NAVY), ("Part", True, True, NAVY), (" Tidak Dapat Langsung Diketahui", True, False, NAVY)],
        ),
        (
            9.75,
            PRES_ASSETS_DIR / "ilustrasi-dampak-produktivitas-mesin.png",
            [("Operator Membutuhkan Waktu untuk Mencari ", True, False, NAVY), ("Part", True, True, NAVY), (", Mengakibatkan Produktivitas Mesin Menurun", True, False, NAVY)],
        ),
    ]
    for cx, img_path, caption_segs in visual_cards:
        cw, ch = 2.94, 5.42
        cy = 1.45
        add_rect(s, cx, cy, cw, ch, fill=WHITE, line=BORDER, line_pt=0.8, rounded=True)
        with Image.open(img_path) as im:
            iw, ih = im.size
        box_w, box_h = cw - 0.24, 3.92
        scale = min(box_w / iw, box_h / ih)
        dw, dh = iw * scale, ih * scale
        dx = cx + (cw - dw) / 2
        dy = cy + 0.14 + (box_h - dh) / 2
        s.shapes.add_picture(str(img_path), Inches(dx), Inches(dy), Inches(dw), Inches(dh))
        add_textbox(
            s, cx + 0.10, cy + 4.14, cw - 0.20, 1.16,
            caption_segs,
            size=10.2, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        )

    # ===== SLIDE 3: RUMUSAN MASALAH, TUJUAN & BATASAN PROYEK =====
    s = blank_slide(prs)
    add_chrome(
        s, "Pendahuluan",
        [("Rumusan Masalah, Tujuan & Batasan Proyek", True, False, NAVY)],
        3,
    )
    # Left section: Rumusan Masalah (top) & Tujuan (bottom) — 100% verbatim from manuscript
    add_rect(s, 0.48, 0.98, 7.50, 2.96, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_rect(s, 0.52, 0.98, 7.42, 0.05, fill=NAVY)
    add_textbox(s, 0.64, 1.08, 7.18, 0.28, [("Rumusan Masalah", True, False, NAVY)], size=11.2)
    add_numbered_list(
        s, 0.64, 1.38, 7.18, 2.48,
        [
            [("Bagaimana mengimplementasikan sistem lokalisasi ", False), ("part", False, True), (" alat berat berbasis UHF RFID yang mengintegrasikan ", False), ("fixed reader", False, True), (", tiga antena, dan pemrosesan komputasi spasial yang terverifikasi secara fungsional melalui pengujian ", False), ("black box", False, True), (" pada area ", False), ("pre-machining", False, True), (" PT Komatsu Remanufacturing Asia?", False)],
            [("Berapa nilai parameter empiris ", False), ("n", False, True), (" dan RSSI₀ model ", False), ("Log-Distance Path Loss", False, True), (" hasil kalibrasi di area ", False), ("pre-machining", False, True), (" PT Komatsu Remanufacturing Asia, serta bagaimana perbandingan akurasi estimasi jarak radial antara model empiris terkalibrasi dengan model ruang bebas pada berbagai jarak aktual?", False)],
            [("Bagaimana akurasi posisi berdasarkan ", False), ("Mean Absolute Error", False, True), (" dan ", False), ("Root Mean Square Error", False, True), (" serta presisi keterulangan estimasi koordinat metode trilaterasi terkalibrasi dibandingkan model ruang bebas pada 9 titik evaluasi ", False), ("grid", False, True), (" 3 × 3 di area ", False), ("pre-machining", False, True), (" PT Komatsu Remanufacturing Asia?", False)],
        ],
        size=8.6, space_after=4,
    )

    add_rect(s, 0.48, 4.06, 7.50, 2.96, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_rect(s, 0.52, 4.06, 7.42, 0.05, fill=NAVY_MID)
    add_textbox(s, 0.64, 4.16, 7.18, 0.28, [("Tujuan", True, False, NAVY)], size=11.2)
    add_numbered_list(
        s, 0.64, 4.46, 7.18, 2.48,
        [
            [("Mengimplementasikan sistem lokalisasi ", False), ("part", False, True), (" alat berat berbasis UHF RFID yang mengintegrasikan ", False), ("fixed reader", False, True), (", tiga antena, dan pemrosesan komputasi spasial yang terverifikasi secara fungsional melalui pengujian ", False), ("black box", False, True), (" pada area ", False), ("pre-machining", False, True), (" PT Komatsu Remanufacturing Asia.", False)],
            [("Menentukan nilai parameter empiris ", False), ("n", False, True), (" dan RSSI₀ model ", False), ("Log-Distance Path Loss", False, True), (" hasil kalibrasi di area ", False), ("pre-machining", False, True), (" PT Komatsu Remanufacturing Asia, serta menganalisis perbandingan akurasi estimasi jarak radial antara model empiris terkalibrasi dengan model ruang bebas pada berbagai jarak aktual.", False)],
            [("Mengevaluasi akurasi posisi berdasarkan ", False), ("Mean Absolute Error", False, True), (" dan ", False), ("Root Mean Square Error", False, True), (" serta presisi keterulangan estimasi koordinat metode trilaterasi terkalibrasi dibandingkan model ruang bebas pada 9 titik evaluasi ", False), ("grid", False, True), (" 3 × 3 di area ", False), ("pre-machining", False, True), (" PT Komatsu Remanufacturing Asia.", False)],
        ],
        size=8.6, space_after=4,
    )

    # Right section: Batasan Proyek (vertical layout)
    add_rect(s, 8.14, 0.98, 4.71, 6.04, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_rect(s, 8.18, 0.98, 4.63, 0.05, fill=TEXT_MUTED)
    add_textbox(s, 8.30, 1.08, 4.40, 0.28, [("Batasan Proyek", True, False, NAVY)], size=11.2)
    scopes = [
        [("1. Lokasi & Lingkup: ", True, False, NAVY), ("Khusus area ", False), ("pre-machining", False, True), (" 13,00 × 7,00 m.", False)],
        [("2. Geometri Antena: ", True, False, NAVY), ("3 antena Ant-RC05 tripod (L = 3,00 m, z = 1,45 m, 30° ", False), ("downtilt", False, True), (").", False)],
        [("3. Luaran Spasial: ", True, False, NAVY), ("Koordinat kontinu 2D (x, y) dalam satuan meter.", False)],
        [("4. Metode Murni: ", True, False, NAVY), ("Deterministik ", False), ("truncated mean", False, True), (" + LDPL + LLS dari RSSI tersaring & geometri antena (tanpa ML & atribut ", False), ("part", False, True), (").", False)],
        [("5. Skenario Uji: ", True, False, NAVY), ("Zona 3,00 × 3,00 m mencakup 9 titik uji dalam kondisi ", False), ("quasistatic", False, True), (" (diam di palet).", False)],
        [("6. Batasan Data Mitra: ", True, False, NAVY), ("Data rahasia internal & metrik dampak pabrik PT KRA tidak diukur dalam penelitian ini.", False)],
    ]
    for i, sc_segs in enumerate(scopes):
        sy = 1.44 + i * 0.91
        add_rect(s, 8.28, sy, 4.43, 0.82, fill=WHITE, line=BORDER, line_pt=0.7, rounded=True)
        add_rect(s, 8.28, sy + 0.03, 0.05, 0.76, fill=NAVY_MID)
        add_textbox(s, 8.38, sy + 0.03, 4.28, 0.76, _break_leading_title(sc_segs), size=8.0, color=TEXT, valign=MSO_ANCHOR.MIDDLE)

    # ===== SLIDE 4: ARSITEKTUR & TATA LETAK =====
    s = blank_slide(prs)
    add_chrome(
        s, "Perancangan Sistem",
        [("Arsitektur Terdistribusi & Tata Letak Antena", True, False, NAVY)],
        4,
    )
    add_figure_card(s, 0.48, 0.98, 5.10, 6.04, "gambar-3.2-diagram-arsitektur-sistem.png")
    add_figure_card(s, 5.74, 0.98, 7.11, 2.96, PRES_ASSETS_DIR / "tata-letak-antena-focus.png")
    add_figure_card(s, 5.74, 4.06, 7.11, 2.96, PRES_ASSETS_DIR / "penampang-vertikal-antena-focus.png")

    # ===== SLIDE 5: PIPELINE DETERMINISTIK (VISUAL 2x2) =====
    s = blank_slide(prs)
    add_chrome(
        s, "Metode Komputasi",
        [("Alur Estimasi Spasial Deterministik (LDPL + LLS)", True, False, NAVY)],
        5,
    )
    method_cards = [
        (
            0.48, 0.98, "1",
            [("Prapemrosesan Sinyal (", True, False, NAVY), ("Truncated Mean", True, True, NAVY), (")", True, False, NAVY)],
            PRES_ASSETS_DIR / "ilustrasi-truncated-mean.png",
            [("Kumpulkan RSSI tiap 2,5 s lalu pangkas 20% pencilan bawah & atas per antena.", False, False, TEXT_MUTED)],
        ),
        (
            6.75, 0.98, "2",
            [("Kalibrasi & Inversi 3D-LDPL", True, False, NAVY)],
            PRES_ASSETS_DIR / "ilustrasi-kalibrasi-ldpl.png",
            [("Ubah RSSI tersaring tiap antena menjadi jarak horizontal (d̂_xy) dengan kompensasi tinggi.", False, False, TEXT_MUTED)],
        ),
        (
            0.48, 4.08, "3",
            [("Trilaterasi ", True, False, NAVY), ("Linear Least Squares", True, True, NAVY), (" (LLS)", True, False, NAVY)],
            PRES_ASSETS_DIR / "ilustrasi-trilaterasi-lls.png",
            [("Potongkan jarak dari tiga antena secara linier menjadi koordinat 2D kontinu (x̂, ŷ).", False, False, TEXT_MUTED)],
        ),
        (
            6.75, 4.08, "4",
            [("Gerbang ", True, False, NAVY), ("Fail-Closed", True, True, NAVY), (" & Status Lokalisasi", True, False, NAVY)],
            PRES_ASSETS_DIR / "ilustrasi-gerbang-fail-closed.png",
            [("Saring estimasi anomali agar posisi pada peta tetap stabil dan status lokalisasi terjaga.", False, False, TEXT_MUTED)],
        ),
    ]
    for mx, my, num_str, title_segs, img_path, desc_segs in method_cards:
        mw, mh = 6.10, 2.94
        add_rect(s, mx, my, mw, mh, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
        add_rect(s, mx + 0.04, my, mw - 0.08, 0.05, fill=NAVY)
        add_rect(s, mx + 0.14, my + 0.12, 0.28, 0.28, fill=NAVY, rounded=True)
        add_textbox(s, mx + 0.14, my + 0.12, 0.28, 0.28, [(num_str, True, False, WHITE)], size=9.2, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s, mx + 0.48, my + 0.12, mw - 0.62, 0.28, title_segs, size=10.6, valign=MSO_ANCHOR.MIDDLE)
        # Inner white visual box
        ix, iy, iw_box, ih_box = mx + 0.14, my + 0.48, mw - 0.28, 1.98
        add_rect(s, ix, iy, iw_box, ih_box, fill=WHITE, line=BORDER, line_pt=0.7, rounded=True)
        with Image.open(img_path) as im:
            iw, ih = im.size
        pad_i = 0.06
        scale = min((iw_box - 2 * pad_i) / iw, (ih_box - 2 * pad_i) / ih)
        dw, dh = iw * scale, ih * scale
        s.shapes.add_picture(str(img_path), Inches(ix + (iw_box - dw) / 2), Inches(iy + (ih_box - dh) / 2), Inches(dw), Inches(dh))
        add_textbox(s, mx + 0.14, my + 2.52, mw - 0.28, 0.36, desc_segs, size=8.8, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # ===== SLIDE 6: REALISASI & BLACK BOX (RM 1) =====
    s = blank_slide(prs)
    add_chrome(
        s, "Implementasi & Verifikasi · Menjawab Rumusan Masalah 1",
        [("Realisasi Fisik Setup v2 & Verifikasi ", True, False, NAVY), ("Black Box", True, True, NAVY)],
        6,
    )
    # Left section: Field documentation (top) + Cropped system screenshot (bottom) — enlarged
    add_figure_card(s, 0.48, 0.98, 5.52, 2.96, "gambar-4.1-realisasi-instalasi-fisik-setup-v2.jpg", pad=0.02)
    add_figure_card(s, 0.48, 4.06, 5.52, 2.96, PRES_ASSETS_DIR / "implementasi-peta-2d-crop.png", pad=0.02)

    # Right section: Full Black Box Testing table (11/11 PASS)
    add_rect(s, 6.16, 0.98, 6.69, 6.04, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_rect(s, 6.20, 0.98, 6.61, 0.05, fill=NAVY)
    add_textbox(s, 6.32, 1.09, 4.20, 0.28, [("Pengujian Fungsional ", True, False, NAVY), ("Black Box", True, True, NAVY)], size=11.0)
    add_rect(s, 10.62, 1.08, 2.08, 0.28, fill=OK_BG, line=OK_BORDER, line_pt=0.75, rounded=True)
    add_textbox(s, 10.64, 1.09, 2.04, 0.26, [("11 / 11 PASS (100,0%)", True, False, OK_TEXT)], size=8.4, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 6.32, 1.44, 6.38, 5.44,
        ["ID", "FR", "Skenario & Verifikasi Utama", "Hasil"],
        [
            ["BB-01", "FR-01", "Akuisisi & simpan observasi 3 antena", "PASS"],
            ["BB-02", "FR-02", "Sliding window & truncated mean 20%", "PASS"],
            ["BB-03", "FR-03", "Inferensi 3D-LDPL + LLS via HTTP REST", "PASS"],
            ["BB-04", "FR-04", "Penanganan antena teramati < 3 (koordinat kosong)", "PASS"],
            ["BB-05", "FR-04", "Tolak residual > 2,26 m; posisi aktif dipertahankan", "PASS"],
            ["BB-06", "FR-04", "Tolak estimasi luar area kerja tanpa clamping", "PASS"],
            ["BB-07", "FR-04", "Validasi skema ketat (HTTP 422) & deteksi geometri singular", "PASS"],
            ["BB-08", "FR-05", "Siklus status BELUM_TERAMATI → TERKINI → TERTAHAN", "PASS"],
            ["BB-09", "FR-06", "Pencatatan 4 riwayat jejak spasial & versi kalibrasi", "PASS"],
            ["BB-10", "FR-07", "Visualisasi peta 2D, filter status, & panel detail part", "PASS"],
            ["BB-11", "FR-07", "Antarmuka konfigurasi model", "PASS"],
        ],
        col_widths=[0.74, 0.70, 4.28, 0.66],
        font_size=7.8,
    )

    # ===== SLIDE 7: KALIBRASI PENUH VS 2.065 SUBSET (RM 2) =====
    s = blank_slide(prs)
    add_chrome(
        s, "Kalibrasi 3D-LDPL · Menjawab Rumusan Masalah 2",
        [("Kalibrasi Penuh vs. Seleksi 2.065 Subset 3D-LDPL", True, False, NAVY)],
        7,
    )
    # 3 sections: Left (3x1 vertical), Middle (2x3 grid), Right (condensed summary)
    add_figure_card(s, 0.48, 0.98, 2.52, 6.04, PRES_ASSETS_DIR / "kalibrasi-penuh-vertical.png", pad=0.04)
    add_figure_card(s, 3.12, 0.98, 5.10, 6.04, PRES_ASSETS_DIR / "sebaran-subset-grid-2x3.png", pad=0.04)

    add_rect(s, 8.34, 0.98, 4.51, 6.04, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_rect(s, 8.38, 0.98, 4.43, 0.05, fill=NAVY)
    add_textbox(s, 8.50, 1.12, 4.20, 0.30, [("Seleksi Subset 3D-LDPL", True, False, NAVY)], size=11.4)
    add_bullets(
        s, 8.50, 1.54, 4.20, 3.45,
        [
            [("2.065 Subset Terpisah: ", True), ("1.981 (A1), 42 (A2), & 42 (A3) dievaluasi terpisah dari ", False), ("grid", False, True), (" 2D.", False)],
            [("Kriteria Seleksi: ", True), ("n_i > 0, df ≥ 2, serta R²_smp tertinggi & σ_smp terendah.", False)],
            [("Konvergensi 4 Titik: ", True), ("Jalur RAW & TM20 memilih ", False), ("4 titik identik", True), (" pada tiap antena.", False)],
        ],
        size=10.0, space_after=12,
    )
    add_accent_note(
        s, 8.50, 5.42, 4.20, 1.42,
        [("Dampak Utama (Antena 3): ", True, False, NAVY), ("Eliminasi titik pantulan 3,00 & 3,50 m memulihkan n₃ dari ", False), ("0,3965 → 1,7208", True), (" dan R²_titik dari ", False), ("0,1221 → 0,9659", True), (".", False)],
        size=9.5,
    )

    # ===== SLIDE 8: PARAMETER TERBAIK & AKURASI JARAK RADIAL (RM 2) =====
    s = blank_slide(prs)
    add_chrome(
        s, "Kalibrasi 3D-LDPL · Menjawab Rumusan Masalah 2",
        [("Parameter 3D-LDPL Terbaik & Akurasi Jarak Radial", True, False, NAVY)],
        8,
    )
    add_figure_card(s, 0.48, 0.98, 12.37, 2.65, "gambar-4.10-model-empiris-versus-ruang-bebas.png")
    add_textbox(s, 0.48, 3.76, 6.2, 0.28, [("Parameter Kalibrasi Terbaik (Jalur Sampel Mentah, k = 4)", True, False, NAVY)], size=10.2)
    add_table(
        s, 0.48, 4.08, 6.28, 1.98,
        ["Antena", "Titik d_xy Terpilih", "RSSI₀ (dBm)", "n_i", "R²_titik"],
        [
            ["Antena 1", "1,25 / 2,50 / 3,25 / 3,50 m", "−73,4807", "1,1134", "0,9946"],
            ["Antena 2", "1,00 / 2,00 / 2,50 / 2,75 m", "−70,7273", "1,4101", "0,9820"],
            ["Antena 3", "1,00 / 1,50 / 2,00 / 2,50 m", "−68,8215", "1,7208", "0,9659"],
        ],
        col_widths=[1.05, 2.18, 1.15, 0.92, 0.98],
        font_size=8.6,
    )
    add_accent_note(
        s, 0.48, 6.20, 6.28, 0.80,
        [("Pentingnya Model 3D: ", True, False, NAVY), ("Mengabaikan beda elevasi Δh menyusutkan eksponen n secara sistematis sebesar ", False), ("15,84%–39,15%", True), (".", False)],
        size=9.3,
    )

    add_textbox(s, 6.96, 3.76, 5.9, 0.28, [("Akurasi Estimasi Jarak Radial (23 Titik Kalibrasi)", True, False, NAVY)], size=10.2)
    add_table(
        s, 6.96, 4.08, 5.89, 2.92,
        ["Model Perambatan", "MAE d_xy", "RMSE d_xy", "Clamping"],
        [
            ["Terbaik tanpa pemrosesan awal", "0,380 m", "0,632 m", "0/23"],
            ["Terbaik + truncated mean", "0,378 m", "0,633 m", "0/23"],
            ["Kalibrasi penuh (mentah)", "0,957 m", "2,104 m", "1/23"],
            ["Ruang bebas satu arah (n = 2,0)", "0,980 m", "1,161 m", "0/23"],
            ["Backscatter dua arah (γ = 4,0)", "1,768 m", "1,887 m", "3/23"],
        ],
        col_widths=[2.79, 1.05, 1.10, 0.95],
        hl_rows=[0],
        warn_rows=[4],
        font_size=8.6,
    )

    # ===== SLIDE 9: AKURASI POSISI 2D GRID (RM 3) =====
    s = blank_slide(prs)
    add_chrome(
        s, "Evaluasi Lokalisasi 2D · Menjawab Rumusan Masalah 3",
        [("Evaluasi Akurasi Posisi 2D pada ", True, False, NAVY), ("Grid", True, True, NAVY), (" U01–U09", True, False, NAVY)],
        9,
    )
    add_figure_card(s, 0.48, 0.98, 6.95, 6.04, "gambar-4.14-peta-vektor-galat-12-variasi.png")
    add_kpi_box(s, 7.60, 0.98, 2.55, 1.25, "1,397 m", [("MAE Konfigurasi Final (>6× lebih kecil vs. kalibrasi penuh)", False, False, RGBColor(0xCB, 0xD5, 0xE1))], style="navy")
    add_kpi_box(s, 10.30, 0.98, 2.55, 1.25, "1,455 m", [("RMSE Posisi · 2/9 titik < 1,0 m · 3/27 ", False, False, TEXT_MUTED), ("clamping", False, True, TEXT_MUTED)])
    add_table(
        s, 7.60, 2.38, 5.25, 3.00,
        ["Model (Agregasi TM20)", "MAE", "RMSE", "Clamping"],
        [
            ["Terbaik (RAW) — Final", "1,397 m", "1,455 m", "3/27"],
            ["Terbaik (TM20)", "1,394 m", "1,449 m", "3/27"],
            ["Kalibrasi Penuh (RAW)", "8,680 m", "12,679 m", "8/27"],
            ["Ruang Bebas n = 2,0", "1,337 m", "1,403 m", "7/27"],
            ["Backscatter γ = 4,0", "1,214 m", "1,293 m", "13/27"],
        ],
        col_widths=[2.30, 0.98, 1.05, 0.92],
        hl_rows=[0],
        warn_rows=[2],
        font_size=8.6,
    )
    add_accent_note(
        s, 7.60, 5.54, 5.25, 1.48,
        [("Mengapa MAE n = 2,0 & γ = 4,0 Bersifat Semu?\n", True, False, NAVY), ("Kurva terlalu curam memaksa ", False), ("7/27", True), (" hingga ", False), ("13/27", True), (" estimasi jarak terpotong (", False), ("clamping", False, True), ("), mendorong hasil mengumpul di tengah segitiga dan memicu penolakan gerbang residual hingga ", False), ("84,33%", True), (".", False)],
        size=9.2,
    )

    # ===== SLIDE 10: SEBARAN GALAT & ZONA GEOMETRI =====
    s = blank_slide(prs)
    add_chrome(
        s, "Analisis Spasial · Evaluasi & Pembahasan",
        [("Sebaran Galat per Titik Uji & Pengaruh Zona Geometri", True, False, NAVY)],
        10,
    )
    add_figure_card(s, 0.48, 0.98, 12.37, 2.62, "gambar-4.15-galat-per-titik-uji.png")
    add_figure_card(s, 0.48, 3.74, 6.20, 3.28, "gambar-4.16-rata-rata-galat-per-zona.png")
    add_rect(s, 6.86, 3.74, 5.99, 3.28, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_textbox(s, 7.04, 3.86, 5.6, 0.28, [("Temuan Kunci Sebaran Galat", True, False, NAVY)], size=11)
    add_bullets(
        s, 7.04, 4.18, 5.65, 1.85,
        [
            [("Terbaik di pusat grid: ", True), ("Galat terendah di U05 (", False), ("0,738 m", True), (") & U04 (", False), ("0,973 m", True), ("); terbesar di tepi jauh U03 (", False), ("2,087 m", True), (") & U01 (", False), ("1,822 m", True), (").", False)],
            [("Stabilitas antarzona: ", True), ("Pada kalibrasi terbaik, MAE zona Dalam (", False), ("1,415 m", True), ("), Tepi (", False), ("1,380 m", True), ("), dan Luar (", False), ("1,396 m", True), (") relatif seimbang.", False)],
            [("Pemusatan estimasi: ", True), ("Estimasi berkumpul di x ∈ [1,67; 2,14] m dan y ∈ [4,07; 4,78] m akibat rentang dinamis RSSI sempit di lingkungan logam.", False)],
        ],
        size=9.5, space_after=5,
    )
    add_accent_note(
        s, 7.04, 6.08, 5.63, 0.80,
        [("Anomali Arah Hadap: ", True, False, NAVY), ("U08 (zona luar) mencatat RSSI terkuat (−71,88 dBm) dibanding U05 (−77,03 dBm) karena interaksi orientasi ", False), ("tag", False, True), (" dan struktur baja.", False)],
        size=9.1,
    )

    # ===== SLIDE 11: PRESISI & KETERSEDIAAN (RM 3) =====
    s = blank_slide(prs)
    add_chrome(
        s, "Evaluasi Lokalisasi 2D · Menjawab Rumusan Masalah 3",
        [("Presisi Keterulangan & Ketersediaan Status TERKINI", True, False, NAVY)],
        11,
    )
    add_figure_card(s, 0.48, 0.98, 6.08, 4.18, "gambar-4.19-status-terkini-12-variasi.png")
    add_figure_card(s, 6.76, 0.98, 6.09, 4.18, "gambar-4.17-presisi-per-titik-uji.png")
    add_kpi_box(s, 0.48, 5.30, 2.98, 1.72, "60,17%", [("Status TERKINI tertinggi (>2× vs. penuh 25,17%; jauh di atas n=2,0 40,00% & γ=4,0 0,17%)", False, False, OK_TEXT)], style="ok")
    add_kpi_box(s, 3.61, 5.30, 2.98, 1.72, "0,147 m", [("Presisi s_xy (2,5 s, 9/9 titik) · menajam ke ", False, False, RGBColor(0xCB, 0xD5, 0xE1)), ("0,092 m", True, False, WHITE), (" pada 3,0 s (8/9 titik)", False, False, RGBColor(0xCB, 0xD5, 0xE1))], style="navy")
    add_kpi_box(s, 6.74, 5.30, 2.98, 1.72, "0,00%", [("Penolakan OUT_OF_BOUNDS (hilang total dari 36,33% pada kalibrasi penuh)", False, False, TEXT_MUTED)])
    add_kpi_box(s, 9.87, 5.30, 2.98, 1.72, "24,33%", [("Anomali residual terendah (vs. 44,50% n=2,0 & 84,33% γ=4,0; <3 ant. tetap 15,50%)", False, False, TEXT_MUTED)])

    # ===== SLIDE 12: GDOP, TERTAHAN & MODEL FINAL =====
    s = blank_slide(prs)
    add_chrome(
        s, "Tata Kelola & Seleksi Model Final",
        [("Efek GDOP, Status TERTAHAN & Penetapan Model Final", True, False, NAVY)],
        12,
    )
    add_figure_card(s, 0.48, 0.98, 6.85, 6.04, "gambar-4.20-distribusi-status-konfigurasi-final.png")
    add_rect(s, 7.50, 0.98, 5.35, 1.74, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_textbox(s, 7.66, 1.08, 5.0, 0.28, [("Kesenjangan Zona Akibat GDOP", True, False, NAVY)], size=10.8)
    add_bullets(
        s, 7.66, 1.40, 5.03, 1.24,
        [
            [("Dalam / Tepi convex hull: ", True), ("Ketersediaan sangat tinggi pada U03 (", False), ("95,56%", True), (") dan U01 (", False), ("93,94%", True), (").", False)],
            [("Luar convex hull: ", True), ("Anomali meningkat tajam sehingga TERKINI turun di U08 (", False), ("3,23%", True), (") & U09 (", False), ("18,57%", True), (").", False)],
        ],
        size=9.4, space_after=5,
    )
    add_rect(s, 7.50, 2.86, 5.35, 3.10, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
    add_rect(s, 7.54, 2.86, 5.27, 0.05, fill=NAVY)
    add_textbox(s, 7.66, 2.98, 5.0, 0.28, [("4 Alasan Penetapan Model Final (RAW + TM20)", True, False, NAVY)], size=10.8)
    add_bullets(
        s, 7.66, 3.30, 5.03, 2.55,
        [
            [("Ketersediaan tertinggi: ", True), ("60,17% TERKINI & 24,33% anomali (terbaik dari 12 variasi).", False)],
            [("Selisih MAE tak signifikan: ", True), ("Hanya ", False), ("6 mm", True), (" dari kandidat empiris terendah (jauh di bawah s_xy = 0,147 m).", False)],
            [("Pemisahan peran tepat: ", True), ("Regresi mentah menjaga sebaran kalibrasi; ", False), ("truncated mean", False, True), (" 2,5 s meredam lonjakan.", False)],
            [("Konsistensi fisis: ", True), ("Ketiga antena memiliki n = 1,1134–1,7208 dan R²_titik ≥ 0,9659.", False)],
        ],
        size=9.3, space_after=5,
    )
    add_accent_note(
        s, 7.50, 6.10, 5.35, 0.92,
        [("Catatan Fail-Closed: ", True, False, NAVY), ("Menahan posisi mencegah pin melompat liar, namun pada perpindahan aktif dapat menimbulkan jeda posisi di zona GDOP tinggi.", False)],
        size=9.0,
    )

    # ===== SLIDE 13: RE-INFERENSI & ANTARMUKA =====
    s = blank_slide(prs)
    add_chrome(
        s, "Verifikasi Integrasi Sistem",
        [("Re-Inferensi Lapangan & Bukti Antarmuka Aktual", True, False, NAVY)],
        13,
    )
    ui_figs = [
        "gambar-4.21-konfigurasi-model-spasial-aktif.png",
        "gambar-4.25-antarmuka-re-inferensi-u04.png",
        "gambar-4.26-antarmuka-re-inferensi-u05.png",
    ]
    for i, fn in enumerate(ui_figs):
        add_figure_card(s, 0.48 + i * 4.19, 0.98, 4.00, 4.44, fn)

    ui_cards = [
        ("6/9 Titik Berstatus TERKINI", OK_TEXT, "U09, U06, U03, U02, U01, dan U05 memperbarui posisi pada peta 2D secara deterministik."),
        ("Transisi Pulih Terbukti", NAVY, "U07–U08 ditolak tanpa pin awal; U04 menahan posisi U01 (2,080; 4,364) m, lalu pulih penuh di U05."),
        ("Paritas Perhitungan ≤ 3 mm", NAVY_MID, "Re-inferensi FastAPI identik dengan evaluasi analitik; setiap entri membawa ID versi aktif."),
    ]
    for i, (t, bar, desc) in enumerate(ui_cards):
        cx = 0.48 + i * 4.19
        add_rect(s, cx, 5.56, 4.00, 1.46, fill=WHITE, line=BORDER, line_pt=0.85, rounded=True)
        add_rect(s, cx, 5.60, 0.06, 1.38, fill=bar)
        add_textbox(s, cx + 0.16, 5.66, 3.74, 0.30, [(t, True, False, NAVY)], size=10.6)
        add_textbox(s, cx + 0.16, 6.00, 3.74, 0.92, [(desc, False, False, TEXT_MUTED)], size=9.4)

    # ===== SLIDE 14: KESIMPULAN =====
    s = blank_slide(prs)
    add_chrome(
        s, "Penutup",
        [("Kesimpulan", True, False, NAVY)],
        14,
    )
    concs = [
        (
            "RUMUSAN MASALAH 1", "11 / 11 PASS", OK_TEXT,
            [("100,0% lulus uji ", False, False, TEXT_MUTED), ("black box", False, True, TEXT_MUTED)],
            "1  Implementasi & Verifikasi Fungsional", NAVY,
            [("Sistem lokalisasi terdistribusi (URA4 + 3 Ant-RC05, Laravel 13, FastAPI, PostgreSQL 18) terwujud utuh pada area ", False), ("pre-machining", False, True), (" PT KRA dan lulus ", False), ("11/11 skenario uji ", True), ("black box", True, True), (" (100,0%)", True), (".", False)],
        ),
        (
            "RUMUSAN MASALAH 2", "0,380 m", NAVY,
            [("MAE jarak radial · 0/23 ", False, False, TEXT_MUTED), ("clamping", False, True, TEXT_MUTED)],
            "2  Kalibrasi Empiris 3D-LDPL", NAVY_MID,
            [("Seleksi 2.065 subset menghasilkan ", False), ("Antena 1: ", True), ("n₁ = ", False, True), ("1,1134", True), (" (R²_titik = 0,9946), ", False), ("Antena 2: ", True), ("n₂ = ", False, True), ("1,4101", True), (" (R²_titik = 0,9820), dan ", False), ("Antena 3: ", True), ("n₃ = ", False, True), ("1,7208", True), (" (R²_titik = 0,9659) dengan ", False), ("MAE jarak 0,380 m", True), (" (RMSE 0,632 m; 0/23 ", False), ("clamping", False, True), ("), unggul jauh dibandingkan kalibrasi penuh (0,957 m), ruang bebas satu arah (n = 2,0: ", False), ("0,980 m", True), ("), serta ", False), ("backscatter", False, True), (" dua arah (γ = 4,0: ", False), ("1,768 m", True), (").", False)],
        ),
        (
            "RUMUSAN MASALAH 3", "1,397 m", NAVY,
            [("MAE posisi 2D · s_xy = 0,147 m · 60,17%", False, False, TEXT_MUTED)],
            "3  Evaluasi Akurasi & Presisi 2D", TEXT_MUTED,
            [("Konfigurasi final mencapai ", False), ("MAE 1,397 m", True), (" dan ", False), ("RMSE 1,455 m", True), (" (>6× lebih akurat dibandingkan kalibrasi penuh), ", False), ("presisi keterulangan s_xy = 0,147 m", True), (" (9/9 titik; 0,092 m pada 3,0 s), serta ketersediaan TERKINI tertinggi ", False), ("60,17%", True), (" dengan 0,00% luar batas.", False)],
        ),
    ]
    for i, (rm_lbl, kpi_val, kpi_col, kpi_sub, ct, bar, segs) in enumerate(concs):
        cy = 1.00 + i * 2.04
        ch = 1.88
        add_rect(s, 0.48, cy, 12.37, ch, fill=SURFACE, line=BORDER, line_pt=0.85, rounded=True)
        add_rect(s, 0.48, cy + 0.04, 0.08, ch - 0.08, fill=bar)
        # Left KPI zone
        add_textbox(s, 0.72, cy + 0.24, 2.55, 0.26, [(rm_lbl, True, False, NAVY_MID)], size=8.5)
        add_textbox(s, 0.72, cy + 0.54, 2.55, 0.56, [(kpi_val, True, False, kpi_col)], size=22)
        add_textbox(s, 0.72, cy + 1.16, 2.55, 0.44, kpi_sub, size=8.8)
        # Vertical divider
        add_rect(s, 3.40, cy + 0.22, 0.015, ch - 0.44, fill=BORDER)
        # Right narrative zone
        add_textbox(s, 3.62, cy + 0.24, 9.00, 0.34, [(ct, True, False, NAVY)], size=12.4)
        add_textbox(s, 3.62, cy + 0.64, 9.00, 1.06, segs, size=10.8, color=TEXT)

    # ===== SLIDE 15: TERIMA KASIH =====
    s = blank_slide(prs)
    add_rect(s, 0, 0, 13.333, 0.11, fill=NAVY)
    add_textbox(
        s, 1.5, 2.95, 10.33, 1.50,
        [("Terima Kasih", True, False, NAVY)],
        size=52, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PATH))
    print(f"Saved {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
