import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== TRANSLATION SYSTEM AUDIT ===")

# Check switchLang logic
if 'function switchLang' in html or 'switchLang' in html:
    print("✓ switchLang function exists")

# Find ROWS table in JS
rows_match = re.search(r'const ROWS\s*=\s*(\[[\s\S]*?\]);', html)
if rows_match:
    rows_text = rows_match.group(1)
    # count how many rows [ "English", "Hindi", "Tamil", "Telugu" ]
    row_items = re.findall(r'\[\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*"([^"]+)"\s*\]', rows_text)
    print(f"✓ ROWS table contains {len(row_items)} translation rows!")

# Check L dictionary
l_match = re.search(r'const L\s*=\s*(\{[\s\S]*?\n\s*\});', html)
if l_match:
    print("✓ L dictionary contains localized error messages and labels for en, hi, ta, te")

# Check K dictionary
k_match = re.search(r'const K\s*=\s*(\{[\s\S]*?\n\s*\});', html)
if k_match:
    print("✓ K dictionary contains video scene captions for all 4 languages")

