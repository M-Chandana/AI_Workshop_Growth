with open('ai-workshop-v2.html','r',encoding='utf-8') as f:
    html = f.read()

# After registration, store me in window._me so the new modal script can access it
old_reg = "me={wlang:$('wlang').value,name:v.name,email:v.email,wa:v.wa,college:v.college,year:v.year,idea:$('idea').value,code:mkCode(v.name),ref:v.ref,src:SRC,t:Date.now()};regs.push(me);save();"
new_reg = old_reg + "window._me=me;"

html = html.replace(old_reg, new_reg)

# Make certId stored on me consistent with what the cert modal expects
old_cert = "$('certId').textContent='NW-'+String(regs.length).padStart(4,'0')+'-'+me.code.slice(-2);"
new_cert = "var certIdVal='NW-'+String(regs.length).padStart(4,'0')+'-'+me.code.slice(-2);me.certId=certIdVal;window._me=me;save();$('certId').textContent=certIdVal;"
html = html.replace(old_cert, new_cert)

with open('ai-workshop-v2.html','w',encoding='utf-8') as f:
    f.write(html)

# Verify both strings were replaced
with open('ai-workshop-v2.html','r',encoding='utf-8') as f:
    check = f.read()

print('window._me=me present:', 'window._me=me' in check)
print('certId stored on me:', 'me.certId=certIdVal' in check)
print('openVerifyModal present:', 'openVerifyModal' in check)
print('closeVerifyModal present:', 'closeVerifyModal' in check)
print('doVerify present:', 'doVerify' in check)
print('modalVerify style=display:none:', 'id="modalVerify" style="display:none' in check)
