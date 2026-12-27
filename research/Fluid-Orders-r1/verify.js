// Study 21. Node standard library. Run node verify.js.
'use strict';
const assert = require('node:assert/strict');
const sum = a => a.reduce((s,x)=>s+x,0);
const unit = a => {const z=sum(a);return a.map(v=>v/z)};
const D = (p,q) => q===1 ? Math.exp(-sum(p.map(x=>x*Math.log(x)))) :
  sum(p.map(x=>x**q))**(1/(1-q));
function close(a,b,tol=1e-10){
  assert.ok(Math.abs(a-b)<tol*Math.max(1,Math.abs(a),Math.abs(b)),[a,b,tol].join(' '));
}
let seed=1206;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32;}
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const randomLaw=n=>unit(list(n,()=>.15+rand()));
const fmt=n=>n.toFixed(8);

// Integrate over dimensionless area coordinates for an actual velocity profile.
const profile=list(200000,j=>2*(1-(j+.5)/200000));
for(const q of [.5,1,2,3,5]){
  const area=D(unit(profile),q)/profile.length;
  const predicted=q===1? Math.sqrt(Math.E)/2:((q+1)/2**q)**(1/(q-1));
  close(area,predicted,2e-8);
  console.log('Parabolic pipe q',q,'effective area / area',fmt(area));
}
const E=(x,p)=>sum(x.map((z,i)=>(p[i]/z)**2));
for(let test=0;test<200;test++){
  const n=2+test%10, p=randomLaw(n), a=randomLaw(n), Q=.25+rand()*5;
  const u=a.map((v,i)=>Q*p[i]/v);
  for(const q of [.5,1,1.7,2,3]){
    const h=v=>q===1?Math.log(v):v**(q-1);
    const hmean=sum(a.map((v,i)=>v*u[i]*h(u[i])))/Q;
    const speed=q===1?Math.exp(hmean):hmean**(1/(q-1));
    const area=q===1? Math.exp(sum(p.map((v,i)=>v*Math.log(a[i]/v)))) :
      sum(p.map((v,i)=>a[i]**(1-q)*v**q))**(1/(1-q));
    close(area,Q/speed);
  }
  const k=.5+rand(),b=.2+rand();
  close(sum(p.map(x=>k*(Q*x)**2+b*(Q*x)**3)),k*Q**2/D(p,2)+b*Q**3/(D(p,3)**2));
  for(const [m,g] of [[1,2],[2,2.5],[2,1],[1,1],[1.7,2.4]]){
    const q=(m+1)/(1+g), x=unit(p.map(v=>v**q));
    const cost=y=>sum(p.map((v,i)=>v**(m+1)/y[i]**g));
    close(cost(x),D(p,q)**(g-m));
    assert.ok(cost(x)<=cost(a)+1e-12);
    const y=unit(p.map(v=>v**(m/g)));
    const drops=p.map((v,i)=>v**m/y[i]**g);
    close(Math.min(...drops),Math.max(...drops));
    close(cost(y),D(p,m/g)**(g-m));
  }
}
console.log('200 different sections, 1000 power/volume and common-pressure allocations passed.');

// Reconstruct costs of concurrent and exclusive routing from discrete outcomes.
for(const n of [1,2,3,4,5,6]){
  const p=[.25,.15,.6], bins=[0,0,0];
  let expected=0;
  function walk(j,w){
    if(j===0){expected+=w*sum(bins.map(z=>(z/n)**2));return}
    for(let i=0;i<3;i++){bins[i]++;walk(j-1,w*p[i]);bins[i]--}
  }
  walk(n,1);
  close(expected,1/n+(1-1/n)/D(p,2));
}
console.log('Exclusive and concurrent routing by enumeration for 1 through 6 loads passed.');

