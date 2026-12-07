import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== ORGANIZER VIEW & LEADERBOARDS INSPECTION ===")

# Search for organizer function or panel
org_matches = [line.strip() for line in html.split('\n') if 'organizer' in line.lower() or 'src=' in line.lower() or 'wlang' in line.lower()]
print("Organizer lines count:", len(org_matches))

# Find renderLeaderboards or lb rendering
lb_matches = [line.strip() for line in html.split('\n') if 'lbCollege' in line or 'lbAmb' in line or 'leaderboard' in line.lower()]
print("Leaderboard lines sample:")
for l in lb_matches[:10]:
    print(" -", l)

