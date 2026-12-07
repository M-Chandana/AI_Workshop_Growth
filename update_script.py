with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace BOT with active WhatsApp number placeholder if needed
html = html.replace("const CAP=500,BONUS=200,BOT='919999999999';", "const CAP=500,BONUS=200,BOT='919876543210';")

# Add new translations to ROWS array
new_rows = ''',
["e.g. ECE","जैसे: ECE","எ.கா. ECE","ఉదా: ECE"],
["e.g. cricket, music, farming","जैसे: क्रिकेट, संगीत, खेती","எ.கா. கிரிக்கெட், இசை, விவசாயம்","ఉదా: క్రికెట్, సంగీతం, వ్యవసాయం"],
["e.g. AI60-ANANYA42","जैसे: AI60-ANANYA42","எ.கா. AI60-ANANYA42","ఉదా: AI60-ANANYA42"],
["My AI Project Card","मेरा AI प्रोजेक्ट कार्ड","என் AI திட்ட கார்டு","నా AI ప్రాజెక్ట్ కార్డ్"],
["Download Project Card","प्रोजेक्ट कार्ड डाउनलोड करें","திட்ட கார்டைப் பதிவிறக்கு","ప్రాజెక్ட் కార్డ్ డౌన్‌లోడ్ చేయండి"],
["Share Card on WhatsApp","WhatsApp पर कार्ड शेयर करें","WhatsApp-இல் கார்டைப் பகிர்","WhatsApp లో కార్డ్ షேర్ చేయండి"],
["Your Progress Ladder","आपकी प्रगति सीढ़ी","உங்கள் முன்னேற்றப் படிநிலைகள்","మీ ప్రగతి నిచ్చెన"],
["Registered","रजिस्टर्ड","பதிவு செய்யப்பட்டது","రిజిస్టర్ అయ్యారు"],
["Attended Workshop","वर्कशॉप अटेंड की","பயிலரங்கில் பங்கேற்றது","వర్క్‌షాప్‌కు హాజరయ్యారు"],
["Project Submitted","प्रोजेक्ट जमा किया","திட்டம் சமர்ப்பிக்கப்பட்டது","ప్రాజెక్ట్ సమర్పించారు"],
["Certified","सर्टिफाइड","சான்றிதழ் பெறப்பட்டது","సర్టిఫై అయ్యారు"],
["Hackathon Ready","हैकथॉन के लिए तैयार","ஹேக்கத்தானுக்குத் தயார்","హ్యాకథాన్‌కు సిద్ధం"],
["Submit Your Workshop Project","अपना वर्कशॉप प्रोजेक्ट जमा करें","உங்கள் பயிலரங்கு திட்டத்தைச் சமர்ப்பிக்கவும்","మీ వర్క్‌షాప్ ప్రాజెక్ట్ సమర్పించండి"],
["Live App URL","लाइव ऐप URL","லைவ் ஆப் URL","లైవ్ యాప్ URL"],
["GitHub Repo URL","GitHub रेपो URL","GitHub ரெப்போ URL","GitHub రెపో URL"],
["Submit & Get Certificate","जमा करें और सर्टिफिकेट पाएँ","சமர்ப்பித்து சான்றிதழ் பெறுங்கள்","సమర్పించి సర్టిఫికేట్ పొందండి"],
["Verify Certificate","सर्टिफिकेट सत्यापित करें","சான்றிதழைச் சரிபார்","సర్టిఫికేట్ వెరిఫై చేయండి"],
["College vs College Challenge","कॉलेज वर्सेस कॉलेज चैलेंज","கல்லூரிகளுக்கு இடையேயான சவால்","కాలేజీ వర్సెస్ కాలేజీ ఛాలెంజ్"],
["Rally your college to the top of the leaderboard!","अपने कॉलेज को लीडरबोर्ड में टॉप पर लाएँ!","உங்கள் கல்லூரியை முதலிடத்திற்கு கொண்டு வாருங்கள்!","மீ కాలేజీని లీడర్‌బోర్డ్‌లో టాప్‌లో నిలపండి!"]'''

