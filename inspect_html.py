import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print('=== HTML SIZE ===', len(html))

# Check key strings and sections
sections = [
    'Save your seat',
    'Build Your First AI Project in 60 Minutes',
    'Leaderboards',
    'Referral',
    'College vs College',
    'Progress Ladder',
    'Certificate',
    'WhatsApp',
    'Organizers',
    'wlang',
    'ROWS',
    'MODALS'
]

for s in sections:
    count = html.count(s)
    print(f"'{s}' count: {count}")

# Check languages
print("\nLanguages present:")
for lang in ['en', 'hi', 'ta', 'te']:
    print(f"  {lang}: {'Yes' if f'{lang}:' in html or f'\"{lang}\"' in html else 'No'}")

# Check modals
modals = re.findall(r'id=["\'](modal[^"\']+)["\']', html)
print(f"\nModals found ({len(modals)}):", set(modals))

