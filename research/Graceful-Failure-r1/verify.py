"""Omega note 47. Python 3.10+, standard library only."""
from math import comb, fsum, log2, isclose
from itertools import product

def H(probs):
    return -fsum(p*log2(p) for p in probs if p)

def h(p):
    return H([p,1-p])

def close(a,b):
    assert isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def mixtures():
    for D in (0,.01,.5,1,2,5,10):
        r=1/(1+2**D)
        close(h(r)-D*r,log2(1+2**(-D)))
        print(f"Gap {D:.2f}: exact survival floor {2**(-D):.9f}, gain at zero survival {h(r)-D*r:.9f}")
    for s in (.01,.1,.28,.45,.9,.999):
        A=log2(1/s)
        for i in range(101):
            r=i/100
            gain=h(s+r*(1-s))-(1-r)*h(s)
            assert gain<=A*r+1e-12
        r=1e-6
        assert (h(s+r*(1-s))-(1-r)*h(s))/r>A-.0001
    print("Binary mixture bound checked along 6 probability grids.")

def F(s):
    return s+(2-s)*h((1-s)/(2-s))

def offspring():
    for s in (0,.1,.2,.5,.9,.95,1):
        print(f"survival {s:.2f}: attainable upper rate {F(s):.10f}")
    lo,hi=0.,1.
    for _ in range(65):
        m=(lo+hi)/2
        if F(m)>1.98:
            lo=m
        else:
            hi=m
    print(f"99% rate allows at most {hi:.10f} survival")
    for n in (10,100,1000,10**6):
        s=1.
        for _ in range(n):
            s-=s*s/4
        assert s<=4/(n+4)+1e-12
        print(f"Full growth optimum at n={n}: survival {s:.10g}")
    # A direct unmarked process. Count child vectors with m live children.
    # Also check identity against a randomly marked line representation.
    for s in (.1,.25,.5,.8,1):
        p=(1-s)/(2-s)
        for k in range(1,17):
            probs=[m/(2*k)*p**(m-1)*(1-p)**(2*k-m) for m in range(1,2*k+1)]
            weights=[comb(2*k,m)*prob for m,prob in enumerate(probs,1)]
            close(fsum(weights),1)
            close(fsum(m*w for m,w in enumerate(weights,1)),1+(2*k-1)*p)
            entropy=-fsum(w*log2(prob) for w,prob in zip(weights,probs) if w)
            marked=log2(2*k)+(2*k-1)*h(p)
            close(entropy+fsum(w*log2(m) for m,w in enumerate(weights,1)),marked)
        # Conditional mean sizes and expected number of live parents over time.
        mean=1.
        marked=1.
        for j in range(1,5001):
            assert mean*s<=1+1e-10
            marked+=1+(2*mean-1)*h(p)
            mean=1+(2*mean-1)*p
        close(s*mean,1)
        lower=(h(s)+s*(marked-log2(mean)))/5001
        upper=(h(s)+s*marked)/5001
        assert lower<=F(s)+1e-3 and upper>F(s)-.01
        print(f"s={s:.2f}: 5001-step rate between {lower:.9f} and {upper:.9f}")
    print("80 unmarked transition distributions checked.")

def small_trees():
    # A range of 3-generation correlated sibling laws, with decisions
    # depending on the live population and the generation. Records keep
    # ordered occupations. Each parent always has expected offspring one.
    tests=0
    for table in product((0,.17,.5,.9,1),repeat=4):
        counts={1:1.}
        bits=0.
        for t in range(3):
            nxt={}
            for k,w in counts.items():
                q=table[(t+k)%4]
                bits+=w*k*(1+h(q))
                pmf=[1.]
                for _ in range(k):
                    out=[0.]*(len(pmf)+2)
                    for i,a in enumerate(pmf):
                        for j,r in enumerate((q/2,1-q,q/2)):
                            out[i+j]+=a*r
                    pmf=out
                for m,b in enumerate(pmf):
                    nxt[m]=nxt.get(m,0)+w*b
            counts=nxt
            s=max(0,min(1,1-counts.get(0,0)))
            close(fsum(k*p for k,p in counts.items()),1.)
            assert bits<=h(s)+(t+1)*F(s)+1e-10
            tests+=1
    print(f"Finite survival bound checked on {tests} small tree profiles.")

if __name__=='__main__':
    mixtures()
    offspring()
    small_trees()
