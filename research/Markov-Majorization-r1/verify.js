// node verify.js. Word probabilities, Lorenz curves, and majorization
// comparisons below use integer counts or exact rational cross-products.
"use strict";
const assert=require("node:assert/strict");
const sum=a=>a.reduce((x,y)=>x+y,0n);
const desc=(x,y)=>x>y?-1:x<y?1:0;
const tensor=(a,b)=>a.flatMap(x=>b.map(y=>x*y)).sort(desc);
const cdf=a=>{let s=0n;return [0n,...a.map(x=>s+=x)]};
const gcd=(a,b)=>b?gcd(b,a%b):a;
function major(a,b){
  const ta=sum(a),tb=sum(b);
  let x=0n,y=0n;
  for(let k=0;k<Math.max(a.length,b.length);k++){
    x+=a[k]??0n;y+=b[k]??0n;
    assert.ok(x*tb<=y*ta,"Lorenz inequality at rank "+(k+1));
  }
}
function envelopes(P){
  const curves=P.map(cdf);
  const low=[], hull=[];
  for(let j=0;j<curves[0].length;j++){
    const v=curves.map(c=>c[j]).sort(desc);
    low.push(v[v.length-1]);
    hull.push([j,v[0]]);
    while(hull.length>=3){
      const [[i,x],[k,y],[t,z]]=hull.slice(-3);
      if((y-x)*BigInt(t-k)>(z-y)*BigInt(k-i))break;
      hull.splice(hull.length-2,1);
    }
  }
  const meet=low.slice(1).map((x,k)=>x-low[k]);
  const seg=hull.slice(1).map(([j,y],i)=>[BigInt(j-hull[i][0]),y-hull[i][1]]);
  const lcm=seg.reduce((a,[n])=>a*n/gcd(a,n),1n);
  const join=seg.flatMap(([n,z])=>Array(Number(n)).fill(z*lcm/n));
  for(const a of [meet,join])assert.deepEqual(a,a.slice().sort(desc));
  for(const p of P){major(meet,p); major(p,join);}
  return [tensor(meet,Array(P.length).fill(1n)),join];
}
// [symbol, next hidden state, integer weight]. 2 visible symbols.
// Include ambiguous emissions, periodicity, and a deterministic emission.
const machines=[
 [[[0,0,2],[0,1,1],[1,1,1]],[[0,0,1],[1,0,2],[1,1,1]]],
 [[[0,1,4]],[[0,0,1],[1,0,3]]],
 [[[0,1,2],[1,2,2]],[[0,1,1],[1,0,3]],[[0,0,1],[0,2,2],[1,0,1]]],
 [[[0,0,1],[0,1,3]],[[0,0,3],[0,1,1]]]
];
function words(M,n,prior){
  let a=[prior.map(BigInt)];
  for(let i=0;i<n;i++)a=a.flatMap(vec=>{
    const out=[M.map(()=>0n),M.map(()=>0n)];
    M.forEach((edges,j)=>edges.forEach(([s,k,c])=>out[s][k]+=vec[j]*BigInt(c)));
    return out;
  });
  const p=a.map(sum).sort(desc);
  assert.equal(sum(p),sum(prior.map(BigInt))*4n**BigInt(n));
  return p;
}
let count=0;
for(const M of machines){
  const pure=M.map((_,i)=>M.map((_,j)=>+(i===j)));
  const priors=[...pure,M.map(()=>1),M.map((_,i)=>2*i+1)];
  for(let L=1;L<=4;L++){
    const [S,J]=envelopes(pure.map(a=>words(M,L,a)));
    let left=[1n],right=[1n];
    for(let k=1;k<=3;k++){
      left=tensor(left,S);right=tensor(right,J);
      for(const a of priors){
        const actual=words(M,L*k,a);
        major(left,actual);major(actual,right); count++;
      }
    }
  }
}
console.log(count+" observed HMM word laws checked against both product bounds at all ranks.");
// Four permanent sectors. All atoms in a sector of exponent e have weight
// 1/(4*2^e). Testing every breakpoint suffices by piecewise linearity.
function sectors(a,n){return a.map(x=>1n<<BigInt(x*n));}
function coverage(s,k,scale){
  let v=0n;
  for(const size of s){
    const t=size<k?size:k;
    v+=t*(scale/size); k-=t;
  }
  return v;
}
function ordered(P,Q){
  const scale=P.at(-1)*Q.at(-1);
  return [...cdf(P),...cdf(Q)].every(k=>coverage(P,k,scale)<=coverage(Q,k,scale));
}
let pairs=0;
for(let n=1;n<=100;n++){
  const A=sectors([2,2,2,17],n);
  for(let m=1;m<=110;m++){
    const B=sectors([1,7,7,7],m);
    if(7*m<=2*n)assert.ok(ordered(A,B));
    if(m===n)assert.ok(!ordered(A,B)&&!ordered(B,A));
    if(7*m>=2*n+1)assert.ok(!ordered(A,B));
    pairs++;
  }
}
console.log(pairs+" pairs of horizons checked by exact ranked sums in the permanent-sector example.");
console.log("Threshold 2/7. Neither source majorizes the other at equal horizons 1 through 100.");
console.log("All checks passed.");
