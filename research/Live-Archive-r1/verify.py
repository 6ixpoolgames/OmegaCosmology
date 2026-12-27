"""Finite checks for Study 16. Standard library, no external inputs."""
from fractions import Fraction as F
from itertools import permutations, product
from math import sqrt


def best_design():
    words = tuple(range(4))
    actions = list(product(words, repeat=4))
    # All attainable reconstruction maps through one bit.
    decodes = [y for y in actions if len(set(y)) <= 2]
    def cost(a, y, counts):
        return sum(w*(i ^ j).bit_count() for i, j, w in zip(a, y, counts))

    for weights in ((1, 1, 1, 1), (1, 2, 4, 5), (1, 0, 0, 1)):
        direct = min(cost(words, y, weights) for y in decodes)
        losses = {(cost(words, a, weights), cost(a, y, weights))
                  for y in decodes for a in actions}
        for b, c in product(range(1, 7), range(7)):
            optimum = min(b, c)*direct
            assert min(b*u+c*v for u, v in losses) == optimum
            for u, v in losses:
                assert b*u+c*v-optimum >= max(0, b-c)*u + max(0, c-b)*v
    print(f"Design: {len(actions)} fitting maps x {len(decodes)} recovery maps,"
          " three priors and 42 price pairs. Optima and regret bounds agree.")


def windows():
    count = 0
    for rates in product(product(range(3), repeat=2), repeat=4):
        for w in range(1, 5):
            unsent = []
            for t, (new, slots) in enumerate(rates):
                unsent = [j for j in unsent if j > t-w] + [t]*new
                unsent = unsent[:max(0, len(unsent)-slots)]
                bound = max([0]+[sum(g-b for g, b in rates[u:t+1])
                                 for u in range(max(0, t+1-w), t+1)])
                assert len(unsent) == bound
                count += 1
    print(f"Working memory: {count} interruption points, newest-first meets every bound.")


def route():
    count = 0
    for p, s in product(range(1, 4), range(1, 11)):
        edges = set()
        times = []
        for start in product(range(1, s+1), repeat=p):
            t, axis, step = min((x if sign == -1 else s+1-x, j, sign)
                                for j, x in enumerate(start) for sign in (-1, 1))
            times.append(t)
            pos = list(start)
            for tick in range(1, t+1):
                edge = (tick, tuple(pos), axis, step)
                assert edge not in edges
                edges.add(edge)
                pos[axis] += step
            assert pos[axis] in (0, s+1)
        for tick in range(s+1):
            assert sum(t > tick for t in times) == max(0, s-2*tick)**p
        count += len(times)
    print(f"Distance: {count} paths across 30 arrays, no edge conflicts, all counts agree.")
    for rho, expected in [(F(1, 4), 108), (F(3, 4), 216)]:
        assert F(216, 2)*min(2, 4*rho) == expected
    # Unequal early loss times. Try every fitting and every sequence of blind commands.
    probs = [F(1, 12), F(1, 6), F(1, 3), F(1, 4)]
    for depth in range(1, 5):
        for b, c in product(range(1, 5), range(1, 5)):
            def loss(a, y):
                return sum(b*(a[x] != x)+sum(probs[t]*c*(a[x] != y[t])
                                             for t in range(depth)) for x in (0, 1))/2
            actual = min(loss(a, y) for a in product((0, 1), repeat=2)
                         for y in product((0, 1), repeat=depth))
            assert actual == F(1, 2)*min(b, c*sum(probs[:depth]))
    print("Unknown interruption time: 64 local optima agree. Cube losses 108 and 216.")


def value(b, c, q, delay, h):
    # Direct finite-horizon maximisation over all causal maps for a fresh bit.
    v = [F(0)]
    for tick in range(1, h+1):
        ok = c + v[-1]
        miss = 0 if delay is None else v[max(0, tick-1-delay)]
        alternatives = []
        for a0, a1, blind in product((0, 1), repeat=3):
            gain = F(b*((a0 == 0)+(a1 == 1)), 2)
            p = q*((a0 != blind)+(a1 != blind))/2
            alternatives.append(gain+(1-p)*ok+p*miss)
        v.append(max(alternatives))
        assert v[-1] == b+ok-F(1, 2)*min(b, q*(ok-miss))
    return v


def renewal():
    tests = 0
    for b, c, q in product((1, 2, 5), (1, 4), map(lambda i: F(i, 4), range(5))):
        flat = F(b, 2)+c
        for delay in (0, 1, 3, 8):
            fit = (b+(1-q/2)*c)/(1+q*delay/2)
            assert (fit > flat) == (b > q*(c+delay*flat))
            r = max(flat, fit)
            v = value(b, c, q, delay, 48)
            for h, actual in enumerate(v):
                assert r*h <= actual <= r*(h+delay)
                tests += 1
        v = value(b, c, q, None, 48)
        assert v[-1]-v[-2] == (flat if q else b+c)
    print(f"Renewal: {tests} finite-horizon bounds and 30 permanent-loss cases agree.")
    print("B=2, C=4, q=1/4: rate with immediate repair 11/2, one-tick repair 5.")


def wiring():
    for r, k, expected in [(1, 1, 37), (2, 1, 156), (2, 2, 252)]:
        # In the binary case distinct nonzero rows suffice up to r=2.
        wirings = list(permutations(range(1, 8), r))
        tables = [[sum(((x & row).bit_count() % 2) << j for j, row in enumerate(rows))
                   for x in range(8)] for rows in wirings]
        best = 0
        for code in product((0, 1), repeat=8):
            score = 0
            for table in tables:
                hist = [[0]*(2**r) for _ in range(2)]
                for message, output in zip(code, table):
                    hist[message][output] += 1
                score += sum(sum(sorted(h, reverse=True)[:k]) for h in hist)
            best = max(best, score)
        assert best == expected
        d = 2**r
        assert best/(8*len(tables)) <= k/d+sqrt(k*(1-k/d)*(1-1/d)/7)
        print(f"Late wiring: r={r}, K={k}, best of 256 records {best}/{8*len(tables)}.")
    u = 2/8+sqrt(2*(1-2/8)*(1-1/8)*15/255)
    assert abs(u-(0.25+sqrt(21/272))) < 1e-12
    print(f"Eight contacts, four recorded bits, three lines, two attempts: bound {u:.8f}.")


if __name__ == "__main__":
    best_design()
    windows()
    route()
    renewal()
    wiring()
