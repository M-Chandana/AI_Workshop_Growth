with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix double declaration if present
content = content.replace("const rateLimitStore = [];\nconst rateLimitStore = [];", "const rateLimitStore = [];")
content = content.replace("const rateLimitStore = [];\r\nconst rateLimitStore = [];", "const rateLimitStore = [];")

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Dups fixed!")
