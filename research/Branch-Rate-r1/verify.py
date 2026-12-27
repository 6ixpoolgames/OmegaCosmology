"""Exact finite checks of the branch-rate examples. Uses the standard library."""

from fractions import Fraction as F
from itertools import product
from math import floor


def endpoints(n, v):
    """Count emissions satisfying light-travel inequalities, c=one (distance per tick)."""
    num, den = v.numerator, v.denominator
    joint = sum(num*j <= (n-j)*den for j in range(1, n+1))
    mutual = sum(num*(n+j) <= (n-j)*den for j in range(1, n+1))
    assert joint == floor(n/(1+v))
    assert mutual == floor(n*(1-v)/(1+v))
    return joint, mutual


def test_cones():
    for beta in [F(0),F(1,10),F(1,2),F(9,10)]:
        j,m = endpoints(110,beta)
        print(f"  v/c={beta}, 110 pairs generated, {j} jointly usable, {m} mutually actionable")
    assert endpoints(86400,F(30000,299792458)) == (86391,86382)
    print("  30 km/s per workshop, 86400 pairs: 86391 jointly usable, 86382 mutually actionable")
    # Any meeting point, on axis. Outside the line the distances are never shorter.
    # Look at all endpoints of the intervals where a bit can be available.
    for n,beta in product((7,31,110),(F(1,10),F(1,2),F(9,10))):
        intervals = [(sign*j*beta - (n-j), sign*j*beta + (n-j))
                     for j in range(1,n+1) for sign in (-1,1)]
        points = {z for pair in intervals for z in pair} | {0}
        best = max(sum(lo <= z <= hi for lo,hi in intervals) for z in points)
        assert best <= floor(2*n/(1+beta))
        if n==110 and beta==F(1,10):
            assert 2*n-best == 20
    print("  110 rounds at c/10: any one readout lacks at least 20 fresh input bits")
    # r(t)=sqrt(t)/2 after t=1, t/2 up to 1. Inspect at square horizons.
    from math import isqrt
    for t in (10**2,10**4,10**6):
        u = max(i for i in range(t-isqrt(t)-1,t+1) if i <= (2*t-2*i)**2)
        w = max(i for i in range(t-isqrt(t)-1,t+1)
                if 2*t-2*i >= isqrt(t) and i <= (2*t-2*i-isqrt(t))**2)
        assert 0 < t-u <= t-w <= isqrt(t)


def test_allocations():
    # A mask sets the final job type for each kit. Credit the earliest feasible time.
    schedules = 0
    for n in range(1,13):
        for v in [F(1,10), F(1,2), F(3,5)]:
            q = (1-v)/(1+v)
            for a,b in ((1,1),(10,11),(10,15),(12,5)):
                cap = floor(q*n)
                best = 0
                for mask in range(1 << n):
                    local = n-mask.bit_count()
                    joint = (mask & ((1 << cap)-1)).bit_count()
                    best = max(best, a*local+b*joint)
                    schedules += 1
                assert best == a*n+max(b-a,0)*cap
    print(f"  {schedules} finite allocations evaluated over horizons 1 to 12")
    q = F(9,11)
    assert (F(19,20)-q)/(1-q) == F(29,40)
    assert 2*4*(110-floor(110*q)) == 160
    assert 90*11+20*10 == 1190
    # Exactly 11 of 40 releases on the joint schedule. At n=440 both the prefix
    # and the entire stream cover whole periods.
    n = 440
    joint_at = lambda j: j%40 < 11
    local = sum(not joint_at(j) for j in range(1,n+1))
    joint = sum(joint_at(j) for j in range(1,floor(q*n)+1))
    assert F(local,n)==F(29,40) and F(local+joint,n)==F(19,20)
    print("  Equal yields: 29/40 local achieves 19/20 rate. Known end at 110: 1190 per site (10,11).")


def test_delegation():
    # Once East's own reversals are fixed, a decoder has two three-bit patterns.
    exact = 0
    hits = 0
    count = 0
    for enc, first, second in product(range(256), range(8), range(8)):
        distances = [(x ^ ((first,second)[(enc>>x)&1])).bit_count() for x in range(8)]
        exact = max(exact, distances.count(0))
        hits = max(hits,24-sum(distances))
        count += 1
    assert count == 16384 and exact == 2 and hits == 18
    majority = [0 if x.bit_count() < 2 else 7 for x in range(8)]
    assert sum((x^y).bit_count() for x,y in enumerate(majority)) == 6
    assert sum(x == y for x,y in enumerate(majority)) == 2
    assert 4*F(hits,8)==9 and 3*4-9==3
    print("  16384 encoder/decoder pairs: whole vector 1/4, minimum mean misses 3/4, gain 3-C bits")


if __name__ == "__main__":
    print("Causal bounds")
    test_cones()
    print("Allocation")
    test_allocations()
    print("Delegation")
    test_delegation()
    print("All checks passed.")
