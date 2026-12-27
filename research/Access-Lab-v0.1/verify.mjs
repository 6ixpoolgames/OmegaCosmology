// No model calls. Run from the package directory using Node 24.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {run,fields,parseCSV,harmTest,interval,bets} from './migration.mjs';
import {coverage} from './audit.mjs';
import {makeExample} from './examples.mjs';
import './math-test.mjs';
const read=f=>readFileSync(new URL(f,import.meta.url),'utf8');
const csv=n=>read('examples/'+n+'.csv');
const near=(x,y,tol=1e-10)=>assert(Math.abs(x-y)<=tol,x+' vs '+y);
const head=fields.join(',')+'\n';
for(const n of ['specialist','hidden','stable','sparse']) assert.equal(csv(n),makeExample(n));
for(const line of ['a,b,1,3,1,','a,b,1.0,3,1,3','a,,0,2,1,4','a,b,5,4,0,1','a,b,0,0,0,1',
  'a,b,0,1,-1,3','a,b,1,2,1,2\na,b,2,2,2,2','"a,b,0,1,0,1','a,b,0,1,1,1,1'])
  assert.throws(()=>parseCSV(head+line));
const quoted=parseCSV('\uFEFF'+head+'"1,3","a""b",0,1,0,1\r\n');
assert.equal(quoted[0].group,'a"b');
assert.equal(parseCSV('new_trials,task_id,old_hits,new_hits,old_trials\n1,t,1,1,1')[0].group,'All tasks');
for(const v of [{k:1.5},{k:5},{k:0},{tolerancePP:0},{tolerancePP:NaN},{scope:'x'},{confirm:'true'}])
  assert.throws(()=>run(csv('pilot'),v));
const pivot=csv('specialist');
const reverse=txt=>head+txt.trim().split('\n').slice(1).reverse().join('\n');
const ref=run(pivot,{scope:'policy',confirm:true});
const flat=run(pivot,{scope:'fixed',confirm:true});
const group=run(pivot,{scope:'group',confirm:true});
assert.deepEqual(ref,run(reverse(pivot),{scope:'policy',confirm:true}));
assert.equal(flat.status,'clear'); assert.equal(ref.status,'harm'); assert.equal(group.status,'harm');
near(flat.estimate,run(csv('hidden')).estimate);
near(ref.estimate,.102783203125);
near(group.estimate,.20703221047455128);
assert.equal(run(csv('pilot')).status,'exploratory');
assert.equal(run(csv('stable'),{confirm:true}).status,'clear');
assert.equal(run(csv('sparse'),{confirm:true}).status,'inconclusive');
assert(ref.low>.08 && flat.high<.02);
assert.equal(ref.curves.length,4);
assert.equal(run(pivot,{k:1}).curves.length,1);
// Exact subset averaging by brute force.
for(let mask=0;mask<16;mask++){
  const bits=i=>[1,2,4,8].filter(x=>i&x).length;
  for(let k=0;k<=4;k++){
    const options=Array.from({length:16},(_,i)=>i).filter(i=>bits(i)===k);
    near(coverage([{hits:bits(mask),trials:4}],[k]),options.filter(s=>s&mask).length/options.length);
  }
}
// Test the factorized mixture against explicit enumeration of two groups
// and three choices per group, including no exposure.
for(let j=0;j<25;j++){
  const rows=Array.from({length:10},(_,i)=>({z:i%2?'A':'B',diff:[((i*7+j)%9-4)/4,((i*3+2*j)%7-3)/3]}));
  const d=(j%5)/10;
  const avg=a=>a.reduce((s,v)=>s+v,0)/a.length;
  for(const mode of ['policy','group']){
    const full=avg(bets.map(t=>{
      const capital=(a,b)=>rows.reduce((s,r)=>{
        const k=r.z==='A'?a:b;
        return k===null?s:s*(1+t*((r.diff[k]??0)-d)/(1+d));
      },1);
      const ks=[-1,0,1];
      if(mode==='group')return avg(ks.flatMap(k=>[capital(k,null),capital(null,k)]));
      return (avg(ks.map(k=>capital(k,k)))+avg(ks.flatMap(a=>ks.map(b=>capital(a,b)))))/2;
    }));
    near(Math.exp(harmTest(rows,mode)(d)),full);
    const {low,high}=interval(rows,mode);
    assert(low<=high && high<=1 && low>=0);
  }
}
const args=['--k','4','--scope','policy','--tolerance-pp','2','--json'];
function invoke(input,flags,stdin){
  const p=spawnSync(process.execPath,['cli.mjs',input,...flags],{cwd:new URL('.',import.meta.url),input:stdin,encoding:'utf8'});
  if(p.error)throw p.error;
  return p;
}
for(const [name,code] of [['specialist',1],['stable',0],['sparse',3]]){
  const p=invoke('examples/'+name+'.csv',[...args,'--confirm']);
  assert.equal(p.status,code,p.stderr);
  assert.deepEqual(JSON.parse(p.stdout),run(csv(name),{confirm:true}));
}
assert.equal(invoke('-',args,csv('pilot')).status,4);
assert.equal(invoke('-',args,head+'oops').status,2);
assert.equal(invoke('examples/pilot.csv',[...args,'--scope','group']).status,2);
const pair=input=>spawnSync(process.execPath,['pair.mjs','-','baseline','revision'],
  {cwd:new URL('.',import.meta.url),input,encoding:'utf8'});
const attempts=read('examples/attempts.jsonl');
const paired=pair(attempts);
assert.equal(paired.status,0);
assert.equal(run(paired.stdout,{k:2}).tasks,2);
assert.equal(pair(attempts+'\n'+attempts).status,2);
assert.equal(pair(attempts.split('\n')[0]).status,2);
assert.equal(pair(attempts.replace('true','1')).status,2);
const html=read('Access-Lab.html');
const js=html.split('<script>')[1].split('</script>')[0];
assert(!/https?:\/\/|src=/.test(html));
assert(!js.includes('/*ENGINE*/'));
assert(!/\b(fetch|XMLHttpRequest|WebSocket)\b/.test(js));
for(const [_,id] of js.matchAll(/\$\('([^']+)'\)/g))assert(html.includes('id="'+id+'"'),id);
new Function(js);
console.log('Passed CSV rejection, subset averaging, both mixtures, row order, CLI parity, offline bundle checks.');
