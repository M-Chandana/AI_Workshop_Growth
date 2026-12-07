import sys, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("=== ORGANIZER DASHBOARD HTML (Lines 240 to 300) ===")
for i in range(240, min(300, len(lines))):
    print(f"L{i+1}: {lines[i]}", end='')

print("\n=== ORGANIZER DASHBOARD JS (Lines 800 to 860) ===")
for i in range(800, min(860, len(lines))):
    print(f"L{i+1}: {lines[i]}", end='')

