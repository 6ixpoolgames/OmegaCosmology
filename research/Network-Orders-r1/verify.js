// Run with node verify.js. No dependencies. Logarithms in bits.
"use strict";
const assert = require("node:assert/strict");
const log = Math.log2;
const sum = v => v.reduce((a,b)=>a+b,0);
const range = n => Array.from({length:n},(_,i)=>i);
const entropy = (p,q=1) => q===1 ? -sum(p.map(x=>x?x*log(x):0)) : log(sum(p.map(x=>x**q)))/(1-q);
const near = (a,b,e=1e-9) => assert.ok(Math.abs(a-b)<e, "Different "+a+" vs "+b);
const ones = n => n===0 ? 0 : 1+ones(n&(n-1));
const bit = (n,k)=> (n>>k)&1;
const subsets = (n,k)=>range(1<<n).filter(i=>ones(i)===k);
const tilt=(p,q)=>p.map(x=>x**q/sum(p.map(y=>y**q)));
const product=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const KL=(v,p)=>sum(v.map((x,i)=>x?x*log(x/p[i]):0));

// Sets of correctly guessed inputs can be chosen arbitrarily up to line size.
// Optimising increasing functions only requires checking sets of maximal size.
function sets(n,k,l) {
  let both=0, either=0, joint=false;
  const A=subsets(n,k), B=subsets(n,l);
  for (const a of A) for (const b of B) {
    const together=ones(a&b), one=ones(a|b);
    both=Math.max(both,together);
    either=Math.max(either,one);
    if(together===Math.min(k,l)&&one===Math.min(n,k+l)) joint=true;
  }
  return {both,either,joint,count:A.length*B.length};
}
assert.deepEqual(sets(4,2,2),{both:2,either:4,joint:false,count:36});
console.log("Four-label exception. No common optimum among all 36 maximal set pairs.");
const concentration=sets(16,8,2), distribution=sets(16,4,4);
assert.deepEqual([concentration.either,concentration.both,distribution.either,distribution.both],[10,2,8,4]);
console.log("Sixteen-label code pairs checked = "+(concentration.count+distribution.count));
const orders=[0.01,0.25,0.5,2/3,0.9,1,1.1,1.5,2,4,10];
for (const event of ["either","both"]) {
  const nums = [concentration[event],distribution[event]];
  const laws = nums.map(k=>range(16).flatMap(i=>i<k?Array(256).fill(1/4096):[1/16]));
  for (const q of orders) {
    const values=laws.map(p=>entropy(p,q));
    for(const i of [0,1]) {
      const f=nums[i]/16;
      near(values[i],4+(q===1?8*f:log(1-f+f*2**(8*(1-q)))/(1-q)));
    }
    assert.equal(values[0]>values[1],event==="either");
  }
  console.log(event+" success counts = "+nums.join(", ")+" of 16. Whole Shannon bits = "+laws.map(p=>entropy(p)).join(", "));
}
console.log("Reversal checked directly at "+orders.length+" orders.");

// Verification of the cutoff with exact finite success fractions and stable logs.
const logAdd=(a,b)=>Math.max(a,b)+log(1+2**(-Math.abs(a-b)));
const n=3000;
function rareGain(event,wide,q) {
  const l=wide?-3*n:-2*n, h=wide?-n:-2*n;
  const lf=event==="both"?l:logAdd(l,h);
  const inactive=Math.log1p(-(2**lf))/Math.LN2;
  return logAdd(inactive,lf+8*n*(1-q))/(n*(1-q));
}
for(const event of ["either","both"]) {
  const E=event==="either"?[1,2]:[3,2];
  for(const q of [0.5,0.625,2/3,0.75,0.875,0.9]) {
    const vals = [true,false].map(wide=>rareGain(event,wide,q));
    for (const i of [0,1]) near(vals[i],Math.max(0,8-E[i]/(1-q)),2.01/(n*(1-q)));
    if(q===2/3) console.log("Order 2/3, "+event+", n=3000. Extra bits per repetition = "+vals.map(x=>x.toFixed(6)).join(", "));
  }
}

// Opposite side information. Exhaustive per-line maps and guesses using the other label.
// An optimum has two distinct guessed inputs per other label whenever both symbols are used.
let optimum=0, tested=0;
const matchMasks=new Set();
for (let f=1;f<15;f++) {
  const g=[];
  for(const i of range(4)) for(const j of range(4)) if(!bit(f,i)&&bit(f,j)) g.push((1<<i)|(1<<j));
  for (const a of g) for(const b of g) for(const c of g) for(const d of g)
    matchMasks.add(a|(b<<4)|(c<<8)|(d<<12));
}
function transpose(mask){
  let out=0;
  for(const i of range(16)) out|=bit(mask,i)<<((i%4)*4+(i>>2));
  return out;
}
const right=Array.from(matchMasks,transpose);
for (const a of matchMasks) for (const b of right) {
  optimum=Math.max(optimum,ones(a&b));
  tested++;
}
assert.equal(optimum,8);
console.log("Opposite side information. "+tested+" distinct pairs of maximal success masks, joint optimum = "+optimum+"/16.");

