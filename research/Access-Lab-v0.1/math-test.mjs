import {coverage,logFloor,logHarm,point,upper} from './audit.mjs';
import assert from 'node:assert/strict';
const near=(a,b)=>assert(Math.abs(a-b)<2e-9);
assert.throws(()=>upper([]));
assert.throws(()=>upper([{z:'x',diff:[NaN]}]));
assert.throws(()=>coverage([{trials:2,hits:1}],[3]));
near(coverage([{trials:4,hits:1},{trials:4,hits:2}],[2,1]),.75);
const zero=Array.from({length:299},()=>({z:'all',diff:[0]}));
near(upper(zero,.05,[1]),1-.05**(1/299));
assert(upper(zero,.05,[1])<.01);
assert(upper(zero.slice(1),.05,[1])>.01);
const both=[{z:'x',diff:[.5,0]},{z:'y',diff:[-.5,0]}];
near(point(both).loss,.25);
near(point(both.map(r=>({...r,z:'all'}))).loss,0);
near(logHarm(both,0,[.5]),0);
near(logHarm([...both,...both],0,[.5]),Math.log(1.25));
assert(logHarm(Array.from({length:200},()=>both[0]),.02)>Math.log(40));
// Check a factorized calculation against direct enumeration of all 9 policies.
for(let trial=0;trial<100;trial++) {
  const rows=Array.from({length:6},(_,i)=>({z:i%2?'B':'A',
    diff:[((i*5+trial)%7-3)/3, ((i*7+trial*2)%9-4)/4]}));
  rows.push(rows[0]);
  let best=-Infinity;
  for(const t of [.2,.7,1]) {
    const d=.28;
    let smallest=Infinity;
    for(const a of [-1,0,1]) for(const b of [-1,0,1]) {
      const diffs=rows.map(r=>r.diff[r.z==='A'?a:b]??0);
      best=Math.max(best,diffs.reduce((s,x)=>s+x,0)/rows.length);
      smallest=Math.min(smallest,diffs.reduce((s,x)=>s*(1+t*(d-x)/(1-d)),1));
    }
    near(Math.exp(logFloor(rows,[t])(d)),smallest);
  }
  near(point(rows).loss,best);
}
// Exact enumeration for a positive mean at the boundary. For each policy
// the average gain is at most 0.25. Examine every prefix out to 10 tasks.
let early=0;
function walk(rows,weight) {
  if (rows.length && logFloor(rows)(.25)>=Math.log(20)) {early+=weight;return;}
  if(rows.length===10) return;
  walk([...rows,{z:'all',diff:[1,-1]}],weight*.625);
  walk([...rows,{z:'all',diff:[-1,1]}],weight*.375);
}
walk([],1);
assert(early<=.05+1e-12);
console.log('Passed factorization, known controls, inversion, and small sequential checks.');
