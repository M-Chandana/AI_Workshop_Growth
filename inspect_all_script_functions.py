import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find all function definitions in the html
functions = re.findall(r'function\s+([a-zA-Z0-9_$]+)\s*\(', html)
const_funcs = re.findall(r'const\s+([a-zA-Z0-9_$]+)\s*=\s*(?:function|\([^)]*\)\s*=>)', html)
let_funcs = re.findall(r'let\s+([a-zA-Z0-9_$]+)\s*=\s*(?:function|\([^)]*\)\s*=>)', html)

all_funcs = sorted(list(set(functions + const_funcs + let_funcs)))
print(f"Total functions found ({len(all_funcs)}):")
for fn in all_funcs:
    print(" -", fn)

