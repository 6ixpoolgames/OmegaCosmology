const $=id=>document.getElementById(id);
const format=n=>n.toLocaleString('en-US');
const pc=x=>(x*100).toFixed(2)+'%';
const pp=x=>(x*100).toFixed(2);
const signed=x=>(x>0?'+':'')+pp(x);
const safe=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const scopes={
  policy:'Each group can choose its own attempt count or skip the model. Measure the largest average loss at the observed task mix.',
  fixed:'Use one attempt count for every task. Gains in one group can offset losses in another.',
  group:'Measure the largest loss within any recorded group, at any tested attempt count.'
};
const titles={clear:'Within tolerance',harm:'Loss exceeds tolerance',inconclusive:'More evidence needed',conflict:'Conflicting evidence'};
const colors={clear:'#11745a',harm:'#af3c25',inconclusive:'#865410',conflict:'#753179'};
const sampleNotes={specialist:'Paired synthetic specialists. The stronger model depends on task type. Try one global retry budget on these same rows.',
  stable:'Independent synthetic attempts with identical underlying rates for both models.',
  sparse:'Only 64 paired synthetic tasks. This example illustrates a wide interval.',
  pilot:'64 arithmetic tasks from the local pilot. Gemma 4 E4B to Qwen3.5 9B, plain prompts. Exploratory data.'};
