"""Finite checks for the plurality studies. Run with Python 3.10 or later."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, log2


def entropy(p):
    return sum(-x * log2(x) for x in (p, 1 - p) if x > 0)


def local():
    # Available menus are {0}, {1}, or {0,1}. The late selector takes C if free.
    menus = ((0,), (1,), (0, 1))
    print("Separate controls, all seven nonempty families")
    rows = []
    for mask in range(1, 8):
        family = [m for j, m in enumerate(menus) if mask >> j & 1]
        outcomes = set()
        for choices in product(family, repeat=2):
            local_matches = late_matches = 0
            for l, c in product(range(2), repeat=2):
                g = c if c in choices[l] else choices[l][0]
                local_matches += (g == l)
                late_matches += (g == c)
            outcomes.add((F(local_matches, 4), F(late_matches, 4)))
        p = max(x for x, y in outcomes)
        best = {y for x, y in outcomes if x == p}
        assert len(best) == 1
        q = best.pop()
        protected = int((0,) in family and (1,) in family)
        assert p <= F(3 + protected, 4) and p + q <= F(3, 2)
        rows.append((p, q, protected))
        print(f"{str(family):26} p={p!s:3} q={q!s:3} protected={protected}")
    # Extreme mixtures satisfying a single entry inequality use at most two rows.
    mixtures = []
    for (p, q, a), (u, v, b) in product(rows, repeat=2):
        for w in ([F(0), F(1)] + ([(F(7, 8) - u) / (p - u)] if p != u else [])):
            if 0 <= w <= 1 and w*p + (1-w)*u >= F(7, 8):
                mixtures.append((w*a + (1-w)*b, 12 + 2*(w*q + (1-w)*v)))
    assert min(a for a, h in mixtures) == F(1, 2)
    assert max(h for a, h in mixtures) == F(53, 4)
    assert (F(1, 2), F(53, 4)) in mixtures
    print("Minimum protected share = 1/2, maximum whole bits per entrant = 53/4")
    optima = []
    for k in range(5):
        # Each pair of entrants receives one full and one partial grant.
        pairs = k
        score = 9*(8 - 2*pairs) + pairs*(13 + F(27, 2))
        assert score == 72 + min(8, 2*k)*F(17, 4)
        optima.append(float(score))
    print("Eight sites, cap 0 to 4:", optima)
    assert 6*13 + 2*F(27, 2) == 105


def advantage_sum(n, menu):
    # Sum over productivity vectors. Divide by 2**n to recover R.
    return n * 2**(n-1) - sum(
        min((c ^ g).bit_count() for g in menu) for c in range(1 << n)
    )


def pooled():
    print("\nEight sites with pooled overrides")
    m = {}
    for b in range(9):
        ball = [j for j in range(256) if j.bit_count() <= b]
        m[b] = F(advantage_sum(8, ball), 256)
        assert m[b] == F(sum(comb(8, i)*min(i, b) for i in range(9)), 256)
    w = (1-m[1]) / (m[2]-m[1])
    assert (m[1], m[2], w) == (F(255, 256), F(502, 256), F(1, 247))
    print(f"M(1)={m[1]}, M(2)={m[2]}, probability of two overrides={w}")
    # Symmetry under common bit flips reduces nominations to zero. Mix the eight
    # cyclic priority orders. IID productivity suffices for identical marginals.
    for b in (1, 2):
        errors = [0]*8
        gain = 0
        for c, offset in product(range(256), range(8)):
            g = 0
            for j in range(8):
                i = (j + offset) % 8
                if c >> i & 1 and g.bit_count() < b:
                    errors[i] += 1
                    g |= 1 << i
            gain += 8 - (g ^ c).bit_count() - 4
        assert set(errors) == {int(256*m[b])} and F(gain, 2048) == m[b]
    mean = (1-w)*m[1] + w*m[2]
    assert 1-mean/8 == F(7, 8) and 104+2*mean == 106
    print(f"One override = {float(104+2*m[1])}, optimal lottery = {104+2*mean}")
    nine = [0] + [1 << j for j in range(8)]
    assert advantage_sum(8, nine) == 255
    for pair in range(256):
        if pair.bit_count() == 2:
            assert advantage_sum(8, nine+[pair]) == 319
    print("Nine-option ball R=255/256, all 28 one-pair extensions R=319/256")
    print("Maximum arithmetic mean menu size =", float(1 + F(255, 4)))
    print(f"Rate bound {entropy(1/8):.9f}, response bound {1-entropy(1/8):.9f}")


def compressed_ten():
    # Enumerate every downward-closed family of size ten up to the choice
    # of active coordinates. A four-set alone would require sixteen members.
    print("\nAll compressed ten-option candidates at eight sites")
    for t in range(4, 9):
        base = [0] + [1 << i for i in range(t)]
        pairs = [x for x in range(1 << t) if x.bit_count() == 2]
        triples = [x for x in range(1 << t) if x.bit_count() == 3]
        values = []
        for k in range(min(9-t, len(pairs)) + 1):
            if k < 9-t and k < 3:
                continue
            for taken in combinations(pairs, k):
                eligible = [x for x in triples if sum((p & x) == p for p in taken) == 3]
                for more in combinations(eligible, 9-t-k):
                    menu = base + list(taken) + list(more)
                    values.append(F(advantage_sum(t, menu), 1 << t))
        assert min(values) >= F(319, 256)
        if t == 8:
            assert min(values) == F(319, 256)
        print(f"{t} active coordinates, {len(values)} families, minimum R={min(values)}")


def small_menus():
    print("\nExhaustive checks on all nonempty menus, n=1 through 4")
    for n in range(1, 5):
        size = 1 << n
        for mask in range(1, 1 << size):
            menu = [i for i in range(size) if mask >> i & 1]
            m = len(menu)
            r = advantage_sum(n, menu)
            left, right = 2*r*(size-1), n*size*(m-1)
            assert left >= right and ((left == right) == (m in (1, size)))
            assert log2(m) <= n*entropy(r/(size*n)) + 1e-10
        print(f"n={n}: {(1 << size)-1} menus, mean and log bounds pass")


def responses():
    # Any mapping L -> G for two sites at a fixed background.
    for f in product(range(4), repeat=4):
        errs = sum((l ^ g).bit_count() for l, g in enumerate(f))
        assert log2(len(set(f))) + 2*entropy(errs/8) >= 2-1e-10
        for i in (1, 2):
            errors = sum(bool((l ^ g) & i) for l, g in enumerate(f))
            follows = sum(not (f[l] & i) and bool(f[l ^ i] & i)
                          for l in range(4) if not l & i)
            assert follows >= 2-errors
    print("All 256 two-site response maps pass the influence bounds")
    votes = Counter()
    for ranking in permutations(range(4)):
        votes[sum(2*ranking[(j+1) % 4] > 2*ranking[j]+1 for j in range(4))] += 1
    assert votes == {1: 4, 2: 16, 3: 4}
    print("Four paid decisions, numbers of common rankings by passes:", sorted(votes.items()))


def unknown_projects():
    # All assignments for (L,T) on three projects, including third-project choices.
    pairs = list(product(range(3), repeat=2))
    for choice in product(range(3), repeat=len(pairs)):
        matches = sum((g == l) + (g == t) for (l, t), g in zip(pairs, choice))
        assert matches <= 12
    for a, b in product(range(21), repeat=2):
        d, e = F(a, 20), F(b, 20)
        lock = 1-e/d if d > e else 0
        assert (1-lock)*d <= e
        assert lock*d == max(0, d-e)
    print("All 19,683 three-project rules and 441 conflict/tolerance pairs pass")


if __name__ == "__main__":
    local()
    pooled()
    compressed_ten()
    small_menus()
    responses()
    unknown_projects()
    print("All checks passed.")
