"""Omega research note 46. Python 3.10+, standard library only."""
from collections import defaultdict
from math import fsum, log2, isclose, floor
from functools import lru_cache

def close(x,y,eps=2e-9):
    assert isclose(x,y,abs_tol=eps,rel_tol=1e-10), (x,y)

def H(probs):
    return fsum(-p*log2(p) for p in probs if p)

def h(p):
    return H((p,1-p))

def loss(rho):
    return 1-h((1+rho)/2)

def schedule(k,t):
    return [(1<<i,1<<((i+1)%k)) for i in range(t%2,k,2)]

@lru_cache(None)
def transition(s,a,b,q):
    # Marginal occupancy law. For 11 two additional port choices are
    # retained in the record and are counted separately.
    state=s&(a|b)
    if state in (0,a|b):
        return ((s,1.),)
    u=s^state
    return tuple((v,p) for v,p in ((u,q/2),(u|a,(1-q)/2),(u|b,(1-q)/2),(u|a|b,q/2)) if p)

def outputs(s,a,b,q,rho):
    if s&(a|b)==a|b:
        return [(s,(1+j*rho)/4) for j in (1,-1,-1,1)]
    return transition(s,a,b,q)

def walk(k,rounds,choose,rho=0):
    law={1:1.}
    bonus=pair_count=jump=score=0.
    check_times={1,2,3,8,32,rounds}
    for t in range(rounds):
        for a,b in schedule(k,t):
            nxt=defaultdict(float)
            for s,w in law.items():
                state=s&(a|b)
                q=choose(s,t,a)
                if state==a|b:
                    pair_count+=w
                    score+=w*(2-loss(rho))
                elif state:
                    jump+=w*q
                    bonus+=w*h(q)
                    score+=w*(1+h(q))
                for y,p in transition(s,a,b,q):
                    nxt[y]+=w*p
            law=nxt
        if t+1 in check_times:
            close(fsum(law.values()),1)
            close(fsum(w*s.bit_count() for s,w in law.items()),1)
            second=fsum(w*s.bit_count()**2 for s,w in law.items())
            close(second-1,jump)
            close(score,t+1+bonus-loss(rho)*pair_count)
            assert bonus<=2*jump+1e-8
    return score,1-law.get(0,0),jump,pair_count

def raw(k,rounds,choose,rho):
    # Generate every complete labelled history. Duplicate occupancies here
    # may have different output ports. They remain distinct histories.
    records=[(1,1.)]
    for t in range(rounds):
        for a,b in schedule(k,t):
            records=[(y,p*w) for s,p in records for y,w in outputs(s,a,b,choose(s,t,a),rho) if w]
    close(fsum(p for s,p in records),1)
    return H(p for s,p in records),fsum(p for s,p in records if s)

def bellman(k,n,rho):
    # Backward induction over all accessible gate choices, including
    # choices that see earlier decisions and their results in this round.
    V=[0.]*(1<<k)
    alive=[int(s!=0) for s in range(1<<k)]
    for t in reversed(range(n)):
        for a,b in reversed(schedule(k,t)):
            W=[]; surv=[]
            for s in range(1<<k):
                options=[]
                for q in (0,.5,1.):
                    out=outputs(s,a,b,q,rho)
                    score=H(p for y,p in out)+fsum(p*V[y] for y,p in out)
                    prob=fsum(p*alive[y] for y,p in out)
                    options.append((score,prob))
                best=max(options)
                W.append(best[0]); surv.append(best[1])
            V,alive=W,surv
    return V[1],alive[1]

def main():
    safe=lambda s,t,a:0
    paired=lambda s,t,a:1
    rich=lambda s,t,a:.5
    adaptive=lambda s,t,a:(0,.5,1.)[(s+t+a)%3]
    for k in (2,4):
        for strategy in (safe,paired,rich,adaptive):
            for rho in (0,.23):
                for n in (1,2,3):
                    x,y=raw(k,n,strategy,rho)
                    u,v,*_=walk(k,n,strategy,rho)
                    close(x,u);close(y,v)
    print("Full history enumeration matches occupancy accounting in 48 checks.")
    for k,n in ((2,80),(4,240),(6,600),(8,1100)):
        base=walk(k,n,safe)
        tie=walk(k,n,paired)
        peak=walk(k,n,rich)
        close(base[0],n);close(base[1],1)
        close(tie[0],n);close(tie[1],1/k,1e-6)
        close(peak[1],1/k,2e-6)
        close(peak[0]-n,2*(k-1),2e-5)
        print(f"K={k}, rounds {n}: tied survival {tie[1]:.8f} vs 1. "
              f"Independent survival {peak[1]:.8f}, excess {peak[0]-n:.8f}")
    for k,n in ((2,12),(4,24),(6,30)):
        x,y=bellman(k,n,0)
        assert x<=n+2*(k-1)+1e-8
        assert x>=walk(k,n,rich)[0]-1e-9
        print(f"Finite optimum K={k} n={n}: excess {x-n:.9f}, survival {y:.9f}")
    rho=.4
    for ceiling in (2,3,4):
        # Stop taking risks when this count is reached, with K=4.
        def stop(s,t,a):
            return .5 if s.bit_count()<ceiling else 0.
        x,s,j,c=walk(4,500,stop,rho)
        y,_,_,d=walk(4,600,stop,rho)
        close(s,1/ceiling);close(j,ceiling-1)
        close((d-c)/100,(ceiling-1)/6)
        close((y-x)/100,1-loss(rho)*(ceiling-1)/6)
        print(f"Cap 4, stop at {ceiling}: pair rate {(d-c)/100:.9f}, score rate {(y-x)/100:.9f}")
    for rho in (.1,.01,.001):
        d=loss(rho)
        M=2+4/d
        m=floor(log2(M))
        gain=lambda n:(2+d)*(1-2.**(-n))-d*n/2
        first=floor(M)+1
        assert gain(first)<0<gain(first-1)
        for n in (1,4,m,60,100):
            x,y=bellman(2,n,rho)
            z=min(m,n)
            close(x-n,gain(z));close(y,(1+2**(-z))/2)
        print(f"rho {rho}, loss {d:.12g}, first full-run reversal {first}, final risk rounds {m}, "
              f"end survival {(1+2**(-m))/2:.10f}")
    q=1-2.**-30
    print(f"100 positions, menu 0 or 1-2^-30. Limiting lead {99*h(q)/q:.12g} bits, survival .01.")
    for k in (2,5,100):
        for i in range(101):
            a=i/100
            s=a+(1-a)/k
            j=(1-a)*(k-1)
            close(j,k*(1-s))
            assert j>=1/s-1-1e-10
    print("303 intermediate trade-off and second-moment checks passed.")

if __name__=="__main__":
    main()
