import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
import {point} from '../Access-Lab-v0.1/audit.mjs';
import {run} from '../Access-Lab-v0.1/migration.mjs';
import {bootstrap,rand,halves,evaluate,observations,validatePolicy,threshold} from './methods.mjs';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
const read=f=>readFileSync(f,'utf8'),sha=f=>createHash('sha256').update(readFileSync(f)).digest('hex');
const meta=JSON.parse(read('manifest.json'));
assert.equal(sha('counts.json'),meta.counts);assert.equal(sha('PROTOCOL.md'),meta.protocol);
const all=JSON.parse(read('counts.json')),splitRng=rand(641027),records=[];
const strong=process.argv.includes('--check');
function add(panel,name,pair,phase,held,seed){
 const [i,j]=pair,rows=observations(panel,i,j);
 const bs=bootstrap([...Map.groupBy(rows,r=>r.z).values()],rows.length,seed);
 const ds=held?[2]:[1,2,5];
 const results=evaluate(rows,panel.n,ds,bs.policy,strong?1.2:1.4);
 const fixed=held?[]:evaluate(rows.map(r=>({...r,z:'all'})),panel.n,ds,bs.fixed,strong?1.2:1.4);
 const primary=results.find(r=>r.pp===2);
 assert.equal(threshold(rows,.02),primary.verdict.Lab);
 const later=held?observations(held,i,j):null;
 if(!held){
  const csv=['task_id,group,old_hits,old_trials,new_hits,new_trials',...panel.rows.map(([id,z,...x])=>[id,z,x[i],panel.n,x[j],panel.n].join(','))].join('\n');
  const out=run(csv);
  assert.equal(out.comparison==='inconclusive'?'open':out.comparison,primary.verdict.Lab);
  for(const k of ['low','high'])assert.ok(Math.abs(out[k]-primary.bounds.Lab[k])<1e-9);
  assert.ok(Math.abs(out.estimate-primary.loss)<1e-10);
 }
 for(const [scope,list] of [['policy',results],['fixed',fixed]])for(const r of list){
  records.push({panel:name,old:panel.models[i],candidate:panel.models[j],phase,scope,tasks:rows.length,trials:panel.n,
   ...r,...(later?{validationMax:point(later).loss,validationFrozen:validatePolicy(r.selected,later)}:{})});
 }
}
for(const [name,p] of Object.entries(all)){
 const [left,right]=halves(p,splitRng);
 let c=0;
 for(const pair of p.pairs){
  const seed=237013+records.length;
  add(p,name,pair,'full',null,seed);
  add(left,name,pair,'split',right,seed+1);
  c++;
 }
 console.log(name,c,'complete');
}
const payload=JSON.stringify(records)+'\n';
const out=records.map(r=>({
 panel:r.panel,current:r.old,candidate:r.candidate,phase:r.phase,scope:r.scope,margin_pp:r.pp,
 tasks:r.tasks,attempts_per_model:r.trials,loss_pp:100*r.loss,
 ...Object.fromEntries(r.rates.map((x,k)=>['loss_k'+(k+1)+'_pp',100*x])),
 budgets:r.selected.map(g=>g.z+'='+(g.index+1)).join('|'),
 ...r.verdict,...Object.fromEntries(Object.entries(r.bounds).flatMap(([m,x])=>[[m+'_low_pp',100*x.low],[m+'_high_pp',100*x.high]])),
 holdout_max_pp:r.phase==='split'?r.validationMax*100:'',holdout_frozen_pp:r.phase==='split'?100*r.validationFrozen:''
}));
const csv=[Object.keys(out[0]).join(','),...out.map(r=>Object.values(r).map(x=>typeof x==='number'?+x.toFixed(8):x).join(','))].join('\n')+'\n';
if(strong){
 assert.equal(payload===read('results.json'),true,'fine integration changed results');
 assert.equal(csv===read('pairs.csv'),true);console.log('Reproduced all verdicts at finer quadrature.');
}else{
 writeFileSync('results.json',payload);writeFileSync('pairs.csv',csv);
}
for(const group of ['GPT','SWE','BCB','LCB','All']){
 const subset=records.filter(r=>(group==='All'||r.panel===group)&&r.pp===2&&r.phase==='full'&&r.scope==='policy');
 console.log(group,...Object.keys(subset[0].verdict).map(k=>k+' '+['clear','harm'].map(y=>subset.filter(r=>r.verdict[k]===y).length).join('/')));
}

