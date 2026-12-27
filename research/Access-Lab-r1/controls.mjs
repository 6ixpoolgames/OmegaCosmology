// Known populations. No model calls. The scoring rule observes at most
// the declared class. Each allowed plan asks A alone 0 to 4 times.
import {coverage,logFloor,logHarm} from './audit.mjs';
let state=70981231;
const u=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296;};
const bank=Array.from({length:5},(_,hits)=>Array.from({length:4},(_,k)=>
  coverage([{trials:4,hits}],[k+1])));
const lookup=bank.map(a=>bank.map(b=>a.map((x,j)=>x-b[j])));
const draw=p=>Number(u()<p)+Number(u()<p)+Number(u()<p)+Number(u()<p);
const repeats=200, target=.02, alpha=.025, sizes=[64,512,2048,8192];
const world=[
  {name:'Equal independent copies',p:.5,visible:true,loss:0},
  {name:'Specialists, class hidden',p:.6,visible:false,loss:0},
  {name:'Specialists, class visible',p:.6,visible:true,loss:.10},
  {name:'Near threshold, class visible',p:.521,visible:true,loss:.021}
];
for (const {name,p,visible,loss} of world) {
  state=70981231; // Identical randomized panels for the hidden and revealed comparisons.
  const cleared=sizes.map(()=>0),harm=sizes.map(()=>0),conflict=sizes.map(()=>0);
  for(let rep=0;rep<repeats;rep++) {
    const rows=[];
    sizes.forEach((size,i)=>{
      while(rows.length<size) {
        const left=u()<.5, rate=left?p:1-p;
        const a=draw(rate),b=draw(1-rate);
        rows.push({z:visible?(left?'L':'R'):'all',diff:lookup[a][b]});
      }
      const clear=logFloor(rows)(target)>=-Math.log(alpha), flag=logHarm(rows,target)>=-Math.log(alpha);
      if(clear&&flag) conflict[i]++;
      else if(clear) cleared[i]++;
      else if(flag) harm[i]++;
    });
  }
  console.log(JSON.stringify({name,loss,target,alpha,repeats,sizes,cleared,harm,conflict}));
}
