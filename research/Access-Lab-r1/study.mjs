import assert from 'node:assert/strict';
const pct=x=>Number((x*100).toFixed(4));

// Exact rational witness. A solution rate equals j/8. Each list of integer
// weights gives its population distribution. B has constant rate 4/8.
const low=[0,1,0,0,7,0,0,1,0], high=[1,0,0,14,0,14,0,0,1];
const total=w=>w.reduce((s,v)=>s+v,0);
const moment=(w,r,s)=>total(w.map((v,j)=>v*j**r*(8-j)**s));
for(let m=0;m<=5;m++) for(let r=0;r<=m;r++)
  assert.equal(moment(low,r,m-r)*total(high),moment(high,r,m-r)*total(low));
assert.notEqual(moment(low,6,0)*total(high),moment(high,6,0)*total(low));
const oracle=w=>total(w.map((v,j)=>v*Math.max(0,j-4)))/(8*total(w));
assert.equal(oracle(low),1/24);
assert.equal(oracle(high),3/40);
console.log('Up to five attempts: all ordered binary record probabilities match.');
console.log('Six successes distinguish the laws. Oracle loss in percentage points:',pct(oracle(low)),pct(oracle(high)));
