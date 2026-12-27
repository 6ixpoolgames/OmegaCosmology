"""Independent checks of archived models. Pure standard library, local CSV only."""
from math import log2 as log, sqrt, comb, isclose, inf, fsum, cos, pi
from itertools import product
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import csv

def check(a,b):
    assert isclose(a,b,abs_tol=1e-10,rel_tol=1e-10),(a,b)
def H(p,q=1):
    ps=[v for v in p if v>0]
    check(sum(ps),1)
    if q==inf:return -log(max(ps))
    if q==1:return -fsum(v*log(v) for v in ps)
    return log(fsum(v**q for v in ps))/(1-q)
def h(p):return H([p,1-p])
def show(*v):print(*(round(t,9) if isinstance(t,float) else t for t in v))
print('Noisy wire, all 16 tables. Error, mean best success, log breadth at q=0,.5,1,2,infinity')
for e in [0,.01,.1,.5]:
    masses=[]
    scores=[]
    for t in product(range(2),repeat=4):
        s=0
        for y,m in product(range(2),repeat=2):
            a=[0,0]
            for x in range(2):
                p=(e if x!=m else 1-e)/4
                a[t[2*x+y]]+=p
                masses.append(p/16)
            check(max(a),a[t[2*m+y]])
            s+=max(a)
        scores.append(s)
    check(sum(scores)/16,1-e/2)
    for q in [0,.5,1,2,inf]:check(H(masses,q),6+H([e,1-e],q))
    show(e,sum(scores)/16,*(H(masses,q) for q in [0,.5,1,2,inf]))

print('Same response with four productive bits for a correct answer, 1/32 wire error')
ep=1/32
def answers(error):
    probabilities=[]
    for t in product(range(2),repeat=4):
        for x,y,m in product(range(2),repeat=3):
            w=(1-error if m==x else error)/64
            n=16 if t[2*m+y]==t[2*x+y] else 1
            if w: probabilities.extend([w/n]*n)
    return probabilities
noisy=answers(ep)
clean=answers(0)
assert max(noisy)<min(clean)
extra=[H(noisy,q)-H(clean,q) for q in [0,.5,1,2,inf]]
check(extra[2],h(ep)-2*ep)
show('Correct probability, clean count, noisy count, gaps at 0,.5,1,2,inf',1-ep/2,len(clean),len(noisy),*extra)

print('Stop risk. Sizes 2..256, exact optima and shared tape reversal')
for N in [2,4,8,16,32,64,128,256]:
    e=1/(N+1)
    old=[1/N]*N
    plus=[(1-e)/N]*N+[e]
    tape0=[1/(N*(N+1))]*(N*(N+1))
    tape1=[1/(N*(N+1))]*(N*N)+[e]
    for q in [0,.5,1,2,10,inf]:
        check(H(plus,q)-H(old,q),log(1+1/N))
        assert H(tape1,q)<H(tape0,q)
    check(H(tape1)-H(tape0),-log(N)/(N+1))
    if N==16:show('Risk, clean bits, fresh bits, tape gain',e,log(N),H(plus),H(tape1)-H(tape0))

print('Conditional independent addition. Background, Shannon A-B, order two A-B')
for k in [0,1]:
    A=[.5/2**k]*2**k+[1/16]*8
    B=[.25/2**k]*2**(k+1)+[.25]*2
    show(k,H(A)-H(B),H(A,2)-H(B,2))
    check(H(A)-H(B),.5)
    assert (H(A,2)>H(B,2))==bool(k)

print('Thermal launch. Steps, order .5, 1, 2, 10, infinity. Full retained gate histories')
# Direct transfer over eight states. Powers apply to individual path weights before summation.
def gate(n,q,exact):
    law=[0.]*8
    if exact:law[4]=1
    else:law=[.125]*8
    P=[]
    for i in range(8):
        x=.245 if i&4 else .0049
        P.append({i:.5,i^4:.01,i^2:x,i^1:.49-x})
    if q==1:
        ent=H(law)
        rows=[H(row.values()) for row in P]
        for _ in range(n):
            ent+=sum(a*b for a,b in zip(law,rows))
            law=[sum(law[i]*P[i].get(j,0) for i in range(8)) for j in range(8)]
        return ent
    if q==inf:return n+(0 if exact else 3)
    v=[x**q if x>0 else 0. for x in law]
    t=log(sum(v))
    v=[x/sum(v) for x in v]
    for _ in range(n):
        a=[sum(v[i]*P[i][j]**q for i in range(8) if j in P[i]) for j in range(8)]
        t+=log(sum(a))
        v=[x/sum(a) for x in a]
    return t/(1-q)
