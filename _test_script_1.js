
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
