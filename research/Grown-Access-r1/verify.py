"""Finite checks and reproducible numerical examples for the growing press."""

from fractions import Fraction as F
from itertools import product, permutations
from math import log2


def close(x, y, tol=2e-10):
    assert abs(x-y) <= tol, (x, y)


def entropy(ps):
    return sum(-p*log2(p) for p in ps if p)


def solve(n, b, risk, partition=None):
    k, m = 1 << b, 1 << n
    if partition is None:
        partition = lambda z: k*sum(z**j for j in range(m//k))
    lo, hi = 0., n+b+1.
    for _ in range(65):
        mid = (lo+hi)/2
        if log2(partition(2**(-risk*mid))) > mid:
            lo = mid
        else:
            hi = mid
    rate = (lo+hi)/2
    close(log2(partition(2**(-risk*rate))), rate)
    return rate


def example():
    print("Eight contacts, four messages")
    print("risk    rate         bits/job     misses/cut   first miss")
    for r in [0, .001, .01, .1, .25, 1]:
        rate = solve(8, 2, r)
        p = [2**(-rate*(1+r*(i//4))) for i in range(256)]
        close(sum(p), 1.)
        g = sum(x*(i//4) for i, x in enumerate(p))
        close(entropy(p)/(1+r*g), rate)
        print(f"{r:5}   {rate:.9f}  {entropy(p):.9f}  {g:.9f}   {1-sum(p[:4]):.9f}")
    print(f"Uniform rate at risk 0.1 = {8/(1+.1*31.5):.9f}")


def search_orders():
    # Enumerate all codes and all search orders for two messages and four faces.
    orders = list(permutations(range(4)))
    tables = set()
    for code in product(range(2), repeat=4):
        for pair in product(orders, repeat=2):
            tables.add(tuple(pair[code[i]][i] for i in range(4)))
    laws = 0
    for a in range(13):
        for b in range(13-a):
            for c in range(13-a-b):
                counts = [a, b, c, 12-a-b-c]
                best = min(sum(x*j for x, j in zip(counts, row)) for row in tables)
                assert best == sum(sorted(counts)[:2])
                laws += 1
    # Check all 24 assignments of the counts to four requirements, including
    # every search, so an unequal number of real histories per head is allowed.
    z = F(3, 4)
    for u in permutations((1, 2, 3, 4)):
        assert max(sum(x*z**j for x, j in zip(u, row)) for row in tables) == 7+3*z
    print(f"All 9,216 search/code pairs, {laws} laws, 24 class allocations: pass")


def finite_control():
    # Bellman optimisation from a ready stroke. The continuation incorporates
    # the horizon actually left after a cut and any failed attempts.
    for n, b, r in ((3, 0, .25), (4, 2, 1), (8, 2, .1), (8, 2, .01)):
        rate = solve(n, b, r)
        d = 1 << (n-b)
        v = [0.]
        for t in range(1, 2001):
            scores = [(1-r)*v[-1]+r*v[max(0, t-1-j)] for j in range(d)]
            largest = max(scores)
            v.append(largest+b+log2(sum(2**(x-largest) for x in scores)))
            assert rate*t-1e-7 <= v[-1] <= rate*(t+d)+1e-7
        close(v[-1]-v[-2], rate, 1e-7)
    print("Finite-horizon optimisation: 4 cases through 2,000 ticks pass")


def allocations(m, k):
    if k == 1:
        yield (m,)
    else:
        for j in range(m+1):
            for tail in allocations(m-j, k-1):
                yield (j,)+tail


def reset_value(m, k, c, z):
    cumulative = [0]
    for j in range(m):
        cumulative.append(cumulative[-1]+z**j)

    def balanced(total, count):
        if not count:
            return 0 if not total else float("-inf")
        d, rem = divmod(total, count)
        return count*cumulative[d]+rem*z**d
    return max(balanced(m, k), max(x*z**c+balanced(m-x, k-1) for x in range(m+1)))


def resets():
    cases = 0
    for z, c in product([F(1, 4), F(2, 3), F(9, 10), F(1)], range(6)):
        f = []
        for d in range(13):
            scores = [sum(z**j for j in range(i))+(d-i)*z**(i+c) for i in range(d+1)]
            assert max(scores) == max(scores[0], scores[-1])
            f.append(max(scores))
        for m, k in product(range(1, 13), range(1, 5)):
            best = max(sum(f[x] for x in ds) for ds in allocations(m, k))
            assert best == reset_value(m, k, c, z)
            cases += 1
    print(f"Search/reset partitions and stopping times: {cases} exact cases pass")
    for cost in [0, 1, 3, 20, 64]:
        rate = solve(8, 2, .1, lambda z: reset_value(256, 4, cost, z))
        assert rate+1e-9 >= max(8/(1+.1*cost), solve(8, 2, .1))
        print(f"Reset costs {cost:2} ticks, best rate = {rate:.9f}")


def window():
    print("20 contacts, 4 bits of backup, risk 1/4, B=4")
    print("Ticks | P(no service given cut) | P(no service) | whole bits")
    d = 1 << 16
    for t in [8, 12, 15, 16, 24]:
        weights = [1 << (t-j) for j in range(t)]
        z = sum(weights)+(d-t)
        outage = F(d-t, z)
        assert outage == F(d-t, 2*((1 << t)-1)+(d-t))
        score = 4*t+4+log2(z)-t
        ps = [w/z for w in weights]
        bits = 4+entropy(ps)+float(outage)*log2(z)
        missed = sum(j*p for j, p in enumerate(ps))+t*float(outage)
        close(bits+4*t-missed, score)
        print(f"{t:5} | {float(outage):.9f}               | {float(outage/4):.9f}   | {score:.9f}")
    for n in (2, 3):
        e = 3/(3+2**(.75*n))
        spend = 3*n+1+log2(1+3*2**(-.75*n))
        close(1+entropy([1-e,e/3,e/3,e/3])+3*n*(1-e/4), spend)
        assert (spend > 2+3*n) == (n == 2)
        print(f"Starter with {n} future strokes: spend={spend:.9f}, reserve={2+3*n}, outage if spent={e/4:.9f}")


if __name__ == "__main__":
    example()
    search_orders()
    finite_control()
    resets()
    window()
    print("All checks passed.")
