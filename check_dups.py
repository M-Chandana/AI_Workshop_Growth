with open('ai-workshop-v2.html','r',encoding='utf-8') as f:
    html = f.read()

# Find how many times modalVerify appears
count = html.count('modalVerify')
count2 = html.count('modalCert')
print(f'modalVerify count: {count}')
print(f'modalCert count: {count2}')

# Show all positions
import re
for m in re.finditer(r'id=["\']modal(Verify|Cert)["\']', html):
    print(f'Found: {m.group()} at char {m.start()}, context: {html[m.start():m.start()+60]}')
