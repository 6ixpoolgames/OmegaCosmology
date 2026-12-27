"""Exact finite checks for Study 12. Only entropy evaluations use floats."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2


def h(p):
    return sum(-x*log2(x) for x in (p, 1-p) if x)


def H(law, positions):
    masses = defaultdict(F)
    for state, p in law.items():
        masses[tuple(state[i] for i in positions)] += p
    return sum(-x*log2(x) for x in masses.values() if x)


def mutual(law, x, y, given=()):
    return H(law, x+given)+H(law, y+given)-H(law, x+y+given)-H(law, given)


def close(x, y):
    assert abs(x-y) < 1e-12, (x, y)


def bit(p):
    return ((0, 1-p), (1, p))


def replacement(policy, i, j, success):
    if success:
        return [(i, j, F(1))]
    if policy == "independent":
        return [(a, b, F(1, 4)) for a, b in product(range(2), repeat=2)]
    if policy == "together":
        return [(i, j, F(1, 2)), (i^1, j^1, F(1, 2))]
    if policy == "one":
        return [(i^1, j, F(1, 2)), (i, j^1, F(1, 2))]
    return [(i, j, 1-policy), (i^1, j, policy/2), (i, j^1, policy/2)]


def step(law, policy, delta):
    # State consists of R, L1, L2. Compute both readings from the physical shafts.
    trace, nxt = defaultdict(F), defaultdict(F)
    for (r, i, j), prior in law.items():
        for x in product(range(2), repeat=2):
            y1, y2 = x[i], x[j ^ r]
            target = x[0] ^ x[1]
            success = (y1 ^ y2) == target
            for a, b, w in replacement(policy, i, j, success):
                for change, v in bit(delta):
                    mass = prior*w*v/4
                    trace[r, i, j, y1, y2, target, success, a, b, r ^ change] += mass
                    nxt[r ^ change, a, b] += mass
    assert sum(nxt.values()) == 1
    return dict(nxt), trace


def state(c):
    return {(r, i, j): (c if i == (j ^ r) else 1-c)/4
            for r, i, j in product(range(2), repeat=3)}


def measurements(trace):
    e = sum(w for s, w in trace.items() if not s[6])
    m = sum(w for s, w in trace.items() if s[1] ^ s[2] ^ s[7] ^ s[8])
    flips = tuple(sum(w for s, w in trace.items() if s[k] != s[k+6]) for k in (1, 2))
    return e, m, flips


def two_shops():
    delta = F(1, 34)
    law = state(F(1, 2))
    for t in range(1, 61):
        c = F(1, 10) + F(2, 5)*F(12, 17)**(t-1)
        assert law == state(c)
        nxt, trace = step(law, "independent", delta)
        e, m, _ = measurements(trace)
        assert (e, m) == (c/2, c/4)
        close(mutual(law, (0,), (1,)), 0)
        close(mutual(law, (0,), (2,)), 0)
        close(mutual(law, (0,), (1, 2)), 1-h(c))
        close(mutual(trace, (5,), (3, 4)), h((1-c)/2)-h(c)/2)
        law = nxt
    print("Joint law, both individual informations, observed information and yield: 60 rounds pass")
    for policy, c in (("together", F(1, 2)), ("independent", F(1, 10)), ("one", F(1, 18))):
        law = state(c)
        nxt, trace = step(law, policy, delta)
        assert nxt == law
        e, m, flips = measurements(trace)
        assert e == c/2 and flips == (e/2, e/2)
        print(f"{policy:12} error={e}, parity change={m}, yield={8*(1-e)}")
        if policy == "independent":
            a = mutual(trace, (0,), (7, 8), (1, 2))
            f = mutual(trace, (0,), (1, 2), (7, 8))
            d = mutual(trace, (0,), (7, 8), (9,))
            close(a-f, d)
            close(d, h(F(1, 10))-h(F(3, 40)))
            close(a, h(F(3, 80))-F(1, 10)*h(F(3, 8)))
            print(f"  held={1-h(c):.9f}, entering={a:.9f}, discarded={f:.9f}, drift={d:.9f}")
            print(f"  fresh target information from marks={mutual(trace,(5,),(3,4)):.9f}")
    for delta, q in product((F(1, 34), F(1, 8), F(1, 3)), (F(i, 20) for i in range(21))):
        k = 1-2*delta
        c = 2*delta/(4*delta+k*q)
        law = state(c)
        nxt, trace = step(law, q, delta)
        e, m, _ = measurements(trace)
        assert nxt == law
        assert e == max(delta/(1+2*delta), F(1, 4)-k*m/(4*delta))
        close(mutual(trace, (0,), (7, 8), (9,)), h(c)-h((c-delta)/k))
    print("Exact change frontier and information bound: 63 stationary policies pass")


def observations():
    # Check all connector decisions and both projects for each value of R.
    for (r, i, j), rule in product(product(range(2), repeat=3),
                                   product(range(2), repeat=4)):
        successes = 0
        data = {}
        for x in product(range(2), repeat=2):
            a, b = x[i], x[j ^ r]
            g = rule[2*a+b]
            t = x[0] ^ x[1]
            ok = int(g == t)
            successes += ok
            recovered_t = g ^ (1-ok)
            rr = (a ^ b ^ i ^ j) if t else None
            assert recovered_t == t and (not t or rr == r)
            observed = (a, b, g, ok)
            summary = (t, a, rr)
            assert observed == data.setdefault(summary, observed)
        assert len(data) == 4
        if i == (j ^ r):
            assert successes == 2
    print("All 128 setting/controller cases: same-shaft limit and post-run reconstruction pass")


def single_shop():
    d = F(1, 38)
    k = 1-2*d
    law = {(l, t): F(1, 4) for l, t in product(range(2), repeat=2)}
    for t in range(1, 51):
        error = sum(w for (l, target), w in law.items() if l != target)
        assert error == F(1, 20)+F(9, 20)*F(9, 19)**(t-1)
        if t == 4:
            assert error < F(1, 10)
            print(f"One workshop, round four error={float(error):.9f}")
        new = defaultdict(F)
        for (l, target), w in law.items():
            for flip, v in bit(d):
                for proposal in (0, 1):
                    end = l if l == target else proposal
                    new[end, target ^ flip] += w*v/2
        law = new
    s = 1-F(5, 81)
    assert k*s/(2-k*s) == F(4, 5)
    assert d+k*d/(2*(1+d)) == F(1, 26)
    assert 8*(1-d) == F(148, 19) == F(38, 5) + F(72, 5)/76
    print("Single-workshop return, displacement, alternating and informed limits pass")


def moulds():
    # Full four-mould inventory, fresh programme change and replacement position.
    nu = F(1, 74)
    law = {s: F(1, 32) for s in product(range(2), repeat=5)}
    for t in range(1, 21):
        err = sum(p*sum(x != s[0] for x in s[1:])/4 for s, p in law.items())
        assert err == F(1, 20)+F(9, 20)*F(27, 37)**(t-1)
        new = defaultdict(F)
        for s, w in law.items():
            for j in range(1, 5):
                for flip, v in bit(nu):
                    nxt = (s[0] ^ flip,)+s[1:j]+(s[0],)+s[j+1:]
                    new[nxt] += w*v/4
        law = new
    print("All 32 project/inventory configurations, 20 rounds: mould forecast passes")


if __name__ == "__main__":
    observations()
    single_shop()
    two_shops()
    moulds()
    print("All checks passed.")
