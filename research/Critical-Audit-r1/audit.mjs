// Independent sensitivity and null checks. Run with node audit.mjs.
import assert from 'node:assert/strict'
const log=Math.log2, L=log(6)
const h=p=>(p>0?-p*log(p):0)+(p<1?-(1-p)*log(1-p):0)
const close=(x,y,t=1e-10)=>assert.ok(Math.abs(x-y)<t,x+' vs '+y)
const sum=a=>a.reduce((u,v)=>u+v,0)
const K=256
// Compute rates by detailed balance, rather than assuming concentration.
function rates(n0,n1,up,choices=9){
  let weights=[1]
  for(let x=n0;x<n1;x++)weights.push(weights.at(-1)*up(x)/(1-up(x+1)))
  const Z=sum(weights)
  let mean=0,prob=0,H=0
  for(let x=n0;x<=n1;x++){
    const p=up(x),mu=weights[x-n0]/Z
    H+=mu*(x===0?2:h(p)+(1-p)*log(choices))
    if(x>0 && Math.abs(2*p-1)<.1)prob+=mu
    mean+=mu*(2*p-(x>0?1:p))
  }
  close(mean,0)
  return {H,propInBand:prob}
}
const theta=Math.PI/(K+1)
const merw=x=>x===1?1:x===K?0:(1+Math.tan(theta)/Math.tan(x*theta))/2
const high=rates(1,K,merw),low=rates(1,K,merw,1)
close(high.H,log(6*Math.cos(theta)))
close(high.H-low.H,log(3))
console.log('Same birth law, nine or one ending labels:',high.H,low.H,'gap',high.H-low.H)
console.log('K=256 gap to common ceiling',L-high.H,'bad-time bound',2*Math.LN2*(L-high.H)/.01)
const alt=rates(1,K,x=>x===1?1:x===K?0:x<=128?.555:.445)
assert.equal(alt.propInBand,0)
console.log('Outside band at every tick, Shannon rate and gap to ceiling:',alt.H,L-alt.H)
const cheap=rates(0,K,x=>x===0?.5:x===K?0:1/3)
assert.equal(cheap.propInBand,0)
assert.ok(cheap.H>L)
console.log('Two open directions, no in-band work, rate:',cheap.H)
const mandatory=rates(0,K,x=>x===0?.25:x===K?0:.5)
console.log('Positive ending floor <=.5, Shannon witness',mandatory.H)
for(const q of [2,3,Infinity]){
  const bound=Math.max(log(5),2+log(4/3)/(q-1))
  assert.ok(bound<mandatory.H)
  console.log('q and asymptotic ceiling under any positive floor',q,bound)
}
// Exact finite-horizon optimum for q=infinity under mandatory ending floor d.
// Given remaining V values, mass capacity of an outcome scales as 2^V.
// Normalize common uniform environment out. A floor constrains the nine endings.
const add=(a,b)=>Math.max(a,b)+Math.log1p(2**(-Math.abs(a-b)))/Math.LN2
function worst(n,capacity,d){
  let v=new Float64Array(capacity+1),u=v.slice()
  for(let j=1;j<=n;j++){
    for(let x=0;x<=capacity;x++){
      const a=x>0?log(9)+v[x-1]:-Infinity
      const work=x===0?-Infinity:x===capacity?a:Math.min(add(a,v[x+1]),a-log(d))
      u[x]=Math.max(log(5)+v[x],2+Math.min(v[x],v[Math.min(capacity,x+1)]),work)
    }
    const prev=v
    v=u
    u=prev
  }
  return v[1]/n
}
for(const d of [0,1e-12,.01]){
  const r=worst(20000,64,d)
  console.log('K=64, 20000 ticks, min entropy, floor and best rate',d,r)
  if(d>0)assert.ok(r>=log(5)-1e-9&&r<=log(5)+(log(9)-log(d))/20000+1e-9)
  else assert.ok(r>2.58)
}
// Capacity sensitivity and independent renewal calculation.
const sa=125/512,sb=250/529
for(const sockets of [1,2,3,4]){
  const ma=sa*1.12*sockets,mb=sb*1.12*sockets
  console.log('Sockets, expected next attempts A and B:',sockets,ma,mb)
}
const gain=(s,g)=>sum(Array.from({length:g},(_,i)=>(s*2.24)**(i+1)))
const reserve=(8**10-1)/7
console.log('Ten generations, parent slots and common tape bits',reserve,reserve*log(92**2*4**4))
for(const inactive of [0,1,2]){
  console.log('Idle bits per socket, ten-generation B minus A in bits',inactive,(1-inactive)*(gain(sb,10)-gain(sa,10)))
}
for(const p of [0,.01,(2-Math.sqrt(3))/4,.1,.25,.5]){
  let price=1,leaves=1
  for(let j=1;j<=5;j++){
    price=(Math.sqrt(1-p)+Math.sqrt(p)*price)**2
    leaves=1-p+2*p*leaves
    if(p>0)assert.ok(price>leaves)
    if(j===2)console.log('Split chance, two-round renewal with two sockets',p,2*leaves/price)
  }
}
console.log('All numerical checks passed')

