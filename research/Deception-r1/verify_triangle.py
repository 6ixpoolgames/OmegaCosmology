"""Finite checks for Triangle.md, TriangleLaw.md and FallbackClaims.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log2, isclose
from collections import defaultdict
from functools import cache


def h(p):
    return -sum(float(t)*log2(t) for t in [p, 1-p] if t)


def law(n, p):
    # Build the last failure bit from the first n-1 fair bits and the switch.
    probs = {}
    for head in product(range(2), repeat=n-1):
        for parity, mass in enumerate((p, 1-p)):
            x = head+((sum(head)+parity) % 2,)
            probs[x] = mass / 2**(n-1)
    assert sum(probs.values()) == 1
    return probs


def check_size():
    tests = 0
    for n in range(2, 11):
        for p in [F(0), F(1,16), F(1,2), F(15,16), F(1)]:
            probs = law(n, p)
            entropy = -sum(float(v)*log2(v) for v in probs.values() if v)
            assert isclose(entropy, n-1+h(p))
            for i in range(n):
                observed = defaultdict(F)
                for x, v in probs.items():
                    observed[x[:i]+x[i+1:]] += v
                assert set(observed.values()) == {F(1, 2**(n-1))}
            gaps = []
            for m in range(n+1):
                def stats(counter):
                    service = all_up = F(0)
                    for x, v in counter.items():
                        repaired = sum(sorted(x, reverse=True)[:m])
                        ready = x.count(0)+repaired
                        service += v*ready
                        all_up += v*(ready == n)
                    return service, all_up
                a,b = stats(probs)
                c,d = stats(law(n,1-p))
                scale = (2*p-1)*(-1)**m / 2**(n-1)
                assert a-c == (scale*comb(n-2,m-1) if 0 < m < n else 0)
                assert b-d == (scale*comb(n-1,m) if m < n else 0)
                gaps.append(int(16*(a-c)))
                tests += 1
            if n == 5 and p == 1:
                print("Five towns at W=16. Even minus odd:", *gaps)
    print("Checked every one-site deletion and", tests, "size, source and spare combinations.")


@cache
def plant(x,m):
    # Search every subset of stations receiving spares, including wasteful placements.
    candidates = []
    for r in range(m+1):
        for use in combinations(range(len(x)), r):
            served = sum(not failed or i in use for i,failed in enumerate(x))
            candidates.append(36*served-12)
    return max(candidates)


@cache
def allocations(v, claims, minimum=0, strict=False):
    ok = []
    for a in range(minimum, v+1):
        for b in range(minimum, v-a+1):
            c = v-a-b
            if c < minimum:
                continue
            totals = [a+b,b+c,c+a]
            if all(got+int(strict) >= need for got,need in zip(totals,claims)):
                ok.append((a,b,c))
    return ok


def towns():
    # Pair order AB, BC, CA.
    pairs = [(0,1),(1,2),(2,0)]
    prices = set()
    for m in (1,2):
        rows = {}
        for x in product(range(2), repeat=3):
            v = plant(x,m)
            claims = tuple(plant((x[i],x[j]),m) for i,j in pairs)
            repair = next(k for k in range(40) if allocations(v+k, claims))
            assert bool(repair == 0) == (sum(x) <= m)
            prices.add((m,sum(x),repair))
            rows[x] = (v, claims, repair)
        for p in (F(0), F(1,16), F(1,6), F(1,3), F(1,2), F(15,16), F(1)):
            probs = law(3,p)
            total = sum(w*rows[x][0] for x,w in probs.items())
            alts = [sum(w*rows[x][1][i] for x,w in probs.items()) for i in range(3)]
            assert alts == [51 if m==1 else 60]*3
            assert total == (78-9*p if m==1 else 87+9*p)
            stable = (total*2 >= sum(alts))
            assert stable == (p <= F(1,6) if m == 1 else p >= F(1,3))
            after = sum(w for x,w in probs.items() if not rows[x][2])
            if p in [0,1,F(1,16),F(15,16)]:
                assert 3*total/4 > max(alts)
                if not stable:
                    assert min(alts)-2*total/3 > 1
                print(f"m={m} p(even)={str(p):5} joint={float(total):7.4f} pair={alts[0]}"
                      f" early={stable!s:5} late probability={after}")
    assert {(m,d,r) for m,d,r in prices if r} == {(1,3,12),(1,2,12),(2,3,30)}
    assert {a+3*b for a in range(25) for b in range(61)} == set(range(205))
    print("Extra joint positions needed at late shortages (spares, failures, positions):",
          sorted(t for t in prices if t[2]))
    for w in range(2,41):
        for f in range(w+1):
            margins = []
            for m,p in product((1,2), (F(0),F(1))):
                probs = law(3,p)
                def value(x):
                    return w*((plant(x,m)+12)//36)-f
                margins.append(sum(mass*(2*value(x)-3*value(x[:2]))
                                   for x,mass in probs.items()))
            assert (margins[0]>0>margins[1] and margins[2]<0<margins[3]) == (w<4*f<2*w)
    vals = [h(F(i,513))-9*F(i,513) for i in range(514)]
    assert vals.index(max(vals)) == 1 and isclose(vals[1], log2(513/512))
    print(f"Best fresh switch on 1/513 grid: 1/513 inferior class, gain {vals[1]:.9f} bit.")


def fallback():
    assert not allocations(8,(6,6,6),1)
    assert allocations(9,(6,6,6),1) == [(3,3,3)]
    assert len(allocations(8,(6,6,6),1,True)) == 3
    assert len(allocations(8,(6,6,2),1)) == 4
    print("Workshop fallback: stable divisions at totals 8 and 9: 0 and 1."
          " Disabling AC permits 4 at total 8.")


def timing():
    # Expected plant output computed from the states, including the best
    # two-town alternative if there is no stable three-town contract.
    def stock_result(p, m):
        probs = law(3, p)
        grand = sum(w*plant(x,m) for x,w in probs.items())
        pair = sum(w*plant(x[:2],m) for x,w in probs.items())
        return grand, pair, (2*grand >= 3*pair)
    ceiling = F(0)
    for i in range(601):
        p = F(i, 600)
        lo, bl, s1 = stock_result(p, 1)
        hi, bh, s2 = stock_result(p, 2)
        assert not (s1 and s2)
        assert (lo+hi)/2 == F(165,2)
        assert 3*(bl+bh)/4 == F(333,4)
        best = ((lo if s1 else bl)+(hi if s2 else bh))/2
        ceiling = max(ceiling, best)
        assert best+h(p) <= 74.5
    a,_,s1 = stock_result(F(0),1)
    b,_,s2 = stock_result(F(1),2)
    assert s1 and s2 and (a+b)/2 == 87 and ceiling == F(147,2)
    print("Timely reading: 87 trials. Stable-contract blind ceiling: 73.5."
          " No robust blind setting on 601-point grid.")


if __name__ == "__main__":
    check_size()
    towns()
    fallback()
    timing()
