"""Manufactured access r1. Python 3.10+ and NumPy. Run from any directory."""
import math, csv
from pathlib import Path

import numpy as np
out=Path(__file__).resolve().parent
def export(name,head,rows):
    with (out/name).open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f);w.writerow(head);w.writerows(rows)
def ent(p):
    p=np.asarray(p,dtype=float)
    assert np.min(p)>-2e-12
    return -(p*np.log2(np.clip(p,1e-300,None))).sum(axis=-1)
def h(p): return float(ent([p,1-p]))
def check(x,y,tol=5e-10):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<tol,(x,y)
I=np.eye(8);u=I[0];g=np.array([i&1 for i in range(8)],dtype=float)
r=1/50;e=1/100;b=1/3;q=.9
def pulse(z):return [(z,(1-z)/2,(1-z)/2)]*2
def law(r,e):return [(r,(1-r)*e,(1-r)*(1-e)),(r,(1-r)/2,(1-r)/2)]
def jump(rows):
    k=np.zeros((8,8))
    for s in range(8):
        for bit,p in zip((1,2,4),rows[s&1]):k[s,s^bit]=p
    check(k,k.T);check(k.sum(axis=1),1);check(np.diag(k),0);assert (k[k>0]>0).all()
    return k
def evolve(k,t):
    vals,U=np.linalg.eigh(k-I)
    P=(U*np.exp(vals*t))@U.T
    check(P.sum(axis=1),1);check(P,P.T)
    return P
A=jump(pulse(q));B=jump(pulse(b));K=jump(law(r,e));J=(K+I)/2
G=(1-r)*(1-h(e)); C=h(b)+1-b-h(q)-1+q
check(G,ent(K)[1]-ent(K)[0]);check(C,ent(B)[0]-ent(A)[0])
R=G/(2*r)
def exact_launch(z,n):
    return (z-b)*R*(1-(1-r)**n)+h(z)+(1-z)-math.log2(3)
# Independent finite Markov calculation and Poisson equation for infinite offset.
diff=u@(A-B); val=-C
v=np.linalg.solve(I-J+np.ones((8,8))/8,ent(J)-np.mean(ent(J)))
check(v[1]-v[0],R)
check(v@diff-C,(q-b)*R-C)
rows=[]
for n in range(1001):
    formula=exact_launch(q,n);check(val,formula)
    if n<=10 or n in (16,32,64,100,250,500,1000):
        rows.append((n,val,formula,diff@g))
    val+=diff@ent(J);diff=diff@J
export('single_stroke.csv',['post_ticks','matrix_bits','formula_bits','gate_advantage_after_ticks'],rows)
print('Gain G, cost C, premium R:',G,C,R)
print('Tick model first positive, asymptote:',next(i for i in range(100) if exact_launch(q,i)>0),(q-b)*R-C)
print('Slope after initial stroke, against thermal choice at b:',R)
zstar=1/(1+2**(1-R));print('Optimal single stroke z, limiting gain',zstar,(zstar-b)*R+h(zstar)+1-zstar-math.log2(3))
# Equal-time observation of continuous-time process. A and B are first
# unit-rate jump kernels for one unit of time. K is then common forever.
d0=(math.exp(-2*b)-math.exp(-2*q))/2
ct=d0*R-C
check((u@(evolve(A,1)-evolve(B,1)))@g,d0)
print('CT exact timing-matched offset, d0, crossover after launch:',ct,d0,-math.log(1-C/(d0*R))/(2*r))
rows=[]
for m in [1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32768]:
    dt=1/m
    a,c,k=[evolve(T,dt) for T in [A,B,K]]
    cost=(ent(c)[0]-ent(a)[0])*m
    gap=ent(k)[1]-ent(k)[0]
    dist=u@(np.linalg.matrix_power(a,m)-np.linalg.matrix_power(c,m))
    check(dist@g,d0)
    offset=-cost+d0*gap/(-math.expm1(-2*r*dt))
    phi=np.linalg.solve(I-k+np.ones((8,8))/8,ent(k)-np.mean(ent(k)))
    check(-cost+dist@phi,offset,2e-8)
    if m<=64:
        # Direct iteration at a finite horizon, keeping every sampled state.
        d=dist.copy(); val=-cost
        for _ in range(100*m):
            val+=d@ent(k);d=d@k
        check(val,-cost+(offset+cost)*(1-math.exp(-2*r*100)),1e-8)
    rows.append((m,dt,cost,gap,offset,offset-ct))
print('sampled offset',[(m,round(v,6)) for m,_,_,_,v,_ in rows])
assert abs(rows[-1][4]-ct)<0.002
export('cadence.csv',['obs_per_time','spacing','launch_cost_bits','post_row_gap_bits','asymptotic_advantage_bits','minus_limit'],rows)
# Explicit common microscopic permutation refinement. A fair index out of 10000
# continues after launch, 60 for the first stroke. Each index selects a bijection.
for T,M in [(A,60),(B,60),(J,10000)]:
    # g-axis is common, then stay, then x or y depending on gate state.
    gate=int(round(T[0,1]*M));stay=int(round(T[0,0]*M))
    actual=np.zeros((8,8),dtype=int)
    for j in range(M):
        perm=[]
        for s in range(8):
            cutoff=gate+stay+int(round(T[s,s^2]*M))
            bit=1 if j<gate else 0 if j<gate+stay else 2 if j<cutoff else 4
            perm.append(s^bit);actual[s,s^bit]+=1
        assert sorted(perm)==list(range(8)) and all(perm[perm[s]]==s for s in range(8))
    check(actual/M,T)
