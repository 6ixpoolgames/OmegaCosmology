// Node standard library. Run node verify.js from this directory.
'use strict';
const assert=require('node:assert/strict');
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const sum=a=>a.reduce((s,x)=>s+x,0);
const norm=a=>{const z=sum(a);return a.map(x=>x/z)};
const log=Math.log2;
function near(x,y,tol=1e-9){assert.ok(Math.abs(x-y)<tol*Math.max(1,Math.abs(x),Math.abs(y)),[x,y].join(' '))}
const H=(p,q=1)=>q===1?-sum(p.filter(x=>x>0).map(x=>x*log(x))):
   log(sum(p.map(x=>x**q)))/(1-q);
const tilt=(p,q)=>norm(p.map(x=>x**q));
let seed=72498;
const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
const law=n=>norm(list(n,()=>rand()+.025));
const orders=[.3,.5,1,1.2,2,3,5];
for(let t=0;t<100;t++){
  const p=law(2+t%5),c=p.map((_,i)=>law(1+(i+t)%7)),joint=c.flatMap((a,i)=>a.map(x=>x*p[i]));
  for(const q of orders){
    const h=c.map(a=>H(a,q)),B=h.map((x,i)=>p[i]**q*2**((1-q)*x)),w=norm(B);
    near(H(joint,q),q===1?H(p)+sum(h.map((x,i)=>p[i]*x)):log(sum(B))/(1-q));
    const escort=tilt(joint,q);
    let j=0;
    c.forEach((a,i)=>{near(w[i],sum(escort.slice(j,j+a.length)));j+=a.length});
    const gate=t%p.length;
    const post=c.flatMap((a,i)=>a.flatMap(x=>i===gate?[p[i]*x/2,p[i]*x/2]:[p[i]*x]));
    near(H(post,q)-H(joint,q),q===1?p[gate]:log(1+w[gate]*(2**(1-q)-1))/(1-q));
  }
}
console.log('700 joint laws, prefix marginals and finite expansions checked.');
const tol=log(1.02/.98)/100;
near(1/(1+2**(100*tol)),.49);
console.log('100-bit split, 1 percentage point tolerance on each share:',tol.toFixed(10));
console.log('10-bit conditional split, order-two sensitivity:',1/1025);

// Unitary gates on real amplitudes. Three flag copies and two local pointer pairs.
function permutation(state,mask,condition){
  return state.map((_,j)=>state[condition(j)? j^mask : j]);
}
function hadamard(state,mask,condition){
  return state.map((v,j)=>condition(j)?((j&mask?-v:v)+state[j^mask])/Math.SQRT2:v);
}
const station=(s,flag,active,bit,mark)=>permutation(
  hadamard(s,bit,j=>!!(j&flag)===active),mark,j=>!!(j&bit));
const A=s=>station(s,2,false,8,16),B=s=>station(s,4,true,32,64);
const init=list(128,j=>j===0||j===7?Math.SQRT1_2:0);
const records=s=>s.filter(v=>v!==0).map(v=>v**2);
const AB=B(A(init)),BA=A(B(init));
assert.deepEqual(AB,BA);
for(const q of orders){
  const start=H(records(init),q), one=H(records(A(init)),q), two=H(records(AB),q);
  near(one,H(records(B(init)),q));near(start,1);near(two,2);
  near(one-start,q===1?.5:log((1+2**(1-q))/2)/(1-q));
  assert.equal(Math.abs(one-start-(two-one))<1e-8,q===1);
  if(q===1||q===2)console.log('Spacelike stations, q',q,'credit in order of crossing:',one-start,two-one);
}
// Bell outcomes (0,0),(1,1). One bit already resolves both.
const bell=[.5,0,0,.5];
near(H(bell)-H([.5,.5]),0);
for(let i=0;i<=100;i++){
  const p=.05+.9*i/100,s=i/100,r=Math.sqrt(1-4*p*(1-p)*(1-s**2));
  const spec=[(1+r)/2,(1-r)/2];
  near(2**(-H(spec,2)),p*p+(1-p)**2+2*p*(1-p)*s*s);
}
console.log('Correlated-record exception and 101 partial marks checked.');

// Exact capacity by ordering the probabilities of binary words.
const p=[.8,.2];
const div=(v,w)=>sum(v.map((x,i)=>x*log(x/w[i])));
for(let n=1;n<=16;n++){
  let words=[1];
  for(let i=0;i<n;i++)words=words.flatMap(v=>p.map(x=>x*v));
  words.sort((a,b)=>b-a);
  for(let k=0;k<=n;k++){
    const f=sum(words.slice(0,2**k));
    for(const q of [1.2,1.5,2,3,5]){
      assert.ok(f<=2**((q-1)/q*(k-n*H(p,q)))+1e-10);
    }
  }
}
console.log('Finite carrier bound passed on binary words through length 16.');
// Sum the K most probable words by multiplicity, independently of the entropy formula.
function exponent(n,R){
  const bits=Math.floor(n*R), budget=1n<<BigInt(bits);
  let left=budget,mult=1n,logMass=-Infinity;
  for(let k=0;left>0n;k++){
    const take=left<mult?left:mult;
    const next=log(Number(take))+(n-k)*log(.8)+k*log(.2);
    const hi=Math.max(next,logMass);
    logMass=hi+log(1+2**(Math.min(next,logMass)-hi));
    left-=take;
    mult=mult*BigInt(n-k)/BigInt(k+1);
  }
  return -logMass/n;
}
for(const q of [1.5,2,3,4]){
  const w=tilt(p,q),R=H(w),exact=div(w,p);
  near(exact,(q-1)/q*(H(p,q)-R));
  for(let i=1;i<=600;i++){
    const v=1+i/100;
    assert.ok((v-1)/v*(H(p,v)-R)<=exact+1e-10);
  }
  const measured=exponent(1800,R);
  assert.ok(measured>=exact-1e-8 && measured-exact<.005);
  console.log('q',q,'R',R.toFixed(6),'captured-weight exponent: limit',exact.toFixed(6),'at n=1800',measured.toFixed(6));
}
// A permanent flag with an idle and a productive continuation.
for(const n of [1,5,10]){
  const words=[.5,...list(2**n,()=>.5/2**n)];
  near(H(words),1+n/2);
  for(const l of [-2,.5,2]){
    const q=1+l/(n+3);
    near((H(words,q)-1)/(n+3),-log((1+2**(-l*n/(n+3)))/2)/l);
  }
}
console.log('Permanent flag and running order verified. All checks passed.');
