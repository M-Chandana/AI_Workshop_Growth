import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== DEEP CODE INSPECTION ===")

sections = ['const Backend', 'renderProjectCard', 'renderCollegeLadder', 'function doVerify', 'function openOut', 'function setLang']

for s in sections:
    pos = html.find(s)
    if pos != -1:
        print(f"\n--- {s} (pos {pos}) ---")
        print(html[pos:pos+600])
    else:
        print(f"\n--- {s}: NOT FOUND ---")

