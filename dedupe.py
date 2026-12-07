with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
seen_rate_limit = False
for line in lines:
    if 'const rateLimitStore = [];' in line:
        if not seen_rate_limit:
            new_lines.append(line)
            seen_rate_limit = True
    else:
        new_lines.append(line)

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Deduped rateLimitStore successfully!")
