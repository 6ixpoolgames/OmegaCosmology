"""Finite checks of the two-walk locking comparison. Python 3 standard library."""
from fractions import Fraction as Q
from math import comb, log, log2, pi, sqrt, fsum, isclose
from array import array
from itertools import product

c = 1+.25*log2(.25)+.75*log2(.75)
# A response table is (build on trigger first or simultaneous, build on loss first).
E,B,F,R=(0,0),(1,1),(1,0),(0,1)
rules=(E,B,F,R)


def hits(k):
    """P(first hit at 2k+1), P(other walk has not hit by 2k)."""
    b=Q(comb(2*k,k),4**k)
    return b/(2*k+2),b


def change(n,t):
    return (min(n,max(0,t-2*n)) - min(n,max(0,t-n))
            + max(0,t-3*n).bit_length())


def direct(t,rule):
    """Enumerate all records including signals before and after lock.
    The first output is used by the second walk. No separate draw for its steps.
    """
    def visit(i,x,y,n,m,decision,weight):
        if i>t:
            yield weight
            return
        released=False
        if n is not None:
            if decision:
                u=i-3*n
                released=2*n<i<=3*n or (u>0 and (u & (u-1))==0)
            else:
                released=n<i<=2*n
        # Once stopped the trigger remains at zero.
        steps=((0,Q(1)),) if n else ((-1,Q(1,2)),(1,Q(1,2)))
        for dx,p in steps:
            nx=x+dx
            nn=i if n is None and nx==0 else n
            for bit in (0,1):
                ny=0 if m else y+2*bit-1
                mm=i if m is None and ny==0 else m
                a=decision
                if a is None and (nn or mm):
                    a=rule[0] if nn else rule[1]
                for other in (0,1):
                    q=Q(1,4) if released else (Q(3,8) if bit==other else Q(1,8))
                    yield from visit(i+1,nx,ny,nn,mm,a,weight*p*q)
    ps=list(visit(1,1,1,None,None,None,Q(1)))
    assert sum(ps)==1
    return len(ps), -fsum(float(p)*log2(p) for p in ps)


def check_finite():
    for t in range(1,6):
        h=[direct(t,rule) for rule in rules]
        assert len({v[0] for v in h})==1
        for (_,hh),rule in zip(h,rules):
            expected=Q(0)
            for k in range((t+1)//2):
                p,b=hits(k)
                expected+=p*(b*rule[0]+(1-b)*rule[1])*change(2*k+1,t)
            assert isclose(hh-h[0][1],float(expected)*c,abs_tol=1e-11)
    print('Direct joint-record check at ticks 1 to 5 for all four tables passed.')
    print('Tick 5:',h[0][0],'records per table.')
    # Check the first-hit recurrence for starting heights x=1,...,6.
    for x in range(1,7):
        current={x:Q(1)}
        for t in range(1,41):
            nxt={}
            for pos,mass in current.items():
                for step in (-1,1):
                    nxt[pos+step]=nxt.get(pos+step,0)+mass/2
            target=Q(x*comb(t,(t+x)//2),t*2**t) if t>=x and (t+x)%2==0 else Q(0)
            assert nxt.pop(0,Q(0))==target
            current=nxt
    print('Conditional first-hit law checked at six starting heights.')


def main():
    check_finite()
    print('I probability 2/pi:',2/pi,'  c:',c,'  c*2/pi:',c*2/pi)
    print('t            F-E             B-E             F-B        F-E-1   expected live ticks')
    limit=2**22
    b=array('d',[1.])
    for k in range(limit//2):
        b.append(b[-1]*((2*k+1)/(2*k+2)))
    for k in range(100):
        p,v=hits(k)
        assert isclose(b[k],float(v),abs_tol=1e-14)
        assert isclose(b[k]/(2*k+2),float(p),abs_tol=1e-14)
    prob=fsum(v*v/(2*k+2) for k,v in enumerate(b))
    assert abs(prob-2/pi)<1e-7
    print('P(I) partial sum through tick',limit+1,prob)
    # P(S>t)=P(N>t)^2. P(N>2k)=b_k and P(N>2k+1)=b_(k+1).
    for j in [4,6,8,10,12,14,16,18,20,22]:
        t=2**j
        f=c*fsum(b[k]**2/(2*k+2)*change(2*k+1,t) for k in range(t//2))
        allbuild=c*fsum(b[k]/(2*k+2)*change(2*k+1,t) for k in range(t//2))
        live=fsum(b[k]**2+b[k+1]**2 for k in range(t//2))
        print(f'{t:7d} {f:14.8f} {allbuild:15.8f} {f-allbuild:15.8f} {f-1:12.8f} {live:15.7f}')
    assert f>1 and f-allbuild>1 and allbuild<0
    print('Irrevocable rental threshold in bits per live tick:',c/log(2))
    print('All checks passed.')


if __name__=='__main__':
    main()
