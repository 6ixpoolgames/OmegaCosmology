import {fields} from './migration.mjs';
export function makeExample(name) {
  if(!['specialist','stable','sparse','hidden'].includes(name))throw Error('Unknown example');
  let state=14973;
  function u(){
    state=(Math.imul(1664525,state)+1013904223)>>>0;
    return state/4294967296;
  }
  const draw=p=>Number(u()<p)+Number(u()<p)+Number(u()<p)+Number(u()<p);
  const rows=[fields.join(',')];
  const n=name==='sparse'?64:8192;
  for(let i=0;i<n;i++){
    const a=u()<.5;
    const group=name==='hidden'?'All requests':a?'Extraction':'Classification';
    const p=name==='stable'?(a?.94:.98):a?.6:.4;
    const other=name==='stable'?p:1-p;
    rows.push(['t'+String(i+1).padStart(4,'0'),group,draw(p),4,draw(other),4].join(','));
  }
  return rows.join('\n')+'\n';
}
