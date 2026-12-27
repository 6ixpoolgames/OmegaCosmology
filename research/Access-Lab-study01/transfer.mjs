import {readFileSync,writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {rand,observations,evaluate,bootstrap,validatePolicy} from './methods.mjs';
import {point} from '../Access-Lab-v0.1/audit.mjs';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
const rng=rand(90210), all=JSON.parse(readFileSync('counts.json')),out=[];
function split(p){
 const G=new Set(p.rows.map(r=>r[1])).size;
 while(true){
  const rows=[...p.rows];
  for(let i=rows.length-1;i>0;i--){
   const j=Math.floor(rng()*(1+i));
   [rows[i],rows[j]]=[rows[j],rows[i]];
  }
  const halves=[rows.slice(0,rows.length/2),rows.slice(rows.length/2)];
  if(halves.every(h=>new Set(h.map(r=>r[1])).size===G))return halves.map(rows=>({...p,rows}));
 }
}
for(const [panel,p] of Object.entries(all)){
 for(let s=1;s<=12;s++){
  const [a,b]=split(p);
  for(const [i,j] of p.pairs){
   const train=observations(a,i,j),test=observations(b,i,j);
   const bs=bootstrap([...Map.groupBy(train,r=>r.z).values()],train.length,638521+out.length);
   const [r]=evaluate(train,p.n,[2],bs.policy);
   out.push({panel,split:s,current:p.models[i],candidate:p.models[j],...r.verdict,estimate_pp:r.loss*100,
    holdout_max_pp:point(test).loss*100,holdout_frozen_pp:validatePolicy(r.selected,test)*100});
  }
 }
 console.log(panel,out.length);
}
const rows=[Object.keys(out[0]).join(','),...out.map(row=>Object.values(row).join(','))];
writeFileSync('transfer.csv',rows.join('\n')+'\n');

