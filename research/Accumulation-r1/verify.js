// Run with node verify.js. No dependencies. All logs in bits unless noted.
"use strict";
const assert=require("node:assert/strict");
const range=n=>Array.from({length:n},(_,i)=>i);
const sum=a=>a.reduce((x,y)=>x+y,0);
const log=Math.log2;
const logSum=a=>{const m=Math.max(...a);return m+log(sum(a.map(x=>2**(x-m))));};
const near=(a,b,tol=1e-8)=>assert.ok(Math.abs(a-b)<tol,a+" vs "+b);
const mean=(x,p)=>sum(x.map((v,i)=>v*p[i]));
const ce=(x,p,s)=>s===0?mean(x,p):s===-Infinity?Math.min(...x)
  : logSum(x.map((v,i)=>log(p[i])+s*v))/s;
const H=(p,q)=>ce(p.map(x=>-log(x)),p,1-q);
const tilt=(p,q)=>{
  if(q===Infinity){const m=Math.max(...p),g=p.filter(x=>x===m).length;return p.map(x=>x===m?1/g:0);}
  const vals=p.map(x=>q*log(x)),z=logSum(vals);
  return vals.map(v=>2**(v-z));
};
const profile=(p,q)=>{
  const v=tilt(p,q);
  const l=-mean(p.map(log),v), h=-sum(v.map(x=>x===0?0:x*log(x)));
  return {l,h,d:l-h};
};
function envelope(p,d,upper) {
  const end=profile(p,upper?0:Infinity);
  if(end.d<=d+1e-14)return upper?end.h:end.l;
  if(d===0)return H(p,1);
  let a=1,b=upper?0:2;
  if(!upper)while(profile(p,b).d<d)b*=2;
  for(let j=0;j<55;j++){
    const mid=(a+b)/2;
    if(profile(p,mid).d<d)a=mid;else b=mid;
  }
  const point=profile(p,(a+b)/2);
  return upper?point.h:point.l;
}
const orders=[0,.01,.1,.25,.5,.75,.9,.99,1,1.01,1.1,1.25,1.5,2,3,5,8,25,100,Infinity];
let dualChecks=0;
for(const p of [[.65,.2,.1,.05],[.45,.45,.1],[.8,.2],[.25,.25,.25,.25]]){
  for(const q of orders){
    if(q===1)continue;
    const {d}=profile(p,q), upper=q<1,c=upper?q/(1-q):1/(q-1);
    const score=(r)=>envelope(p,r,upper)+(upper?-c:c)*r;
    near(H(p,q),score(Math.max(0,d)));
    for(const r of [0,.05,.2,.5,1,3]){
      assert.ok((upper?1:-1)*(H(p,q)-score(r))>=-1e-8);
      dualChecks++;
    }
  }
}
console.log("Two-curve formulas. 76 tangent equalities and "+dualChecks+" supporting inequalities checked.");
// Flat fair trials conditional on a uniform call.
const record=w=>w.flatMap(b=>Array(2**b).fill(1/(w.length*2**b)));
const A=record([3,3,3,4]),B=record([1,1,1,5]);
const delta=log(20/19);
near(H(A,1)-H(B,1),1.25);
for(const q of orders)assert.ok(H(A,q)-H(B,q)>=delta-1e-10);
near(H(A,0)-H(B,0),delta);
assert.ok(40n**108n<256n*38n**108n && 40n**109n>256n*38n**109n);
console.log("Bypass. Per-round least lead "+delta.toFixed(10)+", Shannon 1.25.");
console.log("Exact integer boundary, margins at 108 and 109 = "+[108,109].map(n=>(n*delta-8).toFixed(9)).join(", "));

