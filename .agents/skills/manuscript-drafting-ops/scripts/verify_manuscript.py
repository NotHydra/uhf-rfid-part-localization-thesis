import os
import re
import glob
import sys

# Locate workspace root dynamically
script_dir = os.path.dirname(os.path.abspath(__file__))
workspace_root = os.path.abspath(os.path.join(script_dir, "../../../.."))
thesis_dir = os.path.join(workspace_root, "thesis")
manuscript_dir = os.path.join(thesis_dir, "manuscript")

if not os.path.exists(manuscript_dir):
    print(f"Error: Manuscript directory not found at {manuscript_dir}")
    sys.exit(1)

md_files = sorted(glob.glob(f"{manuscript_dir}/**/*.md", recursive=True))
print(f"Total manuscript markdown files found: {len(md_files)}")

# 1. Check control characters
control_char_errors = []
for file_path in md_files:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    for idx, c in enumerate(content):
        code = ord(c)
        if code < 32 and c not in ("\n", "\t", "\r"):
            control_char_errors.append((file_path, idx, code, repr(c)))

if control_char_errors:
    print(f"FAILED: Found control characters: {control_char_errors}")
    sys.exit(1)
else:
    print("PASSED: No illegal control characters found.")

# 2. Check prohibited terms in manuscript prose
prohibited_global = [
    "interoperabilitas",
    "antrean mesin",
    "machine queue",
    "open bay",
    "engineering constraints",
    "overhead gantry crane",
    "mutual coupling",
    "laminated hang-tag",
    "hang-tag",
    "chamfered",
    "eyelet",
    "mata ayam",
    "twist wire",
    "kawat pilin",
    "current",
    "stale",
    "unobserved",
    "(*posisi aktif*)",
    "(*peringatan oklusi",
    "(*terverifikasi aktif*)",
    "benda kerja",
    "sasis",
    "bodi",
    "radome",
    "rumah pelindung",
    "lanyard",
    "kantong pembawa",
    "bengkel",
    "basis data",
    "derek jembatan",
    "(*crane*)",
    "(*anchors*)",
    "(*anchor nodes*)",
    "(*all-in-one",
    "(*fifo replay*)",
    "area lantai produksi terbuka",
    "lingkungan manufaktur",
    "lantai produksi manufaktur",
    "penapisan",
    "menggelembungkan",
    "mendistorsi",
    "terdistorsi",
    "distorsi",
    "pipa pemrosesan spasial",
    "tabrakan medan",
    "tabrakan gelombang",
    "armada",
    "pencilan",
    "sudut datang sinyal",
    "sudut kedatangan sinyal",
    "sarat",
    "oklusi",
    "usang",
    "temporer",
    "domain kerja",
    "jendela",
    "estimasi sintetik",
    "koordinat semu",
    "posisi semu",
    "sorotan utama berkas",
    "di mana",
    "dimana",
    "tonase",
    "peluruhan",
    "gedung pemesinan",
    "transponder",
    "impedansi konjugat",
    "seperti kode batang",
    "layanan inferensi",
    "modul inferensi",
    "lintasan jamak",
    "garis pandang langsung",
    "sirkular kanan",
    "reader tetap",
    "pemecah",
    "100 part",
    "paket sinyal",
    "alih-alih",
    "waktu tunggu pencarian",
    "kejenuhan kanal",
    "efisiensi kanal",
    "rekayasa sistem yang terstruktur",
    "pantulan sinyal lintasan jamak",
    # Pola 116 - Diction Refinements for Physical & Academic Clarity
    "kapasitas operasional penampungan",
    "bertingkat pantulan logam tinggi",
    "beban puncak",
    "kolom perimeter struktural",
    "metadata bisnis",
    "mekanisme penahanan status koordinat",
    "geometri serupa",
    "mesin cnc",
    "penanda optik",
    "serpihan gram besi",
    "meredam deviasi galat",
    "merumuskan penataan",
    "pedagogis",
    "layanan background service",
    "dispersi pengukuran berulang",
    "alur registrasi perangkat bergerak",
    "gold open access",
    # Pola 117 - Theoretical Scoping & Literature Refinements
    "penahanan status",
    "bingkai inventarisasi",
    "ukuran bingkai",
    "tujuh modul",
    "dispersi posisi",
    # Pola 119 - Testing Diction & Verification Standards
    "tanpa menggunakan pengetahuan",
    "menurut waktu yang bersesuaian",
    "keselarasan stempel waktu",
    "stempel waktu (*timestamp*)",
    "status tampil pada antarmuka",
    "pembaruan antarmuka",
    "100 persen pass",
    "persyaratan sistem",
    "energi galat",
    "long-tailed",
    "s_{\\mathrm{rep}}",
    # Pola 120 & 121 - Low-Level Jargon, Narrative Fluidity & Testing Diction
    "didelegasikan",
    "disiarkan",
    "ble gatt",
    "ketinggian elevasi",
    "spesimen",
    "kode batang",
    # Pola 128 & 129 - Natural Academic Phrasing & Diction Hygiene
    "lantai produksi",
    "lantai kerja",
    "isolasi fungsional",
    "objek pemantul",
    # Pola 130 - Diction & Numeral Hygiene in Empirical Reporting
    "nilai wakil",
    "menumbuk",
    "penolakan residual",
    "ditafsirkan bersama",
    "non-tumpang-tindih",
    "derau",
    # Pola 131 - Non-Destructive DB Testing & Standard Foreign Technical Terms
    "secara tidak merusak",
    "dicadangkan",
    "pencadangan",
    "rataan",
    "menerbitkan",
    "penerbitan",
    "berkode",
    "waktu nyata",
    "repositori daring",
    "notifikasi galat",
    "notifikasi kesalahan",
    "formulir",
    "tangkapan layar",
    "kartu ringkasan",
    "kartu status",
    "target 1 m",
    "target 1,00 m",
    "target 1{,}00",
    "sub-meter",
    "di bawah satu meter",
    "orde satu meter",
    "titik < 1",
    "konsistensi temporal",
    "antar-*settled window*",
    "antartag",
    "antar-lapisan",
    "antar-komponen",
    "suku acak",
    "suku *shadowing*",
    "suku $",
    "dekade",
    "jarak pisah",
    "pencocokan kurva",
    "teorema limit pusat",
    "hukum bilangan besar",
    "kanal",
    # Ban internal experiment version labels in thesis manuscript
    "setup v1",
    "setup v2",
]
prohibited_bab2 = [
    "antena pengindera",
    "lantai kerja",
    "penalti bobot",
    "secara serempak",
    "machine learning",
    "(maupun ",
    "kategori lintasan:",
    "(*propagation delay*)",
    "(*deep fading*)",
    "re vs im",
    "diagram fasor",
    "fasor",
    "lingkaran konsentris",
    "lingkaran jarak",
    "bujur sangkar",
    "penyaringan rata-rata terpangkas",
    "interogasi",
    "fisis",
    "ruang kerja palet",
    "status bendera",
    "bersaing pada putaran",
    "residu matriks",
]

