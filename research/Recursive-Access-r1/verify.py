"""Check the tail certificate and optimal short searches, without simulation."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, sqrt


def tail_certificate():
    partial = F(0)
    for j in range(1, 1001):
        a = F(comb(2*j, j), 4**j)
        assert a == F(comb(2*j-1, j), 2**(2*j-1))
        assert F(1, 4*j) <= a*a <= F(1, 3*j+1)
        assert (3*j+4)*(2*j+1)**2 <= (3*j+1)*(2*j+2)**2
        partial += 2*a**3
        if j == 256:
            cap = F(789658, 1000000)
            remainder = cap-partial
            # Compare 4/(3 sqrt(3j+1)) with the remaining allowance exactly.
            assert remainder > 0 and 16 < 9*(3*j+1)*remainder**2
            assert (1-cap)/2 == F(105171, 1000000)
            print(f"First 512 point-mass bounds summed: {float(partial):.12f}")
            print(f"With analytic tail: {float(partial)+4/(3*sqrt(3*j+1)):.12f}")
            print("Certified full-turn miss probability > 0.210342")
            print("Certified one-bit miss probability > 0.105171")
    print("Central binomial checks passed through 1,000 pairs")


DELTAS = tuple(product((-1, 1), repeat=3))


def advance(unfound):
    nxt = Counter()
    for (x, y, z), paths in unfound.items():
        for dx, dy, dz in DELTAS:
            nxt[x+dx, y+dy, z+dz] += paths
    return nxt


def min_missed(paths, horizon):
    # The first action is free. A hit already wins. On a miss, remove the
    # paths that would have hit before propagating to the next opportunity.
    if horizon == 1:
        return sum(paths.values())-max(paths.values())
    # An empty-site probe is dominated by probing any occupied site.
    best = sum(paths.values())*8**(horizon-1)
    for site in paths:
        remaining = paths.copy()
        remaining.pop(site)
        if not remaining:
            return 0
        best = min(best, min_missed(advance(remaining), horizon-1))
    return best


def short_search():
    full = Counter(DELTAS)
    binary = Counter(((1, 1, 1), (1, 1, -1)))
    failures = [F(1)]
    print("Ticks | full-turn minimum miss | one-bit minimum miss")
    for n in range(1, 5):
        full_miss = F(min_missed(full, n), 8**n)
        binary_miss = F(min_missed(binary, n), 2*8**(n-1))
        bound = 1-sum(F(comb(j, j//2), 2**j)**3 for j in range(1, n+1))
        assert full_miss >= bound
        assert binary_miss == failures[-1]/2
        failures.append(full_miss)
        print(f"{n} | {full_miss} | {binary_miss}")


if __name__ == "__main__":
    tail_certificate()
    short_search()
    print("All checks passed.")
