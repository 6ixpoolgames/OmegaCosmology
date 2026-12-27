import assert from 'node:assert/strict';
import {tail,rejects} from './gaffke.mjs';
import {stats,halves,rand,fractionalRadius} from './methods.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
const close=(x,y,eps=2e-10)=>assert.ok(Math.abs(x-y)<eps,x+' vs '+y);
const choose=(n,k)=>k<0||k>n?0:k===0?1:n*choose(n-1,k-1)/k;
// Independent binomial identities for the Gaffke integral with repeated values.
let checked=0;
for(const m of [1,2,8,21])for(const n of [1,4,15,32])for(const a of [.01,.17,1,1.8,10]){
 const p=a/(1+a);
 let reference=0;
 for(let i=n;i<m+n;i++)reference+=choose(m+n-1,i)*p**i*(1-p)**(m+n-1-i);
 close(tail([a,-1],[m,n]),reference);checked++;
}
for(const x of [[1,.41,-1,-.99,-.13],[1,.6,.2,-.35,-.26,-.13],[-2.3,-2,.55,.12,.07,-.123]]){
 const reference=x.filter(a=>a>0).reduce((s,a)=>s+x.filter(b=>b!==a).reduce((v,b)=>v*a/(a-b),1),0);
 close(tail(x,x.map(()=>1)),reference);checked++;
}
for(const n of [2,50,100,180,183,200,800]){
 const d=.02,hist=new Map([[0,n]]);
 close(tail([1-d,-d],[1,n]),(1-d)**n);
 assert.equal(rejects(hist,d,1,.025),(1-d)**n<.025);
 assert.equal(rejects(hist,d,-1,.025),false);
 checked++;
}
console.log('Gaffke integration identities:',checked);
// Tseng, Table 2, theorem 2.1 I, expected full width at 95%, k=1, R=4.
let width=0,p=0,above=0;
for(let i=0;i<=4;i++)for(let j=0;j<=4;j++){
 const w=choose(4,i)*choose(4,j)*.12**(i+j)*.88**(8-i-j);
 const h=stats(4)[i].h[0]+stats(4)[j].h[0],r=fractionalRadius(h,.05)/400;
 p+=w;width+=w*2*r;above+=Number((i+j)/400>r);
}
close(p,1);close(width,.04364,.000005);assert.equal(above,1);
const w2=2*fractionalRadius(1000*stats(128)[2].h[0],.05)/128000;
close(w2,.002078,.0000005);
console.log('Tseng reference widths:',width,w2);
const panels=JSON.parse(readFileSync('counts.json'));
const rng=rand(641027);
for(const [name,panel] of Object.entries(panels)){
 const [a,b]=halves(panel,rng);
 panel.rows.forEach(([id,g,...hits],i)=>hits.forEach((x,j)=>{
  assert.equal(a.rows[i][2+j]+b.rows[i][2+j],x);
  for(const set of [panel,a,b]){
   const y=set.rows[i][2+j];
   assert.ok(y>=0&&y<=set.n);
   for(let k=1;k<=4;k++)close(stats(set.n)[y].diff[k-1],1-choose(set.n-y,k)/choose(set.n,k));
  }
 }));
 console.log(name,'all counts, splits and pass@k identities passed');
}
const results=JSON.parse(readFileSync('results.json'));
assert.equal(results.length,188*7);
for(const r of results){
 for(const [m,ci] of Object.entries(r.bounds)){
  assert.ok(ci.low>=0&&ci.high<=1&&ci.high>=ci.low);
 }
 if(r.scope==='fixed')close(r.loss,Math.max(0,...r.rates));
 if(r.phase==='split')assert.ok(r.validationFrozen<=r.validationMax+1e-10);
}
console.log('Validated',results.length,'decision records.');

