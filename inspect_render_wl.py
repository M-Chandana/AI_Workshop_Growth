import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

pos_wl = html.find("$('wl').innerHTML")
if pos_wl != -1:
    print("=== WL TABLE RENDERING FOUND ===")
    print(html[pos_wl-100:pos_wl+400])
else:
    print("Searching for 'wl' in render function...")
    matches = [line.strip() for line in html.split('\n') if 'wl' in line]
    for m in matches[:10]:
        print(" -", m)

