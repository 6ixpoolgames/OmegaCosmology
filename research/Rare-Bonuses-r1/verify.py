"""Research note 10. Exact arithmetic except displayed approximations. Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import exp, log2


def collision_test(r):
    # Base B: a fair switch. L gives no new draw, R gives two fair draws.
    n = 7*r
    # A always gives one draw. A^7 strictly beats B^7 plus two sure draws.
    assert F(5, 4)**7 > 4
    # For l left switches B has 2(n-l) draws and A has n.
    # Keep the probabilities as exact integer ratios throughout.
    physical_tail = 0
    collision_tail = 0
    choose = power = 1
    for l in range(n+1):
        bonus = n if l > 4*r else 0
        assert (2*l-n > r) == bool(bonus)
        assert 2*(n-l) + r + bonus >= n
        if bonus:
            physical_tail += choose
            collision_tail += choose*power
        power *= 4
        choose = choose*(n-l)//(l+1)
    prob = F(physical_tail, 2**n)
    tilted = F(collision_tail, 5**n)
    ratio = F(1, 2**r) / (1-tilted + tilted/2**n)
    assert 0 < prob < 1 and 0 < tilted < 1
    assert ratio >= F(5, 4)**n / 4**r > 1
    assert float(prob) < exp(-r/14)
    if r <= 3:
        # Independently group full histories by the string of switch results.
        # Each string has 2^d equal-probability completions, conditional on it.
        sums = [0, 0]
        for sides in product((0, 1), repeat=n):
            l = sum(sides)
            for j, extra in enumerate((n*(l > 4*r), r)):
                d = 2*(n-l) + extra
                sums[j] += F(1, 2**(2*n+d))
        assert sums[1]/sums[0] == ratio
    print(f"{r:4d} {n:5d} {float(prob):.10g} {float(prob*n):.10g} "
          f"{log2(ratio.numerator)-log2(ratio.denominator):.8f}")


def block_bound(first):
    # Sum 7r*exp(-r/14) for integer r from first through infinity.
    x = exp(-1/14)
    return 7*x**first*(first/(1-x)+x/(1-x)**2)


if __name__ == "__main__":
    count = 0
    for k in range(1, 10):
        for r in range(1, 11):
            n = k*r
            for x in range(n+1):
                for y in range(n+1):
                    assert y+r+n*(x-y > r) >= x
                    count += 1
    print("Trigger-count inequalities checked:", count)
    print("r    n   Pr(bonus)  mean_bonus_draws  log2(D_bonus/D_steady)")
    for r in (1, 2, 5, 10, 25, 50, 100, 350, 420):
        collision_test(r)
    print("Bound for mean total bonus draws from r=420:", f"{block_bound(420):.10g}")
    print("All checks passed")
