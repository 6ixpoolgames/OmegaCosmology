import {readFileSync,writeFileSync} from 'node:fs';
const read=f=>readFileSync(new URL(f,import.meta.url),'utf8');
const engine=['audit.mjs','migration.mjs','examples.mjs','browser.js'].map(f=>
  read(f).replace(/^import .*?;$/gm,'').replace(/^export /gm,'')).join('\n');
const script='(function(){\n"use strict";\nconst pilotCSV='+JSON.stringify(read('examples/pilot.csv'))+';\n'+engine+'\n})();';
if(/<\/script/i.test(script))throw Error('Unexpected closing tag');
new Function(script);
writeFileSync(new URL('Access-Lab.html',import.meta.url),read('layout.html').replace('/*ENGINE*/',()=>script));
console.log('Built Access-Lab.html');
