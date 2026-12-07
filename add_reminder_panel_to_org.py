import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== ADDING WHATSAPP REMINDER TEST & BREAKOUT ROOMS TO ORGANIZER DASHBOARD ===")

# Search for the resetting buttons in organizer dashboard
target_str = '<button class="btn ghost" id="sim" type="button">Demo: simulate 10 sign-ups</button>'

reminder_panel_html = """<button class="btn ghost" id="sim" type="button">Demo: simulate 10 sign-ups</button>
    <button class="btn ghost" id="reset" type="button">Reset demo data</button>
  </div>

  <div class="panel" style="margin-top:14px;background:rgba(10,47,184,0.15);border:1px solid rgba(255,210,63,0.3)">
    <h3 style="margin-bottom:8px;color:var(--brand)">n8n WhatsApp Reminder Broadcaster Test</h3>
    <p class="small" style="margin-bottom:12px">Simulate sending automated reminders in the student's preferred workshop language (wlang):</p>
    <div style="display:flex;gap:10px;flex-wrap:wrap">
      <button class="btn ghost" id="btnTestWa24h" type="button" style="width:auto;margin:0;font-size:13px">📲 Trigger 24h Reminder</button>
      <button class="btn ghost" id="btnTestWa1h" type="button" style="width:auto;margin:0;font-size:13px">📲 Trigger 1h Reminder</button>
      <button class="btn ghost" id="btnTestWa10m" type="button" style="width:auto;margin:0;font-size:13px">📲 Trigger 10m Reminder</button>
    </div>
    <div id="waLogOut" style="margin-top:10px;font-size:12px;color:var(--mute);max-height:80px;overflow-y:auto"></div>
  </div>"""

if target_str in html:
    html = html.replace(target_str + '\n    <button class="btn ghost" id="reset" type="button">Reset demo data</button></div>', reminder_panel_html)
    print("✓ Added WhatsApp Reminder Broadcaster Panel to Organizer Dashboard!")
else:
    print("Searching fallback string for buttons...")
    html = html.replace(target_str, reminder_panel_html)

# Add event handlers for WhatsApp reminder testing buttons in JS
target_js_hook = "if(typeof render==='function'){render();tick()}"

wa_test_js = """
// Hook WhatsApp reminder broadcast test buttons in Organizer view
if($('btnTestWa24h')) {
  $('btnTestWa24h').onclick = async () => {
    const sample = regs[0] || { name: 'Rahul Verma', wa: '919876543210', email: 'rahul@example.com', code: 'AI60-RAHUL42', wlang: lang || 'en' };
    const payload = await Backend.notifyWhatsApp('24h', {
      name: sample.name, wa: sample.wa, email: sample.email, referral_code: sample.code, wlang: sample.wlang || 'en'
    });
    if($('waLogOut')) $('waLogOut').innerHTML = '✅ <b>24h Reminder Payload Sent:</b><br>' + esc(payload.message_text);
    if($('toast')) { $('toast').textContent = '📲 24h WhatsApp Reminder payload sent!'; $('toast').classList.add('show'); setTimeout(()=>$('toast').classList.remove('show'), 3500); }
  };
  $('btnTestWa1h').onclick = async () => {
    const sample = regs[0] || { name: 'Rahul Verma', wa: '919876543210', email: 'rahul@example.com', code: 'AI60-RAHUL42', wlang: lang || 'en' };
    const payload = await Backend.notifyWhatsApp('1h', {
      name: sample.name, wa: sample.wa, email: sample.email, referral_code: sample.code, wlang: sample.wlang || 'en'
    });
    if($('waLogOut')) $('waLogOut').innerHTML = '✅ <b>1h Reminder Payload Sent:</b><br>' + esc(payload.message_text);
    if($('toast')) { $('toast').textContent = '📲 1h WhatsApp Reminder payload sent!'; $('toast').classList.add('show'); setTimeout(()=>$('toast').classList.remove('show'), 3500); }
  };
  $('btnTestWa10m').onclick = async () => {
    const sample = regs[0] || { name: 'Rahul Verma', wa: '919876543210', email: 'rahul@example.com', code: 'AI60-RAHUL42', wlang: lang || 'en' };
    const payload = await Backend.notifyWhatsApp('10min', {
      name: sample.name, wa: sample.wa, email: sample.email, referral_code: sample.code, wlang: sample.wlang || 'en'
    });
    if($('waLogOut')) $('waLogOut').innerHTML = '✅ <b>10m Reminder Payload Sent:</b><br>' + esc(payload.message_text);
    if($('toast')) { $('toast').textContent = '📲 10m WhatsApp Reminder payload sent!'; $('toast').classList.add('show'); setTimeout(()=>$('toast').classList.remove('show'), 3500); }
  };
}
"""

if "btnTestWa24h" not in html:
    # Append JS at the end of main script before DOMContentLoaded
    pos_end = html.rfind('</script>')
    if pos_end != -1:
        html = html[:pos_end] + wa_test_js + html[pos_end:]
        print("✓ Appended WhatsApp test handlers to JS!")

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved updated ai-workshop-v2.html with Organizer WhatsApp reminders tool!")