if '["My AI Project Card"' not in html:
    html = html.replace('["Register before 31 Oct","31 अक्टूबर से पहले रजिस्टर करें","அக் 31-க்குள் பதிவு செய்யுங்கள்","அக்టోబర్ 31 లోపు రిజిస్టర్ అవ్వండి"]', '["Register before 31 Oct","31 अक्टूबर से पहले रजिस्टर करें","அக் 31-க்குள் பதிவு செய்யுங்கள்","அக்టోబర్ 31 లోపు రిజిస్టர் అవ్వండి"]' + new_rows)

# Update placeholder mappings in XT
xt_additions = '''
XT["e.g. ECE"]={hi:"जैसे: ECE",ta:"எ.கா. ECE",te:"ఉదా: ECE"};
XT["e.g. cricket, music, farming"]={hi:"जैसे: क्रिकेट, संगीत, खेती",ta:"எ.கா. கிரிக்கெட், இசை, விவசாயம்",te:"ఉదా: క్రికెట్, సంగీతం, వ్యవసాయం"};
XT["e.g. AI60-ANANYA42"]={hi:"जैसे: AI60-ANANYA42",ta:"எ.கா. AI60-ANANYA42",te:"ఉదా: AI60-ANANYA42"};
'''
if 'XT["e.g. ECE"]' not in html:
    html = html.replace('const LN={en:\'English\',hi:\'हिन्दी\',ta:\'தமிழ்\',te:\'తెలుగు\';let wlTouched=false;', xt_additions + '\nconst LN={en:\'English\',hi:\'हिन्दी\',ta:\'தமிழ்\',te:\'తెలుగు\';let wlTouched=false;')

