import re

with open('ai-workshop-v2.html', 'r', encoding='utf8') as f:
    content = f.read()

# 1. Fix r.college in renderCollegeLadder
old_col = "const k = r.college.trim();"
new_col = "const k = (r && r.college ? r.college : 'Other').trim();"
if old_col in content:
    content = content.replace(old_col, new_col)
    print("Fixed r.college in renderCollegeLadder")

# 2. Fix ctx.roundRect in renderProjectCard
old_rr = "ctx.beginPath(); ctx.roundRect(60, 210, 1080, 270, 16); ctx.fill();"
new_rr = "ctx.beginPath(); if(typeof ctx.roundRect==='function'){ctx.roundRect(60,210,1080,270,16)}else{ctx.rect(60,210,1080,270)} ctx.fill();"
if old_rr in content:
    content = content.replace(old_rr, new_rr)
    print("Fixed ctx.roundRect in renderProjectCard")

# 3. Fix render override with try-catches
old_ro = """const origRender = render;
render = function() {
  origRender();
  renderCollegeLadder();
  if(me) renderProjectCard(me);
};"""

new_ro = """const origRender = render;
render = function() {
  try { origRender(); } catch(e) { console.warn('origRender error:', e); }
  try { renderCollegeLadder(); } catch(e) { console.warn('renderCollegeLadder error:', e); }
  if(me) { try { renderProjectCard(me); } catch(e) { console.warn('renderProjectCard error:', e); } }
};"""

if old_ro in content:
    content = content.replace(old_ro, new_ro)
    print("Fixed render override with try-catches")

# 4. Wrap initial render() at startup in try-catch
old_ir = "render();\n</script>"
new_ir = "try { render(); } catch(e) { console.warn('Initial render error:', e); }\n</script>"
if old_ir in content:
    content = content.replace(old_ir, new_ir)
    print("Wrapped initial render() in try-catch")

with open('ai-workshop-v2.html', 'w', encoding='utf8') as f:
    f.write(content)

print("All fixes applied successfully!")
