// Read only public score tables. No vendor code or generations are fetched.
import {execFileSync} from 'node:child_process';
import {writeFileSync,readFileSync,existsSync} from 'node:fs';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
const sha=x=>createHash('sha256').update(x).digest('hex');
const meta={},data={};
const old=existsSync('manifest.json')?JSON.parse(readFileSync('manifest.json')):null;
function fetchScores(name,repo,rev,path){
 const url='https://raw.githubusercontent.com/'+repo+'/'+rev+'/'+path;
 const bytes=execFileSync('curl',['-fsS','--max-time','90','--retry','2',url],{maxBuffer:10000000});
 meta[name]={url,bytes:bytes.length,sha256:sha(bytes)};
 if(old)assert.deepEqual(meta[name],old.sources[name]);
 return bytes.toString('utf8');
}
const osca=path=>JSON.parse(fetchScores(path,'LeiLiLab/OSCA','d85561726721aa01fc438f200781ef0396e195f4',path+'.json'));
function panel(name,n,models,rows,matching=false){
 rows.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
 assert.equal(new Set(rows.map(x=>x[0])).size,rows.length);
 assert.equal(new Set(models).size,models.length);
 for(const [id,group,...hits] of rows){
  assert.ok(id && group && !/[,"\n\r]/.test(id+group));
  assert.equal(hits.length,models.length);
  for(const h of hits)assert.ok(Number.isInteger(h)&&h>=0&&h<=n,'invalid count '+id+' '+h);
 }
 const pairs=[];
 for(let i=0;i<models.length;i++)for(let j=0;j<models.length;j++){
  if(i===j)continue;
  if(matching && models[i].split('_').slice(1).join('_')!==models[j].split('_').slice(1).join('_'))continue;
  pairs.push([i,j]);
 }
 data[name]={n,models,rows,pairs};
 console.log(name,n,models.length,rows.length,pairs.length,[...Map.groupBy(rows,r=>r[1])].map(([g,rs])=>[g,rs.length]));
}
const input=fetchScores('GPT','WenJing95/gpt-regression-data','c0e84807e803e33dca9b5f11cae9613939d21b60','scores/item_scores.csv');
const [head,...lines]=input.trim().split(/\r?\n/);
assert.ok(head.startsWith('benchmark,model,item_id,n,strict_correct_n,strict_score'));
const columns=['gpt-5.4','gpt-5.5','gpt-5.6-sol'],items=new Map();
for(const l of lines){
 const [g,m,id,n,h,s]=l.split(',');
 assert.ok(columns.includes(m)&&+n===50&&h!==''&& +s=== +h/50);
 if(!items.has(id))items.set(id,[id,g]);
 const r=items.get(id);assert.equal(r[1],g);
 const j=2+columns.indexOf(m);assert.equal(r[j],undefined);r[j]=+h;
}
assert.equal(items.size,900);panel('GPT',50,columns,[...items.values()]);
for(const [name,key,n] of [['SWE','swebench_agentless',16],['BCB','bcb_results',300]]){
 const d=osca(key),labels=d.settings.map(o=>o.name);
 assert.ok(d.settings.every(o=>o.runs===n));
 if(name==='SWE'){
  assert.deepEqual(d.training_instances,d.testing_instances);
  assert.deepEqual(d.train,d.test);
 }
 const rows=[];
 for(const side of (name==='SWE'?['test']:['train','test'])){
  const ids=d[side+'ing_instances'];
  for(let j=0;j<labels.length;j++)assert.equal(d[side][j].length,ids.length);
  for(const [i,id] of ids.entries()){
   const g=name==='BCB'?'all':id.startsWith('django__')?'django':id.startsWith('sympy__')?'sympy':'other';
   rows.push([id,g,...labels.map((_,j)=>d[side][j][i])]);
  }
 }
 assert.equal(rows.length,name==='SWE'?300:148); panel(name,n,labels,rows,true);
}
const raw=JSON.parse(fetchScores('LCB','LiveCodeBench/livecodebench.github.io','f186ab5041d6b768733b8ae8145151c867942134','build/v5.json'));
const cfg=raw.models.map(x=>x.model_repr).filter(x=>/^(GPT-4|Claude-|Gemini-|Mistral-|Codestral-)/.test(x))
 .filter(x=>raw.performances.some(r=>r.model===x && r['pass@1']>0 && r['pass@1']<100));
assert.equal(cfg.length,12);
const tasks=new Map();
for(const r of raw.performances){
 const j=cfg.indexOf(r.model);
 if(j<0)continue;
 const id=r.question_id;
 if(!tasks.has(id))tasks.set(id,[id,r.platform]);
 const row=tasks.get(id);assert.equal(row[1],r.platform);assert.equal(row[2+j],undefined);
 assert.ok(typeof r['pass@1']==='number');row[2+j]=r['pass@1']/10;
}
assert.equal(tasks.size,880);panel('LCB',10,cfg,[...tasks.values()]);
const payload=JSON.stringify(data)+'\n';
const manifest={protocol:sha(readFileSync('PROTOCOL.md')),sources:meta,counts:sha(payload)};
if(old)assert.deepEqual(manifest,old);
writeFileSync('counts.json',payload);writeFileSync('manifest.json',JSON.stringify(manifest,null,2)+'\n');

