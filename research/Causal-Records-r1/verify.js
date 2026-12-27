// Run with node verify.js. No external packages. Integer checks on the quantum circuit.
"use strict";
const assert = require("node:assert/strict");
const parity = x => {
  x ^= x >> 2;
  return (x ^ (x >> 1)) & 1;
};
const generators = [1,9,2,10,4,12];
const inputs = Array.from({length:16}, (_,x) => x);
const wires = inputs.map(x => generators.reduce((a,g,j) => a | (parity(x&g)<<j),0));
const sign = (x,b) => 1-2*(b & parity(x&7));
assert.equal(new Set(wires).size,16);
assert.equal(inputs.reduce((a,x) => a+sign(x,1),0),0);

function available(mask,g) {
  return inputs.every(x => (wires[x]&mask)!==0 || !parity(x&g));
}
// Reduced |psi_b><psi_c| multiplied by 16, with unused basis rows left zero.
function reduced(mask,b,c) {
  const mat = new Int32Array(64*64);
  for (const x of inputs) for (const y of inputs) {
    if ((wires[x]^wires[y]) & (63^mask)) continue;
    mat[64*(wires[x]&mask)+(wires[y]&mask)] += sign(x,b)*sign(y,c);
  }
  return mat;
}
function tally(test) {
  let readers=0, phases=0, phaseOnly=0;
  for (let mask=0;mask<64;mask++) {
    const [read,phase] = test(mask);
    readers += +read;
    phases += +phase;
    phaseOnly += +(phase && !read);
  }
  return [readers,phases,phaseOnly];
}
const early = tally(mask => {
  const a=reduced(mask,0,0), b=reduced(mask,1,1);
  // Real symmetric PSD matrices have orthogonal support iff their trace product vanishes.
  const read = a.reduce((s,value,i) => s+value*b[i],0)===0;
  const phase = reduced(mask,0,1).some(value => value!==0);
  assert.equal(phase,available(mask,7));
  assert.equal(read,!available(mask^63,7));
  return [read,phase];
});
console.log("All 64 receiving regions. Counts are readers, phase witnesses, phase-only regions.");
console.log("Early b      "+early.join(", "));
assert.deepEqual(early,[41,23,0]);
for (const [j,g] of generators.entries()) {
  const later = tally(mask => {
    let phase=false, read=true;
    for (const x of inputs) for (const y of inputs) {
      if (!parity((x^y)&g)) continue;
      if (!((wires[x]^wires[y]) & mask)) read=false;
      if (!((wires[x]^wires[y]) & (mask^63))) phase=true;
    }
    assert.equal(read,available(mask,g));
    assert.equal(phase,!available(mask^63,g));
    return [read,phase];
  });
  console.log("Later wire "+(j+1)+" "+later.join(", "));
  assert.deepEqual(later,[39,25,0]);
}
const sum = f => inputs.reduce((a,x) => a+f(x),0);
const coherent = x => (1+sign(x,1))**2/32;
const mixture = x => (sign(x,0)**2+sign(x,1)**2)/32;
assert.equal(sum(coherent),1);
assert.equal(sum(mixture),1);
for (const g of generators) for (const law of [coherent,mixture]) {
  assert.equal(sum(x=>law(x)*parity(x&g)),0.5);
}
const odd = [coherent,mixture].map(law=>sum(x=>law(x)*parity(x&7)));
assert.deepEqual(odd,[0,0.5]);
const cross = sum(x=>sign(x,1)*parity(x&7)/16);
assert.equal(cross,-0.5);
console.log("Odd parity, coherent and dephased = "+odd.join(", ")+". Cross term = "+cross+".");
console.log("All six single-wire marginals agree and are fair.");

// A rooted tree with one descending string of relays. Each relay also has
// a spur to a receiver. Use the same low digits for all capacities at once.
let tests=0;
for (let n=1;n<=14;n++) {
  const weights=[1];
  for (let i=0;i<n;i++) weights.push(...weights.splice(0).flatMap(x=>[4*x,x]));
  weights.sort((a,b)=>b-a);
  const captured = Array(n+1).fill(0);
  for (const [rank,weight] of weights.entries()) {
    let bits = rank;
    for (let c=n;c>=0;c--) {
      bits %= 2**c;
      if (bits===rank) captured[c]+=weight;
    }
  }
  assert.equal(captured[n],5**n);
  for (let c=0;c<=n;c++) {
    assert.equal(captured[c],weights.slice(0,2**c).reduce((a,b)=>a+b,0));
    tests++;
  }
}
console.log("Broadcast tree, exhaustive rank code for n=1..14. All "+tests+" bottlenecks optimal.");

