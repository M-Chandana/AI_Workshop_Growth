with open('ai-workshop-v2.html','r',encoding='utf-8') as f:
    html = f.read()

# FIX 1: The broken multiline string at lines 692-694
broken = """    const txt = 'Here is my official seat card for the 60-Minute AI Workshop!
Project: ' + me.idea + '
Join with my referral code ' + me.code + ': ' + link();"""

fixed = "    const txt = 'Here is my official seat card for the 60-Minute AI Workshop!\\nProject: ' + me.idea + '\\nJoin with my referral code ' + me.code + ': ' + link();"

if broken in html:
    html = html.replace(broken, fixed)
    print('FIX 1 applied: multiline string fixed')
else:
    print('FIX 1 NOT FOUND - searching for pattern...')
    idx = html.find("Here is my official seat card")
    print(f'  Found at char {idx}')
    print('  Context:', repr(html[idx-50:idx+200]))

with open('ai-workshop-v2.html','w',encoding='utf-8') as f:
    f.write(html)

print('\nDone.')
