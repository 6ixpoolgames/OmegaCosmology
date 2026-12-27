"""Checks for Abrupt failure and manufactured access. Python 3.10+ and NumPy."""
import csv
import itertools
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
K = 1.0              # jump rate in each direction on each track
LAM = 12.0           # total rate of the two possible internal flips
E = 0.01             # conditional probability of the rarer flip with the gate closed
GAP = 1 + E * math.log2(E) + (1-E) * math.log2(1-E)
B = LAM * GAP / 2
R = 4*K + LAM        # two tracks


def check(lhs, rhs, atol=2e-10):
    np.testing.assert_allclose(lhs, rhs, atol=atol, rtol=1e-11)


def modes(L):
    x = np.arange(1, L+1, 2) * (math.pi / (2*(L+1)))
    w = 4 * np.cos(x)**2 / (L+1)
    d = 4 * K * np.sin(x)**2
    check(w.sum(), 1.)
    check(w @ (1 / d), L / (2*K))
    return w, d


def mean_two(L):
    """Exact spectral sum apart from rounding. Chunked to limit memory."""
    w, d = modes(L)
    answer = 0.
    for start in range(0, len(w), 64):
        block = slice(start, start+64)
        answer += (w[block, None]*w[None, :] / (d[block, None]+d[None, :])).sum()
    return answer


def solve_killed(L):
    # Independent solution of -Q u = 1 on the L by L interior square.
    a = np.diag(np.full(L, 2*K)) - np.diag(np.full(L-1, K), 1)
    a -= np.diag(np.full(L-1, K), -1)
    qminus = np.kron(a, np.eye(L)) + np.kron(np.eye(L), a)
    return np.linalg.solve(qminus, np.ones(L*L))[0]


