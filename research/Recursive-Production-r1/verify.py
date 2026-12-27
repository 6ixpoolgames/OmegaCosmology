"""Finite checks for note 27. Python 3.10+, standard library. No sampling."""
from functools import lru_cache
from itertools import product
from math import comb, fsum, isclose, log2


def H(ps):
    return -fsum(p*log2(p) for p in ps if p)


def h(p):
    return H([p,1-p])


def check(x,y):
    assert isclose(x,y,abs_tol=1e-10,rel_tol=1e-12),(x,y)


def benches(initial,kits,shifts,recursive,salvage=0):
    @lru_cache(None)
    def best(b,k,t):
        if t==0:
            return k*salvage,()
        candidates=[]
        for make in range(min(k,b if recursive else initial)+1):
            val,schedule=best(b+make,k-make,t-1)
            candidates.append((b-make+val,(make,)+schedule))
        return max(candidates)
    return best(initial,kits,shifts)


def workshop():
    print('1. Complete search of deterministic workshop schedules.')
    for x in [(4,5,4,0),(1,3,5,1)]:
        a,b,c,k=x
        limited,full=[benches(a,b,c,r,k) for r in (False,True)]
        print('initial, kits, shifts, salvage',x,'   founder only',limited,'   recursive',full)
        assert (limited[0],full[0])==((25,25) if a==4 else (11,12))


def pair(e):
    ps=[(1-e)/2,e/2,e/2,(1-e)/2]
    check(sum(ps),1.)
    check(H(ps),1+h(e))
    return H(ps)


raw,work,build=map(pair,[1/16,1/2,1/64])
g=work-raw
c=raw+work-2*build
q=.98


def baseline(n,T):
    return T*((1<<n)*raw+(1<<(n-1))+g)


def premium(n,T,q):
    return fsum((1+q)**(t-1)*(q*((T-t)*g-c)-(1-h(q))) for t in range(1,n+1))


def bound1(n,T):
    return fsum(max(0.,(T-t)*g-c) for t in range(1,min(2**n,T+1)))


def enumerate_cube(q):
    # For each of the 4096 command words, reconstruct the exact trajectory.
    # Pair labels can be summed analytically since this programme never
    # reads them. Commands on all later layers are fair and unarmed.
    masses=[]
    conditional=[]
    makers=[]
    for word in product([0,1],repeat=12):
        on={0}
        prob=1.
        cond=0.
        for r in range(3):
            mask=1<<r
            pairs=[(i,i^mask) for i in range(8) if not i&mask]
            new=set()
            for j,(a,b) in enumerate(pairs):
                assert b not in on
                eligible=a in on
                p=q if eligible else .5
                bit=word[4*r+j]
                prob*=p if bit else 1-p
                if eligible and bit:
                    cond+=2*build
                    new.add(b)
                elif eligible:
                    cond+=work+raw
                else:
                    cond+=2*raw
            on.update(new)
        cond+=7*(4+len(on)*work+(8-len(on))*raw)
        masses.append(prob)
        conditional.append(prob*cond)
        makers.append(prob*len(on))
    check(fsum(masses),1)
    check(fsum(makers),(1+q)**3)
    if q<1:
        assert min(masses)>0
    return H(masses)+fsum(conditional)


def cube():
    print('\n2. Eight stations, ten rounds, four contacts per round.')
    b=baseline(3,10)
    u=b+bound1(3,10)
    check(bound1(3,10),42*g-7*c)
    assert 16**33 < 16*15**33
    print('gain per working station %.12f, cost per conversion %.12f'%(g,c))
    print('baseline %.12f, all founder-only policies <= %.12f'%(b,u))
    for p in [1.,.98,.95,.9]:
        x=enumerate_cube(p)
        check(x,b+premium(3,10,p))
        if p>=.95:
            assert x>u
        print('q = %.2f    joint %.12f    minus ceiling %+.12f'%(p,x,x-u))
    check(11*g-7,premium(3,10,1.)-bound1(3,10))


def depth():
    print('\n3. Recursive policy versus a generous ceiling with lineage depth capped at d.')
    for d,n in [(2,7),(3,10),(4,14),(5,17),(5,18)]:
        T=2*n
        z=(1+q)**n
        actual=g*((z-1)/q+n*z)-c*(z-1)-(1-h(q))*(z-1)/q
        check(actual,premium(n,T,q)+T*g)
        ceiling=g*sum(comb(T,k+1) for k in range(d+1))
        check(ceiling,g*sum(comb(t,k) for t in range(T) for k in range(d+1)))
        print('d=%d n=%d stations=%d rounds=%d   actual %.7f   bound %.7f   margin %+.7f'
              %(d,n,2**n,T,actual,ceiling,actual-ceiling))
        if actual<=ceiling:
            print('   Bound inconclusive at this size.')
        assert (actual>ceiling)==((d,n)!=(5,17))


if __name__=='__main__':
    workshop()
    cube()
    depth()
    print('\nAll checks passed.')