// Independent scalar solution and RK4 integration of the constrained shear dynamics.
function evolve(p,dt){
  const n=p.length, start=p.map(()=>1/n);
  const deriv=state=>{
    const x=state.slice(0,n),w=E(x,p),u=state[n];
    const F=sum(p.map((v,i)=>Math.cbrt(start[i]**3+u*v**2)));
    return x.map((v,i)=>v*((p[i]**2)/(v**3)-w)).concat([3*F**3,w-n]);
  };
  const step=(x,d,c)=>x.map((v,i)=>v+dt*c*d[i]);
  let s=start.concat([0,0]),w=E(start,p),inst,cum;
  const star=unit(p.map(x=>x**(2/3)));
  close(w,n**2/D(p,2));close(E(star,p),D(p,2/3));
  for(let j=1;j<=Math.round(1.5/dt);j++){
    const prev=s,old=w;
    const ka=deriv(s),kb=deriv(step(s,ka,.5)),kc=deriv(step(s,kb,.5)),kd=deriv(step(s,kc,1));
    s=step(s,ka.map((v,i)=>(v+2*kb[i]+2*kc[i]+kd[i])/6),1);
    const x=s.slice(0,n),u=s[n], alt=unit(p.map((v,i)=>Math.cbrt(start[i]**3+u*v**2)));
    close(sum(x),1);
    for(let i=0;i<n;i++)close(x[i],alt[i],2e-8);
    w=E(x,p);assert.ok(w<=old+1e-11);
    if(w<n&&old>=n){assert.ok(!inst);inst=dt*(j-1+(old-n)/(old-w))}
    if(s[n+1]<0&&prev[n+1]>=0){assert.ok(!cum);cum=dt*(j-1+prev[n+1]/(prev[n+1]-s[n+1]))}
  }
  assert.ok(inst>0&&cum>inst);
  close(w,E(star,p),2e-5);
  return [inst,cum];
}
for(const p of [[.8,.2],[.6,.4],[.2,.2,.2,.4],[.45,.3,.15,.1]]){
  const a=evolve(p,.0001),c=evolve(p,.00005);
  close(a[0],c[0],2e-7);close(a[1],c[1],2e-7);
  console.log('Flow shares',p.join('/'),'dimensionless power and cumulative crossover',...c.map(fmt));
}

// Build physical trees from the two optimal constructions and measure W, V and path drops.
function testTree(tree,passive,balanced){
  const pi=Math.PI,a=60,Q=.007,mu=.135,V=.36;
  const leaves=[],edges=[];
  function build(t,path){
    if(typeof t==='number'){
      leaves.push({p:t,path});return {p:t,L:0,child:[]};
    }
    const child=t.map(c=>{
      const e={};edges.push(e);const x=build(c,path.concat(e));
      e.p=x.p;e.node=x;return x;
    });
    const p=sum(child.map(c=>c.p)), L=Math.sqrt(sum(child.map(c=>c.p*(1+c.L)**2))/p);
    return {p,L,child};
  }
  const treeInfo=build(tree,[]);
  close(treeInfo.p,1);
  const d=sum(leaves.map(i=>i.p*i.path.length)),d2=sum(leaves.map(i=>i.p*i.path.length**2));
  const H=Math.log2(D(leaves.map(i=>i.p),1));
  for(const i of leaves){
    let t=1;
    for(const e of i.path){
      e.t=t/(1+e.node.L);t-=e.t;
    }
  }
  const x=unit(edges.map(e=>e.p/(passive?e.t:1)));
  let W=0,vol=0;
  edges.forEach((e,j)=>{
    const r=Math.cbrt(V*x[j]/(pi*a)),length=a*r;
    e.dp=8*mu*length*Q*e.p/(pi*r**4);
    W+=Q*e.p*e.dp;vol+=pi*length*r**2;
  });
  close(vol,V);
  const ratio=W*vol/(8*mu*Q**2*a**2);
  assert.ok(ratio>=H**2-1e-10);
  if(balanced)close(ratio,H**2);
  if(passive){
    const drops=leaves.map(i=>sum(i.path.map(e=>e.dp)));
    close(Math.max(...drops),Math.min(...drops));
    close(ratio,treeInfo.L**2);assert.ok(ratio>=d2-1e-10);
  }else close(ratio,d**2);
  return ratio;
}
for(const [tree,balanced] of [[[[.25,.25],[.25,.25]],true],[[.5,[.25,.25]],false],
  [[.3,[[.2,.1],[.3,.1]]],false],[[[.1,.4],[.1,[.15,.25]]],false]]){
  console.log('Tree',JSON.stringify(tree),'normalised power-volume product, independent vs common outlet pressure',
    fmt(testTree(tree,false,balanced)),fmt(testTree(tree,true,balanced)));
}
// Direct finite deformations and pressure work.
const vol=(p,V,q)=>q===1?Math.exp(sum(p.map((x,i)=>x*Math.log(V[i]/x)))):
  sum(p.map((x,i)=>x**q*V[i]**(1-q)))**(1/(1-q));
