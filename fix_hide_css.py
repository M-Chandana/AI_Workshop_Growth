with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Fix .hide CSS specificity issue so inline display:flex doesn't override display:none
html = html.replace('.hide{display:none}', '.hide{display:none !important}')

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Updated .hide CSS with !important successfully.')
