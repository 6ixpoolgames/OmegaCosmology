"""Check the finite experiments and stopping-time counterexample in research note 23.
No external data. Python 3 standard library only.
"""
from fractions import Fraction as Q
from itertools import product
from math import log2, fsum, sqrt, pi, isclose, comb
from array import array


def H(masses):
    return -fsum(float(x)*log2(x) for x in masses if x)


def h(p):
    return H([p,1-p])


def check(x,y):
    assert isclose(x,y,abs_tol=1e-10,rel_tol=1e-10),(x,y)


c=1-h(.25)
g=1-h(1/3)


def cascade(depth):
    # Root has index 0 and children 2*i+1,2*i+2. Even disconnected
    # gates produce a record. The conditional distribution alone changes.
    for word in product((0,1),repeat=7):
        p=Q(1)
        on=[False]*7
        for i,x in enumerate(word):
            parent=(i-1)//2
            on[i]=(i+1).bit_length()<=depth and (i==0 or (on[parent] and word[parent]==1))
            q=Q(1,2) if on[i] else Q(1,3)
            p*=q if x else 1-q
        yield p,sum(on)


def check_generators():
    print('I. Seven recorded gates. Each of the 4 cases has 128 possible records.')
    print('depth    active mean    gate bits added   net per operation    D-C bits per round')
    for d in range(4):
        leaves=list(cascade(d))
        ps=[p for p,k in leaves]
        assert len(ps)==128 and sum(ps)==1
        count=sum(p*k for p,k in leaves)
        assert count==d
        bits=H(ps)-7*h(1/3)
        check(bits,d*g)
        # Also check the joint entropy of site and gate records without factoring it.
        work=H(p*q for p in ps for q in [Q(3,8),Q(1,8),Q(1,8),Q(3,8)])
        repair=H(p/4 for p,_ in cascade(0) for _ in range(4))
        check(work-repair,bits-c)
        print(f'{d:4d} {float(count):14.1f} {bits:18.9f} {work-repair:19.9f} {(work-repair)/10:19.9f}')
        assert (work>repair)==(d==3)


def check_timing():
    print('\nII. Expected number of launched generators, with identical independent descendants per launch.')
    print('survival    either    first-site    together    Bellman     maximising fixed rules')
    for s in [Q(1,2),Q(4,5),Q(9,10)]:
        # All deterministic stationary rules. 00 cannot launch.
        values={}
        for accept in product((False,True),repeat=3):
            k=sum(accept)
            offered=sum(a*m for a,m in zip(accept,(1,1,2)))
            values[accept]=Q(offered)/(4-s*(4-k))
        v=max(values.values())
        check(float(v),float((s*v+2*max(1,s*v)+max(2,s*v))/4))
        named=[values[a] for a in [(1,1,1),(0,1,1),(0,0,1)]]
        assert named==[1/(1-s/4),Q(3,4)/(1-s/2),Q(1,2)/(1-3*s/4)]
        print(f'{str(s):>8}',*(f'{float(x):11.6f}' for x in named+[v]),sum(x==v for x in values.values()))


def increments(T,n):
    now=min(n,max(0,T-n))
    later=min(n,max(0,T-2*n))+max(0,T-3*n).bit_length()
    return later-now


def check_prefixes():
    # Direct enumeration of complete joint records through five physical ticks.
    # The walk freezes after reaching zero, so no fair steps then go unrecorded.
    def enumerate_history(T,later):
        def go(t,position,n,mass):
            if t>T:
                yield mass
                return
            if n is None:
                steps=[(position-1,Q(1,2)),(position+1,Q(1,2))]
            else:
                steps=[(0,Q(1))]
            for pos,w in steps:
                hit=n if n is not None else (t if pos==0 else None)
                up=False
                if hit is not None:
                    u=t-3*hit
                    if later:
                        up=2*hit<t<=3*hit or (u>0 and u&(u-1)==0)
                    else:
                        up=hit<t<=2*hit
                for pr in ([Q(1,4)]*4 if up else [Q(3,8),Q(1,8),Q(1,8),Q(3,8)]):
                    yield from go(t+1,pos,hit,mass*w*pr)
        probs=list(go(1,1,None,Q(1)))
        assert sum(probs)==1
        return H(probs),len(probs)
    for T in range(1,6):
        a,size=enumerate_history(T,False)
        b,size2=enumerate_history(T,True)
        assert size==size2
        check(b-a,c*fsum((comb(2*k,k)/((k+1)*2**(2*k+1)))*increments(T,2*k+1) for k in range((T+1)//2)))
    print('\nIII. Direct full-prefix check passed. Each plan has',size,'complete histories at tick 5.')


def check_tail():
    # P(N=2k+1)=Catalan(k)/2^(2k+1); P_(k+1)/P_k=(2k+1)/(2k+4).
    horizons=[16,64,256,1024,4096,16384,65536,262144,1048576,4194304]
    ps=array('d',[.5])
    for k in range(horizons[-1]//2):
        ps.append(ps[-1]*((2*k+1)/(2*k+4)))
    for k in range(50):
        check(ps[k],comb(2*k,k)/((k+1)*2**(2*k+1)))
    print('T      later minus early bits     gap/sqrt(T)      expected missed burst    expected new draws')
    for T in horizons:
        # Outside T/3 < n < T both scheduled bursts are equal up to this horizon.
        loss=fsum(ps[k]*min(3*(2*k+1)-T,T-(2*k+1),2*k+1) for k in range((T+3)//6,T//2))
        # Below T/3 the second, continuing generator can have started.
        new=fsum(ps[k]*max(0,T-3*(2*k+1)).bit_length() for k in range((T+3)//6))
        gap=c*(new-loss)
        if T<=65536:
            check(gap,c*fsum(ps[k]*increments(T,2*k+1) for k in range(T//2)))
        print(f'{T:7d} {gap:22.9f} {gap/sqrt(T):15.9f} {loss:23.8f} {new:21.8f}')
    # Leading deficit: (2*sqrt(2/pi))*(2sqrt(2)-1-sqrt(3)).
    coef=c*2*sqrt(2/pi)*(2*sqrt(2)-1-sqrt(3))
    print('Predicted limiting gap/sqrt(T):',-coef)
    assert abs(c*loss/sqrt(T)-coef)<1e-6
    print('Forcing the switch by tick 101 (including the remaining mass at 101):')
    for T in (256,4096,65536,1048576):
        cap=101
        finite=fsum(ps[k]*increments(T,2*k+1) for k in range(cap//2))+(1-fsum(ps[:cap//2]))*increments(T,cap)
        if T>3*cap:
            assert finite>0
        print(f'{T:7d}   {c*finite:+.9f} bits')


if __name__=='__main__':
    check_generators()
    check_timing()
    check_prefixes()
    check_tail()
    print('All checks passed.')
