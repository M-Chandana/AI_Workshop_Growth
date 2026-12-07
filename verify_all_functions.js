const fs = require('fs');
const html = fs.readFileSync('ai-workshop-v2.html', 'utf8');

const s1 = html.match(/<script[\s\S]*?<\/script>/gi)[0].replace(/<\/?script[^>]*>/gi, '');
const s2 = html.match(/<script[\s\S]*?<\/script>/gi)[1].replace(/<\/?script[^>]*>/gi, '');

const elementsMap = {};
function getElem(id) {
  if (!elementsMap[id]) {
    elementsMap[id] = {
      id,
      value: id==='year'?'2027':(id==='wa'?'9876543210':(id==='name'?'Asha Sharma':(id==='email'?'asha@example.com':(id==='college'?'PSG Tech':(id==='wlang'?'en':''))))),
      textContent: '', innerHTML: '', style: {},
      classList: { add(){}, remove(){}, toggle(){}, contains(){return false;} },
      addEventListener(){}, focus(){}, scrollIntoView(){}, appendChild(){},
      getContext: () => ({
        createLinearGradient: () => ({ addColorStop(){} }),
        fillRect(){}, strokeRect(){}, fillText(){}, beginPath(){}, fill(){}, stroke(){}, rect(){}
      })
    };
  }
  return elementsMap[id];
}

const globalStubs = `
var setTimeout = (fn) => fn();
var setInterval = (fn) => {};
var clearTimeout = () => {};
var clearInterval = () => {};
var MutationObserver = function() { return { observe(){}, disconnect(){} }; };
var NodeFilter = { SHOW_TEXT: 4 };
var window = { location: { reload(){}, search: '', href: '' }, _me: null, open(){} };
var location = window.location;
var document = {
  documentElement: { lang: 'en' },
  getElementById: getElem,
  createElement: (tag) => ({ style: {}, setAttribute(){}, appendChild(){} }),
  querySelector: () => null,
  querySelectorAll: () => [],
  createTreeWalker: () => ({ nextNode: () => null })
};
var localStorage = { getItem(){ return '[]'; }, setItem(){} };
var navigator = { clipboard: { writeText: async ()=>{} } };
`;

try {
  const fullCode = globalStubs + '\n' + s1 + '\n' + s2;
  eval(fullCode);
  console.log('Successfully executed script stubs without throwing at initialization!');
  
  // Test calling $('go').onclick()
  console.log("Testing go button onclick...");
  const goBtn = getElem('go');
  if (typeof goBtn.onclick === 'function') {
    goBtn.onclick();
    console.log("go button onclick executed successfully! Done panel classList:", getElem('donePanel').classList);
  } else {
    console.error("go button onclick is NOT set!");
  }

  // Test doVerify
  console.log("Testing doVerify()...");
  if (typeof doVerify === 'function') {
    getElem('inpVerifyId2').value = 'NW-0001-AB';
    doVerify();
    console.log("doVerify() executed successfully! Result:", getElem('verifyResult2').innerHTML);
  }

  // Test openVerifyModal & openCertModal
  console.log("Testing openVerifyModal()...");
  openVerifyModal();
  console.log("modalVerify display:", getElem('modalVerify').style.display);
  closeVerifyModal();
  console.log("modalVerify display after close:", getElem('modalVerify').style.display);

  console.log("Testing openCertModal()...");
  openCertModal('Test Student', 'Test College', 'Test AI Project', 'NW-1234-56');
  console.log("modalCert2 display:", getElem('modalCert2').style.display);
  closeCertModal();
  console.log("modalCert2 display after close:", getElem('modalCert2').style.display);

} catch (err) {
  console.error('Execution Error:', err);
}
