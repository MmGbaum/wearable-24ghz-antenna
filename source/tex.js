const katex=require('/tmp/kx/node_modules/katex');
const input=JSON.parse(require('fs').readFileSync(0,'utf8'));
process.stdout.write(JSON.stringify(input.map(s=>katex.renderToString(s,{displayMode:true,throwOnError:true,output:'html'}))));
