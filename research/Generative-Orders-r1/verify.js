// Study 20. Run node verify.js. No dependencies or file writes.
'use strict';
const assert=require('node:assert/strict');
const sum=a=>a.reduce((x,y)=>x+y,0);
const pow=(p,j)=>sum(p.map(x=>x**j));
function close(a,b,tol=1e-10) {
  assert.ok(Math.abs(a-b)<tol, [a,b,tol].join(' '));
}
function choose(n,j) {
  let v=1;
  for(let h=1;h<=j;h++) v=v*(n+1-h)/h;
  return v;
}
// Count output by direct enumeration, including misses.
function hist(p,n,k,s) {
  const probs=[1-s,...p.map(x=>s*x)];
  const slots=probs.map(()=>0), result=Array(n+1).fill(0);
  function visit(left,prob,y) {
    if(!left) {result[y]+=prob; return;}
    for(let i=0;i<probs.length;i++) {
      if(!probs[i]) continue;
      const extra=i>0 && slots[i]<k ? 1:0;
      slots[i]++;
      visit(left-1,prob*probs[i],y+extra);
      slots[i]--;
    }
  }
  visit(n,1,0);
  close(sum(result),1);
  return result;
}
const mean=h=>sum(h.map((x,i)=>x*i));
const whole=(h,r)=>r===1 ? mean(h): Math.log2(sum(h.map((x,i)=>x*2**((1-r)*i))))/(1-r);
function polynomial(p,n,k,s) {
  let d=Array.from({length:n+1},(_,i)=>Math.min(i,k)),g=0;
  for(let j=1;j<=n;j++){
    d=d.slice(1).map((x,i)=>x-d[i]);
    g+=choose(n,j)*s**j*d[0]*pow(p,j);
  }
  return g;
}
const a=[.49,.49,.02], b=[.66,.17,.17], laws=[a,b,[.5,.5,0],[2/3,1/6,1/6]];
let count=0;
for(const p of laws) for(const s of [.08,.5,1]) for(let n=1;n<=7;n++) for(let k=1;k<=4;k++) {
  const h=hist(p,n,k,s), y=mean(h);
  close(y,polynomial(p,n,k,s));
  if(k+1===n) close(y,n*s-s**n*pow(p,n));
  count++;
}
console.log('Finite-difference output agrees with direct enumeration for',count,'settings.');
const ah=hist(a,3,1,1),bh=hist(b,3,1,1);
const dx=pow(b,2)-pow(a,2),dy=pow(b,3)-pow(a,3);
const rStar=1-Math.log2(dy/(2*dy-3*dx));
close(whole(ah,rStar),whole(bh,rStar));
for(const r of [0,.5,1,1.1,1.4,1.5,2,3,5,10]) {
  assert.equal(whole(ah,r)>whole(bh,r),r>rStar);
  for(let k=1;k<=4;k++){
    const u=whole(hist(a,k+1,k,1),r),v=whole(hist(b,k+1,k,1),r);
    assert.equal(u>v,pow(a,k+1)<pow(b,k+1));
  }
}
console.log('Two attempts A and B',...[a,b].map(p=>mean(hist(p,2,1,1)).toFixed(6)));
console.log('Three attempts A and B',...[ah,bh].map(h=>mean(h).toFixed(6)));
console.log('Order-two full gains',...[ah,bh].map(h=>whole(h,2).toFixed(6)));
console.log('Three-attempt full-history crossover',rStar.toFixed(9));
// Sum the contributions of each possible arrival. Its probability of obtaining
// a socket is evaluated by a forward binomial recursion. No entropy input.
function site(rho,k,L,x) {
  let free=Array(k).fill(0);
  free[0]=1;
  let survival=1,total=0,err=0;
  for(let j=1;j<=L;j++){
    let available=0;
    for(let h=0;h<k;h++)available+=free[h];
    if(available<1e-28) break;
    const term=survival*x*available-err,next=total+term;
    err=(next-total)-term;
    total=next;
    for(let h=k-1;h>=1;h--) free[h]=(1-x)*free[h]+x*free[h-1];
    free[0]*=1-x;
    survival*=j/(j+rho);
  }
  return total;
}
for(const rho of [.6,1,1.5,2.5,4]) for(const k of [1,2,3]) {
  let tail=1, predicted=0;
  for(let n=1;n<=6;n++) {
    predicted+=tail*(n===6?1:rho/(n+rho))*mean(hist(a,n,k,.45));
    tail*=n/(n+rho);
  }
  close(predicted,sum(a.map(x=>site(rho,k,6,.45*x))));
}
console.log('Capped birth process agrees with enumeration for 15 further cases.');
function test(rho,k,L,s,target,eps){
  const f=x=>site(rho,k,L,x);
  const f0=f(s), f1=f(s/2), f2=f(s/4);
  const unit=2*f1-f0, q=Math.log2(unit/(2*f2-f1));
  const measured=(sum(a.map(t=>f(t*s)))-f0)/unit;
  const limit=target===1?-sum(a.map(t=>t*Math.log2(t))):(pow(a,target)-1)/(2**(1-target)-1);
  console.log([rho,k,L,s,target,q.toFixed(6),measured.toFixed(6),limit.toFixed(6)].join('   '));
  close(q,target,eps);
  close(measured,limit,eps);
}
console.log('rho   K   cap   s   target   measured q   measured A   limiting A');
for(const row of [[.6,1,2000000,.0005,.6,.04],[1,1,2000000,.0005,1,.02],
 [1.5,1,2000000,.0005,1.5,.04],[1.5,2,2000000,.0005,1.5,.01],
 [2.5,2,2000000,.0005,2.5,.06],[4,1,2000000,.0005,2,.01],
 [1,1,50,.00001,2,.002],[1.5,2,50,.0001,3,.01]]) test(...row);