for exact in (True,False):
    branches=[(1,1.)] if exact else [(i//4,.125) for i in range(8)]
    for n in range(5):
        for q in [0,.5,1,2,10,inf]:
            check(H([x for _,x in branches],q),gate(n,q,exact))
        branches=[(y,p*r) for g,p in branches for y,r in
                  [(1-g,.01),(g,.5),(g,.245 if g else .0049),(g,.245 if g else .4851)]]
for n in [16,100,1000]:
    gaps=[gate(n,q,True)-gate(n,q,False) for q in [.5,1,2,10,inf]]
    check(gaps[1],.98*(1-h(.01))*(1-.98**n)/.08-3)
    assert gaps[0]<0<gaps[1] and gaps[2]>0 and gaps[-1]==-3
    show(n,*gaps)

print('Chapter 9. Ordinary bias, workshop premium, cost, advantage over capped upper bound')
for p in [1/16,.25,.4,.5]:
    g=1-h(p)
    c=1+h(p)-2*h(1/64)
    show(p,g,c,16*(7*g/4-c/2))
print('Note 68. Independent enumeration of all 1024 binary delivery patterns')
kits=Counter()
for pattern in product([0,1],repeat=10):
    kits[sum(pattern)//2]+=2**(10-sum(pattern))
assert sum(kits.values())==3**10
mean=F(sum(i*kits[i] for i in kits),3**10)*F(18,25)
assert mean==F(167306,164025)
r=float(1/mean)
show('Replacement separation',r,'full mean',mean)
for beta in [1/16,1/2]:
    g=H([2*(1-beta)/3,2*beta/3,1/3])-1
    gain=lambda q:h(q)-h(2/3)+(1+10*g)*(q-2/3)
    show('Neutral split, surplus at replacement, at full engagement',beta,gain(r),gain(1))
    assert (gain(r)>0)==(beta==.5)
print('Ring. Added setting, horizon, excess bits, extinction chance')
q=1/512
T=512
# Before the first change the stock is one. After it the policy locks in safe routing.
unmoved=1.
extra=0.
loss=0.
for i in range(T):
    extra+=unmoved*h(q)
    loss+=unmoved*q/2
    unmoved*=1-q
check(extra,h(q)*(1-(1-q)**T)/q)
show(q,T,extra,loss)
assert extra>6 and loss<.75
print('Four-site original ring. Independent policy versus safe at order two')
# Even if surviving sites produce indefinitely, an atom of 1/4 bounds H2 above by 4.
check(-2*log(.25),4)

print('Recovery deadline. Equal profile sources, demand for one binary answer')
# Approximate p with pairs (a,b,b), H=1. Nondegenerate input has no half-weight subset.
l,u=.5,1
for _ in range(75):
    a=(l+u)/2
    if h(a)+1-a>1:l=a
    else:u=a
p=[a,(1-a)/2,(1-a)/2]
check(H(p),1)
# At least one draw on the largest input is needed. Set conditional chance to .5/a there.
assert p[0]>.5
show('Shannon entropy, largest atom, minimum mean added draws',H(p),p[0],p[0])

print('Access Lab. Descriptive recount of the archived two-point results')
with (Path(__file__).resolve().parents[1]/'Access-Lab-study01'/'pairs.csv').open(encoding='utf-8-sig') as f:
    rows=[x for x in csv.DictReader(f) if x['phase']=='full' and x['scope']=='policy' and float(x['margin_pp'])==2]
keys={(x['panel'],tuple(sorted((x['current'],x['candidate'])))) for x in rows}
show('Directed cases, unordered panel pairs, LCB rows',len(rows),len(keys),sum(x['panel']=='LCB' for x in rows))
for m in ['Lab','Gaffke','TsengI']:
    v=sum(x[m]!='open' for x in rows)
    off=sum(x[m]!='open' and x['panel']!='LCB' for x in rows)
    show(m,v,'without LCB',off)
    assert all(x[m]==x['Lab'] for x in rows if x['Lab']!='open')
    assert v=={'Lab':88,'Gaffke':122,'TsengI':137}[m]
assert len(rows)==188
print('Checks passed')

