with open('ai-workshop-v2.html','r',encoding='utf-8') as f:
    html = f.read()

# ── 1. Fix .hide CSS – use display:none with !important (already done but confirm)
html = html.replace(
    '.hide{display:none !important}',
    '.hide{display:none !important}'
)

# ── 2. Remove the duplicate / broken modal HTML that sits AFTER </script>
# (the ones inserted by fix_modals.py that still have inline display:flex)
OLD_MODAL_BLOCK_START = '\n<!-- CERTIFICATE VIEW MODAL -->'
OLD_MODAL_BLOCK_END   = '</div>\n\n</body>\n</html>'
idx_start = html.rfind(OLD_MODAL_BLOCK_START)
idx_end   = html.rfind('</body>')
if idx_start != -1 and idx_start > 80000:
    html = html[:idx_start] + '\n</body>\n</html>'

# ── 3. Remove any existing modal HTML that was placed before <script>
# (the one from fix_modals.py that also has inline display:flex conflicts)
MOD_MARKER_START = '\n<!-- CERTIFICATE VIEW MODAL -->\n<div id="modalCert"'
MOD_MARKER_END_SEARCH = '<script>'
idx_m = html.find(MOD_MARKER_START)
idx_s = html.find('<script>')
if idx_m != -1 and idx_s != -1 and idx_m < idx_s:
    html = html[:idx_m] + '\n' + html[idx_s:]

