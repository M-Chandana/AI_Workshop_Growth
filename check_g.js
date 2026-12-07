const fs = require('fs');
const html = fs.readFileSync('ai-workshop-v2.html', 'utf8');
['gGo','gBranch','gInt','gOut'].forEach(id => {
  console.log(id + ': ' + html.includes('id="' + id + '"'));
});