for(let j=0;j<100;j++){
  const p=randomLaw(5),V=list(5,()=>1+rand()),rate=list(5,()=>rand()-.5);
  for(const q of [.5,1,1.4,2,3]){
    const B=p.map((x,i)=>V[i]*(x/V[i])**q);
    const speed=sum(B.map((v,i)=>v*rate[i]))/sum(B);
    const logV=t=>Math.log(vol(p,V.map((v,i)=>v*Math.exp(t*rate[i])),q));
    close((logV(.00001)-logV(-.00001))/.00002,speed,1e-8);
    close(vol(p,p.map(x=>x*5),q),5);
    close(vol(p,p.map(()=>.3),q),.3*D(p,q));
    const direct=sum(p.map((x,i)=>q===1?x*rate[i]:
      x**q*V[i]**(1-q)*Math.expm1((1-q)*rate[i])/(1-q)));
    const viaV=q===1?logV(1)-logV(0):
      (Math.exp((1-q)*logV(0))-Math.exp((1-q)*logV(1)))/(q-1);
    close(direct,viaV);
  }
}
console.log('500 independent deformations and integrated work checks passed.');
function loop(pressure){
  const vertices=[[0,0],[.7,0],[.7,.4],[0,.4],[0,0]],out=[0,0];
  for(let j=1;j<vertices.length;j++){
    const a=vertices[j-1],d=vertices[j].map((v,i)=>(v-a[i])/10000);
    for(let s=0;s<10000;s++){
      const B=a.map((v,i)=>{const V=Math.exp(v+(s+.5)*d[i]);return V*pressure((i?.2:.8)/V)});
      const dW=sum(B.map((v,i)=>d[i]*v));
      out[0]+=dW;out[1]+=dW/sum(B);
    }
  }
  return out;
}
for(const q of [.5,1,1.4,2,3])for(const w of loop(x=>x**q)) close(w,0,1e-8);
const mixed=loop(x=>x+x*x);
close(mixed[0],0,1e-8);assert.ok(Math.abs(mixed[1])>.001);
console.log('Mixed pressure cycle, raw work and normalised integral',...mixed.map(fmt));
// Periodic 1D continuity equation, derivative of the actual moment integral.
const X=list(4096,j=>2*Math.PI*j/4096),f=X.map(x=>1+.4*Math.cos(x));
for(const q of [.65,1,1.4,2,3])for(const diffusivity of [0,.17]){
  const w=unit(f.map(x=>x**q)),eps=.00002;
  const deriv=X.map((x,i)=>.4*Math.sin(x)**2-f[i]*Math.cos(x)-diffusivity*.4*Math.cos(x));
  const value=(t,r)=>Math.log(D(f.map((v,i)=>(v+t*deriv[i])/X.length),r)/X.length);
  const expected=sum(w.map((v,i)=>v*(Math.cos(X[i])+q*diffusivity*(.4*Math.sin(X[i])/f[i])**2)));
  close((value(eps,q)-value(-eps,q))/(2*eps),expected,1e-7);
  const logf=f.map(Math.log),mean=sum(w.map((v,i)=>v*logf[i]));
  const slope=q===1?-.5*sum(w.map((v,i)=>v*(logf[i]-mean)**2)):
    -sum(w.map((v,i)=>v*Math.log(v*X.length/f[i])))/(q-1)**2;
  close((value(0,q+.0005)-value(0,q-.0005))/.001,slope,1e-7);
}
console.log('Continuity equation, diffusion and changing order derivatives passed.');
console.log('All checks passed. Tests cover the mathematical models, not empirical validation.');
