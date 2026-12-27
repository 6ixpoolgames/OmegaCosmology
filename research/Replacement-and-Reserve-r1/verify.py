"""Checks for Note 52. Standard library, Python 3.10+. No sampling."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, isclose, log2, sqrt


def check(x, y):
    assert isclose(x, y, abs_tol=2e-10, rel_tol=2e-10), (x, y)


def info(p):
    return log2(p.denominator) - log2(p.numerator)


def stats(law):
    mean = sum(float(p)*info(p) for p in law.values())
    var = sum(float(p)*(info(p)-mean)**2 for p in law.values())
    return mean, var


def levels(law):
    assert sum(law.values()) == 1 and all(p > 0 for p in law.values())
    t = len(next(iter(law)))
    assert all(len(s) == t for s in law)
    layers = [defaultdict(F) for _ in range(t+1)]
    for s, p in law.items():
        for i in range(t+1):
            layers[i][s[:i]] += p
    return [dict(x) for x in layers]


def batch(law, n):
    out = {}
    for paths in product(law, repeat=n):
        p = F(1)
        for s in paths:
            p *= law[s]
        out[tuple(zip(*paths))] = p
    return out


def offer(law, k, t):
    # Add k independent fair binary responses to a specified date.
    return {x[:t]+((x[t], v),)+x[t+1:]: p/2**k
            for x, p in law.items() for v in range(2**k)}


def length(p):
    z = p.denominator.bit_length()-p.numerator.bit_length()
    return z + ((p.numerator << z) < p.denominator)


def coin_tree(dist):
    """Build a binary routing tree using exact rational conditional switches."""
    assert sum(dist.values()) == 1
    ordered = sorted(dist, key=lambda y: length(dist[y]))
    start, prev, leaves, masses = 0, 0, {}, defaultdict(F)
    for y in ordered:
        d = length(dist[y])
        start <<= d-prev
        assert start < (1 << d)
        word = format(start, '0%db' % d) if d else ''
        leaves[y] = word
        for i in range(d+1):
            masses[word[:i]] += dist[y]
        prev, start = d, start+1
    expected = F(0)
    for y, word in leaves.items():
        p = F(1)
        for i in range(len(word)):
            v = word[:i]
            assert masses[v+'0']+masses[v+'1'] == masses[v]
            p *= masses[word[:i+1]]/masses[word[:i]]
            if p <= 0:
                raise AssertionError("impossible path")
        assert p == dist[y]
        expected += len(word)*p
    h = stats(dist)[0]
    assert h-1e-10 <= expected < h+1+1e-10
    return expected


def overlap(rows, cols):
    """Stream intersections. Mappings have the same total, possibly below one."""
    assert sum(rows.values()) == sum(cols.values())
    r, c = [sorted(d, key=d.get, reverse=True) for d in (rows, cols)]
    i = j = 0
    left, right = rows[r[i]], cols[c[j]]
    while i < len(r) and j < len(c):
        w = min(left, right)
        yield r[i], c[j], w
        left -= w
        right -= w
        if not left:
            i += 1
            if i < len(r):
                left = rows[r[i]]
        if not right:
            j += 1
            if j < len(c):
                right = cols[c[j]]
    assert i == len(r) and j == len(c)


def arrange(source, target):
    """Finite causal construction; inputs are complete laws, never actual future draws."""
    X, Y = levels(source), levels(target)
    assert len(X) == len(Y)
    joint = {((), ()): F(1)}
    calls, peak, e_slack = F(0), 0., 0.
    prior_d = {((), ()): 0.}
    for t in range(1, len(X)):
        xchild, ychild = defaultdict(dict), defaultdict(dict)
        for a, p in X[t].items():
            xchild[a[:-1]][a] = p/X[t-1][a[:-1]]
        for b, p in Y[t].items():
            ychild[b[:-1]][b] = p
        blocks = defaultdict(dict)
        for (a0,b0), p in joint.items():
            for a, q in xchild[a0].items():
                blocks[b0][a] = p*q
        next_joint, next_d = {}, {}
        ma, mb = defaultdict(F), defaultdict(F)
        exp2sum = F(0)
        for b0, rows in blocks.items():
            cols = ychild[b0]
            splits = defaultdict(dict)
            for a,b,w in overlap(rows,cols):
                assert w > 0
                next_joint[a,b] = w
                ma[a] += w
                mb[b] += w
                splits[a][b] = w/rows[a]
                loss = min(rows[a],cols[b])/w
                g = info(1/loss)
                e_slack += float(w)*g
                exp2sum += w*loss
                d = info(w/X[t][a])
                check(d, max(prior_d[a[:-1],b0],info(cols[b])-info(X[t][a]))+g)
                next_d[a,b] = d
            for a,p in rows.items():
                calls += p*coin_tree(splits[a])
        assert ma == X[t] and mb == Y[t] and exp2sum <= 2
        prior_d, joint = next_d, next_joint
        peak = max(peak,stats(Y[t])[0]-stats(X[t])[0])
        assert calls+1e-9 >= peak
    t = len(X)-1
    avg_d = sum(float(p)*prior_d[a,b] for (a,b),p in joint.items())
    avg_max = sum(float(p)*max(info(Y[i][b[:i]])-info(X[i][a[:i]])
                               for i in range(t+1))
                  for (a,b),p in joint.items())
    assert avg_max-1e-9 <= avg_d <= avg_max+e_slack+1e-9
    assert avg_d-1e-9 <= calls <= avg_d+t+1e-9 and e_slack <= t+1e-9
    penalty = sum(sqrt(sum(stats(l)[1] for l in layer)) for layer in (X,Y))
    assert peak-1e-9 <= calls <= peak+penalty+2*t+1e-9
    return float(calls), peak

def small_laws():
    # All two-date binary path laws with denominators dividing five.
    paths = list(product((0,1),repeat=2))
    laws = [{s:F(k,5) for s,k in zip(paths,nums) if k}
            for nums in product(range(6),repeat=4) if sum(nums)==5]
    for x,y in product(laws,repeat=2):
        arrange(x,y)
    print(f"Exact joint laws, conditional switches and bounds: {len(laws)**2} ordered pairs")
    for x,y in product(laws[::8], repeat=2):
        sx = batch(x,2)
        sy = batch(y,2)
        for r in range(3):
            for s in range(3):
                calls,peak = arrange(offer(sx,r,0),offer(sy,s,1))
                dx,dy = levels(x),levels(y)
                gap = [2*(stats(yy)[0]-stats(xx)[0]) for xx,yy in zip(dx,dy)]
                check(peak, max(0,gap[1]-r,gap[2]+s-r))
                assert calls >= peak-1e-9
    print(f"Explicit reserve and repayment experiments: {len(laws[::8])**2*9}")


def fixed_slots():
    # With fixed fair supplies and deliveries, match bits in order and issue
    # a new one only when empty. The prefix lower bound is attained exactly.
    def store(source,demand):
        stock = used = need = prefix = 0
        for a,b in zip(source,demand):
            prefix += b-a
            need = max(need,prefix)
            stock += a
            extra = max(b-stock,0)
            used += extra
            stock += extra-b
            assert stock >= 0 and used == need
        assert stock-used == sum(source)-sum(demand)
        return used,stock
    rows = list(product(range(3),repeat=4))
    for x,y in product(rows,repeat=2):
        store(x,y)
    print(f"Deterministic schedules of fair supplies and demands: {len(rows)**2}")
    print("Installation workshop supplies the old schedule")
    print("T  source  required  peak  left  net  reverse_peak")
    for t in (4,10,12,24):
        new = [0]*4+[3]*(t-4)
        old = [2]*t
        need,left = store(new,old)
        reverse,_ = store(old,new)
        print(f"{t:2} {sum(new):5} {sum(old):9} {need:5} {left:5} "
              f"{left-need:+4} {reverse:5}")
        if t==24:
            assert (need,left,reverse)==(8,20,12)


def equal_example():
    x = {(i,):F(1,4) for i in range(4)}
    y = {(i,):F(1 if i else 4,8) for i in range(5)}
    check(stats(x)[0],2)
    check(stats(y)[0],2)
    check(stats(y)[1],1)
    print("Equal entropies. Exact expected optimum in either direction.")
    print("n   binary calls per batch  calls per copy")
    for n in (1,2,3,4,10,100,1000):
        gap = sum(F(comb(n,j)*max(2*j-n,0),2**n) for j in range(n+1))
        assert float(gap) <= sqrt(n)/2 + 1e-9
        if n <= 4:
            a,b = batch(x,n),batch(y,n)
            check(arrange(a,b)[0],float(gap))
            check(arrange(b,a)[0],float(gap))
        print(f"{n:4} {float(gap):17.9f} {float(gap/n):15.9f}")


def marginal_example():
    # Equal one-date marginals. A has two fresh outputs, B repeats its first.
    x = {(i,j):F(1,4) for i,j in product(range(2),repeat=2)}
    y = {(i,i):F(1,2) for i in range(2)}
    check(arrange(x,y)[0],0)
    check(arrange(y,x)[0],1)
    check(arrange(x,offer(y,1,1))[0],0)
    print("Fresh pair to repeated first with an independent bit left: 0 calls")
    print("Repeated first to fresh pair: 1 call")


if __name__ == "__main__":
    small_laws()
    fixed_slots()
    equal_example()
    marginal_example()
    print("All checks passed.")
