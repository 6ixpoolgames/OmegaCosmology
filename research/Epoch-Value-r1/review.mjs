// Compare measured outcomes only after both integrity checks pass.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
const mean = a => a.reduce((s,y)=>s+y,0)/a.length;
for(const root of process.argv.slice(2)){
  const get = name => readFileSync(root+"/"+name,"utf8");
  const integrity = JSON.parse(get("integrity.json"));
  const r = JSON.parse(get("summary.json")), v=JSON.parse(get("verified.json"));
  const labels=get("paired.jsonl");
  assert.equal(createHash("sha256").update(labels).digest("hex"),integrity.labels_sha256);
  const rows=labels.trim().split(/\r?\n/).map(x=>JSON.parse(x));
  console.log(root.toUpperCase());
  console.log('Decisions, headroom, average regret, components, costs',r.overall,r.thresholdHeldOut,r.perEpochHeldOut);
  const m=r.byEpoch.map(o=>[o.epoch,o.Rwins,o.delta,o.GminusF,o.RminusF,o.Rgain,o.Ggain]);
  console.log('epoch Rwins G-R G-F R-F gains R G',m.map(u=>u.map(x=>+x.toFixed(6))));
  console.log('Family, Rwins, margin, headroom, schedule, held-out cutoff', r.byFamily.map((o,i)=>[
    o.family,o.Rwins,+o.delta.toFixed(5),+o.fixed.toFixed(5),+o.schedule.toFixed(5),v.byFamily[i].heldOutFit.cutoff]));
  console.log('Components', ['domain','general'].map(k=>[k,v.overall[k].full,v.overall[k].meanDeltaGMinusR]));
  console.log('Mixture',v.overall.mix.meanLoss,v.overall.mix.fullByProbe,v.overall.bestThresholdWithinSubset);
  console.log('Timings',r.timings);
  console.log('Matched excess by arm and domain',r.structure.map(s=>[s.arm,s.domain,...[s.standardized,...s.byFamily].map(x=>+x.toFixed(5))]));
  console.log('Intervals', r.crossing.length, r.crossing.slice(0,1),r.crossing.slice(-1));
  // An exact scan of the piecewise-linear upper envelope for a constant action.
  // Max headroom occurs at an endpoint or where mean action preference changes.
  const d=rows.map(o=>o.G.domain-o.R.domain),g=rows.map(o=>o.G.general-o.R.general);
  const w=-mean(g)/(mean(d)-mean(g));
  const evalH=w=>{
    const v=g.map((x,i)=>x*(1-w)+d[i]*w);
    return [w,(mean(v.map(Math.abs))-Math.abs(mean(v)))/2];
  };
  const h=[0,1,w].filter(x=>x>=0&&x<=1).map(evalH).sort((x,y)=>y[1]-x[1]);
  console.log('Sensitivity maximum H (weight,H)',h[0]);
  const weights=get("weights.csv").trim().split(/\r?\n/).slice(1).map(row=>row.split(",").map(Number));
  console.log('Maximum schedule headroom on grid', weights.sort((a,b)=>b[4]-a[4])[0]);
  console.log('Fresh-vs-domain control', rows.filter(o=>o.F.domain+o.F.general < o.R.domain+o.R.general).length,
    'F beats R,', rows.filter(o=>o.F.domain+o.F.general < o.G.domain+o.G.general).length,'F beats G');
  console.log('Worst to best replay margins',Math.min(...v.decisions.map(x=>x.delta)),Math.max(...v.decisions.map(x=>x.delta)));
}