prohibited_found = []
for file_path in md_files:
    if "AGENTS.md" in file_path:
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        raw_text = f.read()
    raw_lines = raw_text.splitlines()
    content = raw_text.lower()
    for term in prohibited_global:
        if term in content:
            for line_idx, line in enumerate(raw_lines):
                if term in line.lower():
                    if "DAFTAR_PUSTAKA.md" in file_path and term == "transponder":
                        continue
                    if term == "current" and "rfid_coordinates_current" in line.lower():
                        if not re.search(r'\bcurrent\b', line.lower().replace("rfid_coordinates_current", "")):
                            continue
                    prohibited_found.append((file_path, line_idx + 1, term, line.strip()))
    if re.search(r'[/\\]2\.\d+(?:\.\d+)?_', file_path) or "BAB_2.md" in file_path:
        for term in prohibited_bab2:
            if term in content:
                for line_idx, line in enumerate(raw_lines):
                    if term in line.lower():
                        prohibited_found.append((file_path, line_idx + 1, f"[Bab 2 Strict] {term}", line.strip()))
    # Check for plain capitalized "Area Pre-Machining" outside the locked thesis title
    for line_idx, raw_line in enumerate(raw_lines):
        if '"rancang bangun sistem lokalisasi' in raw_line.lower():
            continue
        if "Area Pre-Machining" in raw_line:
            prohibited_found.append((file_path, line_idx + 1, "Plain capitalized 'Area Pre-Machining'", raw_line.strip()))
        # Ban redundant trailing-zero integer percentages (e.g., 100,0%, 100.0%, 0,00%, 23,00%)
        for m_pct in re.finditer(r'\b\d+(?:[.,]|\{,\})0+\\?%', raw_line):
            prohibited_found.append((file_path, line_idx + 1, f"Redundant trailing-zero percentage '{m_pct.group(0)}'", raw_line.strip()))
        # Ban over-padded 3+ trailing zeros on decimal constants (e.g., +30,0000, -1,8000)
        for m_z in re.finditer(r'[-+]?\d+(?:,|\{,\})\d*000\b', raw_line):
            prohibited_found.append((file_path, line_idx + 1, f"Over-padded trailing-zero constant '{m_z.group(0)}'", raw_line.strip()))

if prohibited_found:
    print(f"FAILED: Found mentions of prohibited terms:")
    for item in prohibited_found:
        print(f"  {item[0]}:{item[1]} -> {item[2]} in: {item[3]}")
    sys.exit(1)
else:
    print("PASSED: Zero mentions of prohibited terms (Global & Bab 2 Strict).")

# 3. Check Modular Manuscript Structure (19 subchapters + 30 sub-subchapters across Bab 1, Bab 2, Bab 3; optional Bab 4–5 / Lampiran)
print("\n[3] Checking Modular Manuscript Structure (Bab 1–3: 19 Subchapters + 30 Sub-Subchapters)...")
bab1_files = [f for f in md_files if re.search(r'[/\\]1\.\d+_', f)]
bab2_files = [f for f in md_files if re.search(r'[/\\]2\.\d+_', f)]
bab3_files = [f for f in md_files if re.search(r'[/\\]3\.\d+_', f)]
bab1_subfiles = [f for f in md_files if re.search(r'[/\\]1\.\d+\.\d+_', f)]
bab2_subfiles = [f for f in md_files if re.search(r'[/\\]2\.\d+\.\d+_', f)]
bab3_subfiles = [f for f in md_files if re.search(r'[/\\]3\.\d+\.\d+_', f)]
bab4_files = [f for f in md_files if re.search(r'[/\\]4\.\d+(?:\.\d+)?_', f)]
bab5_files = [f for f in md_files if re.search(r'[/\\]5\.\d+(?:\.\d+)?_', f)]

structure_errors = []
if len(bab1_files) != 8:
    structure_errors.append(f"Bab 1 expected 8 subchapters, found {len(bab1_files)}")
if len(bab2_files) != 6:
    structure_errors.append(f"Bab 2 expected 6 subchapters, found {len(bab2_files)}")
if len(bab3_files) != 5:
    structure_errors.append(f"Bab 3 expected 5 subchapters, found {len(bab3_files)}")
if len(bab1_subfiles) != 2:
    structure_errors.append(f"Bab 1 expected 2 sub-subchapters, found {len(bab1_subfiles)}")