let dataset='',sourceName='',demo='',latest=null,serial=0;
function invalidate(message){
  latest=null;
  $('json').disabled=$('print').disabled=true;
  $('output').hidden=true;
  $('problem').textContent=message;
  $('problem').hidden=!message;
}
function save(name,content,type){
  const url=URL.createObjectURL(new Blob([content],{type}));
  const el=document.createElement('a');
  el.href=url;el.download=name;document.body.append(el);el.click();el.remove();
  setTimeout(()=>URL.revokeObjectURL(url),1200);
}
function chart(c){
  return '<div aria-hidden="true" class="minibar"><i style="background:#325dba;width:'+pc(c.old)+'"></i><i style="background:#137b64;width:'+pc(c.candidate)+'"></i></div>';
}
function curveTable(curves) {
  const rows=curves.map(c=>'<tr><td>'+c.k+'</td><td>'+pc(c.old)+'</td><td>'+pc(c.candidate)+'</td><td>'+chart(c)+'</td><td class="'+(c.loss>0?'loss':'gain')+'">'+signed(c.loss)+'</td></tr>').join('');
  return '<div class="tablewrap"><table><thead><tr><th>Attempts</th><th><span class="legendv" style="background:#325dba"></span>Current</th><th><span class="legendv" style="background:#137b64"></span>Candidate</th><th>0 – 100%</th><th>Drop (pp)</th></tr></thead><tbody>'+rows+'</tbody></table></div>';
}
function draw(r) {
  const flag=r.comparison,mode=r.confirmedDesign?'Confirmed design':demo==='pilot'||!demo?'Exploratory only':'Synthetic example';
  const range=Math.min(100,Math.max(1,Math.ceil(1.2*Math.max(r.high*100,r.estimate*100,r.tolerancePP))));
  const scale=x=>pc(100*x/range);
  const intervalText=flag==='conflict'?'Review':pp(r.low)+' – '+pp(r.high);
  const lead=flag==='clear'?'The upper bound is below the limit for this scope.':
     flag==='harm'?'The lower bound exceeds the limit. Review the affected workflows.':
     flag==='conflict'?'Both directional tests triggered. Withhold a decision and review the design.':
     'This sample cannot settle which side of the limit the loss falls on.';
  const rows=r.groups.map(g=>'<tr><td>'+safe(g.name)+'</td><td>'+format(g.tasks)+'</td><td>'+(g.worstK||'—')+'</td><td class="'+(100*g.loss>r.tolerancePP?'loss':'')+'">'+pp(g.loss)+'</td></tr>').join('');
  const groupTitle=r.scope==='fixed'?'Group checks outside the global verdict':'Where the estimate comes from';
  const panels=r.groups.map(g=>'<details><summary>'+safe(g.name)+' · '+format(g.tasks)+' tasks</summary>'+curveTable(g.curves)+'</details>').join('');
  const best=r.groups[0];
  const hint=r.scope==='fixed'&&best.loss>r.tolerancePP/100?'The global comparison averages across groups. At least one group has an observed drop above the limit.':
    r.scope==='policy'?'A group can bypass the model. Improvements elsewhere need not compensate a workflow that uses it selectively.':
    r.scope==='group'?'This comparison protects the most affected recorded group, regardless of its share of tasks.':'The same retry budget applies to all tasks.';
  const note=r.confirmedDesign?'This decision covers only verified success under your declared assumptions.':'No release decision issued. '+(demo?'This dataset is a demonstration.':'Use fresh paired data and confirm a predeclared design to issue a decision.');
  $('output').innerHTML='<article id="summary" style="--tone:'+colors[flag]+'"><div class="between"><div class="upper">'+mode+' · '+safe(r.scope)+'</div><span class="sub">'+format(r.tasks)+' tasks · '+format(r.calls)+' attempts</span></div>'+
    '<div class="status">'+titles[flag]+'</div>'+lead+
    '<div class="metrics"><div><small>Loss estimate</small><b>'+pp(r.estimate)+' pp</b></div><div><small>95% interval (pp)</small><b>'+intervalText+'</b></div><div><small>Limit</small><b>'+r.tolerancePP+' pp</b></div></div>'+
    (flag==='conflict'?'':'<div id="scale"><div class="track"><div class="band" style="left:'+scale(r.low)+';width:'+scale(r.high-r.low)+'"></div><div class="dot" style="left:'+scale(r.estimate)+'"></div><div class="cut" style="left:'+scale(r.tolerancePP/100)+'"></div></div><div class="legend"><span>0</span><span>● Estimate &nbsp; ▬ Interval &nbsp; ┆ Limit</span><span>'+range+' pp</span></div></div>')+
    '<p class="banner">'+note+'</p><p class="sub">'+safe(sourceName)+' · Maximum '+r.k+' attempts</p></article>'+
    '<article><h2>Coverage by retry budget</h2><p class="sub">All tasks combined. A positive drop favors the current model.</p>'+curveTable(r.curves)+'<p class="banner">'+hint+'</p></article>'+
    '<article><h2>'+groupTitle+'</h2><p class="sub">Largest observed drop per group. A dash means no positive drop. These rows are descriptive, without individual confidence guarantees.</p><div class="tablewrap"><table><thead><tr><th>Group</th><th>Tasks</th><th>Attempts</th><th>Drop (pp)</th></tr></thead><tbody>'+rows+'</tbody></table></div>'+panels+'</article>';
  $('output').hidden=false;
  $('problem').hidden=true;
  $('json').disabled=$('print').disabled=false;
  latest={...r,datasetType:demo||'user'};
}
function compute() {
  const request=++serial;
  $('scopeText').textContent=scopes[$('scope').value];
  invalidate('Calculating…');
  setTimeout(()=>{
    if(request!==serial)return;
    try {
      if(!dataset)throw Error('Choose a CSV or an example.');
      draw(run(dataset,{k:Number($('k').value),tolerancePP:Number($('limit').value),
        scope:$('scope').value,confirm:!demo && $('confirm').checked}));
    } catch(e){invalidate(e.message)}
  },15);
}
function showSample(){
  demo=$('samples').value;
  if(!demo)return;
  $('file').value='';
  sourceName=$('samples').selectedOptions[0].text;
  $('source').textContent=sampleNotes[demo];
  $('confirmBox').hidden=true;
  $('confirm').checked=false;
  dataset=demo==='pilot'?pilotCSV:makeExample(demo);
  compute();
}
$('file').addEventListener('change',async()=>{
  const file=$('file').files[0];if(!file)return;
  const request=++serial;
  dataset='';demo='';
  $('samples').selectedIndex=-1;
  $('confirmBox').hidden=false;$('confirm').checked=false;
  $('source').textContent=sourceName=file.name;
  invalidate('Reading file…');
  try {
    if(file.size>24000000)throw Error('File exceeds 24 MB.');
    const text=await file.text();
    if(request!==serial)return;
    dataset=text;
    compute();
  }catch(e){if(request===serial)invalidate(e.message)}
});
$('choose').onclick=()=>{$('file').value='';$('file').click()};
$('template').onclick=()=>save('paired-sample.csv',makeExample('sparse'),'text/csv');
$('json').onclick=()=>{if(latest)save('access-lab-report.json',JSON.stringify(latest,null,2)+'\n','application/json')};
$('print').onclick=()=>{if(latest)window.print()};
$('how').onclick=()=>$('method').showModal();
$('close').onclick=()=>$('method').close();
$('run').onclick=compute;
$('samples').onchange=showSample;
$('confirm').onchange=compute;
for(const field of ['scope','k','limit']) $(field).oninput=()=>{$('confirm').checked=false;compute()};
showSample();
