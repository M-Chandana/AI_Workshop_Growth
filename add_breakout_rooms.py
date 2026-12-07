import sys, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== UPDATING BREAKOUT ROOMS IN WL TABLE ===")

old_wl = "$('wl').innerHTML='<tr><th>Language</th><th>Students</th></tr>'+[['en','English'],['hi','Hindi'],['ta','Tamil'],['te','Telugu']].map(([k,n])=>`<tr><td>${n}</td><td>${regs.filter(r=>(r.wlang||'en')===k).length}</td></tr>`).join('');"

new_wl = "$('wl').innerHTML='<tr><th>Language</th><th>Students</th><th>Breakout Rooms (50/room)</th></tr>'+[['en','English'],['hi','Hindi'],['ta','Tamil'],['te','Telugu']].map(([k,n])=>{ const cnt = regs.filter(r=>(r.wlang||'en')===k).length; const bRooms = cnt > 0 ? Math.ceil(cnt / 50) : 0; return `<tr><td><b>${n}</b></td><td>${cnt}</td><td><span style=\"background:rgba(255,210,63,0.15);color:#FFD23F;padding:2px 8px;border-radius:12px;font-size:12px;font-weight:600\">${bRooms} Batch${bRooms !== 1 ? 'es' : ''}</span></td></tr>`; }).join('');"

if old_wl in html:
    html = html.replace(old_wl, new_wl)
    print("✓ Successfully added Breakout Rooms calculation to Language Choice table!")
else:
    print("⚠️ Could not find exact old_wl line, searching pattern...")

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved updated ai-workshop-v2.html")