def record_controls(L, states, p):
    """Construct reversible instruction maps and two distinct record laws."""
    index = {s: i for i, s in enumerate(states)}
    n = len(states)
    maps = np.empty((n, 10), dtype=int)
    for i, s in enumerate(states):
        for j, step, coin in itertools.product((0, 1), (-1, 1), (0, 1)):
            v = list(s)
            v[j] = (s[j]+step) % L
            cross = {s[j], v[j]} == {0, L-1}
            v[4 if cross else j+2] ^= coin
            maps[i, 4*j+2*int(step > 0)+coin] = index[tuple(v)]
        for a in (8, 9):
            v = list(s)
            v[a-3] ^= 1
            maps[i, a] = index[tuple(v)]
        assert len(set(maps[i])) == 10
    for col in maps.T:
        assert np.array_equal(np.sort(col), np.arange(n))
    # A blank orthogonal record can be rotated into the instruction amplitudes.
    probs = p[np.arange(n)[:, None], maps]
    gate = np.array([s[4] for s in states])
    for g in (0, 1):
        block = probs[gate == g]
        check(block - block[0], 0)
        v = np.eye(10)[0] - np.sqrt(block[0])
        u = np.eye(10) - 2*np.outer(v, v)/(v @ v)
        check(u.T @ u, np.eye(10))
        check(u[:, 0]**2, block[0])
    # Uniform 800-way input for the stated sample rates. Identical visible law.
    assert (K, LAM, E) == (1., 12., .01)
    counts = np.zeros((n, n), dtype=int)
    for j in range(800):
        if j < 200:
            dest = maps[:, j//25]
        else:
            a = np.where((j-200) < np.where(gate, 300, 6), 8, 9)
            dest = maps[np.arange(n), a]
        assert np.array_equal(np.sort(dest), np.arange(n))
        counts[np.arange(n), dest] += 1
    check(counts/800, p)


def full_chain(L):
    """Full chain including both positions, both lane bits, gate and two data bits."""
    states = list(itertools.product(range(L), range(L), *([range(2)]*5)))
    lookup = {s: i for i, s in enumerate(states)}
    n = len(states)
    p = np.zeros((n, n))
    for i, s in enumerate(states):
        for j in (0, 1):
            for step in (-1, 1):
                z = (s[j]+step) % L
                crossing = {s[j], z} == {0, L-1}
                for coin in (0, 1):
                    v = list(s)
                    v[j] = z
                    v[4 if crossing else 2+j] = coin
                    p[i, lookup[tuple(v)]] += K/(2*R)
        x = 0.5 if s[4] == 1 else E
        for b, prob in ((5, x), (6, 1-x)):
            v = list(s)
            v[b] ^= 1
            p[i, lookup[tuple(v)]] += LAM*prob/R
    check(p, p.T)
    check(p.sum(axis=1), 1.)
    check(np.diag(p), 0.)
    assert ((p > 0).sum(axis=1) == 10).all()
    record_controls(L, states, p)
    a = np.array([s[0] == s[1] == 0 and s[4] == 1 for s in states], float)
    local = np.array([s[0] == s[1] == 0 for s in states], float)
    a /= a.sum()
    local /= local.sum()
    thermal = np.full(n, 1/n)
    row_h = -(p * np.log2(np.where(p > 0, p, 1.0))).sum(axis=1)
    w, d = modes(L)
    decay = d[:, None]+d[None, :]
    weights = w[:, None]*w[None, :]
    for b, cost in ((local, 1.), (thermal, 1+2*math.log2(L))):
        gap = math.log2((a>0).sum()) - math.log2((b>0).sum())
        check(gap, -cost)
        diff = a-b
        for j in range(101):
            # Direct entropy chain rule at exactly j events versus killed-walk prediction.
            predicted = -cost + B*(weights * (1-(1-decay/R)**j)/decay).sum()
            check(gap, predicted)
            gap += diff @ row_h
            diff = diff @ p
        # Test the infinite-horizon answer using a Poisson equation on the full chain.
        if b is local:
            value = np.linalg.solve(np.eye(n)-p+1/n, row_h-row_h.mean())
        check((a-b) @ value - cost, B*mean_two(L)-cost)
    print(f"L={L}, {n} states, symmetric rates, 10 exits each, both launch tests passed")


def survival(t):
    """Infinite track. Condition on a Poisson number of steps for modest t."""
    assert 0 <= t <= 50
    mu = 2*K*t
    weight = math.exp(-mu)
    ans = 0.
    for n in range(401):
        ans += weight * (math.comb(n, n//2) / 2**n)
        weight *= mu/(n+1)
    return ans


def integrate_inf(t, order):
    # Fourier representation p_t(0)+p_t(1), using Gauss-Legendre quadrature.
    x, w = np.polynomial.legendre.leggauss(order)
    theta = math.pi * (x+1) / 2
    w = w * np.cos(theta/2)**2
    d = 4*K*np.sin(theta/2)**2
    z = d[:, None] + d[None, :]
    return w @ np.exp(-d*t), (w[:, None]*w[None, :] * (-np.expm1(-z*t))/z).sum()


def main():
    print(f"Rates k={K}, lambda={LAM}, e={E}, excess b={B:.12f} bits per time")
    print("Large-L net slope (bits per doubling of L):", 2*B*math.log(2)/(math.pi*K)-2)
    print("Critical lambda/k for full uniform competitor:", 2*math.pi/(GAP*math.log(2)))
    for length in (3, 4, 5):
        full_chain(length)
    print("Blank-record rotations and 800 input permutations verified for each chain")
    for length in (3, 4, 7, 12, 19):
        check(solve_killed(length), mean_two(length))
    print("Independent absorbing square calculations passed")
    lo, hi = 0., 2.
    for _ in range(60):
        mid = (lo+hi)/2
        if survival(mid)**2 > 0.5:
            lo = mid
        else:
            hi = mid
    print("Two-track median failure time:", (lo+hi)/2)
    with (ROOT / "lifetimes.csv").open("w", newline="", encoding="utf8") as f:
        out = csv.writer(f)
        out.writerow(["time", "survival_probability", "mean_truncated_lifetime",
                      "local_net_bits", "pi_time_times_survival"])
        for t in (0, 0.1, 0.25, 0.5, 1, 2, 5, 10, 50, 100, 1000, 10000):
            s, area = integrate_inf(t, 192)
            check([s, area], integrate_inf(t, 256), 2e-8)
            if t <= 50:
                check(survival(t), s)
            if t <= 1000:
                w, d = modes(512)
                check(w @ np.exp(-d*t), s)
            out.writerow([t, s*s, area, B*area-1, math.pi*K*t*s*s])
            if t in (1, 10, 100, 10000):
                print(f"t={t} survival={s*s:.10f}, truncated mean={area:.8f}, net={B*area-1:.8f}")
    with (ROOT / "finite_rings.csv").open("w", newline="", encoding="utf8") as f:
        out = csv.writer(f)
        out.writerow(["sites_per_ring", "mean_time_to_loss", "local_net_bits",
                      "full_uniform_net_bits", "full_uniform_launch_cost_bits"])
        for L in (3, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096):
            mean = mean_two(L)
            cost = 1 + 2*math.log2(L)
            out.writerow([L, mean, B*mean-1, B*mean-cost, cost])
            if L in (4, 16, 64, 256, 1024, 4096):
                print(f"L={L} mean={mean:.8f}, full uniform net={B*mean-cost:.8f}")
    print("All checks passed")


if __name__ == "__main__":
    main()
