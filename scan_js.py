import subprocess, sys

# Use node.js to check JS syntax if available, otherwise do a manual check
with open('ai-workshop-v2.html','r',encoding='utf-8') as f:
    html = f.read()

# Extract all <script> content
import re
scripts = re.findall(r'<script>(.*?)</script>', html, re.DOTALL)
print(f'Found {len(scripts)} script blocks')

combined = '\n'.join(scripts)

# Check for common JS syntax issues:
# 1. Unterminated single-quoted strings spanning multiple lines
lines = combined.split('\n')
in_single = False
in_double = False
in_template = False
issues = []

for i, line in enumerate(lines, 1):
    stripped = line.strip()
    # Count unescaped quotes (rough check)
    single_count = line.count("'") - line.count("\\'")
    double_count = line.count('"') - line.count('\\"')
    
    # Check if a line ends mid-string (very rough heuristic)
    # A line with odd number of unescaped single quotes and no template literal is suspicious
    if stripped and not stripped.startswith('//') and not stripped.startswith('*'):
        # Look for obvious runaway strings by checking if // comments contain quotes
        pass

# Just report total lines and look for specific known patterns
print(f'Total JS lines: {len(lines)}')

# Search for specific dangerous patterns
danger_patterns = [
    ("Unterminated string", r"[^\\]'\s*\n\s*[^'\s]"),
]

for name, pat in danger_patterns:
    matches = list(re.finditer(pat, combined))
    if matches:
        for m in matches[:3]:
            start = combined[:m.start()].count('\n')
            print(f'DANGER [{name}] near JS line {start}: {repr(combined[m.start():m.start()+80])}')
    else:
        print(f'OK [{name}]: no issues found')

# Also check the specific area around the card share function
idx = combined.find('shareCardWa')
if idx >= 0:
    chunk = combined[idx:idx+400]
    print('\nshareCardWa block:')
    print(repr(chunk))
