const fs = require('fs');
const html = fs.readFileSync('ai-workshop-v2.html', 'utf8');
const targets = [
  'wlang', 'lang', 'idea', 'ref', 'go', 'err', 'formPanel', 'donePanel',
  'name', 'email', 'wa', 'college', 'year', 'btnViewCertModal', 'modalVerify',
  'modalCert2', 'inpVerifyId2', 'verifyResult2', 'certLookupBtn'
];
targets.forEach(id => {
  const reg = new RegExp('id=["\']' + id + '["\']');
  console.log(id.padEnd(20) + ': ' + (reg.test(html) ? 'EXISTS' : '!!! MISSING !!!'));
});
