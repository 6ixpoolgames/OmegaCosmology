"""Numerical checks for Universal admission from consistent counting. Standard Python."""
from math import fsum, isclose, log2
from random import Random


def h(p):
    return -fsum(x * log2(x) for x in p if x > 0)


def check(a, b):
    if not isclose(a, b, rel_tol=1e-11, abs_tol=1e-12):
        raise ArithmeticError((a, b))


def read(p, r):
    """r[i] is the probability of seeing 1 for input i."""
    out = []
    for values in ([1-x for x in r], r):
        joint = [a*b for a, b in zip(p, values)]
        prob = fsum(joint)
        if prob:
            out.append((prob, [v/prob for v in joint]))
    return out


def measure(p, r):
    branches = read(p, r)
    hy = h([q for q, _ in branches])
    hyx = fsum(pi*h([ri, 1-ri]) for pi, ri in zip(p, r))
    hxy = fsum(q*h(post) for q, post in branches)
    mutual = hy-hyx
    check(h(p) - hxy, mutual)
    for wx, wy in [(0, 1), (1, 1), (0.25, 2), (1, 0)]:
        order_gap = (wx*h(p) + wy*hyx) - (wy*hy + wx*hxy)
        check(order_gap, (wx-wy)*mutual)
    # The switch-only calculation credits X with its predictive information.
    check((h(p) - hxy) + hyx, hy)
    norm2 = lambda x: fsum(z*z for z in x)
    gain = fsum(q*norm2(post) for q, post in branches) - norm2(p)
    variance = fsum(q*norm2([x-y for x, y in zip(post, p)]) for q, post in branches)
    check(gain, variance)
    return mutual, variance


def main():
    for r in ([.5, .5], [.49, .51], [0., 1.]):
        info, variance = measure([.5, .5], r)
        print(f"Probe {r}, information {info:.14f} bits, squared norm gain {variance:.9f}")
    rng = Random(4612)
    for i in range(1000):
        vals = [rng.random() if rng.random() > .15 else 0. for _ in range(6)]
        vals[i % 6] += .1
        p = [x/fsum(vals) for x in vals]
        measure(p, [rng.random() for _ in p])
        # An observer can read the pair index, never which member of a pair.
        r = [prob for prob in (0., .51, 1.) for _ in range(2)]
        info, _ = measure(p, r)
        for w in (0., .3, 1., 2.):
            def score(v):
                hc = h([v[j]+v[j+1] for j in (0, 2, 4)])
                return hc + w*(h(v)-hc)
            check(score(p)-fsum(q*score(post) for q, post in read(p, r)), info)
    print("All checks passed, including 1,000 six-state cases with partial readout.")


if __name__ == "__main__":
    main()
