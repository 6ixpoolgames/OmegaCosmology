"""Finite checks for research note 5. Python 3.10+, standard library only."""
from itertools import product
from math import comb, fsum, isclose, log2, prod, sqrt


def h(p):
    return -fsum(a * log2(a) for a in p if a)


def lush(p):
    return 2 ** h(p)


def collision(p):
    return 1 / fsum(a*a for a in p)


def check(a, b):
    if not isclose(a, b, rel_tol=1e-11, abs_tol=1e-12):
        raise ArithmeticError((a, b))


def examples():
    for p, rival_ratio in [([.5, .5], 4/3), ([.5, .25, .25], 3/2)]:
        q = [p[0]/2, p[0]/2, *p[1:]]
        check(lush(q)/lush(p), sqrt(2))
        check(collision(q)/collision(p), rival_ratio)
    p = [9/16, 3/16, 3/16, 1/16]
    for q in (p, [.5, .25, .25, 0.], [17/32, 7/32, 7/32, 1/32]):
        check(q[0]+q[1], .75)
        check(q[0]+q[2], .75)
        if p != q:
            assert lush(p) > lush(q) and collision(p) < collision(q)
        print(f"joint {q}   H={h(q):.8f}   L={lush(q):.8f}   L2={collision(q):.8f}")


def explicit_rotation(n, k, p):
    strings = list(product((0, 1), repeat=n))
    probs = {s: prod(p[x] for x in s) for s in strings}
    source = sorted(strings, key=lambda s: -probs[s])
    target = sorted(strings, key=lambda s: sum(s) != k)
    pi = dict(zip(source, target))
    assert len(set(pi.values())) == len(strings)
    pairs = {}
    for s in source:
        t = pi[s]
        for j in range(n):
            pairs[j, t[j:]+t[:j]] = probs[s]/n
    assert len(pairs) == n*2**n
    check(fsum(pairs.values()), 1.)
    check(h(pairs.values()), n*h(p)+log2(n))
    for j in range(n):
        check(fsum(z for (r, _), z in pairs.items() if j == r), 1/n)
    marg = [fsum(z for (_, s), z in pairs.items() if s[i]) for i in range(n)]
    for b in marg:
        check(b, marg[0])
    mass = fsum(probs[s] for s in source[:comb(n, k)])
    assert abs(marg[0] - k/n) <= (1-mass) + 1e-12
    assert h([marg[0], 1-marg[0]]) + 1e-12 >= h(p)
    print(f"permutation n={n}, Pr(target type)={mass:.8f}, marginal={marg[0]:.8f}")


def type_bound(n):
    # p=(.85,.15), target frequency .35. Fill the target type in order of
    # decreasing input probability, retaining all other strings elsewhere.
    slots = comb(n, 35*n//100)
    numerator = 0
    denominator = 20**n
    for j in range(n+1):
        take = min(slots, comb(n, j))
        numerator += take * 3**j * 17**(n-j)
        slots -= take
        if slots == 0:
            break
    assert slots == 0 and 0 < numerator < denominator
    tail = (denominator - numerator) / denominator
    print(f"n={n}, probability outside frequency 0.35 = {tail:.9g}")


if __name__ == "__main__":
    examples()
    for n in (3, 6, 9):
        explicit_rotation(n, n//3, [.85, .15])
    for n in (20, 40, 80, 160, 320):
        type_bound(n)
    print("Checks passed")
