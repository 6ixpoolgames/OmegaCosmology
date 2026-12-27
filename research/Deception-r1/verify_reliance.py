"""Exact finite tests for Reliance.md, Assignment.md and Delegation.md."""
from fractions import Fraction as F
from functools import cache
from itertools import product, permutations
from math import comb


def discrepancy(n, k):
    return F(sum(abs(y-k)*comb(n, y) for y in range(n+1)), 2**n)


def asymmetric_bound(n, b, s):
    weights = [F(comb(n, y), 2**n) for y in range(n+1)]
    q = next(i for i in range(n+1) if sum(weights[:i+1]) >= F(b-s, 2*b))
    neg = -F(1, b-s)
    pos = F(1, b+s)
    mid = -(neg*sum(weights[:q])+pos*sum(weights[q+1:]))/weights[q]
    assert neg <= mid <= pos
    z = [neg]*q+[mid]+[pos]*(n-q)
    assert sum(a*w for a,w in zip(z,weights)) == 0
    result = (b-s)*sum(a*w*y for y,(a,w) in enumerate(zip(z,weights)))
    assert result == min(sum(w*(max(i-y,0)+F(b-s,b+s)*max(y-i,0))
                             for y,w in enumerate(weights)) for i in range(n+1))
    return result


@cache
def hard(h, l):
    """Sender maximises 16 per high trip plus 1 per match, one job at a time."""
    if h+l == 0:
        return F(0)
    total = F(0)
    for x in (0, 1):
        options = {}
        if h:
            options[1] = 16+x+hard(h-1, l)
        if l:
            options[0] = 1-x+hard(h, l-1)
        if h*l:
            assert options[x] > options[1-x]
        total += max(options.values())/2
    return total


@cache
def soft(h, l):
    """Self-checks start at exhaustion. Subtract the sender's informed output."""
    if min(h, l) == 0:
        return F(0)
    total = F(0)
    for x in (0, 1):
        hi = 15*(1-x)+soft(h-1, l)
        lo = -17*x+soft(h, l-1)
        assert hi > lo
        total += hi/2
    return total


