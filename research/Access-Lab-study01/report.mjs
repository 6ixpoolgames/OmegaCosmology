import {readFileSync,writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
import {run} from '../Access-Lab-v0.1/migration.mjs';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
const read=f=>readFileSync(f,'utf8');
const results=JSON.parse(read('results.json')),data=JSON.parse(read('counts.json'));
const main=results.filter(r=>r.pp===2&&r.scope==='policy'&&r.phase==='full'),split=results.filter(r=>r.phase==='split');
const [header,...values]=read('transfer.csv').trim().split(/\r?\n/);
const transfers=values.map(row=>Object.fromEntries(row.split(',').map((v,i)=>[header.split(',')[i],v])));
const methods={Lab:'Access Lab 0.1',Gaffke:'Gaffke',TsengI:'Tseng · independent',TsengM:'Tseng · dependence allowed',Bootstrap:'Paired bootstrap',EB:'Empirical Bernstein+',Hoeffding:'Hoeffding+'};
const panels={GPT:'Commercial GPT migrations',SWE:'SWE-bench Lite',BCB:'BigCodeBench subset',LCB:'LiveCodeBench v5'};
const ms=Object.keys(methods),ps=Object.keys(panels),n=(a,f)=>a.filter(f).length;
const complete=(rs,m)=>n(rs,r=>r.verdict[m]!=='open');
const filters=(r,pp=2,scope='policy')=>r.pp===pp&&r.scope===scope&&r.phase==='full';
const flagged=r=>r.rates[0]<.02&&r.loss>.02;
const tally=[],transfer=[],byPanel=[],sensitivity=[];
for(const m of ms){
 const full=complete(main,m);
 tally.push([methods[m],n(main,r=>r.verdict[m]==='clear'),n(main,r=>r.verdict[m]==='harm'),main.length-full,full,complete(main.filter(r=>r.panel!=='LCB'),m)]);
 const c=transfers.filter(r=>r[m]==='clear'),h=transfers.filter(r=>r[m]==='harm');
 const x=n(c,r=>+r.holdout_max_pp>2+1e-9),y=n(h,r=>+r.holdout_frozen_pp<2-1e-9);
 transfer.push([methods[m],complete(split,m),c.length,x,h.length,y,c.length+h.length,x+y]);
 byPanel.push([methods[m],...ps.map(p=>complete(main.filter(r=>r.panel===p),m))]);
 sensitivity.push([methods[m],...[1,2,5].map(d=>complete(results.filter(r=>filters(r,d)),m)),complete(results.filter(r=>filters(r,2,'fixed')),m)]);
 for(const r of split){
  assert.ok(r.verdict[m]!=='harm'||r.validationFrozen>.02);
  assert.ok(r.verdict[m]!=='clear'||r.validationMax<.02);
 }
}
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const pp=x=>(100*x).toFixed(2);
function table(cols,rows){
 return '<div class="scroll"><table><thead><tr>'+cols.map(x=>'<th>'+esc(x)+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(x=>'<td>'+esc(x)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
}
const label=v=>v==='open'?'Unresolved':v==='harm'?'Harm':'Clear';
const tabs=main.map((r,i)=>{
 const s=split[i],p=data[r.panel],a=p.models.indexOf(r.old),b=p.models.indexOf(r.candidate);
 assert.ok(s.old===r.old&&s.candidate===r.candidate&&s.panel===r.panel);
 const csv=['task_id,group,old_hits,old_trials,new_hits,new_trials',...p.rows.map(([id,g,...x])=>[id,g,x[a],p.n,x[b],p.n].join(','))].join('\n')+'\n';
 assert.ok(!csv.split('\n').some(l=>/^[=+@-]/.test(l)));
 const output=run(csv);
 assert.ok(Math.abs(output.estimate-r.loss)<1e-10);
 const name=r.panel+' '+r.old+' → '+r.candidate;
 const list=ms.map(m=>[methods[m],label(r.verdict[m]),r.bounds[m]?pp(r.bounds[m].low):'—',r.bounds[m]?pp(r.bounds[m].high):'—',label(s.verdict[m])]);
 const budgets=t=>t.selected.map(g=>esc(g.z)+' '+(g.index<0?'keep':g.index+1)).join(' · ');
 return '<details data-panel="'+r.panel+'" data-call="'+r.verdict.Lab+'" data-cross="'+flagged(r)+'" data-split="'+flagged(s)+'"><summary><span>'+esc(name)+'</span><b>'+pp(r.loss)+' pp</b><em class="'+r.verdict.Lab+'">'+label(r.verdict.Lab)+'</em></summary><div class="box">'+
 '<p><strong>One to four tries, same budget everywhere</strong> &nbsp; '+r.rates.map(pp).join(' &nbsp; / &nbsp; ')+' pp</p><p>Highest estimated loss by group &nbsp; '+budgets(r)+'</p>'+
 table(['Method','Full data','Lower pp','Upper pp','First half'],list)+
 '<p><strong>Policy selected on half the attempts</strong> &nbsp; '+budgets(s)+'</p><p>First half '+pp(s.loss)+' pp. Frozen on remaining attempts '+pp(s.validationFrozen)+' pp. Reselecting on remaining attempts '+pp(s.validationMax)+' pp.</p>'+
 '<a download="'+r.panel+'-'+String(i+1).padStart(3,'0')+'.csv" href="data:text/csv;charset=utf-8,'+encodeURIComponent(csv)+'">Save paired counts for Access Lab ↗</a></div></details>';
}).join('\n');
const html='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Access Lab · Migration evidence</title><style>'+
read('report.css')+'</style><main><header>ACCESS LAB &nbsp; / &nbsp; COMPARATIVE STUDY 01 &nbsp; • &nbsp; 26 DEC 2026</header>'+
'<h1>What gets lost when you switch models?</h1><p class="lead">Access Lab exposed retry risks that a one-try score missed. Two stronger statistical tests resolved every case it resolved, and dozens more.</p>'+
'<nav><a href="#methods">Methods</a><a href="#repeat">Repeatability</a><a href="#explore">Inspect 188 comparisons</a><a href="README.md">Study notes</a></nav>'+
'<section><h2>88 decisions in 188 substitutions</h2><p>Each group can keep its current model or switch with a budget of one to four attempts. We measure the largest average drop in the chance that at least one attempt passes. A clear decision places that loss below 2 percentage points. A harm decision places it above 2. Larger decision counts measure how often a method takes a position.</p>'+
table(['Method','Clear','Harm','Unresolved','Decided / 188','Excl. LCB / 56'],tally)+
'<p>Gaffke resolved 34 additional comparisons and Tseng under independent runs resolved 49 more than Access Lab. Neither contradicted any of its decisions. These procedures rely on different assumptions. The data cannot establish an accuracy ranking.</p></section>'+
'<aside><header>CASE STUDY &nbsp; / &nbsp; 900 QUESTIONS</header><h2>GPT-5.5 → GPT-5.6 Sol</h2><p>At one attempt, average strict coverage fell <strong>0.96 points</strong>. With four attempts the average fell 1.87 points. At four attempts, the candidate lost 5.15 points on instruction following and 8.84 on hard math. Keeping the incumbent for the knowledge questions removes the offsetting gain.</p><p>That combination lost <strong>2.70 points</strong> across all tasks. The same rule selected on half the calls lost 2.58 points on the rest. All seven methods left the full comparison unresolved. Access Lab’s interval was 0.45 to 4.89 points.</p></aside>'+
'<section id="methods"><h2>Decisions by panel</h2>'+table(['Method','GPT / 6','SWE / 40','BCB / 10','LCB / 132'],byPanel)+
'<p>GPT uses 50 attempts per item. SWE-bench Lite uses 16 patch attempts, and the BigCodeBench subset uses 300. LiveCodeBench trial counts are reconstructed from score increments and the documented ten-sample setup. Its 132 comparisons dominate pooled totals.</p>'+
'<h3>What changes the ranking?</h3><p>Access Lab and the two concentration bounds work on paired task scores. Gaffke assumes independent, identically distributed tasks here. Tseng uses independent repetitions on a fixed suite and can exploit more attempts. The second variant allows dependence between models. The bootstrap is approximate. The final column below forces a common retry budget across groups.</p>'+
table(['Method','1 pp','2 pp','5 pp','Common budget · 2 pp'],sensitivity)+'</section>'+
'<section id="repeat"><h2>Do the decisions hold up?</h2><p>On half the attempts, 19 of 113 substitutions that looked acceptable at one try crossed the margin with group-specific retries. Frozen and applied to the other half, 15 of the 19 still crossed. Access Lab did not certify harm in any of these 19.</p>'+
'<p>All methods’ decisive calls on half the attempts agreed with the corresponding held-out estimates. The next check used 12 overlapping random splits by task. We compared a clear call with the worst loss on held-out tasks and a harm call with the loss under the policy fixed on the discovery tasks.</p>'+
table(['Method','Half attempts · calls','Half tasks · clear','Misses','Harm','Misses','Calls / 2,256','All misses'],transfer)+
'<p>A miss means a held-out point estimate crossed the line in the opposite direction. The reselected maximum can be biased upward. These exploratory splits reuse tasks and model pairs. They cannot establish false-positive rates. Fixed-suite confidence guarantees do not extend to new tasks.</p></section>'+
'<section id="explore"><h2>Inspect each substitution</h2><p>Open a row to inspect all methods and download paired counts. Positive losses favor the incumbent. “Keep” leaves a group untouched. The Gaffke calculation tests the margin directly, so its interval columns are blank.</p>'+
'<div class="filters"><label>Panel<select id="panel"><option value="">All panels</option>'+ps.map(p=>'<option value="'+p+'">'+panels[p]+'</option>').join('')+'</select></label><label>Access Lab<select id="call"><option value="">All calls</option><option value="clear">Clear</option><option value="harm">Harm</option><option value="open">Unresolved</option></select></label><label>One-try gap<select id="gap"><option value="">All</option><option value="cross">Full data</option><option value="split">First half</option></select></label><label>Model<input id="query" placeholder="Filter names"></label></div><p id="count">188 comparisons</p>'+
tabs+'</section><footer>Retrospective benchmark analysis · 2,228 tasks · 188 directed substitutions · <a href="pairs.csv">Complete results CSV</a> · <a href="PROTOCOL.md">Protocol</a></footer></main>'+
'<script>const get=id=>document.getElementById(id);function filter(){let n=0;for(const e of document.querySelectorAll("details")){const d=e.dataset;const ok=(!get("panel").value||d.panel===get("panel").value)&&(!get("call").value||d.call===get("call").value)&&(!get("gap").value||d[get("gap").value]==="true")&&e.querySelector("summary span").textContent.toLowerCase().includes(get("query").value.trim().toLowerCase());e.hidden=!ok;if(ok)n++}get("count").textContent=n+" of 188 comparisons"}document.addEventListener("input",filter);filter();</script></html>';
writeFileSync('Report.html',html);
console.log('Counts',tally,'Held-out checks',transfer);

