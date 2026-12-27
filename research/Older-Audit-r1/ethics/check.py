"""Independent finite checks for Audit.md. Standard library only. Writes nothing."""

from fractions import Fraction as F
from itertools import product
from math import comb, log2, sqrt


def dispatches(horizon, stakes, incident, extra):
    """Unnormalised prior mass 1 on exchangeable model plus single-fault atoms."""
    checks = []
    for t in range(1, horizon + 1):
        past = int(incident is not None and incident < t)
        weight = F(1, t * comb(t - 1, past))
        next_error = weight * F(past + 1, t + 1)
        for atom, mass in extra.items():
            if (past and atom == incident) or (not past and atom >= t):
                weight += mass
                if atom == t:
                    next_error += mass
        p = next_error / weight
        if stakes * min(p, 1 - p) >= 1:
            checks.append(t)
        else:
            # All unchecked instructions must result in correct routes.
            assert (p > F(1, 2)) == (incident == t)
    return checks


def learning():
    def runs(m, extra):
        return [dispatches(2*m-1, m+F(1, 8), incident, extra)
                for incident in (None, m-1)]

    assert runs(8, {}) == [list(range(1, 8)), list(range(1, 16))]
    alt = runs(8, {7: F(8, 503), 8: F(1, 503)})
    assert alt == [list(range(1, 9)), list(range(1, 8))]
    print("Trust: original +64 bits for accuracy; changed prior -8. Checks", alt)
    for m in range(16, 130, 2):
        clean, err = runs(m, {})
        assert len(err) - len(clean) == m
        extras = {i: F(4, m*m) for i in range(m-1, 3*m//2)}
        clean, err = runs(m, extras)
        assert clean == err + list(range(m, 3*m//2))
        assert m-1 in err
    print("Trust: sign reversal +m to -m/2 checks, every even m = 16..128")


def rehabilitation():
    # Solve equations for F, P from F = a + 3 F/8 + P/8, P = b + F/2.
    def strict_values(a, b):
        full = (a + F(b, 8)) / F(9, 16)
        return full, b + full/2

    vf, vp = strict_values(18, 2)
    hf, hp = strict_values(15, 8)
    assert 6 < (vf - vp)/2 < 48 and vf/2 > 16
    assert (hf, hp) == (F(256, 9), F(200, 9))
    # Check the upper ceiling's witness, including the private tie.
    v, h = F(33), F(459, 16)
    def continuation(y, b):
        return (5*y + 24*(b + y/2))/29
    assert (v - continuation(v, 2))/2 == 6 and v/2 > 16
    assert v == 18 + 3*v/8 + continuation(v, 2)/8
    assert h == 15 + 3*h/8 + continuation(h, 8)/8
    # At zero continuation, every positive grant loses both temptations.
    upper = F(0)
    for shifts_remaining in range(1, 21):
        # Overcredit the operator by every trial it could extract on any
        # job for which serving even the smaller temptation can be optimal.
        feasible = [F(k, 3) for k in (1, 2, 3) if upper/2 >= 6*F(k, 3)]
        upper = upper/2 + 54*max(feasible, default=F(0))
        assert upper == 0
    tv = 1 - sum(F(1, 2**n) for n in range(1, 21))
    omitted = 2 - sum(F(1, 2**j) for j in range(20))
    assert tv == F(1, 2**20) and omitted == 2*tv
    print(f"Rehabilitation: strict {hf}, frontier {h}, TV {tv}, omitted {omitted}")


def justice():
    # Exhaust 17^3 cap vectors and 3 module levels. For total T, the three
    # lower pair bounds are separate upper bounds on the opposite shares.
    best_shannon, best_root = [-1]*3, [-1]*3
    for caps in product(range(17), repeat=3):
        for k in range(3):
            total = 32 + 2*k - min(caps)
            upper = [total - (24 - d) for d in caps]
            if min(upper) < 4 or sum(upper) < total or total < 12:
                continue
            # Net of 6 automatic bits. Empty roster and three singletons
            # are constant. Restoring them gives full Shannon entropy.
            varying = [total - 3*k] + [24-d for d in caps]
            shannon = 3 + 6 + F(3*4 + sum(varying), 8)
            # The root moment is a+b*sqrt(2). Use a floating check here.
            root = sum(2**(v/2) for v in varying)
            best_shannon[k] = max(best_shannon[k], shannon)
            best_root[k] = max(best_root[k], root)
    assert best_shannon == [F(45, 2), F(183, 8), F(93, 4)]
    assert best_root[::2] == [73984, 45056]
    assert abs(best_root[1] - (2**15*sqrt(2)+9216)) < 1e-8
    lo, hi = 1., 4.
    for _ in range(55):
        z = (lo + hi) / 2
        if z**7 > 1 + z + z**2 + z**3:
            hi = z
        else:
            lo = z
    print("Justice: k=0,1,2 Shannon", list(map(float, best_shannon)))
    print("Justice: varying square-root sums", best_root)
    print("Justice: positive-order crossover", round(1-log2(z)/2, 9))


def controls():
    # Punishment, full forfeiture reallocates k unrelated trials to B.
    assert next(k for k in range(51) if F(6+k, 2) > 4) == 3
    assert 12 > 12 - F(26-24, 6) > 8
    # Pooled menu, uniform disagreement sets.
    m1, m2 = [F(sum(min(sum(d), k) for d in product((0, 1), repeat=8)), 256)
              for k in (1, 2)]
    assert m1 == F(255, 256) and m2 == F(502, 256)
    assert (246*m1 + m2)/247 == 1
    # Conditional collision probabilities before drift from a fresh collision.
    # After success retain both. After failure resample or flip just one.
    for independent in (True, False):
        survive = 0
        for x, y, l, r in product((0, 1), repeat=4):
            if x == y or (independent and l == r):
                survive += 1
        delta = F(1, 34)
        c = delta / (1 - (1-2*delta)*F(survive, 16))
        assert 8-4*c == (F(38, 5) if independent else F(70, 9))
    # A retained octal draw feeds the same visible distributions.
    for mapping, expected in [("AAAABBCD", 1.75), ("AABBCCDD", 2)]:
        p = [mapping.count(i)/8 for i in "ABCD"]
        assert -sum(u*log2(u) for u in p) == expected
        assert len(set(enumerate(mapping))) == 8
    print("Controls: transfer 3, pooled mean 1, output 38/5 vs 70/9, joint selector 3")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    learning()
    rehabilitation()
    justice()
    controls()