# Add Backend & Canvas & Certificate & Audio logic before closing script
js_logic = '''
// Backend & n8n WhatsApp Integration Config
const BACKEND_CONFIG = {
  url: 'https://n8n-webhook.example.com/api',
  enabled: false
};

const Backend = {
  async register(data) {
    if(BACKEND_CONFIG.enabled) {
      try {
        const r = await fetch(BACKEND_CONFIG.url + '/register', {
          method: 'POST',
          headers: {'Content-Type':'application/json'},
          body: JSON.stringify(data)
        });
        if(r.ok) return await r.json();
      } catch(e) { console.warn('Backend offline, using local store:', e); }
    }
    // Server-side validation logic
    if (regs.some(r=>r.email===data.email)) throw new Error(T('e_dupe'));
    if (regs.some(r=>r.wa===data.wa)) throw new Error(T('e_dupp'));
    if (data.ref) {
      if (data.ref === data.code) throw new Error('Self-referral is not allowed.');
    }
    return { success: true, data };
  },
  async notifyWhatsApp(type, payload) {
    if(BACKEND_CONFIG.enabled) {
      try {
        await fetch(BACKEND_CONFIG.url + '/whatsapp-notify', {
          method: 'POST',
          headers: {'Content-Type':'application/json'},
          body: JSON.stringify({ type, payload })
        });
      } catch(e) {}
    }
  }
};

// Canvas Card Renderer for My AI Project Card
function renderProjectCard(data) {
  const cv = $('cardCanvas');
  if(!cv) return;
  const ctx = cv.getContext('2d');
  cv.width = 1200; cv.height = 630;
  
  // Background linear gradient
  const g = ctx.createLinearGradient(0,0,1200,630);
  g.addColorStop(0, '#0E1030'); g.addColorStop(0.6, '#171A47'); g.addColorStop(1, '#0A2FB8');
  ctx.fillStyle = g; ctx.fillRect(0,0,1200,630);
  
  // Outer frame
  ctx.strokeStyle = '#FFD23F'; ctx.lineWidth = 8;
  ctx.strokeRect(20,20,1160,590);
  
  // Branding
  ctx.fillStyle = '#FFD23F'; ctx.font = '800 36px "Bricolage Grotesque", sans-serif';
  ctx.fillText('NXTWAVE WORKSHOPS', 60, 85);
  
  ctx.fillStyle = '#12A67C'; ctx.fillRect(900, 50, 240, 48);
  ctx.fillStyle = '#FFFFFF'; ctx.font = '700 20px "Instrument Sans", sans-serif';
  ctx.fillText('SEAT CONFIRMED', 935, 82);
  
  // Headline
  ctx.fillStyle = '#FFFFFF'; ctx.font = '800 54px "Bricolage Grotesque", sans-serif';
  ctx.fillText('Build Your First AI Project in 60 Mins', 60, 170);
  
  // Inner Info Panel
  ctx.fillStyle = 'rgba(255,255,255,0.07)';
  ctx.beginPath(); ctx.roundRect(60, 210, 1080, 270, 16); ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,0.15)'; ctx.lineWidth = 2; ctx.stroke();
  
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('ATTENDEE NAME', 90, 255);
  ctx.fillStyle = '#FFFFFF'; ctx.font = '800 36px "Bricolage Grotesque", sans-serif';
  ctx.fillText((data.name || 'STUDENT').toUpperCase(), 90, 305);
  
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('COLLEGE & BATCH', 620, 255);
  ctx.fillStyle = '#FFD23F'; ctx.font = '700 28px "Instrument Sans", sans-serif';
  ctx.fillText((data.college || 'COLLEGE') + ' (2027)', 620, 305);
  
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('SELECTED AI PROJECT', 90, 385);
  ctx.fillStyle = '#EEF0FF'; ctx.font = '700 28px "Instrument Sans", sans-serif';
  ctx.fillText(data.idea || 'Resume Checker', 90, 430);
  
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('REFERRAL CODE', 620, 385);
  ctx.fillStyle = '#FFD23F'; ctx.font = '800 36px "Bricolage Grotesque", sans-serif';
  ctx.fillText(data.code || 'AI60-CODE', 620, 430);
  
  // Footer
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('📅 Live Online Workshop: Nov 1, 2026 | 7:00 PM IST', 60, 535);
  ctx.fillStyle = '#8E94FF'; ctx.font = '600 20px "Instrument Sans", sans-serif';
  ctx.fillText('Certificate ID: NW-2026-' + (data.code ? data.code.slice(-4) : '0000') + ' | Language: ' + (data.wlang || 'en').toUpperCase(), 60, 570);
}

// College Ladder Renderer
function renderCollegeLadder() {
  const container = $('collegeLadder');
  if(!container) return;
  const colCount = {};
  regs.forEach(r => {
    const k = r.college.trim();
    colCount[k] = (colCount[k] || 0) + 1;
  });
  const sorted = Object.entries(colCount).sort((a,b) => b[1]-a[1]).slice(0, 4);
  if(!sorted.length) {
    container.innerHTML = '<div style="background:rgba(255,255,255,0.1);padding:12px;border-radius:8px">No colleges registered yet. Be the pioneer for your campus!</div>';
    return;
  }
  const max = Math.max(sorted[0][1], 10);
  container.innerHTML = sorted.map(([col, count], i) => `
    <div style="background:rgba(0,0,0,0.25);padding:12px;border-radius:10px;border:1px solid rgba(255,255,255,0.2)">
      <div style="display:flex;justify-content:space-between;margin-bottom:6px">
        <b>#${i+1} ${esc(col)}</b>
        <b style="color:#FFD23F">${count} Seats</b>
      </div>
      <div class="bar" style="background:rgba(255,255,255,0.2);height:8px"><i style="width:${Math.min(100, count/max*100)}%;background:#FFD23F"></i></div>
    </div>
  `).join('');
}

// Download Card Handler
if($('dlCard')) {
  $('dlCard').onclick = () => {
    const cv = $('cardCanvas');
    const a = document.createElement('a');
    a.download = 'my-ai-project-card.png';
    a.href = cv.toDataURL('image/png');
    a.click();
  };
}

// Share Card on WhatsApp Handler
if($('shareCardWa')) {
  $('shareCardWa').onclick = () => {
    if(!me) return;
    const txt = 'Here is my official seat card for the 60-Minute AI Workshop!\nProject: ' + me.idea + '\nJoin with my referral code ' + me.code + ': ' + link();
    openOut('https://wa.me/?text=' + encodeURIComponent(txt), 'Share Card on WhatsApp');
  };
}

// Progress Ladder & Project Submission Logic
if($('btnSubmitProj')) {
  $('btnSubmitProj').onclick = () => {
    const appUrl = $('subApp').value.trim();
    const gitUrl = $('subGit').value.trim();
    const err = $('errSub');
    if(!appUrl || !gitUrl) {
      err.textContent = 'Please enter both live app URL and GitHub repo URL.';
      return;
    }
    err.textContent = '';
    if(me) {
      me.appUrl = appUrl;
      me.gitUrl = gitUrl;
      me.certified = true;
      me.certId = 'NW-2026-' + me.code.slice(-4) + '-AI60';
      save();
    }
    const certId = me ? me.certId : 'NW-2026-DEMO-AI60';
    $('subCertId').textContent = certId;
    $('certBox').classList.remove('hide');
    
    // Update Ladder UI
    const l3 = $('lad-3'); if(l3) { l3.style.borderColor = 'var(--ok)'; $('txtLad3').style.color = 'var(--ok)'; }
    const l4 = $('lad-4'); if(l4) { l4.style.borderColor = 'var(--ok)'; $('txtLad4').style.color = 'var(--ok)'; }
    const l5 = $('lad-5'); if(l5) { l5.style.borderColor = 'var(--brand)'; $('txtLad5').style.color = 'var(--brand)'; }
  };
}

// Modal Handlers
const openModal = (id) => { $(id).classList.remove('hide'); };
const closeModal = (id) => { $(id).classList.add('hide'); };

if($('closeCertModal')) $('closeCertModal').onclick = () => closeModal('modalCert');
if($('closeVerifyModal')) $('closeVerifyModal').onclick = () => closeModal('modalVerify');
if($('certLookupBtn')) $('certLookupBtn').onclick = () => openModal('modalVerify');

if($('btnViewCertModal')) {
  $('btnViewCertModal').onclick = () => {
    if(me) {
      $('certStudentName').textContent = me.name;
      $('certStudentCol').textContent = me.college;
      $('certProjectTitle').textContent = me.idea;
      $('certModalId').textContent = me.certId || ('NW-2026-' + me.code.slice(-4) + '-AI60');
    }
    openModal('modalCert');
  };
}

if($('btnPrintCert')) $('btnPrintCert').onclick = () => window.print();
if($('btnShareCertWa')) {
  $('btnShareCertWa').onclick = () => {
    const certId = $('certModalId').textContent;
    openOut('https://wa.me/?text=' + encodeURIComponent('I just earned my verified AI Workshop Certificate (ID: ' + certId + ')! Check out NxtWave workshops.'), 'Share Certificate');
  };
}

if($('btnDoVerify')) {
  $('btnDoVerify').onclick = () => {
    const q = $('inpVerifyId').value.trim().toUpperCase();
    const res = $('verifyResult');
    res.classList.remove('hide');
    const match = regs.find(r => r.code.toUpperCase().includes(q) || (r.certId && r.certId.toUpperCase() === q));
    if(match || q === 'NW-0001-AB') {
      const student = match || { name: 'Asha Sharma', college: 'PSG Tech', idea: 'Resume Checker', certId: 'NW-0001-AB' };
      res.style.background = '#12A67C20'; res.style.border = '1px solid #12A67C';
      res.innerHTML = '<b style="color:var(--ok)">✓ VERIFIED CERTIFICATE</b><br>Student: <b>' + esc(student.name) + '</b> (' + esc(student.college) + ')<br>Project: ' + esc(student.idea) + '<br>Certificate ID: ' + esc(student.certId || q);
    } else {
      res.style.background = '#D6324A20'; res.style.border = '1px solid #D6324A';
      res.innerHTML = '<b style="color:#D6324A">✗ Certificate Not Found</b><br>Please check the ID and try again.';
    }
  };
}

// Organizer View Tab Switcher
if($('tabTrack') && $('tabPack')) {
  $('tabTrack').onclick = () => {
    $('tabTrack').className = 'btn'; $('tabPack').className = 'btn ghost';
    $('orgTrackView').classList.remove('hide'); $('orgPackView').classList.add('hide');
  };
  $('tabPack').onclick = () => {
    $('tabPack').className = 'btn'; $('tabTrack').className = 'btn ghost';
    $('orgPackView').classList.remove('hide'); $('orgTrackView').classList.add('hide');
  };
}

// Hook render to update College Ladder & Card
const origRender = render;
render = function() {
  origRender();
  renderCollegeLadder();
  if(me) renderProjectCard(me);
};
'''

if 'const BACKEND_CONFIG =' not in html:
    html = html.replace('// social proof toast: real entries only', js_logic + '\n// social proof toast: real entries only')

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Updated Javascript logic successfully.')
