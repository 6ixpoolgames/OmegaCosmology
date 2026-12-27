"""Exact finite checks of the exchange of conditional backgrounds. Standard Python."""
from fractions import Fraction as F
from itertools import product

ONE = (F(1),)
FAIR = (F(1, 2), F(1, 2))


def cross(*laws):
    result = ONE
    for law in laws:
        result = tuple(p*q for p in result for q in law)
    return result


def cases(a, b, c, t):
    weights = (t, t, 1-2*t)
    dist = sorted(w*p for w, law in zip(weights, (a, b, c)) if w for p in law)
    assert sum(dist) == 1
    return dist


def collision(dist):
    return 1/sum(p*p for p in dist)


def check(p, q, r, m, t):
    a = cases(cross(p, m), q, r, t)
    b = cases(p, cross(q, m), r, t)
    # Add the same conditional record to A and B, retaining every outcome.
    aa = cases(cross(p, m, q, q), cross(q, p, p), cross(r, p, q), t)
    bb = cases(cross(p, q, q), cross(q, m, p, p), cross(r, p, q), t)
    w = cross(p, q)
    assert aa == sorted(cross(b, w))
    assert bb == sorted(cross(a, w))
    scores = tuple(map(collision, (a, b, aa, bb)))
    assert scores[2] == scores[1]*collision(w)
    assert scores[3] == scores[0]*collision(w)
    return scores


if __name__ == "__main__":
    scores = check(ONE, FAIR, ONE, FAIR, F(1, 2))
    assert scores == (4, F(16, 5), F(32, 5), 8)
    print("Sealed room, collision counts A, B, A', B':", *scores)
    laws = (ONE, FAIR, (F(2, 3), F(1, 3)), (F(1, 6), F(2, 6), F(3, 6)))
    total = reversals = 0
    for p, q, r, m, t in product(laws, laws, laws, laws[1:], (F(1, 2), F(1, 3), F(1, 7))):
        a, b, aa, bb = check(p, q, r, m, t)
        if a != b:
            assert (a-b)*(aa-bb) < 0
            reversals += 1
        else:
            assert aa == bb
        total += 1
    print("Exact exchanges:", total)
    print("Strict collision reversals:", reversals, "preserved ties:", total-reversals)
    print("All checks passed")
