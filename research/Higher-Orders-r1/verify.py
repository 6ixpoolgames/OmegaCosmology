"""Independent finite checks of Study 19. Python standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from math import floor, isclose, log2


def exact_ring(k, order, horizon):
    # Recursion allows observation after every pair. Full pairs produce four
    # different histories even though the occupancy is unchanged.
    @lru_cache(None)
    def solve(step, sites):
        if step == horizon*k//2:
            return F(1), F(sites == 0), F(sites == 0)
        clock, index = divmod(step, k//2)
        pos = (2*index+clock % 2) % k
        left, right = 1 << pos, 1 << ((pos+1) % k)
        pair = left | right
        bare = sites & ~pair
        if not sites & pair:
            return solve(step+1, sites)
        if sites & pair == pair:
            z, low, high = solve(step+1, sites)
            return z/4**(order-1), low, high
        alternatives = []
        for suffix in ((left, right), (0, pair), (0, left, right, pair)):
            n = len(suffix)
            z, low, high = zip(*(solve(step+1, bare | x) for x in suffix))
            alternatives.append((sum(z)/n**order, sum(low)/n, sum(high)/n))
        best = min(x[0] for x in alternatives)
        return (best, min(lo for z, lo, hi in alternatives if z == best),
                max(hi for z, lo, hi in alternatives if z == best))

    out = solve(0, 1)
    solve.cache_clear()
    return out


def rings():
    count = 0
    for k in (2, 4, 6, 8):
        for n in range(1, 9):
            z, low, high = exact_ring(k, 2, n)
            if n == 1:
                assert z == low == high == F(1, 4)
            else:
                assert z*2**(n-2) == (F(7, 64) if k == 2 else F(25, 256))
                assert low == high == (F(3, 8) if k == 2 else F(25, 64))
            count += 1
            if k >= 4:
                z, low, high = exact_ring(k, 3, n)
                assert z == F(1, 4**(n+1)) and low == high == F(1, 4)
                count += 1
    print("Ring: exact optimum and extinction range verified in", count, "finite games.")
    # Continuous one-line first move, independently sample the entire q grid.
    checks = 0
    for t in (.25, .5, 1, 2, 5):
        for w in (1, .75, .2, .01):
            for z in (1, .9, .5, .001):
                b = 2**((t+1)/t)*(1+w)**(-1/t)
                L = 2*z**(-1/t)+b
                def cost(q):
                    return 2**(-1-t)*(q**(1+t)*(1+w)+2*(1-q)**(1+t)*z)
                assert isclose(cost(b/L), L**(-t))
                assert cost(b/L) <= min(cost(q/1000) for q in range(1001))+1e-12
                checks += 1
    print("Adjustable gate:", checks, "one-step optima checked against 1001 settings.")


def root(f, lo, hi):
    for _ in range(60):
        mid = (lo+hi)/2
        if f(mid)*f(lo) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


def pressure():
    alpha = root(lambda a: 2**(a-3)*(1+2**(-2*(a-1)))**2-1, 2, 3)
    switch = root(lambda a: 9**a+8**a+1-10**a-2*4**a, 4, 5)
    assert round(alpha, 9) == 2.758292843 and round(switch, 8) == 4.12729149
    print(f"Orders at the two crossings: ring {alpha:.9f}, services {switch:.9f}.")
    for weights in [(9, 8, 1), (10, 4, 4), (7, 6, 5), (6, 6, 6)]:
        p = [i/18 for i in weights]
        for a in (1.1, 1.5, 2, 3, 4.5, 8):
            g = 1-1/a
            power = sum(x**a for x in p)
            q = [x**a/power for x in p]
            value = sum(x*y**g for x, y in zip(p, q))
            assert isclose(value, power**(1/a))
            assert value+1e-12 >= max(sum(x*(i/100)**g for x, i in zip(p, (l, r, 100-l-r)))
                                     for l in range(101) for r in range(101-l))
    print("Pressure: 24 optima checked against 5151 allocations each.")


def comparison():
    # Subdivide a common record into individually reachable subhistories.
    for a, first in [(2, 14), (1.1, 73)]:
        assert first == floor(a/(a-1)*log2(99))+1
        for m in range(81):
            def score(setting):
                return (2**m*(.99/2**m)**a*(2**(1-a) if setting else 1)
                        + .01**a*(1 if setting else 2**(1-a)))
            assert (score(0) < score(1)) == (m >= first)
    assert sum(x*x for x in (17, 7, 7, 1)) == 388 < 400
    print("Background: reversals at 14 and 73 bits. Observer collision check 388 < 400.")


if __name__ == "__main__":
    rings()
    pressure()
    comparison()
