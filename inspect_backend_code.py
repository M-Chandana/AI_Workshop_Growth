import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== BACKEND & HANDLERS INSPECTION ===")

# Search for BACKEND_URL
backend_match = re.search(r'const BACKEND_URL\s*=\s*[\'"]([^\'"]*)[\'"]', html)
if backend_match:
    print(f"BACKEND_URL: '{backend_match.group(1)}'")
else:
    print("BACKEND_URL not defined as a simple const, checking regex...")
    print("BACKEND references:", [line for line in html.split('\n') if 'BACKEND' in line or 'backend' in line.lower()][:5])

# Search for N8N or WEBHOOK
webhooks = [line.strip() for line in html.split('\n') if 'n8n' in line.lower() or 'webhook' in line.lower() or 'bot' in line.lower()]
print("\nWebhook / WhatsApp references:", webhooks[:5])

# Search for form submit handler
sub_handler = [line.strip() for line in html.split('\n') if 'onsubmit' in line or 'addEventListener(\'submit\'' in line or 'submit' in line][:10]
print("\nSubmit references:", sub_handler)

