"""Research note 9. Exact finite laws and numerical entropy checks. Python 3.10+."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import fsum, isclose, log2


def h(law):
    return fsum(-p*log2(p) for p in law if p > 0)


def check(x, y):
    if not isclose(x, y, rel_tol=1e-11, abs_tol=1e-12):
        raise ArithmeticError((x, y))


def histories(placement, room, survive=F(2, 3), left_bias=F(1, 2)):
    # Four slots are retained in every arm: existing, new, room 1, room 2.
    # d is dormant. f fails at the second date. a and b finish at the third.
    result = {}
    for side in ("L", "R"):
        slots = [side == "R", placement == side, room and side == "L", room and side == "L"]
        rules = []
        for i, active in enumerate(slots):
            bias = left_bias if i == 1 and side == "L" else F(1, 2)
            if active:
                rules.append({"f": 1-survive, "a": survive*bias, "b": survive*(1-bias)})
            else:
                rules.append({"d": F(1)})
        for leaves in product(*rules):
            w = F(1, 2)
            for law, leaf in zip(rules, leaves):
                w *= law[leaf]
            status = tuple("s" if x in ("a", "b") else x for x in leaves)
            result[(side, status, leaves)] = w
    assert sum(result.values()) == 1 and min(result.values()) > 0
    return result


def marginal(law, projection):
    result = defaultdict(F)
    for path, w in law.items():
        result[projection(path)] += w
    return dict(result)


def profile(law):
    # Derive remaining openness directly by counting the completions of each prefix.
    out = []
    for t in range(4):
        prefixes = marginal(law, lambda path: path[:t])
        completions = defaultdict(int)
        for path in law:
            completions[path[:t]] += 1
        open_prob = sum((w for p, w in prefixes.items() if completions[p] > 1), F(0))
        out.append((open_prob, h(prefixes.values())))
    return out


def compare(room, s, bias):
    a, b = (histories(x, room, s, bias) for x in ("L", "R"))
    assert marginal(a, lambda p: (p[0], p[2][2:])) == marginal(b, lambda p: (p[0], p[2][2:]))
    for law in (a, b):
        for side in ("L", "R"):
            cond = {k[2]: v*2 for k, v in law.items() if k[0] == side}
            x = marginal(cond, lambda p: p[:2])
            z = marginal(cond, lambda p: p[2:])
            assert all(cond.get(i+j, 0) == u*v for (i, u), (j, v) in product(x.items(), z.items()))
    pa, pb = profile(a), profile(b)
    assert [a0-b0 for (a0, _), (b0, _) in zip(pa, pb)] == [
        F(0), F(0) if room else F(1, 2), -(1-s)*s*s/2 if room else s*s/2, F(0)
    ]
    for (_, ha), (_, hb) in zip(pa[:-1], pb[:-1]):
        check(ha, hb)
    check(pb[-1][1]-pa[-1][1], float(s)/2*(1-h([bias, 1-bias])))
    if s == F(2, 3) and bias == F(1, 2):
        for name, law, prof in (("A", a, pa), ("B", b, pb)):
            inv = 1/sum(w*w for w in law.values())
            print(name, "room" if room else "base", "openness", [str(row[0]) for row in prof],
                  "H", [round(row[1], 9) for row in prof], "inverse collision", inv)
            count = 1 + int(room)
            check(prof[2][1], 1 + count*h([s, 1-s]))
            check(prof[-1][1], 1 + count*log2(3))


def reversal_examples():
    # If an additional live process changes the marginal score, an affected
    # allocation can be preferred before adding the room and lose afterwards.
    tested = 0
    for d0, d1 in product(range(1, 11), range(-5, 16)):
        if d0 == d1:
            continue
        p = F(1, 2) + F(abs(d0-d1), 4*(abs(d0)+abs(d1)))
        old = (2*p-1)*d0
        new = p*min(d0, d1) - (1-p)*max(d0, d1)
        assert 0 < p < 1 and old > 0 > new
        tested += 1
    print("Strict reversals for unequal marginal scores:", tested)


if __name__ == "__main__":
    for room in (False, True):
        compare(room, F(2, 3), F(1, 2))
        compare(room, F(2, 3), F(3, 5))
        for i in range(1, 100):
            compare(room, F(i, 100), F(1, 2))
    print("H(B)-H(A) at 60/40:", (1-h([.6, .4]))/3, "bits")
    print("Exact prefix checks passed for 99 interior survival probabilities in both worlds.")
    reversal_examples()
    print("All checks passed")
