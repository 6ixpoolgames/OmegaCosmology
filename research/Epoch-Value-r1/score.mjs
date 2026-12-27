// node score.mjs [results directory]. Consumes completed families only.
import { readFileSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import assert from "node:assert/strict";
import { join } from "node:path";
const dir=process.argv[2] || 'offline', file=join(dir,"paired.jsonl");
const verified=JSON.parse(execFileSync(process.execPath,["verify.mjs",file],{encoding:"utf8"}));
const load=name=>readFileSync(join(dir,name),"utf8").trim().split(/\r?\n/).map(s=>JSON.parse(s));
const rows=load('paired.jsonl'),logs=load("log.jsonl").filter(s=>s.train_tokens);
assert.equal(logs.length,3);
assert.ok(load("log.jsonl").filter(s=>s.script).every(s=>s.script===load("log.jsonl")[0].script));
const sum=a=>a.reduce((x,y)=>x+y,0);
const avg=(arr,fn=x=>x)=>sum(arr.map(fn))/arr.length;
const score=(r,arm,w=.5)=>r[arm].domain*w+r[arm].general*(1-w);
const delta=(r,w=.5)=>score(r,'G',w)-score(r,'R',w);
const best=(r,w=.5)=>delta(r,w)>0?"R":"G";
const probe=(r,w=.5)=>score(r,"probeR",w)<score(r,"probeG",w)?"R":"G";
const aligned=r=>r.alignR>r.alignG?"R":"G";
const boundary=r=>{
  const g=delta(r,0),d=delta(r,1);
  return g*d<0 ? -g/(d-g) : null;
};
const compare=(arr,w=.5)=>{
  const cost=(r,choice)=>score(r,choice,w)-score(r,best(r,w),w);
  const evalRule=fn=>({wrong:arr.filter(r=>cost(r,fn(r))>0).length,regret:avg(arr,r=>cost(r,fn(r)))});
  const fixed=Math.min(...["R","G"].map(c=>evalRule(()=>c).regret));
  const schedule=Math.min(...[0,1,2,4,8].map(c=>evalRule(r=>r.epoch<=c?"R":"G").regret));
  return {w,n:arr.length,Rwins:arr.filter(r=>best(r,w)==="R").length,delta:avg(arr,r=>delta(r,w)),fixed,schedule,
      GminusF:avg(arr,r=>score(r,'G',w)-score(r,'F',w)),RminusF:avg(arr,r=>score(r,'R',w)-score(r,'F',w)),
      Rgain:avg(arr,r=>score(r,'parent',w)-score(r,'R',w)),Ggain:avg(arr,r=>score(r,'parent',w)-score(r,'G',w)),
      probe:evalRule(r=>probe(r,w)),...(w===.5?{alignment:evalRule(aligned)}:{})};
};
const overall=compare(rows);
const match=(x,y)=>assert.ok(Math.abs(x-y)<1e-10);
match(overall.fixed,verified.overall.mix.oracleHeadroomVsBestConstant);
match(overall.schedule,verified.overall.bestThresholdWithinSubset.meanRegret);
match(overall.probe.regret,verified.overall.mix.meanRegret.probe);
const partner=(r,arm,domain)=>{
  const vec=k=>r[k].slice(domain*32,domain*32+32);
  const a=vec('cal0'),b=vec('cal8'+arm),c=vec('calEnd'+arm);
  assert.ok([a,b,c].every(v=>v.length===32 && v.every(x=>Number.isFinite(x)&&x>0)));
  const x=b.map((v,i)=>1-v/a[i]), y=c.map((v,i)=>1-v/b[i]);
  const mx=avg(x),my=avg(y);
  const cov=offset=>avg(x,(v,i)=>(v-mx)*(y[offset(i)]-my));
  const observed=cov(i=>i^1);
  const same=cov(i=>i);
  // The expected paired covariance under uniform random matching of distinct excerpts.
  const nullMean=-same/(x.length-1);
  const pairedExcess=observed-nullMean;
  const spread=Math.sqrt(covariance(x)*covariance(y));
  function covariance(z){const m=avg(z);return avg(z,v=>(v-m)**2);}
  return {same,observed,nullMean,pairedExcess,standardized:spread?pairedExcess/spread:0};
};
const structure=[];
for(const arm of ["R","G"]) for (const domain of [0,1]){
  const stat=rows.map(r=>partner(r,arm,domain));
  const means=Object.fromEntries(Object.keys(stat[0]).map(k=>[k,avg(stat,s=>s[k])]));
  structure.push({arm,domain, ...means, byFamily:[0,1,2].map(f=>avg(stat.filter((s,i)=>rows[i].family===f),s=>s.standardized))});
}
const trainingSeconds=r=>r.seconds.Rfirst+r.seconds.Rnext7+r.seconds.Rrest;
const costExtra=r=>{
  const t=r.seconds,discard=probe(r)==="R"?"G":"R";
  // Trial G first, save it, restore the parent, then try R. Estimate a second
  // snapshot with the parent copy time. Restore G only if actually selected.
  return 2*t.copy+t.Rrestore+(discard==="R"?t.Grestore:0)+t[discard+"first"]+t[discard+"next7"]+t.Reval+t.Geval;
};
const timings={trainTokens:sum(logs.map(s=>s.train_tokens)),elapsedS:sum(logs.map(s=>s.seconds)),
    peakMiB:Math.max(...logs.map(s=>s.peak_mib)),trainBlockS:avg(rows,trainingSeconds),
    estimatedExtraProbeS:avg(rows,costExtra),gradientS:avg(rows,r=>r.seconds.gradient),
    estimatedExtraProbeFraction:avg(rows,costExtra)/avg(rows,trainingSeconds)};
const mixGrid=Array.from({length:101},(_,k)=>compare(rows,k/100));
const summary={overall,thresholdHeldOut:verified.overall.mixMeanRegret.thresholdHeldOut,perEpochHeldOut:verified.overall.mixMeanRegret.perEpochHeldOut,
    byEpoch:[1,2,4,8].map(epoch=>({epoch,...compare(rows.filter(r=>r.epoch===epoch))})),
    byFamily:[0,1,2].map(family=>({family,...compare(rows.filter(r=>r.family===family))})),
    sensitivity:mixGrid.filter((s,i)=>i%25===0),structure,timings,
    crossing:rows.map(boundary).filter(x=>x!==null).sort((a,b)=>a-b)};
const csv=(name,table)=>writeFileSync(join(dir,name),table.map(row=>row.join(",")).join("\n")+"\n");
csv('weights.csv',[['domain_weight','R_wins','G_minus_R','fixed_headroom','schedule_headroom','probe_regret'],
  ...mixGrid.map(s=>[s.w,s.Rwins,s.delta,s.fixed,s.schedule,s.probe.regret])]);
csv('decisions.csv',[['family','stream','epoch','parent','R','G','F','G_minus_R','domain_margin','general_margin','switch_weight','best','probe','alignment','probe_margin','G_minus_F','R_minus_F'],
  ...rows.map(r=>[r.family,r.stream,r.epoch,...['parent','R','G','F'].map(s=>score(r,s)),delta(r),delta(r,1),delta(r,0),
    boundary(r),best(r),probe(r),aligned(r),score(r,'probeG')-score(r,'probeR'),score(r,'G')-score(r,'F'),score(r,'R')-score(r,'F')])]);
for (const [name,obj] of Object.entries({summary,verified})) writeFileSync(join(dir,name+'.json'), JSON.stringify(obj,null,2)+'\n');
console.log(JSON.stringify(summary,null,2));