# ── 4. Inject clean modal HTML right before </body>
CLEAN_MODALS = '''
<!-- ── VERIFY CERTIFICATE MODAL ── -->
<div id="modalVerify" style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.7);z-index:200;align-items:center;justify-content:center;padding:16px">
  <div style="background:var(--card);border-radius:16px;max-width:460px;width:100%;padding:28px;position:relative;box-shadow:0 12px 40px rgba(0,0,0,.4)">
    <button onclick="closeVerifyModal()" style="position:absolute;top:12px;right:16px;background:none;border:none;font-size:28px;cursor:pointer;color:var(--ink);line-height:1" aria-label="Close">&times;</button>
    <h2 style="font-size:22px;margin:0 0 8px">Verify Certificate</h2>
    <p style="font-size:14px;color:var(--mute);margin:0 0 16px">Enter a Certificate ID (e.g. <b>NW-0001-AB</b>) to confirm it is authentic.</p>
    <label for="inpVerifyId2" style="font-size:14px;font-weight:600;display:block;margin-bottom:6px">Certificate ID</label>
    <input id="inpVerifyId2" placeholder="e.g. NW-0001-AB"
      style="width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);font:inherit;box-sizing:border-box"
      onkeyup="if(event.key==='Enter')doVerify()">
    <button onclick="doVerify()"
      style="width:100%;margin-top:12px;padding:13px;background:var(--ok);color:#fff;border:none;border-radius:10px;font:700 16px inherit;cursor:pointer">
      Verify Now
    </button>
    <div id="verifyResult2" style="display:none;margin-top:14px;padding:12px;border-radius:10px;font-size:14px"></div>
  </div>
</div>

<!-- ── VIEW CERTIFICATE MODAL ── -->
<div id="modalCert2" style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.7);z-index:200;align-items:center;justify-content:center;padding:16px">
  <div style="background:var(--card);border-radius:16px;max-width:680px;width:100%;padding:28px;position:relative;border:3px solid var(--hot);box-shadow:0 12px 40px rgba(0,0,0,.4)">
    <button onclick="closeCertModal()" style="position:absolute;top:12px;right:16px;background:none;border:none;font-size:28px;cursor:pointer;color:var(--ink);line-height:1" aria-label="Close">&times;</button>
    <div style="text-align:center;padding:20px;border:4px double var(--brand);border-radius:12px;background:var(--bg)">
      <div style="font-family:'Bricolage Grotesque',sans-serif;font-size:20px;color:var(--brand);letter-spacing:1px;margin-bottom:4px">NXTWAVE WORKSHOPS</div>
      <h2 style="font-size:28px;margin:8px 0 4px;color:var(--ink)">Certificate of Completion</h2>
      <p style="font-size:13px;color:var(--mute);margin:0">This is to certify that</p>
      <h3 id="cert2Name" style="font-size:26px;margin:10px 0 4px;color:var(--brand)">—</h3>
      <p style="font-size:13px;color:var(--mute);margin:0">from <b id="cert2Col">—</b> has successfully built and deployed</p>
      <h4 id="cert2Project" style="font-size:18px;margin:8px 0;color:var(--ok)">—</h4>
      <p style="font-size:13px;margin-top:10px">in the live AI Workshop on <b>1 Nov 2026</b>.</p>
      <div style="display:flex;justify-content:space-between;margin-top:18px;border-top:1px solid var(--line);padding-top:10px;font-size:12px">
        <span>ID: <b id="cert2Id" style="font-family:monospace">—</b></span>
        <span style="color:var(--ok);font-weight:700">VALID &amp; AUTHENTIC</span>
      </div>
    </div>
    <div style="display:flex;gap:10px;margin-top:14px">
      <button onclick="window.print()" style="flex:1;padding:11px;background:var(--ok);color:#fff;border:none;border-radius:10px;font:700 14px inherit;cursor:pointer">Print / Save as PDF</button>
      <button onclick="shareMycert()" style="flex:1;padding:11px;background:transparent;color:var(--ink);border:1px solid var(--line);border-radius:10px;font:600 14px inherit;cursor:pointer">Share on WhatsApp</button>
    </div>
  </div>
</div>

<script>
// ── Modal helpers (global so onclick= attributes work) ──
function openVerifyModal(){
  var m=document.getElementById('modalVerify');
  m.style.display='flex';
  setTimeout(function(){document.getElementById('inpVerifyId2').focus();},60);
}
function closeVerifyModal(){document.getElementById('modalVerify').style.display='none';}
function openCertModal(name,college,project,id){
  document.getElementById('cert2Name').textContent=name||'—';
  document.getElementById('cert2Col').textContent=college||'—';
  document.getElementById('cert2Project').textContent=project||'—';
  document.getElementById('cert2Id').textContent=id||'—';
  document.getElementById('modalCert2').style.display='flex';
}
function closeCertModal(){document.getElementById('modalCert2').style.display='none';}
function shareMycert(){
  var id=document.getElementById('cert2Id').textContent;
  window.open('https://wa.me/?text='+encodeURIComponent('I earned my verified NxtWave AI Workshop Certificate! ID: '+id),'_blank');
}
function doVerify(){
  var inp=document.getElementById('inpVerifyId2');
  var res=document.getElementById('verifyResult2');
  if(!inp||!res)return;
  var q=(inp.value||'').trim().toUpperCase();
  if(!q){inp.focus();return;}
  res.style.display='block';
  // Check against real registrations stored in localStorage
  var regsRaw=[];try{regsRaw=JSON.parse(localStorage.getItem('nw2')||'[]');}catch(e){}
  var match=regsRaw.find(function(r){
    return (r.certId&&r.certId.toUpperCase()===q)||(r.code&&r.code.toUpperCase()===q);
  });
  // Demo certificate always verifies
  if(!match && q==='NW-0001-AB'){
    match={name:'Asha Sharma',college:'PSG Tech',idea:'Resume Checker',certId:'NW-0001-AB'};
  }
  if(match){
    res.style.background='#12A67C18';res.style.border='1px solid #12A67C';
    res.innerHTML='<b style="color:#12A67C">&#10003; VERIFIED</b><br>'
      +'Student: <b>'+match.name+'</b> ('+match.college+')<br>'
      +'Project: '+match.idea+'<br>'
      +'Certificate ID: <code>'+((match.certId)||q)+'</code>';
  } else {
    res.style.background='#D6324A18';res.style.border='1px solid #D6324A';
    res.innerHTML='<b style="color:#D6324A">&#10007; Not found.</b> Check the ID and try again.';
  }
}
// Backdrop click to close
document.getElementById('modalVerify').addEventListener('click',function(e){if(e.target===this)closeVerifyModal();});
document.getElementById('modalCert2').addEventListener('click',function(e){if(e.target===this)closeCertModal();});

// Wire Verify Certificate button in navbar
var btnLookup=document.getElementById('certLookupBtn');
if(btnLookup)btnLookup.onclick=function(e){e.preventDefault();openVerifyModal();};

// Wire "View & Print Certificate" button in done panel
var btnViewCert=document.getElementById('btnViewCertModal');
if(btnViewCert){
  btnViewCert.onclick=function(){
    var me=null;try{var r=JSON.parse(localStorage.getItem('nw2')||'[]');if(r.length)me=r[r.length-1];}catch(e){}
    // If the page-level 'me' variable exists use it
    if(typeof window._me!=='undefined'&&window._me)me=window._me;
    if(me){
      openCertModal(me.name,me.college,me.idea,me.certId||('NW-'+String(r&&r.length||1).padStart(4,'0')+'-AI60'));
    } else {
      openCertModal('Your Name','Your College','Your AI Project','NW-0001-AB');
    }
  };
}
</script>
'''

# Insert before </body>
html = html.replace('\n</body>\n</html>', CLEAN_MODALS + '\n</body>\n</html>')

with open('ai-workshop-v2.html','w',encoding='utf-8') as f:
    f.write(html)

print('Done. Clean modals injected.')
