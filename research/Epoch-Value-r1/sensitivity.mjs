// Exact sensitivity to any linear mixture of the two held-out evaluation losses.
// These are exploratory checks. The primary gate remains the 50:50 objective.
import {readFileSync,writeFileSync} from "node:fs";
import assert from "node:assert/strict";
const avg = a=>a.reduce((x,y)=>x+y,0)/a.length;
const line = obj=>[obj.general,obj.domain];
const value = (l,w)=>l[0]+w*(l[1]-l[0]);
const cross = (a,b)=>{
  const g=a[0]-b[0],d=a[1]-b[1];
  return g/(g-d);
};
const inUnit = x=>x>=0 && x<=1;
const critical = all => [...new Set([0,1,...all.flatMap((a,i)=>all.slice(i+1).map(b=>cross(a,b))).filter(inUnit)])].sort((x,y)=>x-y);
const minValue = (all,w)=>Math.min(...all.map(l=>value(l,w)));
const lineMean = lines=>[0,1].map(i=>avg(lines.map(l=>l[i])));
const id = r=>[r.family,r.stream,r.epoch];

for (const dir of process.argv.slice(2)) {
  const data=readFileSync(dir+'/paired.jsonl','utf8').trim().split(/\r?\n/).map(s=>JSON.parse(s));
  assert.equal(data.length,24);
  const choices=data.map(r=>[line(r.G),line(r.R)]);
  const policy=cutoff=>lineMean(data.map(r=>line(r.epoch<=cutoff?r.R:r.G)));
  const schedules=[0,1,2,4,8].map(policy);
  const ceiling=(policies,w)=>minValue(policies,w)-avg(choices.map(arms=>minValue(arms,w)));
  // Between adjacent schedule intersections the best fixed schedule is linear
  // and the average oracle loss is concave. Their difference is convex there.
  const maximum=policies=>{
    const result=critical(policies).map(w=>({w,h:ceiling(policies,w)})).sort((a,b)=>b.h-a.h)[0];
    for(let j=0;j<=1000;j++) assert.ok(result.h+1e-10>=ceiling(policies,j/1000));
    return result;
  };
  // Determine the whole interval in which replay can match the best fresh action.
  const winning=data.map(r=>{
    const fresh=[line(r.F),line(r.G)], replay=line(r.R);
    const advantage=w=>minValue(fresh,w)-value(replay,w);
    const peak=critical(fresh).map(w=>({w,delta:advantage(w)})).sort((a,b)=>b.delta-a.delta)[0];
    const feasible=critical([...fresh,replay]).filter(w=>advantage(w)>=-1e-12);
    return {id:id(r),peak,interval:feasible.length?[Math.min(...feasible),Math.max(...feasible)]:null};
  });
  const endpoint = key=>{
    const wins = (a,b)=>data.filter(r=>r[a][key]<r[b][key]);
    const Rwins=wins("R","G");
    const counts = Object.fromEntries(["R","G","F"].map(arm=>[arm,wins(arm,"parent").length]));
    const byEpoch=[1,2,4,8].map(e=>{
      const group=data.filter(r=>r.epoch===e);
      return {e,Rwins:Rwins.filter(r=>r.epoch===e).length,...Object.fromEntries(["parent","R","G","F"].map(arm=>[arm,avg(group.map(r=>r[arm][key]))]))};
    });
    return {RbeatsG:Rwins.length,FbeatsR:wins("F","R").length,FbeatsG:wins("F","G").length,
      improvedVsParent:counts, RwinsDespiteWorsening:Rwins.filter(r=>r.R[key]>r.parent[key]).length,byEpoch};
  };
  const results={constantMax:maximum([schedules[0],schedules[4]]),scheduleMax:maximum(schedules),
    domain:endpoint("domain"),general:endpoint("general"),replayViableWithBothFresh:winning.filter(o=>o.peak.delta>0),
    allMargins:winning};
  writeFileSync(dir+'/sensitivity.json',JSON.stringify(results,null,2)+'\n');
  console.log(dir,results.constantMax,results.scheduleMax,results.domain,results.general,results.replayViableWithBothFresh);
}