if len(bab2_subfiles) != 17:
    structure_errors.append(f"Bab 2 expected 17 sub-subchapters, found {len(bab2_subfiles)}")
if len(bab3_subfiles) != 11:
    structure_errors.append(f"Bab 3 expected 11 sub-subchapters, found {len(bab3_subfiles)}")

for ch in [
    "BAB_1.md", "BAB_2.md", "BAB_3.md",
    "KATA_PENGANTAR.md", "ABSTRAK.md", "ABSTRACT.md",
    "DAFTAR_ISI.md", "DAFTAR_GAMBAR.md", "DAFTAR_TABEL.md", "DAFTAR_NOTASI.md",
    "DAFTAR_PUSTAKA.md",
]:
    ch_path = os.path.join(manuscript_dir, ch)
    if not os.path.exists(ch_path):
        structure_errors.append(f"Required file {ch} is missing from {manuscript_dir}")

thesis_agents_path = os.path.join(thesis_dir, "AGENTS.md")
if not os.path.exists(thesis_agents_path):
    structure_errors.append(f"Required file AGENTS.md is missing from {thesis_dir}")

total_subchapters = len(bab1_files) + len(bab2_files) + len(bab3_files)
total_subsubchapters = len(bab1_subfiles) + len(bab2_subfiles) + len(bab3_subfiles)
if structure_errors or total_subchapters != 19 or total_subsubchapters != 30:
    print(f"FAILED: Manuscript structure mismatch: {structure_errors}")
    sys.exit(1)
else:
    extra = f" + {len(bab4_files)} Bab 4 / {len(bab5_files)} Bab 5 files" if (bab4_files or bab5_files) else ""
    print(f"PASSED: Exactly 19 subchapters (8+6+5) and 30 sub-subchapters (2+17+11) present + Navigation Indices{extra}.")

# 4. Check Citations and Bi-Directional Parity with DAFTAR_PUSTAKA.md
print("\n[4] Verifying In-Text Citations & Bi-Directional Parity with DAFTAR_PUSTAKA.md...")
daftar_pustaka_path = os.path.join(manuscript_dir, "DAFTAR_PUSTAKA.md")
if not os.path.exists(daftar_pustaka_path):
    print(f"FAILED: DAFTAR_PUSTAKA.md not found at {daftar_pustaka_path}")
    sys.exit(1)

with open(daftar_pustaka_path, "r", encoding="utf-8") as f:
    dp_content = f.read()

# Extract cited authors and years from text (both parenthetical and narrative)
p_parenthetical = re.compile(r"\(([A-Za-z0-9\s\.\*\u00C0-\u017F]+(?:dkk\.|et al\.|dan [A-Za-z0-9\s\u00C0-\u017F]+)?),\s*(20\d\d[a-z]?|19\d\d[a-z]?)(?:,\s*([^)]+))?\)")
p_narrative = re.compile(r"([A-Za-z0-9\s\u00C0-\u017F]+(?:dkk\.|et al\.|dan [A-Za-z0-9\s\u00C0-\u017F]+)?)\s*\((20\d\d[a-z]?|19\d\d[a-z]?)(?:,\s*([^)]+))?\)")

ignore_words = ["Tabel", "Gambar", "Persamaan", "Bab", "Section", "Juli", "Agustus", "September", "Oktober", "November", "Tugas Akhir Ini", "Solusi Rekayasa Tugas Akhir Ini"]
prefix_clean = [
    "Diadaptasi dari ",
    "Sebagaimana dijelaskan oleh ",
    "Pendekatan ini dikembangkan lebih lanjut oleh ",
    "Penggunaan model regresi dieksplorasi oleh ",
    "Efisiensi protokol komunikasi nirkabel pada kondisi padat diinvestigasi oleh ",
    "didasarkan pada temuan empiris "
]

all_citations = set()
for file_path in md_files:
    if file_path == daftar_pustaka_path or "AGENTS.md" in file_path or os.path.basename(file_path) == "RIWAYAT_PENULIS.md":
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for line in lines:
        for m in p_parenthetical.finditer(line):
            auth = m.group(1).replace("*", "").strip()
            yr = m.group(2).strip()
            if any(w in auth for w in ignore_words):
                continue
            for pfx in prefix_clean:
                if auth.startswith(pfx):
                    auth = auth[len(pfx):]
            all_citations.add((auth, yr))
        for m in p_narrative.finditer(line):
            auth = m.group(1).strip()
            yr = m.group(2).strip()
            if any(w in auth for w in ignore_words):
                continue
            for pfx in prefix_clean:
                if auth.startswith(pfx):
                    auth = auth[len(pfx):]
            if "GS1" in line and ("Release" in line or auth == "1"):
                auth = "GS1"
            all_citations.add((auth, yr))

print(f"Found {len(all_citations)} unique in-text citation patterns:")
citation_errors = []
for c in sorted(all_citations):
    first_author = c[0].split()[0]
    matched = (first_author in dp_content) and (c[1] in dp_content)
    if matched:
        print(f"  - {c[0]} ({c[1]}) -> MATCHED in DAFTAR_PUSTAKA.md")
    else:
        print(f"  - {c[0]} ({c[1]}) -> NOT FOUND in DAFTAR_PUSTAKA.md")
        citation_errors.append(c)

if citation_errors:
    print(f"\nFAILED: {len(citation_errors)} citations not found in DAFTAR_PUSTAKA.md")
    sys.exit(1)

# Check reverse parity: every entry in DAFTAR_PUSTAKA.md must be cited in text
dp_entries = [line.strip() for line in dp_content.splitlines() if line.strip() and not line.startswith("#")]
print(f"\nVerifying {len(dp_entries)} entries in DAFTAR_PUSTAKA.md against in-text citations...")