// Cross-check the HTML's independent recurrence for losses against admissions.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'Split.html'),'utf8');
const dom=Object.fromEntries([...html.matchAll(/id="([A-Za-z]+)"/g)].map(m=>[m[1],{}]));
const c={document:{getElementById:id=>dom[id]}};
dom.level.value=11;dom.capacity.value=1;dom.rho.value=1;dom.fuel.value=200000;
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],c);
const base=dom.order.textContent;
console.log('Equal clocks in the interactive experiment, connection chance 1/2048');
console.log('Cap 200000',base,dom.values.textContent);
dom.fuel.value=50;c.render();
console.log('Cap 50',dom.order.textContent,dom.values.textContent);
close(+base,1,.05);close(+dom.order.textContent,2,.02);
dom.reset.onclick();assert.equal(base,dom.order.textContent);
let settings=0;
for(const k of [1,2,3])for(const rho of [.5,1,1.5,2,2.5,3,3.5,4])for(const L of [50,2000,200000]){
  const {q,gain}=c.curve(rho,k,L);
  for(const z of q){assert.ok(z>0 && z<=k+1+1e-8); settings++;}
  for(const s of [1,1/8,1/64]) {
    const actual=2*site(rho,k,L,s/2)-site(rho,k,L,s);
    close(gain[-Math.log2(s)],actual,1e-9);
  }
}
console.log('Interactive range checked for',settings,'settings, gains cross-checked at 216 settings.');
// Independent midpoint integration of the clock mixture in Growth §5.
const bins=256, targets=[1000,10000,100000], mass=targets.map(()=>0);
let average=0;
for(let j=0;j<bins;j++){
  const rho=1+(j+.5)/bins,w=2*(rho-1)/bins;
  average+=w*rho/(rho-1);
  let survival=1,n=1;
  for(let t=0;t<targets.length;t++){
    for(;n<targets[t];n++)survival*=n/(n+rho);
    mass[t]+=w*survival*rho/(n+rho);
  }
}
close(average,3);
const ratios=mass.map((a,j)=>a*(targets[j]*Math.log(targets[j]))**2/2);
console.log('Mixed clock mean starters',average,'and pmf / leading term at',targets.join(', '),ratios.map(x=>x.toFixed(4)).join(', '));
assert.ok(ratios[0]>ratios[1] && ratios[1]>ratios[2] && ratios[2]>1);
console.log('All checks passed. Finite-scale estimates are rounded, not exact exponents.');