print('Exact permutation lifts verified. Full index histories tie.')
# Finite unitary lift: take 2 blank qubits per step. For each step, condition
# rotations of record on g, then xor the nonblank record into the data state.
def lift(T):
    U=np.zeros((32,32))
    for s in range(8):
        codes=[0,1,2,4]
        target=np.sqrt(T[s,[s^k for k in codes]])
        v=np.eye(4)[0]-target
        H=np.eye(4)-2*np.outer(v,v)/(v@v)
        for i,k in enumerate(codes):U[(s^k)*4+i,s*4:s*4+4]=H[i]
        check(U[:,s*4].reshape((8,4))**2 @ np.ones(4),T[s])
    check(U.T@U,np.eye(32))
    return U
for T in [A,B,J]:lift(T)
# Independent enumeration of the quantum records through 6 common ticks.
def tree(T):
    state={0:np.array([1.])}
    for K0 in [T]+[J]*6:
        U=lift(K0)
        amps=np.stack([state.get(s,np.zeros_like(next(iter(state.values())))) for s in range(8)])
        new=(U[:,::4]@amps).reshape(8,-1)
        check((new**2).sum(),1.)
        assert np.max((abs(new)>1e-10).sum(axis=0))==1
        state=dict(enumerate(new))
    return ent((new**2).ravel())
check(tree(A)-tree(B),exact_launch(q,6));print('Unitary lift, 6 post-tick lead',exact_launch(q,6))
# Negative and positive controls
for rr,ee in [(.02,.5),(.5,.01),(.02,.01)]:
    T=(jump(law(rr,ee))+I)/2
    phi=np.linalg.solve(I-T+np.ones((8,8))/8,ent(T)-np.mean(ent(T)))
    gain=u@(A-B)@phi-C
    check(gain,(q-b)*(1-rr)*(1-h(ee))/(2*rr)-C)
    print('r, e, single-stroke gain:',rr,ee,gain)
# Compare with a one-shot fully mixed launch over all eight states.
# Includes a fixed allocation losing the whole 3 bits of alternatives
# in the scored record, and an allocation concentrating just the gate bit.
def launchU(p):
    v=np.eye(8)[0]-np.sqrt(p)
    H=np.eye(8)-2*np.outer(v,v)/(v@v)
    U=np.zeros((64,64))
    for s in range(8):
        for j in range(8):U[(s^j)*8+j,8*s:8*s+8]=H[j]
    check(U.T@U,np.eye(64))
    check((U[:,0]**2).reshape((8,8)).sum(axis=1),p)
    return U
def full(z):return (g*z+(1-g)*(1-z))/4
thermal=full(.5);target=I[1];gateonly=full(1)
for p in [target,thermal,gateonly]: launchU(p)
rows=[]
for n in [0,1,4,5,8,15,16,20,32,64,100,256,512,1000]:
    a=R*(1-(1-r)**n)
    results=[]
    for p in [target,gateonly]:
        diff=p-thermal
        val=ent(p)-3.
        for _ in range(n):
            val+=diff@ent(J);diff=diff@J
        check(val,a/2-(3-ent(p)));results.append(val)
    rows.append((n,*results))
export('equilibrium.csv',['post_ticks','exact_target_minus_uniform_bits','gate_only_minus_uniform_bits'],rows)
print('Thermal test at 16, 100:',rows[6],rows[10])
print('Equilibrium limits: exact target, gate-only:', R/2-3,R/2-1)
def score(z):
    return R*(math.exp(-2*b)-math.exp(-2*z))/2+h(z)+1-z-math.log2(3)
def grad(z):return R*math.exp(-2*z)+math.log2((1-z)/(2*z))
lo,hi=b,1.
for _ in range(60):
    mid=(lo+hi)/2
    if grad(mid)>0:lo=mid
    else:hi=mid
check(grad(lo),0.)
check((score(b+1e-6)-score(b-1e-6))/(2e-6),grad(b),1e-8)
assert score(lo)>score(q)>score(b)+1e-7
print('Continuous pulse derivative at uniform, optimum, lead:',grad(b),lo,score(lo))
# General time-dependent controls with fixed state-independent routing.
# Check the dominance inequality on variable schedules independently.
gen=np.random.default_rng(421)
for n in range(2,32):
    schedules=gen.dirichlet(np.ones(3),size=n)
    dist=u.copy()
    for p in schedules:dist=dist@evolve(jump([p,p]),1/n)
    avg=schedules.mean(axis=0)[0]
    check(dist@g,(1-math.exp(-2*avg))/2)
    val=R*((dist@g)-(1-math.exp(-2*b))/2)+ent(schedules).mean()-math.log2(3)
    assert val<=score(avg)+1e-11 and score(avg)<=score(lo)+1e-11
print('All checks passed')
