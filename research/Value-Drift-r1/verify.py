"""Research note 50. Numerical checks in Python 3.10+ using only the standard library."""
from math import comb, log2, log, exp, fsum, isclose, prod, sqrt, lgamma
from itertools import product
from collections import Counter

def close(a,b):
    assert isclose(a,b,rel_tol=2e-9,abs_tol=2e-10),(a,b)

def entropy(xs):
    return -fsum(x*log2(x) for x in xs if x>0)

def var(k,n):
    return k*(n-k)/(n*n)

def binomial(n,p):
    if p==0 or p==1:
        return [float(i==int(n*p)) for i in range(n+1)]
    # Start at the mode to avoid underflow in the tails.
    a,b=log(p),log(1-p)
    j=int((n+1)*p)
    row=[0.]*(n+1)
    row[j]=exp(lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)+j*a+(n-j)*b)
    for k in range(j,n):
        row[k+1]=row[k]*((n-k)/(k+1))*(p/(1-p))
    for k in range(j,0,-1):
        row[k-1]=row[k]*(k/(n-k+1))*((1-p)/p)
    return row

def forward(ns):
    u=[0.,1.,0.]
    q=1.
    L=0.
    for n,r in zip(ns,ns[1:]):
        nxt=[0.]*(r+1)
        for k,mass in enumerate(u):
            for j,p in enumerate(binomial(r,k/n)):
                nxt[j]+=mass*p
        u=nxt
        q*=1-1/r
        L+=r*log2(n)
        close(sum(u),1)
        close(sum(p*var(j,r) for j,p in enumerate(u)),q/4)
    active=fsum(u[1:-1])
    assert q<=active+1e-10 and active<=2*exp(3)*q+1e-10
    qlaw=[u[j]*4*var(j,ns[-1])/q for j in range(ns[-1]+1)]
    close(sum(qlaw),1)
    cost=fsum(p*log2(4*var(j,ns[-1])/q) for j,p in enumerate(qlaw) if p)
    assert -log2(active)-1e-10<=cost<=-log2(q)+1e-10
    return L,active,q,cost

def enumerate_maps(ns):
    law=Counter()
    protected=Counter()
    total=0
    def visit(t,x,w):
        nonlocal total
        if t==len(ns)-1:
            total+=1
            law[sum(x)]+=1
            protected[sum(x)]+=w
            return
        n,r=ns[t:t+2]
        actions=list(product(range(n),repeat=r))
        h=var(sum(x),n)
        z=0
        for a in actions:
            y=tuple(x[j] for j in a)
            prob=var(sum(y),r)/((1-1/r)*h*len(actions)) if h else 0.
            z+=prob
            visit(t+1,y,w*prob)
        if h: close(z,1)
    visit(0,(0,1),1.)
    L,s,q,cost=forward(ns)
    close(log2(total),L)
    close(1-(law[0]+law[ns[-1]])/total,s)
    for j,count in law.items():
        close(protected[j],count/total*4*var(j,ns[-1])/q)
    return total

def ancestry():
    for n in range(2,201):
        for y in (1,2,3,7,20,100,200,500,10000):
            r=1-1/n
            u=(n-1)*(1-r**y)
            assert u<=min(y*r, y/(1+y/(2*n)))+1e-10
    print("Backward occupancy bounds passed over 1,791 pairs.")
    n=sum(enumerate_maps(s) for s in ([2,2,2,2],[2,3,4,3],[2,4,2,3],[2,3,2,2,2]))
    print(f"Enumerated {n:,} full succession histories, including all physical donor identities.")
    for T in (1,2,5,10,20):
        L,s,q,cost=forward([2]*(T+1))
        close(s,2**(-T))
        close(cost,T)
        print(f"Two successors, 10 issues, T={T:2}: bits={10*L:.0f}, probability of one available rule {(1-s)**10:.10f}")
    anchored=[0.,1.]
    neutral=[0.,1.,0.]
    for n in range(2,42):
        # One permanently zero regulator. n other successors are free.
        a=[0.]*(n+1)
        b=[0.]*(n+2)
        for k,mass in enumerate(anchored):
            for j,p in enumerate(binomial(n,k/n)):
                a[j]+=mass*p
        for k,mass in enumerate(neutral):
            for j,p in enumerate(binomial(n+1,k/n)):
                b[j]+=mass*p
        close(fsum(a[1:]),fsum(b[1:-1]))
        anchored,neutral=a,b
    print("With one permanent answer, the chance of continued disagreement still matches for all 40 growth steps.")
    for T in (2,6,14,30,62,126,254):
        L,s,q,cost=forward(list(range(2,T+3)))
        close(q,2/(T+2))
        assert s<=8/T+1e-10
        print(f"Linear growth T={T:3}, N={T+2:3}: bits={L:12.5f}, last={((T+2)*log2(T+1)):10.4f}, live={s:.9f}, probability of one rule (10 issues)={(1-s)**10:.8f}, insurance cost lower={-log2(s):.6f}, achieved={cost:.6f}, upper={-log2(q):.6f}")
    print(f"Doubling population from two, lower bound for continued variation after 100 generations {prod(1-2**(-i) for i in range(2,102)):.8f}")

def returns():
    # One initial 0 and 1. Count all histories directly for two successors
    # with variable numbers of extra binary records while both are live.
    for b in ([0]*9,[1]*8,[0,1]*4,[2]*6,[1,0,2,0,0,1,1]):
        T=len(b)
        live,closed=1,0
        for g in b:
            live,closed=2*live*2**g,4*closed+2*live*2**g
        z=sum(2**(sum(b[:j])-j) for j in range(1,T+1))+2**(sum(b)-T)
        close(live+closed,z*4**T)
        close(live/(live+closed),2**(sum(b)-T)/z)
        print(f"Extra bits {b}: gain above base {log2(z):.7f}, live at cutoff under horizon optimum {live/(live+closed):.7f}")
    for T in (7,15,31,63,127,255):
        L,s,q,cost=forward(list(range(2,T+3)))
        A=-log2(q)
        for g in (0,.25,.5,1,1.5,2):
            gain=g*A-cost
            assert gain+1e-8>=(g-1)*A
    print("Comparison scale for linear growth and permanent preservation checked.")

def renewal():
    for e in (.01,.05,.15,.35):
        for t in range(1,81):
            r=2*t+1
            eps=sum(binomial(r,e)[t+1:])
            assert 0<eps<=(2*sqrt(e*(1-e)))**r*(1+1e-8)
        v=2*e*(1-e)
        f=v/(.5+v)
        close(f,v+(.5-v)*f)
    e=.1
    rho=2*sqrt(e*(1-e))
    u=rho*rho
    for T in (5,10,20,30):
        mass=10*rho*u**(T+1)*((T+3)/(1-u)+u/(1-u)**2)
        direct=sum(10*(t+2)*rho**(2*t+1) for t in range(T+1,400))
        close(mass,direct)
        print(f"Recovery ceiling beyond T={T:2}, 10 issues, per-copy error .1: {mass:.6g}")
    print("All checks passed.")

if __name__=="__main__":
    ancestry()
    returns()
    renewal()
