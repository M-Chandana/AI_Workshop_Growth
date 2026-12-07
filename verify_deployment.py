import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== DEPLOYMENT & INTEGRITY VERIFICATION ===")

# Check size
print(f"1. File size: {len(html)} bytes")

# Check standalone scripts and styles
print(f"2. Self-contained CSS & JS: {'<style>' in html and '<script>' in html}")

# Check google fonts or icons
external_urls = re.findall(r'https?://[^\s\'"]+', html)
print(f"3. External URLs referenced: {len(external_urls)}")
for u in set(external_urls):
    print("   -", u)

# Check form elements
form_inputs = re.findall(r'<input[^>]+id=["\']([^"\']+)["\']', html)
print(f"4. Key Input IDs found: {set(form_inputs)}")

# Check key buttons
buttons = re.findall(r'id=["\'](btn[^"\']+|submit[^"\']+)["\']', html)
print(f"5. Key Buttons found: {set(buttons)}")

