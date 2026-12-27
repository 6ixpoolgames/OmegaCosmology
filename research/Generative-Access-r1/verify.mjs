// Run with node verify.mjs. Pure calculation, no external dependencies.
import assert from 'node:assert/strict'
const log = Math.log2
const sum = xs => xs.reduce((a,b)=>a+b,0)
const close=(a,b,eps=1e-10)=>{
  assert.ok(Number.isFinite(a) && Number.isFinite(b) &&
    Math.abs(a-b)<=eps*Math.max(Math.abs(a),Math.abs(b),1e-14), a+' versus '+b)
}
const H = x => x===0||x===1 ? 0 : -x*log(x)-(1-x)*log(1-x)
const D = (x,p) => -H(x)-x*log(p)-(1-x)*log(1-p)
const norm=(a,c)=>sum(a.map(v=>v**(1/c)))**c
const step=(p,c,k=1)=>norm([1-p,p*k*k],c)
function price(h,p,c){
  let k=1
  for(let j=0;j<h;j++) k=step(p,c,k)
  return k
}
function enumerate(h,p,c){
  if(h===0) return [{mass:1,edge:1,leaves:1,stepMass:1}]
  const sub=enumerate(h-1,p,c)
  const u=(p*price(h-1,p,c)**2)**(1/c)
  const v=u/(u+(1-p)**(1/c))
  const a=p**(1/c)/(p**(1/c)+(1-p)**(1/c))
  const pad=step(p,c)**(-(2**h-2))
  const all=[{mass:1-p,edge:1-v,leaves:1,stepMass:(1-a)**c*pad}]
  for(const l of sub) for(const r of sub) all.push({
    mass:p*l.mass*r.mass,
    edge:v*l.edge*r.edge,leaves:l.leaves+r.leaves,
    stepMass:a**c*l.stepMass*r.stepMass
  })
  return all
}
let count=0
for(const p of [0.01,1/17,0.1,0.2,0.4]) for(const c of [2,3]) for(let h=1;h<=4;h++){
  const all=enumerate(h,p,c)
  const s=sum(all.map(t=>t.edge**c))
  const cal=sum(all.map(t=>t.stepMass))
  close(sum(all.map(t=>t.edge)),1)
  close(sum(all.map(t=>t.mass)),1)
  close(1/s,price(h,p,c))
  close(1/s,norm(all.map(t=>t.mass),c))
  close(1/cal,step(p,c)**(2**h-1))
  for(const t of all) {
    close(t.edge**c/s,t.mass)
    close(t.stepMass/cal,t.mass)
    count++
  }
}
console.log('Ordered tree histories checked under both policies:',count)
const p=0.1, c=2, small=enumerate(2,p,c)
const base=sum(small.map(t=>t.mass*t.leaves))
close(base,1.12)
close(price(2,p,c),529/250)
close(step(p,c)**3,512/125)
console.log('Five records. Each row gives target mass, source proposal, final pass mass, calibrated pass mass, leaves')
for(const t of small) console.log(...[t.mass,t.edge,t.edge**c,t.stepMass].map(x=>x.toFixed(10)),t.leaves)
const pgf=(s,z)=>1-s+s*sum(small.map(t=>t.mass*z**(2*t.leaves)))
const deltas = []
for(const s of [125/512,250/529]){
  const m=2*base*s
  let extinction=0, bits=0
  for(let i=0;i<2000;i++) extinction=pgf(s,extinction)
  for(let i=1;i<=10;i++) bits+=m**i
  close(extinction,pgf(s,extinction))
  console.log('s, m, survival, ten-generation mean bits, sockets at break-even',
    ...[s,m,1-extinction,bits,2/m].map(x=>x.toFixed(9)))
  const ds=[]
  for(const r of [0,0.5,1,2,4]){
    if(r===1){ds.push(m+m*m);continue}
    const z=2**(1-r)
    ds.push(log(pgf(s,z*pgf(s,z)))/(1-r))
  }
  deltas.push(ds)
  console.log('Two-generation log Hill gains at 0, .5, 1, 2, 4:',...ds.map(x=>x.toFixed(7)))
}
assert.ok(deltas[1].every((d,i)=>d>deltas[0][i]))
console.log('h, s, m for two sockets, p=.1')
for(let h=1;h<=5;h++){
  const s=1/price(h,p,c)
  const m=2*s*(1+p*(1-(2*p)**h)/(1-2*p))
  console.log(h,s.toFixed(10),m.toFixed(10))
  assert.equal(m>1,h<=2)
}
// Same four terminal probabilities at two stages, changed grouping.
const arrangements=[[[.4,.4],[.1,.1]],[[.4,.1],[.4,.1]]]
const nested=(rows,c1,c2)=>norm(rows.map(row=>norm(row,c2)),c1)
const values=arrangements.map(rows=>nested(rows,2,3))
console.log('Access prices for two groupings with identical terminal Hill profiles:',...values)
assert.ok(values[0]>values[1])
close(nested(arrangements[0],2,2),nested(arrangements[1],2,2))
// Test the bisection solution of the infinite-depth reliability curve
// against the fixed-point dual and finite-depth feasible laws.
const criticalP=c=>(1-Math.sqrt(1-4**(1-c)))/2
const criticalC=p=>-log(p*(1-p))/2
function finiteExactLimit(p,c){
  const a=(1-p)**(1/c), b=p**(1/c)
  if(c>criticalC(p)+1e-13) return Infinity
  return c*log(2*a/(1+Math.sqrt(Math.max(0,1-4*a*b))))
}
function limitRate(p,c,R){
  if(R===0) return [(c-1)*H(p)/(1-2*p),p,1]
  let lo=p,hi=.5
  for(let j=0;j<80;j++){
    const mid=(lo+hi)/2
    if(D(mid,p)<R*(1-2*mid)) lo=mid
    else hi=mid
  }
  const t=c<=criticalC(p)?Math.min(lo,(1-Math.sqrt(Math.max(0,1-4*(p*(1-p))**(1/c))))/2):lo
  const ce=log(p*(1-p))/log(t*(1-t))
  const l=(c-1)/(ce-1)-1
  const ans=((c-1)*H(t)-D(t,p))/(1-2*t)
  close(ans,l*R+(1+l)*finiteExactLimit(p,ce),3e-8)
  assert.ok(D(t,p)/(1-2*t)<=R+1e-9)
  for(const h of [1,5,25,60]){
    const lower=ans*(1-(2*t)**h)
    const upper=l*R+(1+l)*log(price(h,p,ce))
    assert.ok(lower<=upper+1e-8 && ans<=upper+ans*(2*t)**h+1e-8)
  }
  return [ans,t,1/ce]
}
console.log('p*, Ccrit(.1), high precision slope at .1',criticalP(2),criticalC(.1),1/(criticalC(.1)-1)-1)
for(const r of [0,.01,.1,1,5,10,100]){
  console.log('R, limiting price in bits, tilted split, effective order',r,...limitRate(p,c,r).map(v=>v.toFixed(8)))
}
for(const a of [.01,.04,.1,.2]) for(const k of [2,3]) for(const r of [.01,.1,.5,1,5,20]) limitRate(a,k,r)
for(const k of [2,3]) {
  const a=criticalP(k)
  close(4*(a*(1-a))**(1/k),1)
  const z=2**(finiteExactLimit(a,k)/k)
  close(2*a**(1/k)*z,1,1e-7)
}
// Exhaust the common finite tape. Never compare two reported labels at
// a remote judge. A centre can check its own two incident proposals.
const massUnits=[900,81,9,9,1]
const tables=[Array(5).fill(0),Array(5).fill(0)]
const check=(a,b)=>a===b
for(let i=0;i<92;i++) for(let j=0;j<92;j++) {
  for(let pair=0;pair<256;pair++) {
    const l=(pair&3)===0, r=((pair>>2)&3)===0
    const u=((pair>>4)&3)===0, v=((pair>>6)&3)===0
    const agreed=check(l,r)&&check(u,v)
    for(const mode of [0,1]){
      const threshold=mode===0?23:32
      const a=i<threshold,b=j<threshold
      if(!check(a,b)) continue
      if((mode===0||a)&&!agreed) continue
      const label=a?1+Number(l)+2*Number(u):0
      tables[mode][label]++
    }
  }
}
const trials=92*92*256
for(const [mode,counts] of tables.entries()){
  const passed=sum(counts)
  const [num,den]=mode===0?[125,512]:[250,529]
  assert.equal(passed*den,trials*num)
  for(let i=0;i<5;i++) assert.equal(counts[i]*1000,passed*massUnits[i])
  console.log('Common tape, passed out of',trials,'and counts by record:',passed,...counts)
}
for(const coef of [2,3,4]){
  const split=criticalP(coef)/2, a=(1-split)**(1/coef),b=split**(1/coef)
  const survival=2**coef*Math.sqrt(split*(1-split))
  const z=2*a/(survival**(1/coef))
  close(z,(a+b*z*z)/(survival**(1/coef)))
  close(2*b*z/(survival**(1/coef)),1)
}
// A finite Catalan shell calculation at k splits. Upper and lower prices
// have the same power slope when the retained shell mass dwarfs error.
for(const k of [100,1000,10000]){
  let logcat=0,logz=-Infinity
  const add=(x,y)=>Math.max(x,y)+log(1+2**(-Math.abs(x-y)))
  for(let j=0;j<=k;j++){
    if(j) logcat+=log((4*j-2)/(j+1))
    const term=logcat+(log(1-p)+j*log(p*(1-p)))/c
    logz=add(logz,term)
  }
  const logShell=logcat+log(1-p)+k*log(p*(1-p))
  // Tail beyond k is between shell(k+1) and shell(k+1)/(1-4p(1-p)).
  const logTol=logShell+log((4*k+2)/(k+2)*p*(1-p)/(1-4*p*(1-p)))
  const upper=c*logz-Math.log1p(-(2**logTol))/Math.LN2
  const lower=c*(logcat+(logShell-logcat)/c+log(1-2**(logTol-logShell)))
  assert.ok(lower<upper)
  console.log('k and one-attempt slope bounds at shell tolerance',k,
    (lower/(-logTol)).toFixed(8),(upper/(-logTol)).toFixed(8))
}
console.log('Checks passed.')

