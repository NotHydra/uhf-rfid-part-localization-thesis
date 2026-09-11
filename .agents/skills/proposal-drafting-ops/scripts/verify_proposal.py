import os
import re
import glob
import sys

# Locate workspace root dynamically
script_dir = os.path.dirname(os.path.abspath(__file__))
workspace_root = os.path.abspath(os.path.join(script_dir, "../../../.."))
proposal_dir = os.path.join(workspace_root, "proposal")

if not os.path.exists(proposal_dir):
    print(f"Error: Proposal directory not found at {proposal_dir}")
    sys.exit(1)

md_files = glob.glob(f"{proposal_dir}/**/*.md", recursive=True)
print(f"Total markdown files found: {len(md_files)}")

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

# 2. Check prohibited terms: "antrean mesin" or "machine queue" in manuscript prose
prohibited_terms = ["antrean mesin", "machine queue"]
prohibited_found = []
for file_path in md_files:
    if "AGENTS.md" in file_path:
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read().lower()
    for term in prohibited_terms:
        if term in content:
            lines = content.splitlines()
            for line_idx, line in enumerate(lines):
                if term in line:
                    prohibited_found.append((file_path, line_idx + 1, term, line.strip()))

if prohibited_found:
    print(f"FAILED: Found mentions of prohibited terms:")
    for item in prohibited_found:
        print(f"  {item[0]}:{item[1]} -> {item[2]} in: {item[3]}")
    sys.exit(1)
else:
    print("PASSED: Zero mentions of prohibited terms.")

# 3. Check citations in DAFTAR_PUSTAKA.md
daftar_pustaka_path = os.path.join(proposal_dir, "DAFTAR_PUSTAKA.md")
if not os.path.exists(daftar_pustaka_path):
    print(f"FAILED: DAFTAR_PUSTAKA.md not found at {daftar_pustaka_path}")
    sys.exit(1)

with open(daftar_pustaka_path, "r", encoding="utf-8") as f:
    dp_content = f.read()

# Extract cited authors and years from text
print("\nVerifying In-Text Citations...")
citation_regex = re.compile(r'([A-Z][a-zA-Z\s]+(?:dkk\.|et al\.|dan [A-Z][a-zA-Z\s]+)?),\s*(\d{4})')
all_citations = set()
for file_path in md_files:
    if file_path == daftar_pustaka_path or "AGENTS.md" in file_path:
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    matches = citation_regex.findall(text)
    for m in matches:
        author = m[0].strip()
        year = m[1].strip()
        all_citations.add((author, year))

print(f"Found {len(all_citations)} unique in-text citation patterns:")
for c in sorted(all_citations):
    print(f"  - {c[0]} ({c[1]})")

# 4. Check Single-Source Citation Invariant (zero multi-citations with semicolon)
multi_citation_regex = re.compile(r'\([^)]*(?:19\d\d|20\d\d)[^)]*;[^)]*(?:19\d\d|20\d\d)[^)]*\)')
multi_citations_found = []
for file_path in md_files:
    if file_path == daftar_pustaka_path or "AGENTS.md" in file_path:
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
    print("\nPASSED: Zero multi-citations found (Single-Source Citation Invariant satisfied).")

print("\nVerification script completed successfully.")