// Recurrent trust model. Enumerate low/high inputs and compute direct power sums.
let trustChecks=0;
for(const k of [6,8,9,12])for(const n of [1,5,10,14]){
  const truth=[],alternative=[];
  const g=(k-8)/(k+1);
  for(let x=0;x<2**n;x++){
    let timer=0,lows=0,a=0,b=0;
    for(let j=0;j<n;j++){
      const high=(x>>j)&1;
      if(!high)lows++;
      const base=9+16*high;
      a+=base;b+=base;
      if(timer){b--;timer--;}
      else if(!high){b+=8;timer=k;}
    }
    if(k>8)assert.ok(a-b>=g*lows-k-1e-10);
    else assert.ok(a<=b);
    truth.push(a);alternative.push(b);
  }
  const weights=truth.map(()=>1/(2**n));
  for(const s of [1,.5,0,-.5,-1]){
    const r=1/(1+2**(-16*s));
    const diff=ce(truth,weights,s)-ce(alternative,weights,s);
    const ratio=[1];
    for(let j=1;j<=n;j++){
      const checked=Math.min(j-1,k);
      ratio[j]=r*ratio[j-1]+(1-r)*2**(s*(8-checked))*ratio[j-1-checked];
    }
    if(s!==0)near(diff,-log(ratio[n])/s);
    if(k<=8)assert.ok(diff<0);
    else assert.ok(diff>=-n*log(1-(1-2**(-g))/65537)-k-1e-8);
    trustChecks++;
  }
}
console.log("Recurring checks. "+trustChecks+" order/horizon/interval tests passed.");
// Two irreducible machines with different output banks. Ordinary transition
// matrix [[3/4,1/4],[1/2,1/2]], stationary law (2/3,1/3), max hitting time 4.
const P=[[.75,.25],[.5,.5]],wa=[[3,1],[3,1]],wb=[[1,0],[0,2]];
function machine(w,q,n){
  const s=1-q, y=w.map((r,i)=>r.map((v,j)=>v-log(P[i][j])));
  let u=[0,0];
  for(let j=0;j<n;j++)u=y.map((r,i)=>ce(r.map((v,k)=>v+u[k]),P[i],s));
  let h;
  if(q===1)h=mean(y.map((r,i)=>mean(r,P[i])),[2/3,1/3]);
  else if(q===Infinity)h=Math.min(y[0][0],y[1][1],(y[0][1]+y[1][0])/2);
  else {
    const [a,b,c,d]=y.flatMap((r,i)=>r.map((v,j)=>P[i][j]*2**(s*v)));
    h=log((a+d+Math.sqrt((a-d)**2+4*b*c))/2)/s;
  }
  const C=4*(Math.max(...y.flat())-Math.min(...y.flat()));
  for(const v of u)assert.ok(Math.abs(v-n*h)<=C+1e-7);
  return u;
}
for(const q of orders)for(const n of [1,2,5,10,100])for(const w of [wa,wb])machine(w,q,n);
near(Math.max(...machine(wb,0,2)),log(23));
assert.ok(Math.min(...machine(wa,1,2))>6.15);
near(Math.min(...machine(wa,Infinity,2)),4);
assert.ok(Math.max(...machine(wb,1,2))<3.781);
const length=16;
const margin=Math.min(...orders.slice(1).map((q,i)=>
  Math.min(...machine(wa,q,length))-Math.max(...machine(wb,orders[i],length))));
assert.ok(margin>0);
console.log("Irreducible machines. Block length 16, smallest order-grid bound = "+margin.toFixed(8)+" bits.");
// Permanent regimes, same two-bit ticket.
const pi=[.25,.25,.25,.25],a=[1,1,1,16],b=[0,6,6,6];
const window=ce(a,pi,-1)-ce(b,pi,-1);
near(window,log((1+3/64)/(1.5+2**(-16))));
assert.ok(window<0);
for(const n of [1,10,100,1000,1e6]){
  const gap=q=>(ce(a.map(x=>n*x),pi,1-q)-ce(b.map(x=>n*x),pi,1-q))/n;
  near(gap(1+1/n),window);
  near(gap(1),.25);
  if(n===1e6){near(gap(.5),10,1e-5);near(gap(2),1,1e-5);}
}
console.log("Permanent regimes. Moving-order lead per tick = "+window.toFixed(9)+". Fixed limiting leads = 10, 0.25, 1.");
console.log("All checks passed.");
