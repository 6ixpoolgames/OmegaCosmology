// Node.js, no dependencies. Run with node verify.js.
"use strict";
const assert = require("node:assert/strict");
const log = Math.log2;
const range = n=>Array.from({length:n},(_,i)=>i);
const sum = a=>a.reduce((x,y)=>x+y,0);
const near=(a,b,eps=1e-9)=>assert.ok(Math.abs(a-b)<eps,a+" vs "+b);
const logSum=arr=>{
  const m=Math.max(...arr);
  return m+log(sum(arr.map(x=>2**(x-m))));
};
const H=(p,w,q)=>q===1 ? sum(p.map((x,i)=>x*(w[i]-log(x)))) :
  logSum(p.map((x,i)=>q*log(x)+(1-q)*w[i]))/(1-q);
const score=(menu,p,k,q)=>Math.max(...menu.map(a=>H(p,a.map((v,j)=>v+k[j]),q)));
const worst=(B,A)=>Math.max(...B.map(b=>Math.min(...A.map(a=>Math.max(...b.map((x,i)=>x-a[i]))))));
const p=[1/2,1/3,1/6], A=[[2,0,4],[1,4,1],[4,1,0]], B=[[1,1,1],[2,2,2],[3,0,2]];
const orders=[0.01,0.1,0.25,0.5,0.75,0.9,0.99,1,1.1,1.5,2,8,50,500];
let tested=0;
for(const [b,a] of [[A,B],[B,A],[A,A]]) {
  const d=worst(b,a);
  for(const q of orders) for(let u=0;u<=5;u++) for(let v=0;v<=5;v++) for(let z=0;z<=5;z++) {
    const k=[u,v,z].map(j=>log(1+j));
    assert.ok(score(b,p,k,q)-score(a,p,k,q)<=d+1e-10); tested++;
  }
  const b0=b.find(row=>Math.min(...a.map(other=>Math.max(...row.map((x,i)=>x-other[i]))))===d);
  const L=1e7, n=p.map((x,i)=>Math.ceil(L*x/(2**b0[i]))), k=n.map(log);
  const eta=log(1+Math.max(...b0.map((w,i)=>2**w/(L*p[i])))),q=1000000;
  const gap=score(b,p,k,q)-score(a,p,k,q);
  assert.ok(gap>=d-eta-(log(L)+eta-d)/(q-1)-1e-10 && gap<=d+1e-10);
  console.log("Worst shortfall "+d+" bits. Finite separating test "+gap.toFixed(8)+".");
}
console.log("Menu/order/background tests = "+tested);

// Simultaneous workshops. Each binding project has independent agreement and zero flags.
const net=(matches,checks)=>24*14+76*12+2*matches-26*4-10*checks-900;
assert.ok(1-4*20/76<0 && 8*(76+24/2)/100>7);
const weights=(n,x)=>{
  const w=[(1-x)**n];
  for(let i=1;i<=n;i++)w.push(w[i-1]*(n-i+1)/i*x/(1-x));
  near(sum(w),1);return w;
};
for(const [name,count,prob] of [["quota",20,0.5],["independent",76,10/76]]){
  const P=weights(76,.5), Q=weights(count,prob);
  let gains=[], law=[];
  P.forEach((v,i)=>Q.forEach((w,j)=>{gains.push(net(i,j));law.push(v*w);}));
  const mean=sum(gains.map((w,i)=>w*law[i]));
  near(mean,220);
  const second=-log(sum(gains.map((w,i)=>law[i]*2**(-w))));
  near(second,244-76*log(5/8)-count*log(1+1023*prob));
  const floor=Math.min(...gains);
  assert.equal(floor,name==="quota"?44:-516);
  for(const q of orders) {
    const g=q===1?mean:logSum(law.map((v,i)=>log(v)+(1-q)*gains[i]))/(1-q);
    assert.ok(g>=floor-1e-8); if(q===2)near(g,second);
  }
  console.log(name+" checks. Minimum, Shannon and order two gains = "+floor+", "+mean.toFixed(0)+", "+second.toFixed(8)+" bits.");
}
console.log("Entry payoff = 7.04. False-zero advantage = -1/19.");

