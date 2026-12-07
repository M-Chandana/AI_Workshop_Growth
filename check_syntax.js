const fs = require('fs');
const html = fs.readFileSync('ai-workshop-v2.html','utf8');
const re = /<script>([\s\S]*?)<\/script>/g;
let m, i=0;
while((m=re.exec(html))!==null){
  i++;
  try{
    new Function(m[1]);
    console.log('Script block '+i+': OK ('+m[1].split('\n').length+' lines)');
  }catch(e){
    const lines = m[1].split('\n');
    const errLine = e.stack ? e.stack.match(/<anonymous>:(\d+)/) : null;
    const lineNum = errLine ? parseInt(errLine[1]) : 0;
    console.log('Script block '+i+': SYNTAX ERROR at line '+lineNum+' - '+e.message);
    if(lineNum > 0){
      for(let l=Math.max(0,lineNum-3);l<Math.min(lines.length,lineNum+2);l++){
        console.log('  L'+(l+1)+': '+lines[l]);
      }
    }
  }
}