// One four-valued source, four binary relays, one receiver for every two relays.
// A receiver can recover no more than that relay pair. Relays can forward both
// original shares so enumeration of assignments of the four source words suffices.
const pairs=subsets(4,2);
let best=0;
for(const code of range(1<<16)){
  const words=range(4).map(i=>(code>>(4*i))&15);
  for(let s=1;s<16;s++) {
    if(ones(s)<=best) continue;
    const selected=words.filter((_,i)=>bit(s,i));
    if(pairs.every(mask=>new Set(selected.map(w=>w&mask)).size===selected.length)) best=selected.length;
  }
}
assert.equal(best,2);
// With source in W, the 10 other vertices are the 4 relays and 6 receivers.
let K=0,minCapacity=Infinity;
for(const w of range(1024)){
  if((w>>4)===63) continue;
  let capacity=4-ones(w&15);
  for(const [j,pair] of pairs.entries()) if(!bit(w,4+j)) capacity+=ones(w&pair);
  K++;
  minCapacity=Math.min(minCapacity,capacity);
}
assert.equal(minCapacity,2);
assert.ok(1/(1+K)<=best/4);
console.log("Four binary relays. "+K+" cuts, min cut "+minCapacity+" bits. Packing bound 1. Actual joint success "+best+"/4 over 65536 codes.");
const transform = b=>(b>>1)|((bit(b,0)^bit(b,1))<<1);
const shares=range(16).map(x=>{
  const a=x&3, b=x>>2;
  return [a,b,a^b,a^transform(b)];
});
for(const mask of pairs){
  const keys=shares.map(row=>row.filter((_,i)=>bit(mask,i)).join(","));
  assert.equal(new Set(keys).size,16);
}
console.log("Two records processed together. All six receiver pairs recover all 16 labels.");

// Single active partial bottleneck. The law from the saddle equations
// beats all the trial laws of a finite simplex grid.
const base=[0.8,0.2], marginal=tilt(base,2), p=product(base,base);
const v=product(marginal,base), R=entropy(marginal);
function objective(r){
  const joint=entropy(r);
  const hA=entropy([r[0]+r[1],r[2]+r[3]]);
  const hB=entropy([r[0]+r[2],r[1]+r[3]]);
  return KL(r,p)+Math.max(0,joint-hB-R,joint-hA-1,joint-R-1);
}
const exact=objective(v);
near(exact,KL(marginal,base));
assert.ok(Math.abs(v[1]-v[2])>0.1);
let grid=0,gridBest=Infinity;
const d=85;
for(let a=0;a<=d;a++)for(let b=0;b<=d-a;b++)for(let c=0;c<=d-a-b;c++) {
  const val=objective([a,b,c,d-a-b-c].map(x=>x/d));
  gridBest=Math.min(gridBest,val);
  grid++;
}
near(gridBest,exact);
console.log("Partial bottleneck. "+grid+" trial laws. Minimum "+exact.toFixed(9)+" at "+v.map(x=>x.toFixed(6)).join(", "));

// Proper coalitions of the GHZ input have no cross term because on the omitted
// sites the two computational basis strings differ. Compute pointer masses
// from amplitudes and test all proper marginal laws independently.
let coalitions=0;
for(let k=2;k<=10;k++){
  const N=2**k;
  const laws=[0,Math.PI/2].map(phi=>range(N).map(x=>{
    const sign=ones(x)%2?-1:1;
    return ((1+sign*Math.cos(phi))**2+Math.sin(phi)**2)/(2*N);
  }));
  for(const q of orders) for(const i of [0,1]) near(entropy(laws[i],q),k-1+i);
  for(let mask=0;mask<N-1;mask++){
    const a=new Float64Array(N),b=new Float64Array(N);
    for(let x=0;x<N;x++){
      a[x&mask]+=laws[0][x];
      b[x&mask]+=laws[1][x];
    }
    for(let j=0;j<N;j++) near(a[j],b[j]);
    coalitions++;
  }
}
console.log("Quantum parity. "+coalitions+" proper coalition pointer laws agree. Whole gap one bit at all tested orders.");
console.log("All checks passed.");
