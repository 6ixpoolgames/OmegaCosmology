// Finite checks for Critical.md. No external packages.
import assert from 'node:assert/strict'
const log=Math.log2
const L=log(6), w=log(3), ordinary=log(5),theta=K=>Math.PI/(K+1)
function la(u,v){
  if(u===-Infinity||v===-Infinity)return Math.max(u,v)
  return Math.max(u,v)+Math.log1p(2**(-Math.abs(u-v)))/Math.LN2
}
function close(a,b,t=2e-10){
  assert.ok(Math.abs(a-b)<t, a+' versus '+b)
}
const criticalQ=1+log(4/3)/log(6/4)
const floorQ=1+log(4/3)/log(5/4)
const upper=q=>q<=1?L:Math.min(L,Math.max(ordinary,2+log(4/3)/(q-1)))
console.log('Empty stock crossover orders',criticalQ,floorQ)
console.log('K, gap in bits, average fraction bound outside 0.1, expected conditional successors at x=1, 2, middle, K-1, K')
for(const K of [5,16,64,256]){
  const a=theta(K), lambda=6*Math.cos(a)
  const u=x=>x===0||x===K+1?0:3**x*Math.sin(x*a)
  const up=x=>u(x+1)/(lambda*u(x))
  const down=x=>u(x-1)/(lambda*u(x))
  const pi=x=>2*Math.sin(x*a)**2/(K+1)
  const badBound=Math.min(1,2*Math.LN2*(L-log(lambda))/.01)
  let shannon=0,bad=0
  for(let x=1;x<=K;x++){
    const p=up(x),d=down(x)
    close(p+9*d,1)
    close(2*p,1+Math.tan(a)/Math.tan(x*a))
    if(x<K)close(pi(x)*p,pi(x+1)*9*down(x+1))
    if(Math.abs(2*p-1)>=.1)bad+=pi(x)
    const entropy=-(p?p*log(p):0)-(d?9*d*log(d):0)
    const loss=L-entropy-w*(2*p-1)
    assert.ok(loss+1e-12>=(2*p-1)**2/(2*Math.LN2))
    shannon+=pi(x)*entropy
  }
  close(shannon,log(lambda))
  assert.ok(bad<=badBound+1e-10)
  console.log(K,(L-log(lambda)).toFixed(9),badBound.toFixed(7),...[1,2,Math.ceil(K/2),K-1,K].map(x=>(2*up(x)).toFixed(6)))
}
// Independent finite-horizon optimization. V measures excess log Hill
// breadth after subtracting the uniform environment's two bits per tick.
function future(a,b,q) {
  if(q===1)return .75*a+.25*b
  if(q===Infinity)return Math.min(a,b)
  const d=1-q
  return la(log(.75)+d*a,-2+d*b)/d
}
function solve(K,n,q){
  let v=new Float64Array(K+1),next=v.slice()
  for(let j=0;j<n;j++){
    for(let x=0;x<=K;x++){
      const search=2+future(v[x],v[Math.min(K,x+1)],q)
      const work=x?la(log(9)+v[x-1],x<K?v[x+1]:-Infinity):-Infinity
      next[x]=Math.max(ordinary+v[x],search,work)
    }
    ;[v,next]=[next,v]
  }
  return [v[0]/n,v[1]/n]
}
console.log('q, finite empty rate, limiting empty rate, finite one-job rate, limiting one-job rate')
const K=48,n=10000
console.log('capacity',K,'ticks',n)
for(const q of [0,.5,1,1.5,criticalQ,2,floorQ,3,Infinity]){
  const [a,b]=solve(K,n,q)
  assert.ok(a<=upper(q)+1e-9 && b<=L+w/n+1e-9)
  assert.ok(a>=upper(q)-.015 && b>=L-.015)
  console.log(q,...[a,upper(q),b,L].map(x=>x.toFixed(9)))
}
// Enumerate all small joint histories under a nonuniform, noncritical
// policy and check the identities for the reweighted measures.
function explore(x,h,prefix=1,acc=0){
  if(h===0)return [{p:prefix,x,acc}]
  const choices=x===0?[.7,.1,.1,.1]:x===2?[.4,...Array(8).fill(.075)]:[.28,...Array(9).fill(.08)]
  const out=[]
  for(let e=0;e<4;e++)for(let i=0;i<choices.length;i++){
    const y=x===0?(i===e?1:0):x===2?1:i===0?2:0
    const Z=x===2?12:24
    const ref=3**(y-x)/Z
    out.push(...explore(y,h-1,prefix*choices[i]/4,acc+log(24/Z)-log(ref)))
  }
  return out
}
const all=explore(1,3)
const sum=f=>all.reduce((a,r)=>a+f(r),0)
close(sum(r=>r.p),1)
for(const q of [.1,.5,.9]){
  const z=sum(r=>r.p**q)
  const Q=r=>r.p**q/z
  const h=-sum(r=>Q(r)*log(Q(r)))
  const d=sum(r=>Q(r)*log(Q(r)/r.p))
  close(log(z)/(1-q),h-q*d/(1-q))
  close(3*log(24)-h+w*(1-sum(r=>r.x*Q(r))),sum(r=>Q(r)*(r.acc+log(Q(r)))))
}
console.log('Joint histories checked for each of three orders below one',all.length)
console.log('Checks passed.')

