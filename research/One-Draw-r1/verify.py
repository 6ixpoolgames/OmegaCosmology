"""Exact finite checks for Omega Cosmology research note 11. Standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb


def tails(r):
    # n=7r trials of B. A switch selects L with probability 1/2.
    # The contributions of L and R to the sum of squares are 1/4 and 1/16.
    # Under normalised squared weights the probability of L is therefore 4/5.
    n = 7*r
    count = power = 1
    physical = weighted = 0
    for i in range(n+1):
        if i > 4*r:
            physical += count
            weighted += count*power
        count = count*(n-i)//(i+1)
        power *= 4
    return F(physical, 2**n), F(weighted, 5**n)


def direct(r):
    # Sum squared full path probabilities grouped only by the switch string.
    # The independent additional selector J is included in all three arms.
    n = 7*r
    sums = [F(0)]*3
    active = F(0)
    for switches in product((0, 1), repeat=n):
        left = sum(switches)
        fires = left > 4*r
        active += F(int(fires), 2**n)
        for selector in (0, 1):
            for i, extra in enumerate((0, fires, selector)):
                d = 2*(n-left)+extra
                # 2^d completions, each of probability 2^(-n-1-d).
                sums[i] += F(1, 2**(2*n+2+d))
    p, u = tails(r)
    assert p == active
    assert sums[0]/sums[1] == 1/(1-u/2)
    assert sums[0]/sums[2] == F(4, 3)


def check_gate(r):
    p, u = tails(r)
    n = 7*r
    # The m=2 draw halves the contribution to the squared sum where it fires.
    ratio = 1/(1-u/2)
    fair = F(4, 3)
    assert p < F(1, 2) < u and ratio > fair
    # In the example, the step from zero to one extra rare draw itself suffices.
    assert 1/(1-u+u/2**n) > 2**r
    assert ratio**7 > 2
    assert 1 < F(100, 99)**7 < 2  # independent reference with q=1/8
    if r == 420:
        assert p == F(sum(comb(n, i) for i in range(4*r+1, n+1)), 2**n)
        print("Physical trigger probability:", f"{float(p):.13g}")
        print("Reciprocal probability:", f"{float(1/p):.13g}")
        print("One minus squared-weight trigger share:", f"{float(1-u):.13g}")
        print("Inverse collision multiplier, rare:", f"{float(ratio):.12g}", "(rounded)")
        print("Inverse collision multiplier, independent fair trigger:", fair)
        print("Ratio of multipliers:", f"{float(ratio/fair):.12g}", "(rounded)")
        print("Shannon increments in bits:", f"{float(p):.13g}", "and 1/2")


def check_cover():
    # The proof covers K by s guaranteed additions plus a full cap on {K>s}.
    cases = 0
    for n in range(1, 51):
        for b in (1, 2, 3):
            cap = b*n
            for s in range(n+1):
                for current in range(cap+1):
                    assert s + cap*(current > s) >= current
                    cases += 1
    print("Deterministic cover inequalities checked:", cases)


def check_lifetimes():
    for n in range(1, 81):
        # P(tau=t)=1/(t(t+1)). P(tau>n)=1/(n+1).
        capped = sum(F(t, t*(t+1)) for t in range(1, n+1)) + F(n, n+1)
        assert capped == sum(F(1, t) for t in range(1, n+1))
        # P(T=t)=2^-t, one payment of 2^(t+1) fair bits at time T.
        uncapped = sum(F(2**(t+1), 2**t) for t in range(1, n+1))
        assert uncapped == 2*n
    print("Capped and uncapped lifetime identities checked through horizon 80.")


if __name__ == "__main__":
    for r in (1, 2):
        direct(r)
    print("Direct switch-string checks passed for 7 and 14 trials.")
    for r in (1, 2, 5, 10, 20, 100, 420):
        check_gate(r)
    check_cover()
    check_lifetimes()
    print("All checks passed. Fractions used throughout except for displayed decimals.")
