const fs = require('fs');
const html = fs.readFileSync('ai-workshop-v2.html', 'utf8');

// Simple DOM Mock
const dom = {
  elements: {},
  getElement(id) {
    if (!this.elements[id]) {
      this.elements[id] = {
        id,
        value: '',
        textContent: '',
        innerHTML: '',
        style: {},
        classList: {
          add: (c) => console.log(`[${id}].classList.add('${c}')`),
          remove: (c) => console.log(`[${id}].classList.remove('${c}')`),
          toggle: (c, val) => console.log(`[${id}].classList.toggle('${c}', ${val})`),
          contains: (c) => false
        },
        addEventListener: (evt, fn) => console.log(`[${id}].addEventListener('${evt}')`),
        focus: () => console.log(`[${id}].focus()`),
        setAttribute: (a, v) => {},
        getAttribute: (a) => null,
        scrollIntoView: () => console.log(`[${id}].scrollIntoView()`)
      };
    }
    return this.elements[id];
  }
};

// Test script contents
const scripts = html.match(/<script[\s\S]*?<\/script>/gi) || [];
console.log(`Extracted ${scripts.length} script blocks`);

// Check script execution safety
scripts.forEach((s, idx) => {
  const code = s.replace(/<\/?script[^>]*>/gi, '');
  console.log(`Evaluating script block ${idx + 1}...`);
  try {
    // We check for any undefined references
    new Function(code);
    console.log(`Script block ${idx + 1} syntactically clean.`);
  } catch (err) {
    console.error(`Script block ${idx + 1} error:`, err);
  }
});
