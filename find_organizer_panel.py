import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Search for organizer button click or organizer section
for line_num, line in enumerate(html.split('\n'), 1):
    if 'organizer' in line.lower() or 'btnorg' in line.lower() or 'orgview' in line.lower():
        print(f"Line {line_num}: {line[:120]}")

