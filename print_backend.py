import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's extract code around BACKEND_CONFIG and Backend
backend_code_match = re.search(r'// Backend & n8n[\s\S]*?(?=// ──|\nfunction|\nconst L\b|\nclass\b)', html)
if backend_code_match:
    print("=== BACKEND CODE FOUND ===")
    print(backend_code_match.group(0)[:2500])

