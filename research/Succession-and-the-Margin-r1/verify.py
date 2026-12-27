"""Research note 41. Python 3.10+, standard library. No sibling imports."""
from itertools import product
from fractions import Fraction
from math import comb, floor, fsum, log, log1p, log2, pi, sin, tan

LN2=log(2)
N=32
t=9*pi/64


def delta(k,b):
    return -log1p(-2.0**(-b)*(1-2.0**(-k)))/LN2


def h(p):
    return -fsum(x*log2(x) for x in (p,1-p) if x>0)


def J(x,m=1):
    s=sin(x)**2
    return h(s)+m*s


def jp(x,m=1):
    return sin(2*x)*(m-2*log2(tan(x)))


def loss(a,m):
    return N*(J(t)-J(t-a/N))-J(a,m)


def critical():
    def minimum(m):
        lo,hi=.45,pi/4
        for _ in range(60):
            x=(lo+hi)/2
            if jp(t-x/N)>jp(x,m):
                hi=x
            else:
                lo=x
        return (lo+hi)/2
    lo,hi=1.5,2.
    for _ in range(50):
        m=(lo+hi)/2
        if loss(minimum(m),m)>0:
            lo=m
        else:
            hi=m
    return (lo+hi)/2-1.5,loss(pi/2,1.5)


def count():
    for k,b in product(range(1,5),range(7)):
        all_words=list(product(range(2**b),range(2**k)))
        allowed=[(w,g) for w,g in all_words if w or not g]
        assert len(allowed)==2**(k+b)-2**k+1
        assert abs(log2(len(all_words)/len(allowed))-delta(k,b))<1e-12
        assert all((Fraction(1 if not w else 2**k,len(allowed))*
                    Fraction(1,1 if not w else 2**k)==Fraction(1,len(allowed)))
                   for w,g in allowed)
    # All partitions into blocks and whole-number capacity allocations by DP.
    from functools import lru_cache
    @lru_cache(None)
    def best(n,b,r):
        if n==0:
            return 0 if b==0 else float('inf')
        return min(delta(k,w)+best(n-k,b-w,r)
                   for k in range(1,min(n,r)+1) for w in range(b+1))
    for n in range(1,11):
        check=best(n,2*n,1)
        assert abs(check-n*delta(1,2))<1.e-11
        assert abs(best(n,2*n,n)-delta(n,2*n))<1.e-11
        for k in range(1,n+1):
            low=n/k*2.**(-2*k)/(2*LN2)
            assert best(n,2*n,k)+1.e-13>=low
    print('28 exact record counts and uniform schedules. Block partitions and command allocations through ten sites checked.')


def inheritance():
    # Distribution of the number of live children, not just its mean.
    for rho in (Fraction(2,5),Fraction(1,2),Fraction(3,4),Fraction(1)):
        law={1:Fraction(1)}
        for j in range(6):
            assert sum(law.values())==1
            assert sum(k*p for k,p in law.items())==(2*rho)**j
            if j==5:
                break
            new={}
            for k,p in law.items():
                for i in range(2*k+1):
                    new[i]=new.get(i,0)+p*comb(2*k,i)*rho**i*(1-rho)**(2*k-i)
            law=new
    print('Transmission: exact binomial distributions through five generations at four edge probabilities.')


def run():
    count()
    inheritance()
    low,high=critical()
    d=delta(1,2)
    print('Launch premium thresholds: some chance %.10f, guaranteed %.10f.'%(low,high))
    print('Shortfall per independent binary veto with two command bits %.12f.'%d)
    print('Generations   sites    separate vetoes     joint veto      sure net (separate)')
    for T in range(1,7):
        k=2**T-1
        pool=fsum(delta(2**j,2*2**j) for j in range(T))
        print('%8d %9d  %16.10f %15.10f  %+19.10f'%(T,k,k*d,pool,k*d-high))
    assert d<low<3*d and 7*d<high<15*d
    assert loss(pi/4,1.5+3*d)<0
    print('Two generations: p=1/2 net gain %.10f.'%-loss(pi/4,1.5+3*d))
    four=fsum(delta(2**j,2*2**j) for j in range(4))
    tail=2/LN2*2**-32/(1-2**-32)
    assert four+tail<.267223<low
    print('All finite joint-veto totals below %.12f. Remaining distance to first threshold > %.9f.'%
          (four+tail,low-four-tail))
    print('Single veto on all fifteen sites %.12g.'%delta(15,30))
    print('Fidelity cutoffs for strict eventual gains %.10f and %.10f.'%((1-d/low)/2,(1-d/high)/2))
    print('Critical transmission: first generation counts for nonzero and guaranteed rescue %d and %d.'%
          (floor(low/d)+1,floor(high/d)+1))
    surv=1.
    for _ in range(12):
        surv=1-(1-.5*surv)**2
    print('Probability a thirteenth generation is present at critical transmission %.10f.'%surv)
    print('After 13 generations at critical transmission, guaranteed rescue leads by %.10f.'%(13*d-high))
    print('Four complete generations, break-even extra cost per living site, bits %.10f.'%(d-high/15))
    print('An aligned p=.60 local split: four-generation sure net %.10f.'%(15*(d-(1-h(.6)))-high))
    for eps in (.01,.05):
        mass=2**h(eps)
        allowed=mass/(6+mass)
        gain=3-log2(6+mass)
        assert abs(3-gain-(h(allowed)+allowed*h(eps)+(1-allowed)*log2(6)))<1e-12
        print('Veto error %.2f: cost per site %.10f, four-generation sure net %+.10f.'%
              (eps,gain,15*gain-high))
    for g in range(1,21):
        sites=2**g
        for width in range(1,2*g+1):
            groups=(sites+width-1)//width
            smaller,extra=divmod(sites,groups)
            upper=(groups-extra)*delta(smaller,2*smaller)+extra*delta(smaller+1,2*smaller+2)
            lower=sites/width*2**(-2*width)/(2*LN2)
            assert lower<=upper
    print('Local pooling estimates checked for 420 frontier sizes and group widths.')
    print('Independent late marks example (note 37): n=10, d=8, k=6, p=1/4, q=11.')
    loss1=fsum(comb(8,m)*.25**m*.75**(8-m)*(m>2) for m in range(9))*log2(11)
    print('First locally settled priority saves %.10f bits in that model.'%loss1)
    print('All checks passed.')


if __name__=='__main__':
    run()
