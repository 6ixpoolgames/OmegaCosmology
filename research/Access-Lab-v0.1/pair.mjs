#!/usr/bin/env node
// Convert attempt-level local logs. Send only the selected columns to stdout.
import {readFileSync} from 'node:fs';
import {fields,parseCSV} from './migration.mjs';
const args=process.argv.slice(2);
const usage='node pair.mjs attempts.jsonl CURRENT_NAME CANDIDATE_NAME\nEach JSON object needs task_id, model, attempt, ok and optional group.\nTask and attempt IDs may be nonnegative integers or nonempty strings. ok must be boolean.';
function id(x) {
  if(typeof x==='string' && x.length && x.trim()===x && !/[\x00-\x1f\x7f]/.test(x))return x;
  if(Number.isSafeInteger(x)&&x>=0)return String(x);
  throw Error('Expected a clean, nonempty identifier');
}
function quote(s){
  return /[",]/.test(s)?'"'+s.replaceAll('"','""')+'"':s;
}
if(args.length===1 && args[0]==='--help')console.log(usage);
else try{
  if(args.length!==3||!args[1]||!args[2]||args[1]===args[2])throw Error(usage);
  const [file,before,after]=args;
  const tasks=new Map();
  const lines=readFileSync(file==='-'?0:file,'utf8').replace(/^\uFEFF/,'').split(/\r?\n/);
  for(let n=0;n<lines.length;n++){
    if(!lines[n].trim())continue;
    try{
      const a=JSON.parse(lines[n]);
      if(typeof a?.model!=='string')throw Error('Missing model');
      if(a.model!==before && a.model!==after)throw Error('Unexpected model. Filter unrelated records first');
      const key=id(a.task_id), group=a.group===undefined?'All tasks':id(a.group);
      const attempt=id(a.attempt);
      if(typeof a.ok!=='boolean')throw Error('Expected a boolean ok');
      if(!tasks.has(key))tasks.set(key,{group,hits:[0,0],trials:[new Set(),new Set()]});
      const t=tasks.get(key),j=Number(a.model===after);
      if(t.group!==group)throw Error('Group changed within task');
      if(t.trials[j].has(attempt))throw Error('Repeated attempt ID within model and task');
      t.trials[j].add(attempt);t.hits[j]+=Number(a.ok);
    }catch(e){throw Error('Line '+(n+1)+' — '+(e instanceof SyntaxError?'Invalid JSON':e.message))}
  }
  const out=[fields.join(',')];
  for(const [key,v] of tasks) {
    if(v.trials.some(s=>s.size===0))throw Error('Unpaired task. Include both models for every task.');
    out.push([quote(key),quote(v.group),v.hits[0],v.trials[0].size,v.hits[1],v.trials[1].size].join(','));
  }
  const text=out.join('\n')+'\n';
  parseCSV(text);
  process.stdout.write(text);
}catch(e){console.error('Pairing failed: '+e.message);process.exitCode=2}
