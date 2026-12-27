#!/usr/bin/env node
import {readFileSync} from 'node:fs';
import {run,version} from './migration.mjs';
const help='Access Lab '+version+'  /  Paired model migration\n\n'+
'node cli.mjs results.csv --k 4 --tolerance-pp 2 --scope policy [--confirm] [--json]\n'+
'Headers: task_id,group,old_hits,old_trials,new_hits,new_trials\n'+
'Only group may be omitted. Use one line per independent paired task.\n'+
'policy protects average coverage of any configured class-based retry rule.\n'+
'fixed protects any single retry budget used globally.\n'+
'group protects the worst represented group. Only logged groups are assessed.\n'+
'--confirm asserts an independent, predeclared test with fixed sample counts,\n'+
'reliable verification, independent retries and all required groups present.\n'+
'Exits: 0 clear, 1 harm, 2 invalid, 3 unresolved/conflict, 4 exploratory.\n'+
'See README.md before interpreting the output.';
const args=process.argv.slice(2);
if(args.length===1 && ['--help','-h'].includes(args[0]))console.log(help);
else try {
  const input=args.shift();
  if(!input || input.startsWith('--'))throw Error(help);
  const flags=new Map();
  while(args.length){
    const flag=args.shift();
    if(flags.has(flag))throw Error('Repeated flag '+flag);
    if(['--confirm','--json'].includes(flag))flags.set(flag,true);
    else if(['--k','--tolerance-pp','--scope'].includes(flag)&&args.length&&!args[0].startsWith('--'))
      flags.set(flag,args.shift());
    else throw Error('Unknown flag or missing argument '+flag);
  }
  for(const f of ['--k','--tolerance-pp','--scope']) if(!flags.has(f))throw Error('Missing '+f);
  const report=run(readFileSync(input==='-'?0:input,'utf8'),{k:Number(flags.get('--k')),
      tolerancePP:Number(flags.get('--tolerance-pp')),scope:flags.get('--scope'),confirm:flags.has('--confirm')});
  if(flags.has('--json'))console.log(JSON.stringify(report,null,2));
  else {
    const p=v=>(v*100).toFixed(3);
    console.log('Access Lab '+version+'  /  '+report.status.toUpperCase()+'  /  '+report.scope);
    console.log(report.tasks+' tasks, '+report.calls+' attempts, k up to '+report.k);
    console.log('Estimated loss '+p(report.estimate)+' pp   95% interval ['+p(report.low)+', '+p(report.high)+'] pp   limit '+report.tolerancePP+' pp');
    console.log(' k     Current  Candidate     Drop (pp)');
    for(const c of report.curves) console.log(String(c.k).padStart(2)+p(c.old).padStart(12)+p(c.candidate).padStart(11)+p(c.loss).padStart(14));
    console.log('Largest observed group drops, descriptive only');
    for(const g of report.groups.slice(0,5)) console.log(JSON.stringify(g.name)+'   n='+g.tasks+'   '+(g.worstK?'k='+g.worstK:'no loss')+'   '+p(g.loss)+' pp');
    if(!report.confirmedDesign)console.log('Exploratory only. No release verdict issued.');
  }
  process.exitCode=({clear:0,harm:1,conflict:3,inconclusive:3,exploratory:4})[report.status];
} catch(e){
  console.error('Access Lab failed: '+e.message);
  process.exitCode=2;
}
