// No dependencies. Finite checks of lemmas in Coherent.md and Seven.md.
// The projection test uses real coefficients. The sign of each crossing term matters.
import assert from 'node:assert/strict';
const vec=(n,f)=>Array.from({length:n},(_,j)=>f(j));
const mat=(n,m,f)=>vec(n,i=>vec(m,j=>f(i,j)));
const sum=a=>a.reduce((x,y)=>x+y,0);
const dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
const trn=A=>vec(A[0].length,j=>A.map(r=>r[j]));
const mul=(A,B)=>{const T=trn(B);return A.map(r=>T.map(c=>dot(r,c)))};
const gram=A=>mul(trn(A),A);
const trace=A=>sum(A.map((r,i)=>r[i]));
const square=A=>sum(A.map(r=>dot(r,r)));
const norm=x=>Math.sqrt(dot(x,x));
const scale=(a,t)=>a.map(x=>x*t);
const close=(a,b,t=1e-9)=>assert.ok(Math.abs(a-b)<=t*Math.max(1,Math.abs(a),Math.abs(b)),a+' vs '+b);
const le=(a,b)=>assert.ok(a<=b*(1+1e-9)+1e-12,a+' > '+b);
const minus=(a,b)=>a.map((x,i)=>x-b[i]);
const wt=(M,r,a)=>M.map((row,i)=>row.map((x,j)=>x*(r[i]*r[j])**a));
const kron=(a,b)=>a.flatMap(x=>scale(b,x));
const units=n=>mat(n,n,(i,j)=>+(i===j));
const basis=rows=>{
 const U=[];
 for(const row of rows){
  let v=[...row];
  for(let r=0;r<2;r++)for(const u of U)v=minus(v,scale(u,dot(v,u)));
  if(norm(v)>1e-9)U.push(scale(v,1/norm(v)));
 }
 return U;
};
let state=130923;
const uniform=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return (state+.5)/4294967296};
const random=(n,m)=>mat(n,m,()=>2*uniform()-1);
const weights=n=>{let a=vec(n,()=>uniform()**4+.001);return scale(a,1/sum(a))};
const contract=(n,m)=>basis(random(m,m)).slice(0,n).map(v=>scale(v,.5+uniform()/2));
const arm=(A,B,py,z,x)=>{
 const y=py.length;
 return A.flatMap(a=>B.map(b=>vec(z*x,j=>sum(py.map((p,k)=>Math.sqrt(p)*a[Math.floor(j/x)*y+k]*b[k*x+j%x])))));
};
const reduced=(E,px,z)=>mat(z,z,(i,j)=>sum(px.map((p,k)=>p*E[i*px.length+k][j*px.length+k])));
const marginal=(M,p)=>dot(p,gram(M).map((r,i)=>r[i]));
const trial=()=>{
 const z=4,x=2,y=3;
 const pz=kron(weights(2),weights(2)),px=weights(x),py=weights(y),R=kron(pz,px);
 const A=contract(4,z*y),B=contract(3,y*x),Q=basis(random(3,12));
 const M=arm(A,B,py,z,x),E=gram(mul(Q,M)),F=reduced(E,px,z);
 const a=marginal(A,kron(pz,py)),b=marginal(B,kron(py,px));
 const G=wt(E,R,.25);
 const P=gram(basis(G));
 const c=trace(wt(P,R,.5));
 le(square(G),a*b);le(trace(wt(E,R,.5))**2,a*b*c);
 le(c,3*Math.max(...R));
 le(square(wt(F,pz,.25))**2,a*b**3*c);
 for(let j=0;j<4;j++){
  const t=random(1,z)[0];le(dot(t,F.map(r=>dot(r,t))),b*dot(t,t));
 }
 return wt(F,pz,.25);
};
for(let i=0;i<256;i++){
 const mats=[trial(),trial(),trial()];
 let cycle=0;
 for(let ket=0;ket<8;ket++)for(let bra=0;bra<8;bra++){
  const pair=(s,i)=>2*((s>>i)&1)+((s>>((i+1)%3))&1);
  cycle+=mats.reduce((a,F,j)=>a*F[pair(ket,j)][pair(bra,j)],1);
 }
 le(Math.abs(cycle),mats.map(F=>Math.sqrt(square(F))).reduce((a,b)=>a*b));
}
console.log('768 weighted arm tests and 256 doubled triangle contractions passed.');
// P is an input projection on X and Z. Verify failure of a naive operator norm argument.
for(const d of [4,8,16]){
 const n=d+1,N=n*n;
 const T=mat(d,N,(i,j)=>(j===i+1||j===(i+1)*n)?Math.SQRT1_2:0);
 const P=gram(T),PCP=gram(P.filter((r,i)=>i%n===0));
 const F=reduced(PCP,vec(n,()=>1),n);
 close(F[0][0],d/4);
 for(let j=1;j<n;j++)close(F[j][j],.25);
}
console.log('Naive partial trace bound fails as predicted. Largest eigenvalues 1, 2, 4.');
// Seven-site nonflat rank-one protocols, with signed cancellation. The ordered
// cuts are {a}, {b}, {a,b} with weights 1/4, 3/4, 1/4. Hub is the anchor.
const pair=(p)=>{
 const t=.2+.7*uniform(),u=.2+.7*uniform();
 const L=[[1,t],[-u,1]];
 const R=[[1,u],[-t,1]].map(v=>v.map((x,j)=>x/(1+t*u)/Math.sqrt(p[j])));
 for(let i=0;i<2;i++)for(let j=0;j<2;j++)close(dot(L[i].map((x,k)=>x*Math.sqrt(p[k])),R[j]),+(i===j));
 return {L,R,p};
};
const pow=(v,p,q)=>v.map((x,i)=>x*p[i]**q);
function charge(rows,p,lambda){
 const U=[],terms=[];
 for(const x of rows){
  const v=pow(x,p,lambda/2);
  let t=[...v];for(const u of U)t=minus(t,scale(u,dot(t,u)));
  const u=scale(t,1/norm(t));U.push(u);
  const m=dot(p,u.map(x=>x*x));
  le(dot(t,t),dot(x,x)*m**lambda);terms.push({t,m});
 }
 le(sum(terms.map(r=>r.m)),1);
 return terms;
}
const normalized=M=>M.map(v=>scale(v,1/Math.sqrt(square(M))));
function one(){
 const Z=vec(3,()=>pair(weights(2))),X=vec(3,()=>pair(weights(2))),Y=vec(3,()=>pair(weights(2)));
 const H=normalized(vec(2,i=>kron(kron(X[0].R[i],X[1].R[i]),X[2].R[i])));
 const arms=vec(3,j=>{
  const l=Z[(j+2)%3],r=Z[j],x=X[j],y=Y[j];
  const pz=kron(l.p,r.p);
  const A=normalized(vec(2,i=>kron(kron(l.R[i],r.L[i]),y.L[i])));
  const B=normalized(vec(2,i=>kron(y.R[i],x.L[i])));
  const ca=charge(A,kron(pz,y.p),.25),cb=charge(B,kron(y.p,x.p),.75);
  // Mixed passing a,b labels give zero exactly on the inner wire.
  for(let i=0;i<2;i++)le(norm(arm([A[i]],[B[1-i]],y.p,4,2)[0]),1e-10);
  const merged=vec(2,i=>arm([ca[i].t],[cb[i].t],[1,1],4,2)[0]);
  const cp=charge(merged,kron(pz,x.p),.25);
  return vec(2,i=>({
   original:pow(arm([A[i]],[B[i]],y.p,4,2)[0],kron(pz.map(p=>Math.sqrt(p)),x.p),.5),
   projected:cp[i].t,cost:ca[i].m**.25*cb[i].m**.75*cp[i].m**.25
  }));
 });
 const amplitude=(lab,mode)=>{
  let total=0;
  for(let z=0;z<8;z++)for(let x=0;x<8;x++){
   let val=H[lab][x];
   for(let j=0;j<3;j++){
    const left=(z>>((j+2)%3))&1,right=(z>>j)&1,xi=(x>>(2-j))&1;
    val*=arms[j][lab][mode][4*left+2*right+xi];
   }
   total+=val;
  }
  return total;
 };
 let check=0;
 for(let lab=0;lab<2;lab++){
  const a=amplitude(lab,'original'),b=amplitude(lab,'projected');
  assert.ok(a>0);close(a/b,1,1e-7);
  le(a*a,arms.reduce((p,v)=>p*v[lab].cost,1));
  check+=(a*a)**(4/15);
 }
 le(check,1);
}
for(let i=0;i<256;i++)one();
console.log('256 nonflat seven-site rank-one protocols passed both label checks.');
console.log('These are finite checks, not a proof for arbitrary residual systems.');