// Stable direct sums for each tail. Never subtract a near-one weight from one.
function logBig(x) {
  if (!x) return -Infinity;
  const b=x.toString(2);
  return Math.log2(Number.parseInt(b.slice(0,50),2))+Math.max(0,b.length-50);
}
function logAdd(x,y) {
  if (x===-Infinity || y===-Infinity) return Math.max(x,y);
  return Math.max(x,y)+Math.log1p(2**(-Math.abs(x-y)))/Math.LN2;
}
function tails(n,C) {
  let left=1n<<BigInt(C), count=1n;
  let good=-Infinity, bad=-Infinity;
  for (let k=0;k<=n;k++) {
    const keep=left<count ? left : count;
    left-=keep;
    const logWeight=(n-k)*Math.log2(0.8)+k*Math.log2(0.2);
    good=logAdd(good,logBig(keep)+logWeight);
    bad=logAdd(bad,logBig(count-keep)+logWeight);
    count=count*BigInt(n-k)/BigInt(k+1);
  }
  assert.equal(left,0n);
  assert.ok(Math.abs(logAdd(good,bad))<1e-9);
  return [-good/n,-bad/n];
}
const entropy = x=>-x*Math.log2(x)-(1-x)*Math.log2(1-x);
const rate = q=>entropy(1/(1+4**q));
console.log("80/20 records. Rates in bits per record. Exponents at n=3000 use floor(nR) bits.");
console.log("q    R          tail         limit       finite n");
for (const q of [3,2,1,0.5]) {
  const w=1/(1+4**q), R=rate(q);
  const KL=w*Math.log2(w/0.2)+(1-w)*Math.log2((1-w)/0.8);
  const derivative = -q*w*(1-w)*Math.log(4)**2/Math.LN2;
  assert.ok(Math.abs((rate(q+1e-5)-rate(q-1e-5))/2e-5 - derivative)<1e-8);
  const values=tails(3000,Math.floor(3000*R));
  const measured = q>1?values[0]:values[1];
  const event=q>1?"success":q<1?"failure":"threshold";
  if (q!==1) assert.ok(Math.abs(measured-KL)<0.01);
  else assert.ok(values.every(x=>x<0.01));
  console.log(String(q).padEnd(5)+R.toFixed(8)+" "+event.padEnd(13)+KL.toFixed(8)+"  "+
    (q===1 ? values.map(x=>x.toFixed(8)).join(" / ")+" (success / failure)" : measured.toFixed(8)));
}
// Find the slope from neighbouring capacity measurements without fitting a power law.
function curveAt(R) {
  let lo=0, hi=0.5;
  for(let j=0;j<80;j++) {
    const m=(lo+hi)/2;
    if(entropy(m)<R) lo=m;
    else hi=m;
  }
  const t=(lo+hi)/2;
  return t*Math.log2(t/0.2)+(1-t)*Math.log2((1-t)/0.8);
}
console.log("Recovering the Hill profile by tangent, using numerical slopes in capacity.");
console.log("order    slope        intercept    Hill number");
for(const q of [3,2,1.5,0.75,0.5,0.25]) {
  const R=rate(q), dx=1e-6;
  const slope=(curveAt(R+dx)-curveAt(R-dx))/(2*dx);
  const recovered=1/(1+slope);
  const intercept=R-curveAt(R)/slope;
  assert.ok(Math.abs(q-recovered)<1e-7);
  assert.ok(Math.abs(intercept-Math.log2(0.8**q+0.2**q)/(1-q))<1e-7);
  console.log(recovered.toFixed(4)+"   "+slope.toFixed(7).padStart(10)+"   "+intercept.toFixed(8)+"   "+(2**intercept).toFixed(8));
}
console.log("All checks passed.");