orphaned_dp_entries = []
for entry in dp_entries:
    m_entry = re.match(r'^([A-Za-z0-9\s,\.]+?),\s*(20\d\d[a-z]?|19\d\d[a-z]?)\.', entry)
    if not m_entry:
        m_entry = re.match(r'^([A-Za-z0-9\s]+?),\s*(20\d\d[a-z]?|19\d\d[a-z]?)\.', entry)
    if m_entry:
        entry_lead = m_entry.group(1).split(",")[0].split()[0]
        entry_yr = m_entry.group(2)
        is_cited = any(c[0].startswith(entry_lead) and c[1] == entry_yr for c in all_citations)
        if not is_cited:
            orphaned_dp_entries.append((entry_lead, entry_yr, entry[:60]))

if orphaned_dp_entries:
    print(f"FAILED: Found orphaned bibliography entries in DAFTAR_PUSTAKA.md (not cited in manuscript):")
    for o in orphaned_dp_entries:
        print(f"  - {o[0]} ({o[1]}): {o[2]}...")
    sys.exit(1)
else:
    print(f"PASSED: 100% bi-directional citation parity verified ({len(dp_entries)} entries cited).")

# Check Harvard author conjunction language: zero " and " in author list
dp_conjunction_errors = []
for entry in dp_entries:
    m_lead = re.match(r'^(.*?),\s*(?:19\d\d|20\d\d)', entry)
    if m_lead:
        author_part = m_lead.group(1)
        if " and " in author_part:
            dp_conjunction_errors.append(entry[:70])

if dp_conjunction_errors:
    print(f"FAILED: Found English 'and' in DAFTAR_PUSTAKA.md author names (must use 'dan'): {dp_conjunction_errors}")
    sys.exit(1)
else:
    print("PASSED: Zero English 'and' in DAFTAR_PUSTAKA.md author names (standard 'dan' used).")

# 5. Check Single-Source Citation Invariant (zero multi-citations with semicolon)
print("\n[5] Checking Single-Source Citation Invariant (Zero Multi-Citations)...")
multi_citation_regex = re.compile(r'\([^)]*(?:19\d\d|20\d\d)[^)]*;[^)]*(?:19\d\d|20\d\d)[^)]*\)')
multi_citations_found = []
for file_path in md_files:
    if file_path == daftar_pustaka_path or "AGENTS.md" in file_path or os.path.basename(file_path) == "RIWAYAT_PENULIS.md":
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for line_idx, line in enumerate(lines):
        matches = multi_citation_regex.findall(line)
        if matches:
            for match in matches:
                multi_citations_found.append((file_path, line_idx + 1, match))

if multi_citations_found:
    print(f"\nFAILED: Found multi-citations (violating Single-Source Citation Invariant):")
    for item in multi_citations_found:
        print(f"  {os.path.basename(item[0])}:{item[1]} -> {item[2]}")
    sys.exit(1)
else:
    print("PASSED: Zero multi-citations found (Single-Source Citation Invariant satisfied).")

# 6. Check Mermaid Diagrams Linting in Manuscript Files
print("\n[6] Checking Mermaid Diagram Syntax Cleanliness in Manuscript Files...")
mermaid_errors = []
for file_path in md_files:
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    blocks = re.finditer(r'```mermaid\s*\n(.*?)```', text, re.DOTALL)
    for m in blocks:
        block_text = m.group(1)
        start_line = text[:m.start()].count("\n") + 1
        lines = block_text.splitlines()
        non_empty = [l.strip() for l in lines if l.strip() and not l.strip().startswith("%%")]
        if not non_empty:
            continue
        first_token = non_empty[0].split()[0]
        if first_token == "sequenceDiagram":
            for idx, line in enumerate(lines, 1):
                sline = line.strip()
                curr_line = start_line + idx
                if not sline or sline.startswith("%%"):
                    continue
                if "->" in sline or "->>" in sline or "-->>" in sline:
                    if ":" in sline:
                        _, msg = sline.split(":", 1)
                        if "<->" in msg or "-->" in msg or "<-" in msg or "<--" in msg:
                            mermaid_errors.append(f"{os.path.basename(file_path)}:{curr_line}: Nested arrow symbol in message label `{sline}`")
                        if ";" in msg:
                            mermaid_errors.append(f"{os.path.basename(file_path)}:{curr_line}: Semicolon in message label `{sline}`")

if mermaid_errors:
    print(f"FAILED: Found Mermaid syntax issues in manuscript:")
    for err in mermaid_errors:
        print(f"  - {err}")
    sys.exit(1)
else:
    print("PASSED: All Mermaid sequence diagrams have clean message labels.")

# 7. Check Sequential Gapless Figure Numbering in Bab 2
print("\n[7] Checking Sequential Gapless Figure Numbering in Bab 2...")
def _section_sort_key(path):
    m = re.search(r'[/\\](\d+)\.(\d+)(?:\.(\d+))?_', path)
    if not m:
        return (999, 999, 999, path)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3) or 0), path)

bab2_figs = []
for file_path in sorted(bab2_files + bab2_subfiles, key=_section_sort_key):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    matches = re.findall(r'\*\*Gambar 2\.(\d+)\.\*\*', text)
    for m in matches:
        bab2_figs.append((int(m), os.path.basename(file_path)))

fig_numbers = [num for num, _ in bab2_figs]
expected_numbers = list(range(1, 11)) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

if fig_numbers != expected_numbers:
    print(f"FAILED: Bab 2 figures are not sequentially numbered from 2.1 to 2.10 without gaps!")
    print(f"  Found figures: {[f'Gambar 2.{num} ({src})' for num, src in bab2_figs]}")
    print(f"  Expected: {expected_numbers}")
    sys.exit(1)
