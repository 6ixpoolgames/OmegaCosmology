// Run with node verify.mjs. Checks finite examples, not asymptotic or quantum proofs.
import assert from 'node:assert/strict';
const sum=a=>a.reduce((s,x)=>s+x,0);
const close=(x,y)=>assert.ok(Math.abs(x-y)<1e-10,x+' vs '+y);
const H=(p,q)=>q===1?-sum(p.map(x=>x*Math.log2(x))):Math.log2(sum(p.map(x=>x**q)))/(1-q);
const power=(t,p)=>(t-1)*H(p,1/t);

// Every deterministic decision table of the four-node path with three binary edges.
// Each end has 2 inputs, each inner site 4. Output 0, 1 or failure.
// The unrestricted referee accepts any uniform matching outcomes. In the local
// test, an inconsistent all-pass assignment invalidates the entire table.
let referee=0,flags=0;
for(let k=0;k<3**12;k++){
 let z=k;const tab=[];
 for(let j=0;j<12;j++){tab.push(z%3);z=Math.floor(z/3)}
 let bad=false;const hits=[0,0];
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++){
  const u=tab[a],v=tab[2+2*a+b],w=tab[6+2*b+c],x=tab[10+c];
  if(u===2||v===2||w===2||x===2)continue;
  if(u===v&&u===w&&u===x)hits[u]++;else bad=true;
 }
 if(hits[0]===hits[1]){
  referee=Math.max(referee,sum(hits)/8);
  if(!bad)flags=Math.max(flags,sum(hits)/8);
 }
}
close(referee,.5);close(flags,.25);
console.log('Path decision tables',3**12,'referee',referee,'flags',flags);

// Verify an explicit primal and dual optimum on the seven-vertex graph.
// Vertices 0,1,2 are the rim, 3,4,5 the subdividing vertices and 6 the hub.
const E=[[0,1],[1,2],[2,0],[0,3],[1,4],[2,5],[3,6],[4,6],[5,6]];
const cuts=Array.from({length:63},(_,j)=>j+1); // choose side excluding hub
const cross=(mask,[u,v])=>((mask>>u)^(mask>>v))&1;
const primal=[.25,.25,.25,.5,.5,.5,.5,.5,.5];
const dual=new Map();
for(let j=0;j<3;j++){
 const a=1<<j,b=1<<(j+3);
 dual.set(a,.25);dual.set(b,.75);dual.set(a+b,.25);
}
for(const mask of cuts)assert.ok(sum(E.map((e,i)=>primal[i]*cross(mask,e)))>=1);
for(const e of E)close(sum([...dual].map(([m,v])=>cross(m,e)*v)),1);
close(sum(primal),sum([...dual.values()]));close(sum(primal),15/4);
const singleton=[1/6,1/6,1/6,2/3,2/3,2/3,1/3,1/3,1/3];
for(let i=0;i<7;i++)close(sum(E.map((e,j)=>cross(1<<i,e)*singleton[j])),1);
close(sum(singleton),7/2);
console.log('Verified',cuts.length,'cuts, A =',7/2,'C =',15/4);

// Test local projections using integral orthogonal representations on C3 and C4.
// Edge i meets edge i+1 at site i. Allocate linear and square terms to site i
// and each nonzero cross term to the corresponding shared site.
const dot=(x,y)=>sum(x.map((v,i)=>v*y[i]));
function projection(c,b,L){
 const m=c.length,d=c[0].length;
 for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)if(j-i!==1&&j-i!==m-1)close(dot(c[i],c[j]),0);
 const coords=Array.from({length:b**m},(_,num)=>c.map((_,j)=>Math.floor(num/b**j)%b));
 const rhs=x=>c[0].map((_,j)=>sum(c.map((v,i)=>x[i]*v[j])));
 const groups=Map.groupBy(coords,x=>rhs(x).join(','));
 const group=[...groups.values()].sort((a,b)=>b.length-a.length)[0],g=rhs(group[0]);
 const pieces=x=>c.map((v,i)=>{
  const j=(i+1)%m;
  return (i===0?dot(g,g):0)+dot(v,v)*x[i]**2-2*x[i]*dot(g,v)+2*dot(v,c[j])*x[i]*x[j];
 });
 const entries=coords.map(x=>{
  const terms=pieces(x),err=rhs(x).map((t,i)=>t-g[i]);close(sum(terms),dot(err,err));
  return {x,terms};
 });
 const classes=new Map();
 for(let s=0;s<entries.length**L;s++){
  const block=Array.from({length:L},(_,t)=>entries[Math.floor(s/entries.length**t)%entries.length]);
  const local=c.map((_,i)=>sum(block.map(r=>r.terms[i])));
  const key=local.join(',');
  if(!classes.has(key))classes.set(key,{valid:0,invalid:0,seen:c.map(()=>new Set())});
  const part=classes.get(key);
  if(block.some(r=>rhs(r.x).some((t,i)=>t!==g[i]))){part.invalid++;continue}
  part.valid++;
  for(let i=0;i<m;i++)part.seen[i].add(block.map(r=>r.x[i]+','+r.x[(i+1)%m]).join('|'));
 }
 const chosen=[...classes.values()].sort((a,b)=>b.valid-a.valid)[0];
 assert.equal(chosen.invalid,0);assert.ok(chosen.valid>1);
 for(const seen of chosen.seen)assert.equal(seen.size,chosen.valid);
 assert.equal(sum([...classes.values()].map(t=>t.valid)),group.length**L);
 console.log('Cycle',m,'edge alphabet',b**L,'assignments',entries.length**L,'retained',chosen.valid,'false passes',chosen.invalid);
}
projection([[1],[1],[1]],3,3);
projection([[1,0],[1,1],[0,1],[1,-1]],3,3);

const p=[.8,.2];
const rates=[power(1.5,p),.5*H(p,1),1.5+Math.log2(.8)];
assert.deepEqual(rates.map(x=>x.toFixed(6)),['0.401338','0.360964','1.178072']);
console.log('Triangle rates',rates);
for(const k of [3,4,6]){
 const b=k/2-1;
 console.log('Boundary sites',k,'upper bound on 40-bit success','2^'+(-40*b));
}
console.log('Passed finite checks.');
