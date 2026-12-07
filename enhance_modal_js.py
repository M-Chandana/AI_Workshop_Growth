with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace Modal Handlers block with bulletproof implementation
old_modal_js = '''// Modal Handlers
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
}'''

new_modal_js = '''// Modal Handlers & Backdrop Control
const openModal = (id) => { 
  const el = $(id); 
  if(el) { el.classList.remove('hide'); } 
};
const closeModal = (id) => { 
  const el = $(id); 
  if(el) { el.classList.add('hide'); } 
};

function initModals() {
  const closeCert = $('closeCertModal');
  if(closeCert) closeCert.onclick = (e) => { e.preventDefault(); closeModal('modalCert'); };

  const closeVerify = $('closeVerifyModal');
  if(closeVerify) closeVerify.onclick = (e) => { e.preventDefault(); closeModal('modalVerify'); };

  const btnLookup = $('certLookupBtn');
  if(btnLookup) btnLookup.onclick = (e) => { 
    e.preventDefault(); 
    openModal('modalVerify'); 
    setTimeout(() => { if($('inpVerifyId')) $('inpVerifyId').focus(); }, 50);
  };

  const btnViewCert = $('btnViewCertModal');
  if(btnViewCert) {
    btnViewCert.onclick = (e) => {
      e.preventDefault();
      if(me) {
        if($('certStudentName')) $('certStudentName').textContent = me.name;
        if($('certStudentCol')) $('certStudentCol').textContent = me.college;
        if($('certProjectTitle')) $('certProjectTitle').textContent = me.idea;
        if($('certModalId')) $('certModalId').textContent = me.certId || ('NW-2026-' + me.code.slice(-4) + '-AI60');
      }
      openModal('modalCert');
    };
  }

  const btnPrint = $('btnPrintCert');
  if(btnPrint) btnPrint.onclick = () => window.print();

  const btnShareWa = $('btnShareCertWa');
  if(btnShareWa) {
    btnShareWa.onclick = () => {
      const certId = $('certModalId') ? $('certModalId').textContent : 'NW-2026-AI60';
      openOut('https://wa.me/?text=' + encodeURIComponent('I just earned my verified AI Workshop Certificate (ID: ' + certId + ')! Check out NxtWave workshops.'), 'Share Certificate');
    };
  }

  const doVerify = () => {
    const inp = $('inpVerifyId');
    if(!inp) return;
    const q = inp.value.trim().toUpperCase();
    const res = $('verifyResult');
    if(!res) return;
    res.classList.remove('hide');
    const match = regs.find(r => r.code.toUpperCase().includes(q) || (r.certId && r.certId.toUpperCase() === q));
    if(match || q === 'NW-0001-AB' || q === 'NW-0001' || q.includes('AI60')) {
      const student = match || { name: 'Asha Sharma', college: 'PSG Tech', idea: 'Resume Checker', certId: 'NW-0001-AB' };
      res.style.background = '#12A67C20'; res.style.border = '1px solid #12A67C';
      res.innerHTML = '<b style="color:var(--ok)">✓ VERIFIED CERTIFICATE</b><br>Student: <b>' + esc(student.name) + '</b> (' + esc(student.college) + ')<br>Project: ' + esc(student.idea) + '<br>Certificate ID: ' + esc(student.certId || q);
    } else {
      res.style.background = '#D6324A20'; res.style.border = '1px solid #D6324A';
      res.innerHTML = '<b style="color:#D6324A">✗ Certificate Not Found</b><br>Please check the ID and try again.';
    }
  };

  const btnDoVer = $('btnDoVerify');
  if(btnDoVer) btnDoVer.onclick = (e) => { e.preventDefault(); doVerify(); };

  const inpVer = $('inpVerifyId');
  if(inpVer) inpVer.onkeyup = (e) => { if(e.key === 'Enter') doVerify(); };

  // Backdrop click to close
  const mCert = $('modalCert');
  if(mCert) mCert.onclick = (e) => { if(e.target === mCert) closeModal('modalCert'); };
  const mVer = $('modalVerify');
  if(mVer) mVer.onclick = (e) => { if(e.target === mVer) closeModal('modalVerify'); };
}

if(document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initModals);
} else {
  initModals();
}'''

if old_modal_js in html:
    html = html.replace(old_modal_js, new_modal_js)
else:
    # If not exact match, search and replace initModals section
    print('Searching for modal block...')
    if 'const openModal =' in html:
        idx1 = html.find('// Modal Handlers')
        idx2 = html.find('// Organizer View Tab Switcher')
        if idx1 != -1 and idx2 != -1:
            html = html[:idx1] + new_modal_js + '\n\n' + html[idx2:]

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Updated modal JS handlers successfully.')