else:
    print(f"PASSED: Exactly 10 figures sequentially numbered (Gambar 2.1 to 2.10) across Bab 2.")

# 8. Check Zero Narrative Semicolons, Mid-Sentence Colons & Parenthetical Prose Asides
print("\n[8] Checking Zero Narrative Semicolons, Mid-Sentence Colons & Parenthetical Prose Asides...")
semicolon_errors = []
colon_errors = []
parenthetical_errors = []
_paren_skip_files = {
    "DAFTAR_PUSTAKA.md", "DAFTAR_NOTASI.md", "DAFTAR_ISI.md",
    "DAFTAR_GAMBAR.md", "DAFTAR_TABEL.md",
    "PERNYATAAN_ORISINALITAS.md", "PERNYATAAN_PUBLIKASI.md",
    "LEMBAR_PENGESAHAN.md", "KATA_PENGANTAR.md", "RIWAYAT_PENULIS.md",
}
_paren_citation_re = re.compile(r"^\([A-Z][^()]*,\s*(?:19|20)\d\d[a-z]?(?:,\s*[^()]+)?\)$")
_paren_year_cite_re = re.compile(r"^\((?:19|20)\d\d[a-z]?(?:,\s*[^()]+)?\)$")
_paren_eq_re = re.compile(r"^\(\d+\.\d+\)$")
_paren_source_re = re.compile(r"^\(Sumber:.*\)$")
_paren_italic_gloss_re = re.compile(r"^\((?:(?:\*|_)[A-Za-z0-9\-\s]+(?:\*|_)(?:\s+(?:dan|atau)\s+)?)+(?:\*|_)?\)$")
_paren_acronym_re = re.compile(
    r"^\((?:[A-Z][A-Z0-9/\-\.\&]{0,10}(?:\s+[A-Z0-9][A-Za-z0-9/\-\.]{0,6}){0,2}"
    r"|dBm|dBi|mW|MHz|GHz|kHz|IoT|LoS|NLoS|LoRa|S\.Kom|S\.T\.|M\.Eng\.|Ph\.D\.)\)$"
)
_paren_math_symbol_re = re.compile(
    r"^\(\$(?:"
    r"\\text\{(?:mW|m|s|Hz|MHz|GHz|dBm|dBi|dB|W)\}(?:\^\d+)?"
    r"|1/[A-Za-z](?:\^\d+)?"
    r"|(?:\\?[A-Za-z]+)(?:_\{?[A-Za-z0-9\\]+\}?|\^\{?[A-Za-z0-9\\]+\}?)*(?:\([A-Za-z,\s]+\))?"
    r")\$\)$"
)
for file_path in md_files:
    if "AGENTS.md" in file_path:
        continue
    base_name = os.path.basename(file_path)
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    in_code_block = False
    in_display_math = False
    for line_idx, line in enumerate(lines):
        sline = line.strip()
        if sline.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue

        # Check display math toggles
        if "$$" in sline:
            count_display = sline.count("$$")
            if count_display % 2 != 0:
                in_display_math = not in_display_math
                continue
        if in_display_math:
            continue

        # Clean display math if self-contained on line
        cleaned = re.sub(r'\$\$.*?\$\$', '', sline)
        # Clean inline math $...$
        cleaned = re.sub(r'\$.*?\$', '', cleaned)
        # Clean inline code `...`
        cleaned = re.sub(r'`.*?`', '', cleaned)

        if ";" in cleaned:
            semicolon_errors.append((file_path, line_idx + 1, sline))

        # Check mid-sentence explanatory colons in narrative prose (Pola 132)
        if base_name != "DAFTAR_PUSTAKA.md" and sline and not (
            sline.startswith("#")
            or sline.startswith("|")
            or sline.startswith(">")
            or sline.startswith("![")
            or sline.startswith("*(Sumber:")
            or sline.startswith("_(Sumber:")
            or sline.startswith("**Kata kunci:**")
            or sline.startswith("***Keywords:***")
        ):
            colon_cleaned = re.sub(r'https?://\S+', '', cleaned)
            colon_cleaned = re.sub(r'\b\d+:\d+\b', '', colon_cleaned)
            if re.search(r':\s+\S', colon_cleaned):
                colon_errors.append((file_path, line_idx + 1, sline))

        # Check disallowed parenthetical prose asides in running narrative prose
        if base_name not in _paren_skip_files and sline and not (
            sline.startswith("#")
            or sline.startswith("|")
            or sline.startswith(">")
            or sline.startswith("![")
            or sline.startswith("**Gambar")
            or sline.startswith("**Tabel")
            or sline.startswith("*(Sumber:")
            or sline.startswith("_(Sumber:")
            or sline.startswith("**Kata kunci:**")
            or sline.startswith("***Keywords:***")
        ):
            paren_line = re.sub(r'\$\$.*?\$\$', '', sline)
            paren_line = re.sub(r'\[[^\]]*\]\([^)]*\)', '', paren_line)
            in_im = False
            in_tk = False
            stack = []
            for ch_idx, ch in enumerate(paren_line):
                if ch == '`' and not in_im:
                    in_tk = not in_tk
                elif ch == '$' and not in_tk:
                    in_im = not in_im
                elif not in_im and not in_tk:
                    if ch == '(':
                        stack.append(ch_idx)
                    elif ch == ')' and stack:
                        st = stack.pop()
                        if not stack:
                            seg = paren_line[st:ch_idx + 1]
                            if not (
                                _paren_citation_re.match(seg)
                                or _paren_year_cite_re.match(seg)
                                or _paren_eq_re.match(seg)
                                or _paren_source_re.match(seg)
                                or _paren_italic_gloss_re.match(seg)
                                or _paren_acronym_re.match(seg)
                                or _paren_math_symbol_re.match(seg)
                            ):
                                parenthetical_errors.append((file_path, line_idx + 1, seg))

