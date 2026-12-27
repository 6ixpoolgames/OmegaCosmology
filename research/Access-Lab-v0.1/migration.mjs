import {coverage, upper, point} from './audit.mjs';

export const version='0.1.0';
export const fields=['task_id','group','old_hits','old_trials','new_hits','new_trials'];
export const bets=[1,.7,.4,.2,.1,.05,.025,.0125,.00625];
const alpha=.025;
const bad=message=>{throw new Error(message)};
function csvLine(s,n) {
  const out=[];
  let word='',quote=false,end=false;
  for(let i=0;i<s.length;i++){
    const c=s[i];
    if(quote) {
      if(c!=='"') word+=c;
      else if(s[i+1]==='"'){word+='"';i++}
      else {quote=false;end=true}
    } else if(c===','){out.push(word.trim());word='';end=false}
    else if(c==='"' && word==='' && !end) quote=true;
    else if(c==='"'||end) bad('Line '+n+' has invalid CSV quoting.');
    else word+=c;
  }
  if(quote) bad('Line '+n+' has an unclosed quote. Use one line per task.');
  out.push(word.trim());
  return out;
}
export function parseCSV(text) {
  if(typeof text!=='string'||text.length>24000000) bad('Use a UTF-8 CSV up to 24 MB.');
  const lines=text.replace(/^\uFEFF/,'').split(/\r\n?|\n/);
  const headers=csvLine(lines[0],1);
  if(new Set(headers).size!==headers.length || headers.some(h=>!fields.includes(h)) ||
     fields.some(h=>h!=='group' && !headers.includes(h))) bad('Expected headers '+fields.join(',')+'. Only group may be omitted.');
  const seen=new Set(), groups=new Set(), rows=[];
  for(let i=1;i<lines.length;i++){
    if(!lines[i].trim())continue;
    const values=csvLine(lines[i],i+1);
    const fail=m=>bad('Line '+(i+1)+' — '+m);
    if(values.length!==headers.length) fail('Wrong number of columns.');
    const v=Object.fromEntries(headers.map((h,j)=>[h,values[j]]));
    v.group??='All tasks';
    for(const field of ['task_id','group']) if(!v[field] || v[field].length>150 || /[\x00-\x1f\x7f\uFFFD]/.test(v[field])) fail('Invalid '+field+'.');
    if(seen.has(v.task_id))fail('Duplicate task_id. Combine attempts from one task into one row.');
    seen.add(v.task_id); groups.add(v.group);
    if(groups.size>100)fail('At most 100 predeclared groups. Avoid per-task labels.');
    for(const field of fields.slice(2)){
      if(!/^\d+$/.test(v[field])||Number(v[field])>100000000)fail('Use whole counts from 0 to 100000000 for '+field+'.');
      v[field]=Number(v[field]);
    }
    for(const side of ['old','new']){
      if(!v[side+'_trials'] || v[side+'_hits']>v[side+'_trials']) fail('Check '+side+' counts. Trials must be positive and at least as large as hits.');
    }
    rows.push(v);
    if(rows.length>100000)fail('Maximum file size is 100,000 tasks.');
  }
  if(!rows.length)bad('No paired tasks.');
  // Stable iteration. No test uses the ordering or content of identifiers.
  return rows.sort((a,b)=>a.task_id<b.task_id?-1:a.task_id>b.task_id?1:0);
}
function logMean(a){
  const m=Math.max(...a);
  if(m===-Infinity)return m;
  return m+Math.log(a.reduce((s,x)=>s+Math.exp(x-m),0)/a.length);
}
// Average a fixed prior over policies, computed without enumerating their cross product.
// Logs avoid underflow. The null is loss <= d. No score ordering or holdout fitting.
export function harmTest(rows,scope='policy'){
  const width=rows[0].diff.length;
  const groups=new Map();
  for(const {z,diff} of rows) {
    if(!groups.has(z))groups.set(z,new Map());
    const h=groups.get(z), key=diff.join(',');
    if(!h.has(key)) h.set(key,{v:[0,...diff],n:0});
    h.get(key).n++;
  }
  return d=>logMean(bets.map(t=>{
    const individual=[],common=Array(width+1).fill(0);
    for(const hist of groups.values()){
      const logs=Array(width+1).fill(0);
      for(const {v,n} of hist.values()) for(let k=0;k<=width;k++)
        logs[k]+=n*Math.log1p(t*((v[k]-d)/(1+d)));
      individual.push(logMean(logs));
      for(let k=0;k<=width;k++)common[k]+=logs[k];
    }
    if(scope==='group') return logMean(individual);
    return logMean([logMean(common),individual.reduce((a,b)=>a+b,0)]);
  }));
}
export function interval(rows,scope='policy'){
  if(!['policy','group'].includes(scope))bad('Choose policy or group.');
  const parts=Map.groupBy(rows,r=>r.z);
  const bounds=scope==='group'?[...parts.values()]:[rows];
  const high=Math.max(...bounds.map(rs=>upper(rs,alpha,bets)));
  const harm=harmTest(rows,scope);
  let a=0,b=1;
  for(let i=0;i<40;i++){
    const x=(a+b)/2;
    if(harm(x)>=-Math.log(alpha))a=x;
    else b=x;
  }
  return {low:a,high};
}
const average=v=>v.reduce((s,x)=>s+x,0)/v.length;
function profile(rows,k){
  return Array.from({length:k},(_,j)=>{
    const old=average(rows.map(r=>r.old[j])), candidate=average(rows.map(r=>r.candidate[j]));
    return {k:j+1,old,candidate,loss:old-candidate};
  });
}
export function run(csv,{k=4,tolerancePP=2,scope='policy',confirm=false}={}){
  if(!Number.isInteger(k)||k<1||k>16)bad('Retry budget must be a whole number from 1 to 16.');
  if(!Number.isFinite(tolerancePP)||tolerancePP<=0||tolerancePP>=100)bad('Tolerance must be above 0 and below 100 percentage points.');
  if(typeof confirm!=='boolean')bad('Confirm must be boolean.');
  if(!['policy','group','fixed'].includes(scope))bad('Choose policy, fixed or group.');
  const data=parseCSV(csv);
  const available=data.reduce((n,v)=>Math.min(n,v.old_trials,v.new_trials),Infinity);
  if(available<k)bad('The smallest paired sample has '+available+' attempt(s). Set the maximum to '+available+' or collect more trials. No tasks were dropped.');
  const rows=data.map(v=>{
    const curve=side=>Array.from({length:k},(_,j)=>coverage([{hits:v[side+'_hits'],trials:v[side+'_trials']}],[j+1]));
    const old=curve('old'), candidate=curve('new');
    return {z:v.group,old,candidate,diff:old.map((s,j)=>s-candidate[j])};
  });
  const groups=Array.from(Map.groupBy(rows,r=>r.z),([name,rs])=>{
    const curves=profile(rs,k);
    const worst=curves.reduce((p,c)=>c.loss>p.loss?c:p,{k:0,loss:0});
    return {name,tasks:rs.length,worstK:worst.k,loss:worst.loss,curves};
  }).sort((a,b)=>b.loss-a.loss || (a.name<b.name?-1:a.name>b.name?1:0));
  const tested=scope==='fixed'?rows.map(r=>({z:'all',diff:r.diff})):rows;
  const estimate=scope==='group'?groups[0].loss:point(tested).loss;
  const {low,high}=interval(tested,scope==='fixed'?'policy':scope);
  const verdict=low>high?'conflict':high<tolerancePP/100?'clear':low>tolerancePP/100?'harm':'inconclusive';
  const calls=data.reduce((n,v)=>n+v.old_trials+v.new_trials,0);
  return {version,scope,k,tolerancePP,tasks:rows.length,calls,confidence:.95,estimate,low,high,
    status:confirm?verdict:'exploratory',comparison:verdict,confirmedDesign:confirm,
    curves:profile(rows,k),groups};
}
