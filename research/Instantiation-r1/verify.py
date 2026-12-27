"""Small finite checks for Study 15. No external packages or network access."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import log2


def direct(gains, c):
    keep = max(g - k * c for k, g in enumerate(gains))
    lose = max([0] + [g - k * c for k, g in enumerate(gains, 1)])
    return keep - lose


def teams():
    tests = 0
    for values in combinations_with_replacement(range(7), 4):
        gains = tuple(4 * v for v in values)  # quarter units
        peak = max(Fraction(g, k) for k, g in enumerate(gains, 1))
        assert direct(gains, peak) == peak
        for c in range(33):
            d = direct(gains, c)
            a = max(g - k*c for k, g in enumerate(gains))
            assert d == min(c, a) and 0 <= d <= min(c, peak)
            assert (d == c) == (c <= peak)
            for r in range(26):
                switch = c > r and (gains[0] > r or any(
                    g > r + k*c for k, g in enumerate(gains[1:], 1)))
                assert (d > r) == switch
                tests += 1
    print("Perfect teams, exact peak and strict switch:", tests, "comparisons.")
    for i in range(141):
        c = Fraction(i, 4)
        assert (direct((0, 0, 12), c) > 2) == (2 < c < 5)
        d = (3*direct((0, 16), c) + direct((0, 48), c))/4
        assert (d > 5) == (5 < c < 14 or 20 < c < 28)
    print("Three ports (2,5) and delayed tasks (5,14), (20,28) verified on quarter grid.")


def launches():
    tests = 0
    # B=8. For a distribution in eighths each weight is its gross benefit.
    for w in product(range(9), repeat=4):
        if sum(w) != 8:
            continue
        best = sorted(w, reverse=True)
        for cap in range(1, 5):
            for price in range(19):
                # All subsets, accounting in half units.
                net = max(2*sum(s) - price*k for k in range(cap+1)
                          for s in combinations(w, k))
                loss = 2*sum(best[cap:]) + sum(min(2*x, price) for x in best[:cap])
                assert 16-net == loss
                tests += 1
    print("Stale archives, all feasible subsets:", tests, "comparisons.")

    def uniform(d, cap, price):
        m = 2**d
        return 16-max(k*(Fraction(16, m)-price) for k in range(min(m, cap)+1))

    vals = [uniform(d, 2**d, Fraction(1, 4)) for d in (0, 3, 4)]
    assert vals == [Fraction(1, 4), 2, 4]
    print("D at c=1/4 for 0, 3, 4 missing bits:", ", ".join(map(str, vals)))
    floors = [uniform(d, 256, 0) for d in (8, 9, 10)]
    assert floors == [0, 8, 12]
    print("D at c=0 and K=256 for 8, 9, 10 missing bits:", ", ".join(map(str, floors)))
    for d in range(11):
        for cap in (1, 3, 8, 127, 224, 256, 1024):
            for price in (0, Fraction(1, 8), Fraction(1, 4), 1, 2, 3, 16):
                loss = uniform(d, cap, price)
                for r in range(1, 16):
                    boundary = Fraction(16, 2**d) - Fraction(16-r, min(cap, 2**d))
                    assert (loss > r) == (price > boundary)
                    if price == 0:
                        assert (loss > r) == (2**d*(16-r) > cap*16)
    print(f"Free-copy threshold at B=16, r=2, K=256: {log2(256/(1-2/16)):.6f} bits.")


def archive():
    # Three required settings, one transmitted bit. Exhaust all message maps.
    words = range(8)
    partitions = [[tuple(i for i in words if code[i] == bit) for bit in (0, 1)]
                  for code in product((0, 1), repeat=8)]
    for weights in ((1,)*8, (0, 3, 1, 8, 5, 3, 1, 2)):
        for k in (1, 2, 3, 4, 5):
            def hits(group):
                return max(sum(weights[i] for i in trial)
                           for trial in combinations(group, min(k, len(group))))
            best = max(sum(map(hits, groups)) for groups in partitions)
            assert best == sum(sorted(weights, reverse=True)[:2*k])
    print("All 256 one-bit update rules checked for two priors and five list sizes.")

    def errors(group):
        return min(sum((i ^ guess).bit_count() for i in group) for guess in words)

    best = min(sum(map(errors, groups)) for groups in partitions)
    assert best == 6
    print("n=3, b=1, K=1: exact success 1/4, best fraction correct", 1-best/24)
    low, high = 0, 0.5
    for _ in range(55):
        x = (low+high)/2
        if -x*log2(x) - (1-x)*log2(1-x) < 0.5:
            low = x
        else:
            high = x
    print(f"Half-rate limiting fraction correct: {1-x:.8f}.")
    assert 0.88997 < 1-x < 0.88998


if __name__ == "__main__":
    teams()
    launches()
    archive()
