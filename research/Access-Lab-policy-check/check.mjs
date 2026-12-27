// Descriptive reanalysis of already inspected data. No new inference or runs.
import {readFileSync, writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {rand,halves,observations} from '../Access-Lab-study01/methods.mjs';
const read=f=>readFileSync(new URL('../Access-Lab-study01/'+f,import.meta.url),'utf8');
const raw=read('counts.json');
assert.equal(createHash('sha256').update(raw).digest('hex'),JSON.parse(read('manifest.json')).counts);
const original=JSON.parse(read('results.json')).filter(r=>r.scope==='policy'&&r.pp===2);
const rng=rand(641027),out=[];
const sum=xs=>xs.reduce((x,y)=>x+y,0);
function margins(panel,i,j){
  const rows=observations(panel,i,j);
  return Object.fromEntries([...Map.groupBy(rows,r=>r.z)].map(([group,items])=>[group,
    [0,...[0,1,2,3].map(k=>100*sum(items.map(row=>row.diff[k]))/rows.length)]]));
}
function search(train,test){
  const groups=Object.keys(train),choices=[0,1,2,3,4];
  const result={};
  for(let k=0;k<5**groups.length;k++){
    const a=groups.map((_,i)=>choices[Math.floor(k/5**i)%5]);
    const positive=new Set(a.filter(x=>x>0));
    const select=a.includes(0);
    const score=x=>sum(groups.map((g,i)=>x[g][a[i]]));
    const pp=score(train);
    const allowed={uniform:(!select||positive.size===0)&&positive.size<=1,
      partial:positive.size<=1,variable:!select||positive.size===0,full:true};
    for(const [policy,ok] of Object.entries(allowed)){
      if(ok && (!result[policy]||pp>result[policy].pp+1e-10))
        result[policy]={pp,k:Object.fromEntries(groups.map((g,i)=>[g,a[i]])),heldout:test?score(test):null};
    }
  }
  return result;
}
for(const [panel,p] of Object.entries(JSON.parse(raw))){
  const [left,right]=halves(p,rng);
  for(const [i,j] of p.pairs) for(const phase of ['full','split']){
    const old=p.models[i],candidate=p.models[j];
    const fit=search(margins(phase==='full'?p:left,i,j),phase==='split'?margins(right,i,j):null);
    const ref=original.find(r=>r.panel===panel&&r.old===old&&r.candidate===candidate&&r.phase===phase);
    assert.ok(Math.abs(fit.full.pp-100*ref.loss)<1e-8);
    assert.ok(Math.abs(fit.uniform.pp-100*Math.max(0,...ref.rates))<1e-8);
    out.push({panel,old,candidate,phase,...fit});
  }
}
assert.equal(out.length,376);
const above=x=>x>2+1e-9,below=x=>x<2-1e-9;
for(const phase of ['full','split']){
  const rows=out.filter(r=>r.phase===phase);
  const cases=rows.filter(r=>below(r.uniform.pp)&&above(r.full.pp));
  console.log(phase,rows.length,'comparisons,',cases.length,'crossings');
  for(const key of ['uniform','partial','variable','full']){
    const matched=cases.filter(r=>above(r[key].pp));
    console.log(key, 'total above',rows.filter(r=>above(r[key].pp)).length,
      'among crossings',matched.length,'retained on withheld attempts',phase==='split'?matched.filter(r=>above(r[key].heldout)).length:'-');
  }
  console.table(cases.map(r=>[r.panel,r.old,r.candidate,...['uniform','partial','variable','full'].map(k=>+r[k].pp.toFixed(4)),phase==='split'?+r.partial.heldout.toFixed(4):null]));
}
writeFileSync(new URL('policies.json',import.meta.url),JSON.stringify(out,null,2)+'\n');

