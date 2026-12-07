import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== CHECKING BACKEND AND ORGANIZER SECTIONS ===")

# Search for organizer html block
org_html_pos = html.find('id="organizerView"')
if org_html_pos != -1:
    print(f"organizerView HTML element found at pos {org_html_pos}")
    print(html[org_html_pos:org_html_pos+500])
else:
    print("organizerView element not found by exact ID, searching for organizer...")
    org_pos = html.find('Organizer')
    if org_pos != -1:
        print(f"Organizer text found at {org_pos}")
        print(html[org_pos:org_pos+400])