if semicolon_errors:
    print(f"FAILED: Found narrative semicolons (;) in manuscript prose:")
    for fp, lno, text in semicolon_errors:
        print(f"  - {os.path.basename(fp)}:{lno}: {text}")
    sys.exit(1)
if colon_errors:
    print(f"FAILED: Found mid-sentence narrative colons (:) in manuscript prose:")
    for fp, lno, text in colon_errors:
        print(f"  - {os.path.basename(fp)}:{lno}: {text}")
    sys.exit(1)
if parenthetical_errors:
    print(f"FAILED: Found disallowed parenthetical prose asides in manuscript prose:")
    for fp, lno, seg in parenthetical_errors:
        print(f"  - {os.path.basename(fp)}:{lno}: {seg}")
    sys.exit(1)
print("PASSED: Zero narrative semicolons, mid-sentence colons, and disallowed parenthetical prose asides found across all manuscript prose.")

# 9. Check DOX, Rule, and Skill File Sizes (< 24,000 Bytes), Frontmatter & Relative Links
print("\n[9] Checking DOX, Rule & Skill File Sizes (< 24,000 B) and Relative Links...")
size_errors = []
frontmatter_errors = []
link_errors = []

for root_dir, dirs, files in os.walk(workspace_root):
    dirs[:] = [
        d for d in dirs
        if d not in (".git", "node_modules", ".venv", "__pycache__", "temp", "itk-students", "other-students")
    ]
    for fname in files:
        if not fname.endswith(".md"):
            continue
        fpath = os.path.join(root_dir, fname)
        rel_path = os.path.relpath(fpath, workspace_root).replace("\\", "/")

        # Check < 24,000 byte limit on AGENTS.md and .agents/**/*.md
        if fname == "AGENTS.md" or rel_path.startswith(".agents/"):
            sz = os.path.getsize(fpath)
            if sz >= 24000:
                size_errors.append(f"{rel_path}: {sz} bytes (>= 24,000 limit)")

        # Check YAML frontmatter on .agents/rules/*.md and .agents/skills/*/SKILL.md
        if rel_path.startswith(".agents/rules/") or (rel_path.startswith(".agents/skills/") and fname == "SKILL.md"):
            with open(fpath, "r", encoding="utf-8") as f:
                txt = f.read()
            if not txt.startswith("---\n") or "\n---\n" not in txt[4:]:
                frontmatter_errors.append(f"{rel_path}: Missing valid YAML frontmatter block")

        # Check relative Markdown links in AGENTS.md, README.md, .agents/**/*.md, and thesis/manuscript/**/*.md
        is_manuscript_checked = rel_path.startswith("thesis/manuscript/")
        if fname in ("AGENTS.md", "README.md") or rel_path.startswith(".agents/") or is_manuscript_checked:
            with open(fpath, "r", encoding="utf-8") as f:
                txt = f.read()
            cleaned_txt = re.sub(r"```.*?```", "", txt, flags=re.DOTALL)
            for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", cleaned_txt):
                target = m.group(1).strip()
                if target.startswith(("http://", "https://", "mailto:", "#", "conversation://", "file://")) or "<" in target or ">" in target:
                    continue
                target_path = target.split("#")[0]
                if not target_path:
                    continue
                resolved = os.path.normpath(os.path.join(os.path.dirname(fpath), target_path))
                if not os.path.exists(resolved):
                    link_errors.append(f"{rel_path} -> broken link '{target}'")

if size_errors or frontmatter_errors or link_errors:
    if size_errors:
        print(f"FAILED: Files exceeding 24,000 bytes: {size_errors}")
    if frontmatter_errors:
        print(f"FAILED: Frontmatter errors: {frontmatter_errors}")
    if link_errors:
        print(f"FAILED: Broken relative links: {link_errors}")
    sys.exit(1)
else:
    print("PASSED: All AGENTS.md, rules, and skills are < 24,000 B with valid frontmatter and 0 broken links.")