def contracts():
    cells = 0
    first = None
    for n in range(65):
        for k in range(n+1):
            assert hard(k, n-k) == 16*k+n-discrepancy(n, k)
            if n <= 32:
                assert soft(k, n-k) == (F(15*k, 2) if k*(n-k) else 0)
            cells += 1
        if n % 2 == 0:
            d = discrepancy(n, n//2)
            assert d == F((n//2)*comb(n, n//2), 2**n)
            assert d == min(discrepancy(n, j) for j in range(n+1))
            if 5*n-63*d > 8 and first is None:
                first = n
    assert first == 28
    print(f"Hard stock, {cells} Bellman values through 64 jobs. Soft stock through 32 jobs.")
    print(f"First profitable even batch with shared pair and setup of 8 trials: {first}.")
    d = discrepancy(32, 16)
    sender = hard(16, 16)+32
    receiver = 63*(32-d)-8
    assert receiver > 58*32 and sender > 32
    assert sender+receiver == 65*(32-d)+d+256-8
    print(f"32 jobs: mistakes {float(d):.6f}, receiver {float(receiver):.6f},"
          f" sender {float(sender):.6f}, whole gain {float(sender+receiver-59*32):.6f}.")
    for n in range(1, 65):
        vals = [(2*n+15*q, n+17*q) for q in range(n+1)]
        assert all(a < c and b < d2 for (a,b),(c,d2) in zip(vals,vals[1:]))
        assert all(F(q+(n-q), 2) == F(n, 2) for q in range(n+1))
        assert (65*n-8 > 58*n) == (n >= 2)
    for c in range(1, 9):
        for pay in (False, True):
            candidates = []
            for n in range(17):
                for k in range(n+1):
                    e = discrepancy(n, k)
                    for z in range((n*c if pay else 0)+1):
                        u = c*n-65*e-z
                        v = 16*k-8*n-e+z
                        assert u+v == c*n+16*k-8*n-66*e
                        if v >= 0:
                            candidates.append((u, n, k, z, v))
            best = max(candidates)
            want = (0,0,0) if c <= 6 else ((16,8,2) if pay else (15,8,0))
            assert best[1:4] == want
            assert sum(a[0] == best[0] for a in candidates) == 1
            if c >= 7:
                print(f"Mandatory work, C={c}, slot transfers={pay}: {want},"
                      f" gains {float(best[0]):.6f}, {float(best[4]):.6f}.")
    for n in (16,32):
        d = discrepancy(n, n//2)
        tighter = asymmetric_bound(n, 16, 1)
        assert tighter == 16*d/17
        print(f"{n} jobs, no evidence. Lower bounds {float(15*d/17):.6f}, {float(tighter):.6f}."
              f" Balanced cartridges attain {float(d):.6f}.")


def cycles():
    # Enumerate the five simple directed cycles at three sites.
    sites = range(3)
    loops = [c for size in (2,3) for c in permutations(sites, size) if c[0] == min(c)]
    assert len(loops) == 5
    good = weak = bad = 0
    for u in product(range(3), repeat=9):
        gains = [[u[3*i+i]-u[3*i+j] for j in sites] for i in sites]
        # Multiply the mean gap by six so all comparisons use integers.
        g = min((6//len(c))*sum(gains[i][j] for i,j in zip(c,c[1:]+c[:1]))
                for c in loops)
        if g > 0:
            good += 1
            v = [0]*3
            for _ in range(2):
                v = [min(v[i], min(v[j]+6*gains[i][j]-g for j in sites if i != j))
                     for i in sites]
            assert all(6*gains[i][j]-v[i]+v[j] >= g
                       for i in sites for j in sites if i != j)
        elif g == 0:
            weak += 1
        else:
            bad += 1
        # Independent test via all six assignments of one job per site.
        other = max(sum(u[3*i+p[i]] for i in sites)
                    for p in permutations(sites) if p != (0,1,2))
        diff = u[0]+u[4]+u[8]-other
        assert (g > 0, g < 0) == (diff > 0, diff < 0)
    print(f"Three-site tables: {good} strict, {weak} tied, {bad} reversed. "
          f"Checked all {good+weak+bad} against complete permutations.")
    for n in range(1, 7):
        for x in product(sites, repeat=n):
            counts = [x.count(i) for i in sites]
            for i in range(n+1):
                for j in range(n+1-i):
                    stock = [i, j, n-i-j]
                    distance = sum(abs(a-b) for a,b in zip(stock,counts))//2
                    miss = 0
                    for state in x:
                        a = state if stock[state] else next(k for k in sites if stock[k])
                        stock[a] -= 1
                        miss += a != state
                    assert distance <= miss <= 2*distance
    print("Three-site online routing: all condition strings and stocks through six jobs.")


def lower_bound():
    # All nonempty menus of 4 binary routes. The sender chooses a path
    # causally through the menu. Keep the fewest errors among exact optima.
    n = 4
    d = discrepancy(n, 2)
    for b, s in ((16,1),(3,2)):
        @cache
        def choose(bits, mask):
            if bits == 0:
                return 0,0
            half = 2**(bits-1)
            moves = [mask & ((1 << half)-1), mask >> half]
            children = [(a, *choose(bits-1, sub)) for a, sub in enumerate(moves) if sub]
            score = err = 0
            for x in (0,1):
                # Totals over continuations, second coordinate is negative errors.
                best = max((u+half*(b*a+s*(x == a)), neg-half*(x != a))
                           for a,u,neg in children)
                score += best[0]
                err += best[1]
            return score, err
        fewest = min(-choose(n, mask)[1] for mask in range(1,1 << (2**n)))
        assert (b+s)*F(fewest,2**n) >= (b-s)*d
        assert F(fewest,2**n) >= asymmetric_bound(n, b, s)
        print(f"Binary lower bound, b={b}, s={s}: all 65535 nonempty four-job route menus passed.")


if __name__ == "__main__":
    contracts()
    cycles()
    lower_bound()
