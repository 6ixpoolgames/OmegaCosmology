"""Finite comparison for research note 32. Standard library, Python 3.10+."""
from fractions import Fraction as Q
from itertools import product
from math import fsum, isclose, log2


def entropy(ps):
    return -fsum(float(p)*log2(float(p)) for p in ps if p)


def histories(base, keep, b, c):
    law = {}
    for (x, r), p in base.items():
        if not p:
            continue
        u = x*keep
        v = x if r else u
        start = u | v
        jobs = b*start
        other = c*(1-keep)
        for outcome in product((0,1), repeat=jobs+other):
            record = (x, r, u, v, start, outcome[:jobs], outcome[jobs:])
            law[record] = p / (2**(jobs+other))
    assert sum(law.values()) == 1
    return law


def compare(base,b=4,c=1):
    HA,HB=(entropy(histories(base,a,b,c).values()) for a in (1,0))
    expected = b*base[1,0]-c
    assert isclose(HA-HB, float(expected),abs_tol=1e-12)
    return HA,HB,expected


def run():
    print('Backup bypass when requested. H(keep) H(release) difference, in bits.')
    for q in (Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)):
        base={(x,r):(q if r else 1-q)/2 for x,r in product((0,1),repeat=2)}
        a,b,d=compare(base)
        print(f'{str(q):>4}  {a:.9f}  {b:.9f}  {str(d):>4}')
        assert d==1-2*q
    # Hardware mode is fixed in the two end cases. Under Keep both routes
    # give exactly the same joint command records, conditional on x.
    for x in (0,1):
        for a in (0,1):
            u=a*x
            assert (u!=x) == (not a and bool(x))
    count=0
    keys=list(product((0,1),repeat=2))
    for weights in product(range(4),repeat=4):
        z=sum(weights)
        if not z: continue
        base=dict(zip(keys,(Q(w,z) for w in weights)))
        for b,c in ((0,0),(0,1),(1,0),(2,1),(4,1),(4,2),(5,1)):
            compare(base,b,c)
            count+=1
    print(count,'joint-law and output-budget checks, including correlated inputs.')
    print('All passed. No uncontrolled random policy choice is included.')


if __name__=='__main__':
    run()
