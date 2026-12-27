"""Exact finite checks, plus numerical values of the asymptotic bounds."""

from fractions import Fraction as F
from itertools import product
from math import log2


def h(x):
    return sum(-u*log2(u) for u in (x, 1-x) if u > 0)


def inverse_h(target):
    low, high = 0.0, 0.5
    for _ in range(75):
        mid = (low+high)/2
        if h(mid) < target:
            low = mid
        else:
            high = mid
    return (low+high)/2


def one_site():
    # Tables index by (local end, target) and (local end, received bit).
    w = (39, 1), (37, 1), (9, 1)
    cases = []
    for u, a, b, noise in product((0, 1), repeat=4):
        cases.append((u ^ a, u ^ b, noise, w[0][a]*w[1][b]*w[2][noise]))
    total = sum(n for _, _, _, n in cases)
    assert F(sum(n for l, t, _, n in cases if l != t), total) == F(1, 20)
    print("Eight forced calibrations = 112 bits, voluntary maximum = 106 bits")
    tables = list(product((0, 1), repeat=4))
    best = {}
    winners = set()
    for f, g in product(tables, repeat=2):
        fits = sum(n for l, t, noise, n in cases if g[2*l+(f[2*l+t] ^ noise)] == t)
        exposed = (g[0] != g[1]) + (g[2] != g[3])
        score = F(8*fits, total)
        best[exposed] = max(best.get(exposed, 0), score)
        if score == F(38, 5):
            winners.add(g)
    assert winners == {(0, 0, 1, 1)}
    assert best == {0: F(38, 5), 1: F(37, 5), 2: F(36, 5)}
    print("All 256 single-site policies. Unique best decoder G=L.")
    print("Whole bits for 0, 1, 2 responsive rows:", [float(best[i]) for i in range(3)])


def pooled():
    # Condition on any fixed local proposal vector, express all choices as flips.
    xs = range(4)
    weights = [19**(2-x.bit_count()) for x in xs]
    channel = [[9**(2-(x ^ y).bit_count()) for y in xs] for x in xs]
    assert sum(weights) == 400 and all(sum(row) == 100 for row in channel)
    decoders = list(product(xs, repeat=4))
    best = -1
    winners = []
    for f in product(xs, repeat=4):
        # Score for every possible received word and joint final correction.
        score = [[sum(weights[e]*channel[f[e]][y]*(2-(e ^ g).bit_count())
                      for e in xs) for g in xs] for y in xs]
        for g in decoders:
            value = sum(score[y][g[y]] for y in xs)
            if value > best:
                best, winners = value, []
            if value == best:
                winners.append((f, g))
    assert len(winners) == len(set(f for f, g in winners)) == 8
    for f, g in winners:
        assert any(all(f[e] == (f[0] ^ (3 if e & i else 0))
                       and g[e] == (i if e == f[i] else 0) for e in xs)
                   for i in (1, 2))
    gain = F(best, 40000) - F(38, 20)
    assert gain == F(31, 1000)
    print("All 65,536 two-site encoder/decoder pairs per proposal vector")
    print(f"{len(winners)} optima. Extra fits = {float(gain)}, extra bits = {float(8*gain)}")


def signal():
    # Acceptance probabilities x,y in steps of 1/90.
    frontier = {}
    for i, j in product(range(91), repeat=2):
        lo, hi = sorted((i, j))
        false, useful = 9*lo + hi, lo + 9*hi
        assert useful <= 9*false
        cost = F(8*(19*false - useful), 20*900)
        for threshold in range(useful//90 + 1):
            frontier[threshold] = min(frontier.get(threshold, 8), cost)
    for k in range(10):
        assert frontier[k] == F(8*k, 180)
    assert frontier[10] == F(36, 5)
    print("8,281 receiver lotteries. Reversal cost at 90% = 0.4 bits, at 100% = 7.2 bits")


def scaling():
    p, eta = .05, .1
    cutoff = h(eta) / (1-h(p))
    error = (inverse_h(1-h(eta))-p)/(1-2*p)
    assert .65722 < cutoff < .65723 and .07841 < error < .07842
    assert h(p+.9*.07)+h(eta) < 1 < h(p+.9*.08)+h(eta)
    print(f"h(p)={h(p):.9f}, signal capacity={1-h(eta):.9f} bits")
    print(f"Minimum connected fraction in the limit = {cutoff:.9f}")
    print(f"Maximum independent proxy error in the limit = {error:.9f}")
    print(f"At 8% proxy error, mismatch fraction >= {inverse_h(h(.122)+h(.1)-1):.9f}")


if __name__ == "__main__":
    one_site()
    pooled()
    signal()
    scaling()
    print("All checks passed.")