# ---------------------------------------------------------------------------
# Extended consistency guards (captions, headings, numbering, visual provenance)
# ---------------------------------------------------------------------------
def _read_text(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def _norm_title(text):
    cleaned = text.replace("`", "")
    cleaned = re.sub(r"\*\*|\*|__|_", "", cleaned)
    cleaned = cleaned.replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip().lower()


def _first_heading(path):
    for line in _read_text(path).splitlines():
        if line.startswith("#"):
            return line.lstrip("#").strip()
    return ""


def _sha256(path):
    import hashlib

    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


chapter_files = {
    2: sorted(bab2_files + bab2_subfiles, key=_section_sort_key),
    3: sorted(bab3_files + bab3_subfiles, key=_section_sort_key),
    4: sorted(bab4_files, key=_section_sort_key),
}

# 10. Caption parity between DAFTAR_GAMBAR.md / DAFTAR_TABEL.md and the manuscript
print("\n[10] Checking Caption Parity between Visual Indices and Manuscript Captions...")
caption_errors = []


def _parse_index_captions(index_filename, label):
    entries = {}
    index_path = os.path.join(manuscript_dir, index_filename)
    if not os.path.exists(index_path):
        caption_errors.append(f"Missing visual index file {index_filename}")
        return entries
    pattern = re.compile(r"^\|\s*\*\*" + label + r" (\d+)\.(\d+)\.\*\*\s*\|\s*(.*?)\s*\|")
    for row in _read_text(index_path).splitlines():
        match = pattern.match(row)
        if match:
            entries[(int(match.group(1)), int(match.group(2)))] = _norm_title(match.group(3))
    return entries


def _parse_manuscript_captions(label):
    entries = {}
    caption_re = re.compile(r"^\*\*" + label + r" (\d+)\.(\d+)\.\*\*\s*(.*)$")
    for path in md_files:
        if "AGENTS.md" in path:
            continue
        for row in _read_text(path).splitlines():
            match = caption_re.match(row)
            if match:
                key = (int(match.group(1)), int(match.group(2)))
                entries.setdefault(key, []).append((_norm_title(match.group(3)), os.path.basename(path)))
    return entries


for label, index_filename in (("Gambar", "DAFTAR_GAMBAR.md"), ("Tabel", "DAFTAR_TABEL.md")):
    index_entries = _parse_index_captions(index_filename, label)
    manuscript_entries = _parse_manuscript_captions(label)
    for key, variants in sorted(manuscript_entries.items()):
        expected_text = index_entries.get(key)
        for caption_text, source_file in variants:
            if expected_text is None:
                caption_errors.append(f"{label} {key[0]}.{key[1]} in {source_file} is missing from {index_filename}")
            elif caption_text != expected_text:
                caption_errors.append(
                    f"{label} {key[0]}.{key[1]} caption mismatch: {source_file} -> '{caption_text}' vs {index_filename} -> '{expected_text}'"
                )
    for key in sorted(set(index_entries) - set(manuscript_entries)):
        caption_errors.append(f"{index_filename} lists {label} {key[0]}.{key[1]} without a manuscript caption")

if caption_errors:
    print("FAILED: Caption parity violations found:")
    for err in caption_errors:
        print(f"  - {err}")
    sys.exit(1)
else:
    print("PASSED: Every Gambar/Tabel caption matches its DAFTAR_GAMBAR.md / DAFTAR_TABEL.md entry.")

# 11. Heading parity between DAFTAR_ISI.md, BAB_1-4.md, and modular section files
print("\n[11] Checking Heading Parity across DAFTAR_ISI.md, Chapter Indices, and Section Files...")
heading_errors = []
link_re = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
for index_name in ("DAFTAR_ISI.md", "BAB_1.md", "BAB_2.md", "BAB_3.md", "BAB_4.md", "BAB_5.md"):
    index_path = os.path.join(manuscript_dir, index_name)
    if not os.path.exists(index_path):
        continue
    for match in link_re.finditer(_read_text(index_path)):
        link_text = match.group(1)
        target = match.group(2).strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_path = os.path.normpath(os.path.join(manuscript_dir, target.split("#")[0]))
        if not os.path.exists(target_path):
            continue
        heading = _first_heading(target_path)
        if not re.match(r"^(BAB\s|\d+\.\d+\.)", heading):
            continue
        if _norm_title(link_text) != _norm_title(heading):
            heading_errors.append(
                f"{index_name} -> '{_norm_title(link_text)}' differs from {os.path.basename(target_path)} heading '{_norm_title(heading)}'"
            )

if heading_errors:
    print("FAILED: Navigation heading parity violations found:")
    for err in heading_errors:
        print(f"  - {err}")
    sys.exit(1)
else:
    print("PASSED: Every section link title matches the exact heading of its target file.")

# 12. Sequential gapless figure and table numbering per chapter
print("\n[12] Checking Sequential Gapless Figure & Table Numbering across Bab II, III, IV...")
numbering_errors = []
expected_totals = {
    ("Gambar", 2): 10, ("Gambar", 3): 7, ("Gambar", 4): 32,
    ("Tabel", 2): 4, ("Tabel", 3): 5, ("Tabel", 4): 15,
}
for chapter, files in chapter_files.items():
    for label in ("Gambar", "Tabel"):
        numbers = []
        caption_re = re.compile(r"^\*\*" + label + r" " + str(chapter) + r"\.(\d+)\.\*\*")
        for path in files:
            for row in _read_text(path).splitlines():
                match = caption_re.match(row)
                if match:
                    numbers.append(int(match.group(1)))
        if numbers != list(range(1, len(numbers) + 1)):
            numbering_errors.append(
                f"Bab {chapter} {label} numbering is not gapless and ascending: {numbers}"
            )
        expected_total = expected_totals.get((label, chapter))
        if expected_total is not None and len(numbers) != expected_total:
            numbering_errors.append(
                f"Bab {chapter} expected {expected_total} {label} captions, found {len(numbers)}"
            )

if numbering_errors:
    print("FAILED: Figure/table numbering violations found:")
    for err in numbering_errors:
        print(f"  - {err}")
    sys.exit(1)
else:
    totals = ", ".join(
        f"{label} {'/'.join(str(v) for (lbl, _), v in sorted(expected_totals.items()) if lbl == label)}"
        for label in ("Gambar", "Tabel")
    )
    print(f"PASSED: Gapless sequential numbering verified ({totals}).")

# 13. Every visual must be introduced in preceding prose, with zero vague pointers
print("\n[13] Checking Narrative Introduction of Every Gambar/Tabel and Zero Vague Pointers...")
introduction_errors = []
vague_pointer_re = re.compile(r"\b(gambar|tabel)\s+(di\s+bawah|di\s+atas|berikut|tersebut)\b", re.IGNORECASE)
for chapter, files in chapter_files.items():
    chapter_texts = {path: _read_text(path) for path in files}
    for label in ("Gambar", "Tabel"):
        caption_re = re.compile(r"^\*\*" + label + r" " + str(chapter) + r"\.(\d+)\.\*\*")
        for position, path in enumerate(files):
            text = chapter_texts[path]
            preceding_chapter_text = "".join(chapter_texts[other] for other in files[:position])
            for match in caption_re.finditer(text):
                number = match.group(1)
                preceding_text = preceding_chapter_text + text[: match.start()]
                reference_re = re.compile(r"\b" + label + r"\s+" + str(chapter) + r"\." + number + r"\b")
                if not reference_re.search(preceding_text):
                    introduction_errors.append(
                        f"{os.path.basename(path)}: {label} {chapter}.{number} is never introduced in preceding prose"
                    )
        for path in files:
            for line_idx, row in enumerate(chapter_texts[path].splitlines()):
                if vague_pointer_re.search(row):
                    introduction_errors.append(
                        f"{os.path.basename(path)}:{line_idx + 1}: vague visual pointer '{vague_pointer_re.search(row).group(0)}'"
                    )

if introduction_errors:
    print("FAILED: Visual introduction audit violations found:")
    for err in introduction_errors:
        print(f"  - {err}")
    sys.exit(1)
else:
    print("PASSED: Every Gambar/Tabel is introduced in preceding prose and zero vague pointers remain.")

# 14. Image asset usage and Gambar 4.x empirical provenance hashes
print("\n[14] Checking Image Asset References and Gambar 4.x Source Hash Parity...")
image_errors = []
images_dir = os.path.join(thesis_dir, "assets", "images")
referenced_images = set()
image_ref_re = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
for path in md_files:
    for match in image_ref_re.finditer(_read_text(path)):
        referenced_images.add(os.path.basename(match.group(1).strip()))

if os.path.isdir(images_dir):
    for filename in sorted(os.listdir(images_dir)):
        file_path = os.path.join(images_dir, filename)
        if os.path.isfile(file_path) and filename not in referenced_images:
            image_errors.append(f"assets/images/{filename} is never referenced by the manuscript")

    source_hashes = {}
    for source_root in (
        os.path.join(workspace_root, "field-documentation", "thesis"),
        os.path.join(thesis_dir, "black-box-testing"),
    ):
        for root_dir, _dirs, files in os.walk(source_root):
            for filename in files:
                if filename.lower().endswith((".png", ".jpg", ".jpeg")):
                    source_path = os.path.join(root_dir, filename)
                    source_hashes.setdefault(_sha256(source_path), os.path.relpath(source_path, workspace_root))

    # Derived site photographs (cropped/background-blurred for visual focus) still verify source existence
    derived_gambar4_sources = {
        "gambar-4.1-realisasi-instalasi-fisik.jpg": os.path.join(
            workspace_root, "field-documentation", "thesis", "photos", "v2-01-segitiga-antena-l300-dan-ura4.jpg"
        ),
    }

    for filename in sorted(os.listdir(images_dir)):
        if not filename.startswith("gambar-4."):
            continue
        file_path = os.path.join(images_dir, filename)
        if not os.path.isfile(file_path):
            continue
        if filename in derived_gambar4_sources:
            if not os.path.isfile(derived_gambar4_sources[filename]):
                image_errors.append(
                    f"assets/images/{filename} derived source missing: {os.path.relpath(derived_gambar4_sources[filename], workspace_root)}"
                )
        elif _sha256(file_path) not in source_hashes:
            image_errors.append(
                f"assets/images/{filename} has no byte-identical source under field-documentation/thesis/ or thesis/black-box-testing/"
            )

erd_png = os.path.join(thesis_dir, "assets", "diagrams", "erd-database", "erd-database.png")
erd_figure = os.path.join(images_dir, "gambar-3.5-erd-database.png")
if os.path.exists(erd_png) and os.path.exists(erd_figure) and _sha256(erd_png) != _sha256(erd_figure):
    image_errors.append("assets/diagrams/erd-database/erd-database.png and assets/images/gambar-3.5-erd-database.png are not byte-identical")

if image_errors:
    print("FAILED: Image asset audit violations found:")
    for err in image_errors:
        print(f"  - {err}")
    sys.exit(1)
else:
    print("PASSED: All active image assets are referenced and every Gambar 4.x asset matches its empirical source hash.")

# 15. Zero en-dash (U+2013) and LaTeX range double-hyphen outside DAFTAR_PUSTAKA.md and RIWAYAT_PENULIS.md
print("\n[15] Checking Zero En-Dash (–) and LaTeX Range '--' Outside DAFTAR_PUSTAKA & RIWAYAT_PENULIS...")
en_dash_errors = []
en_dash_exempt = {"DAFTAR_PUSTAKA.md", "RIWAYAT_PENULIS.md"}
latex_range_re = re.compile(r"\$[^$\n]*--[^$\n]*\$")
for path in md_files:
    bn = os.path.basename(path)
    if bn in en_dash_exempt:
        continue
    for ln_no, line in enumerate(_read_text(path).splitlines(), 1):
        if "\u2013" in line:
            en_dash_errors.append(f"{bn}:{ln_no} contains en-dash (U+2013): {line.strip()[:100]}")
        m_lr = latex_range_re.search(line)
        if m_lr:
            en_dash_errors.append(f"{bn}:{ln_no} contains LaTeX '--' range: {m_lr.group(0)}")

if en_dash_errors:
    print("FAILED: En-dash / LaTeX range '--' violations found:")
    for err in en_dash_errors:
        print(f"  - {err}")
    sys.exit(1)
else:
    print("PASSED: Zero en-dashes (–) or LaTeX range '--' found outside DAFTAR_PUSTAKA.md and RIWAYAT_PENULIS.md.")

print("\n" + "=" * 60)
print("SUCCESS: ALL MANUSCRIPT VERIFICATION CHECKS PASSED CLEANLY!")
print("=" * 60)
