"""Finite checks for note 13. Python 3.10+, standard library only."""
from fractions import Fraction as Q
from itertools import combinations
from math import fsum, log2, isclose, sqrt
from random import Random


def equal(x, y):
    assert isclose(x, y, rel_tol=1e-11, abs_tol=1e-11), (x, y)


def entropy(p):
    return fsum(-x * log2(x) for x in p if x)


def life(p, exposure):
    return fsum(-x * log2(w) for x, w in zip(p, exposure))


def survival_area(p, exposure):
    times = [-log2(w) for w in exposure]
    edges = sorted(set([0.0] + times))
    return fsum((b-a)*sum(x for x,t in zip(p,times) if t >= b)
                for a,b in zip(edges,edges[1:]))


def random_law(rng, n):
    a = [rng.randrange(1, 100) for _ in range(n)]
    return [Q(x,sum(a)) for x in a]


def partitions(n, d):
    for breaks in combinations(range(1,n), d-1):
        ends = (0,)+breaks+(n,)
        yield [Q(b-a,n) for a,b in zip(ends,ends[1:])]


def filter_checks():
    rng = Random(1314)
    count = 0
    for n in range(2,13):
        for d in range(2,min(5,n)+1):
            for p in partitions(n,d):
                q = random_law(rng,d)
                h = entropy(p)
                equal(life(p,p),h)
                equal(survival_area(p,q),life(p,q))
                assert life(p,q) >= h - 1e-12
                # An arbitrary partition of the routes into equally exposed classes.
                tags = [rng.randrange(d) for _ in p]
                grouped = [sum(p[i] for i in range(d) if tags[i]==k) for k in range(d)]
                equal(life(p,[grouped[k] for k in tags]), entropy(grouped))
                # Overlapping failure modes. Each row hits its own route and may hit others.
                modes = [{j} | {i for i in range(d) if rng.random()<.3} for j in range(d)]
                b = max(map(len,modes))
                def loads(alloc):
                    return [sum(alloc[j] for j in range(d) if i in modes[j]) for i in range(d)]
                assert life(p,loads(q)) >= h-log2(b)-1e-12
                assert life(p,loads(p)) <= h+1e-12
                # The linear and accelerating schedules give different optimisers.
                r = sum(sqrt(x) for x in p)
                linear = [sqrt(x)/r for x in p]
                score = lambda u: fsum(x*(1/y-1) for x,y in zip(p,u))
                equal(score(linear), r*r-1)
                assert score(q) >= score(linear)-1e-12
                c = sum(x*x for x in p)
                fast = [x*x/c for x in p]
                accel = lambda u: fsum(2*x*(1-sqrt(y)) for x,y in zip(p,u))
                equal(accel(fast),2*(1-sqrt(c)))
                assert accel(q) >= accel(fast)-1e-12
                count += 1
    print('Rational laws checked with area, pressure, shared faults and alternative schedules:', count)


def profile_checks():
    for n in range(1,61):
        steady = [1+2*n]*2
        split = [1+n, 1+3*n]
        high = [1+n, 1+5*n]
        # Each mode carries half the total probability. Individual histories have mass 2^-t.
        for times in (steady,split,high):
            assert sum(Q(2**(t-1),2**t) for t in times)==1
        mean = lambda times: Q(sum(times),2)
        tail = lambda times,s: Q(sum(x>s for x in times),2)
        assert mean(steady)==mean(split)==1+2*n
        assert mean(high)==1+3*n
        early,late = 1+Q(3*n,2),1+Q(5*n,2)
        assert tail(steady,early)==1 and tail(steady,late)==0
        for times in (split,high):
            assert tail(times,early)==tail(times,late)==Q(1,2)
    print('All-horizon examples checked through 60 ticks.')


def boundary_checks():
    # Count by extension at empty support. The completed terminal record is certain.
    def count(p):
        return 2**entropy(p) if p else 0
    assert count([])==0 and count([1])==1
    for x in [[],[1],[.5,.5],[.25,.75]]:
        for y in [[],[1],[.5,.5],[.25,.75]]:
            equal(count([a*b for a in x for b in y]),count(x)*count(y))
    print('Checked empty products and certain records.')
    for k in range(1,10):
        e=Q(1,2**k)
        penalty=entropy([e,1-e])
        for n in range(11):
            # Record the open or closed flag. The closed outcome is certain given closure.
            risky=[e]+[(1-e)/2**n]*(2**n)
            equal(n-entropy(risky),e*n-penalty)
        threshold=penalty/e
        # n = bit length of t when a fair bit arrives at every power of two.
        first=1 << int(threshold)
        assert (first-1).bit_length() <= threshold < first.bit_length()
        assert e*k < penalty
    print('Gate identity and first strict crossover for sparse branching checked for 9 risks.')


if __name__=='__main__':
    filter_checks()
    profile_checks()
    boundary_checks()
    for label,p in [('A',[.25]*4), ('B',[.55]+[.1125]*4)]:
        print(f'{label} exponential {entropy(p):.9f}  linear {sum(map(sqrt,p))**2-1:.9f}')
    x = [Q(3,4),Q(1,4)]
    print('A shared dependency versus two separate ones:',life([.5,.5],[1,1]),entropy(x))
    # Side information about one of two independent fair bits.
    p = [Q(1,4)]*4
    equal(life(p,[Q(1,2)]*4),entropy(p)-1)
    for n in (1,3,6,12):
        g = Q(2**n,2**n+1)
        h = entropy([g,1-g])+g*n
        equal(h,log2(2**n+1))
        assert h>n and g*n<n
        print(f'{n} open bits, optimal opening for breadth {g}, full bits {h:.9f}, live-only delay {float(g*n):.9f}')
    print('All checks passed.')