// Integer sign of the endpoint sum. Common denominator is 65536^(n-1) * 2^(n-1).
function endpoint(n) {
  let a=0n, power=1n;
  for(let j=0;j<n;j++){
    a+=power*((1n<<BigInt(n+7-j))-(1n<<BigInt(n-1))) << BigInt(16*(n-1-j));
    power*=65537n;
  }
  const digits=10n**13n;
  const dec=Number(a*digits/(1n<<BigInt(17*(n-1))))/Number(digits);
  return {sign:a>0n?1:a<0n?-1:0,dec};
}
for(const n of [510,511]){
  const z=endpoint(n);
  assert.equal(z.sign,n===510?1:-1);
  console.log("Exact endpoint sign n="+n+" = "+z.sign+". Sum approximately "+z.dec.toFixed(10)+".");
}
for(const [q,target] of [[2,10],[1,10],[.9,12],[.75,19],[.5,51],[.25,155],[.1,315],[.01,486]]){
  const s=(1-q)*Math.LN2;
  let g=0,first=0;
  for(let j=0;j<520;j++){
    g+=(1+Math.exp(-16*s))**j*(s===0?8-j:Math.expm1(s*(8-j))/s);
    if(g<0){first=j+1; break;}
  }
  assert.equal(first,target);
  console.log("Dispatch q="+q+" first strict truth win = "+first);
}
// Direct calculation from site tapes. Independent common scheduling tickets cancel.
for(let n=1;n<=14;n++){
  const workT=[],workC=[];
  for(let x=0;x<2**n;x++){
    let high=0,first=n;
    for(let j=0;j<n;j++){
      if((x>>j)&1)high++;else first=Math.min(first,j);
    }
    const a=9*n+16*high;
    workT.push(a);workC.push(a+(first===n?0:8-(n-1-first)));
  }
  const weight=workT.map(()=>2**(-n));
  for(const q of [.25,.75,1,1.25,2]){
    const t=2**(1-q),r=t**16/(1+t**16);
    const ratio=r**n+(1-r)*sum(range(n).map(j=>r**(n-1-j)*t**(8-j)));
    const formula=q===1?10*(1-2**(-n))-n:log(ratio)/(1-q);
    near(H(weight,workC,q)-H(weight,workT,q),formula,1e-7);
  }
}
console.log("Dispatch transform agrees with direct enumeration through horizon 14.");
const checks=e=>range(15).filter(j=>{
  const v=(j>=7?e+1:1)/(j+2);
  return 65*Math.min(v,1-v)>=8;
}).length;
assert.equal(8*(checks(1)-checks(0)),64);
console.log("Single detected reversal. Extra verification displaces 64 bits.");
// Three towns. Check every necessary cap tuple using the optimistic full-production bound.
const root=t=>t**14-1-t**2-t**4-t**6;
let l=1,h=2;
for(let n=0;n<55;n++){
  const mid=(l+h)/2;
  if(root(mid)>0)h=mid;else l=mid;
}
const cross=1-log((l+h)/2);
near(cross,0.8127076812366423);
let cases=0;
for(const q of [0.01,.3,.5,.81,cross-1e-6,cross+1e-6,.9,1,1.1,2]){
  const t=2**(1-q);
  const value=(s,i,j,k)=>q===1?30+s+72-i-j-k:
    Math.sign(1-q)*(t**(30+s)+t**(24-i)+t**(24-j)+t**(24-k));
  const best=q<cross?value(2,8,0,0):value(0,0,0,0);
  for(let s=0;s<=2;s++)for(let i=0;i<=16;i++)for(let j=0;j<=16;j++)for(let k=0;k<=16;k++){
    if(i+j+k<4*s)continue;
    assert.ok(value(s,i,j,k)<=best+Math.abs(best)*1e-12); cases++;
  }
}
console.log("Three-town cutoff q="+cross.toFixed(12)+". Upper-bound cases checked = "+cases);
console.log("All checks passed.");
