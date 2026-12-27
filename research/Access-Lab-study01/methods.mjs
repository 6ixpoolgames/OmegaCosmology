import {coverage,logFloor,point} from '../Access-Lab-v0.1/audit.mjs';
import {interval,harmTest,bets} from '../Access-Lab-v0.1/migration.mjs';
import {rejects} from './gaffke.mjs';
const A=.025,K=4;
export function rand(seed){
 let state=seed>>>0;
 return ()=>{
  state=(state+0x6d2b79f5)>>>0;
  let t=Math.imul(state^(state>>>15),state|1);
  t^=t+Math.imul(t^(t>>>7),t|61);
  return ((t^(t>>>14))>>>0)/4294967296;
 }
}
export function halves(panel,rng){
 const l=[],r=[],n=panel.n,h=Math.floor(n/2);
 for(const [id,g,...x] of panel.rows){
  const first=x.map(c=>{
   let a=0;
   for(let j=0;j<h;j++)a+=Number(rng()<(c-a)/(n-j));
   return a;
  });
  l.push([id,g,...first]);r.push([id,g,...x.map((b,i)=>b-first[i])]);
 }
 return [{...panel,n:h,rows:l},{...panel,n:n-h,rows:r}];
}
const cache=new Map();
export function stats(n){
 if(!cache.has(n)){
  const data=Array.from({length:n+1},(_,hits)=>{
   const f=Array.from({length:Math.min(n,2*K)+1},(_,k)=>1-coverage([{trials:n,hits}],[k]));
   const diff=[],h=[];
   for(let k=1;k<=K;k++){
    const s=Math.min(2*k,n);
    diff.push(1-f[k]);h.push(n/k*(f[k]-f[s])+(2*k-s)/k*Number(hits===1));
   }
   return {diff,h};
  });
  cache.set(n,data);
 }
 return cache.get(n);
}
export function observations(panel,i,j){
 const tab=stats(panel.n);
 return panel.rows.map(([,z,...x])=>{
  const a=tab[x[i]],b=tab[x[j]];
  return {z,diff:a.diff.map((v,k)=>v-b.diff[k]),h:a.h.map((v,k)=>v+b.h[k])};
 });
}
export const decide=({low,high},d)=>low>high+1e-10?'conflict':high<d-1e-12?'clear':low>d+1e-12?'harm':'open';
function limits(low,high){return {low:Math.max(0,low),high:Math.min(1,high)}}
function policies(parts,n){
 const G=parts.length,M=5**G,out=[];
 const moments=parts.map(rs=>Array.from({length:5},(_,k)=>{
  let x=0,x2=0;const hist=new Map();
  for(const r of rs){
   const d=k?r.diff[k-1]:0;
   x+=d;x2+=d*d;hist.set(d,(hist.get(d)??0)+1);
  }
  return {x,x2,hist};
 }));
 for(let i=1;i<M;i++){
  const choices=parts.map((_,g)=>Math.floor(i/5**g)%5);
  let x=0,x2=0;const hist=new Map();
  choices.forEach((k,g)=>{
   const m=moments[g][k];x+=m.x;x2+=m.x2;
   for(const [v,f] of m.hist)hist.set(v,(hist.get(v)??0)+f);
  });
  const common=choices.every(k=>k===choices[0]);
  out.push({mean:x/n,s2:Math.max(0,(x2-x*x/n)/(n-1)),hist,alpha:A*(.5/M+(common?.5/5:0))});
 }
 return out.sort((a,b)=>b.mean-a.mean);
}
function ordinary(P,n,eb){
 let low=0,high=0;
 for(const p of P){
  const r=a=>{const c=Math.log((eb?2:1)/a);return eb?
   Math.sqrt(2*p.s2*c/n)+14*c/(3*(n-1)):Math.sqrt(2*c/n)};
  low=Math.max(low,p.mean-r(p.alpha));high=Math.max(high,p.mean+r(A));
 }
 return limits(low,high);
}
export function gaffke(P,d,factor=1.4){
 if(P[0].mean<d){
  for(const p of P)if(!rejects(p.hist,d,1,A,factor))return 'open';
  return 'clear';
 }
 for(const p of P){
  if(p.mean<=d)break;
  if(rejects(p.hist,d,-1,p.alpha,factor))return 'harm';
 }
 return 'open';
}
// Theorem 2.1. Allocate A to each side, use a two-sided theorem for each
// selected statement. Upper uses true best k in each stratum, lower protects all.
export function fractionalRadius(H,a){
 const L=Math.log(3/a),V=H+Math.sqrt(2*H*L)+L;
 let left=0,right=Math.sqrt(2*V*L)+2*L;
 const rate=x=>(V+x)*Math.log1p(x/V)-x;
 if(rate(right)<L)throw Error('invalid Bennett bracket');
 for(let j=0;j<48;j++){
  const t=(left+right)/2;
  if(rate(t)<L)left=t;else right=t;
 }
 return right;
}
export function tseng(parts,n,R,b){
 let low=0,high=0;
 for(const rs of parts){
  let l=0,u=0;
  for(let k=1;k<=K;k++){
   let x=0,H=0;
   for(const row of rs){x+=row.diff[k-1];H+=row.h[k-1]/b}
   const radius=a=>b*fractionalRadius(H,a)*k/R;
   l=Math.max(l,x-radius(A/(parts.length*K)));
   u=Math.max(u,Math.min(rs.length,x+radius(A/parts.length)));
  }
  low+=l/n;high+=u/n;
 }
 return limits(low,high);
}
export function bootstrap(parts,n,seed,B=1999){
 const rng=rand(seed),index=[],v=[];
 parts.forEach((group,i)=>{for(const r of group){index.push(i*K);v.push(...r.diff)}});
 const a=new Float64Array(v),z=new Uint16Array(index),s=new Float64Array(K*parts.length);
 const sim=new Float64Array(B),common=new Float64Array(B);
 for(let b=0;b<B;b++){
  s.fill(0);
  for(let j=0;j<n;j++){
   const p=Math.floor(rng()*n),q=z[p],h=4*p;
   s[q]+=a[h];s[q+1]+=a[h+1];s[q+2]+=a[h+2];s[q+3]+=a[h+3];
  }
  let x=0;
  for(let i=0;i<s.length;i+=K)x+=Math.max(0,s[i],s[i+1],s[i+2],s[i+3]);
  sim[b]=x/n;
  let m=0;
  for(let i=0;i<K;i++){
   let t=0;for(let j=i;j<s.length;j+=K)t+=s[j];
   m=Math.max(t,m);
  }
  common[b]=m/n;
 }
 const ci=t=>{t.sort();return limits(t[Math.floor(A*(B+1))-1],t[Math.ceil((1-A)*(B+1))-1])};
 return {policy:ci(sim),fixed:ci(common)};
}
export function evaluate(rows,R,ds,boot,factor=1.4){
 const n=rows.length,parts=[...Map.groupBy(rows,r=>r.z).values()],P=policies(parts,n);
 const m=point(rows), rates=rows[0].diff.map((_,k)=>rows.reduce((s,r)=>s+r.diff[k],0)/n);
 if(Math.abs(m.loss-Math.max(0,P[0].mean))>1e-10)throw Error('optimum mismatch');
 const bounds={Lab:interval(rows),Hoeffding:ordinary(P,n,false),EB:ordinary(P,n,true),Bootstrap:boot,
  TsengI:tseng(parts,n,R,1),TsengM:tseng(parts,n,R,2)};
 return ds.map(pp=>{
  const d=pp/100, verdict=Object.fromEntries(Object.entries(bounds).map(([k,v])=>[k,decide(v,d)]));
  verdict.Gaffke=gaffke(P,d,factor);
  if(Object.values(verdict).includes('conflict'))throw Error('conflicting limits');
  return {pp,loss:m.loss,rates,selected:m.selected,bounds,verdict};
 });
}
export function validatePolicy(selected,rows){
 const map=new Map(selected.map(r=>[r.z,r.index]));
 return rows.reduce((s,r)=>s+(map.get(r.z)<0?0:r.diff[map.get(r.z)]),0)/rows.length;
}
export function threshold(rows,d){
 return logFloor(rows,bets)(d)>Math.log(40)?'clear':harmTest(rows)(d)>Math.log(40)?'harm':'open';
}

