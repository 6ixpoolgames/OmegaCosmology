"""Finite checks for research note 16. Python 3, standard library only."""
from collections import Counter
from math import comb, expm1, fsum, isclose, isqrt, log, log1p, log2, sqrt, pi


def near(a, b, tol=2e-10):
    assert isclose(a, b, abs_tol=tol, rel_tol=tol), (a, b)


def entropy(p):
    return fsum(-x*log2(x) for x in p if x)


def ring(L):
    # Propagate only paths that have not yet returned.
    p = [1.] + [0.]*(L-1)
    h = 0.
    for n in range(1, L*L+1):
        h += sum(p)
        p = [0.] + [(p[i-1]+p[(i+1) % L])/2 for i in range(1, L)]
        if n in (1, L, L*L):
            residual = fsum(p[i]*i*(L-i) for i in range(1, L))
            near(h+residual, L)
        if n <= L:
            m = n//2
            near(h, (4*m+n%2)*comb(2*m, m)/(4**m))
    assert 0 < h < L
    return h


def rings_and_traps():
    for L in (3, 4, 5, 10, 32, 100):
        h = ring(L)
        print(f'Ring L={L:3d}, tick {L*L:5d}: A={L}, B={h:.8f}, B ceiling={L}')
        for r in (.0001, .03, .3, .8, 1.):
            z = 1 + r*(L-1)
            stationary = [1/z] + [r/z]*(L-1)
            rows = [[0.]*L for _ in range(L)]
            for i in range(L):
                move = r if i == 0 else 1.
                rows[i][i] = 1-move
                rows[i][(i+1) % L] = rows[i][(i-1) % L] = move/2
            for i in range(L):
                near(sum(rows[i]), 1)
                for j in range(L):
                    near(stationary[i]*rows[i][j], stationary[j]*rows[j][i])
            rate = fsum(stationary[i]*entropy(rows[i]) for i in range(L))
            near(rate, (entropy([r, 1-r])+L*r)/z)
    horizon = 1000000
    escape = -expm1(log1p(-.01)/horizon)
    near((1-escape)**horizon, .99)
    print('30 detailed balance and entropy rate checks. Trap depth for 99% at 10^6:', round(-log(escape), 8))


def used_labels(n, word, mode):
    # Simulate the occupied routes in the finite board. The full word also
    # lets us test the implementation that keeps every unused random bit.
    x = 0
    labels = []
    for t in range(1, n+1):
        if mode == 'A' and isqrt(t)**2 != t:
            continue
        b = (word >> (t-1)) & 1
        labels.append((t, x, b))
        if mode == 'B':
            x += 2*b-1
            if x == 0:
                break
    return tuple(labels)


def records():
    # Each active site splits the branch amplitude by 1/sqrt(2).
    # A length-l occupied record must have Born mass 2^-l and arise
    # from exactly 2^(n-l) equiprobable full source tapes.
    for n in range(1, 15):
        for mode in ('A', 'B'):
            counts = Counter(used_labels(n, word, mode) for word in range(2**n))
            assert all(k == 2**(n-len(x)) for x, k in counts.items())
            probs = [2.**(-len(x)) for x in counts]
            near(sum(probs), 1)
            h = entropy(probs)
            near(h, fsum(len(x)*k/2**n for x, k in counts.items()))
            near(h+fsum(k/2**n*log2(k) for k in counts.values()), n)
            if mode == 'A':
                near(h, isqrt(n))
            else:
                m = n//2
                c = comb(2*m, m)/4**m
                near(h, (4*m+n%2)*c)
                live = [x for x in counts if len(x) == n and x[-1][1]+2*x[-1][2]-1 != 0]
                assert len(live) == 2**n*c
    print('Local board event records, Born weights, full-source ties and live path counts through tick 14 checked.')


def first_return():
    # Exact ratio recurrence evaluated in floating point at large horizons.
    c = 1.0
    moment = 0.
    for n in range(1, 1000001):
        moment += (n**.75-(n-1)**.75)*c
        if n % 2 == 0:
            c *= (n-1)/n
        if n in [100, 10000, 1000000]:
            print(f'n={n:7d}: live bits={n+log2(c):.6f}, mean bits={2*n*c:.6f}, '
                  f'E[min(T,n)^.75]/n^.25={moment/n**.25:.6f}')
        if n % 1000 == 0:
            # s_t <= 1/sqrt(t+1) implies this elementary upper estimate.
            assert moment <= 1+3*n**.25
    assert abs(c*sqrt(n)-sqrt(2/pi)) < 1e-6


def energy_counts():
    # Exactly count Fock states of one species with positive integer mode
    # indices and energy ||l||_1. Group the identical-energy modes.
    budget = 120
    for d in (1, 2, 3):
        ways = [1]+[0]*budget
        for q in range(d, budget+1):
            g = comb(q-1, d-1)
            # s quanta spread across g independent boson modes.
            multiplicity = [comb(g+s-1, s) for s in range(budget//q+1)]
            ways = [sum(ways[e-q*s]*multiplicity[s] for s in range(e//q+1))
                    for e in range(budget+1)]
        for x in range(1, budget+1):
            upper_zeta = 1+1/d  # integral test
            y = (d*upper_zeta/x)**(1/(d+1))
            logbound = y*x + upper_zeta/y**d
            bits = log2(sum(ways[:x+1]))
            assert bits <= logbound/log(2)
        print(f'd={d}, mode budget {budget}: exact log2 count {bits:.5f}, upper bound {logbound/log(2):.5f}')
    print('360 mode-count inequalities checked.')


if __name__ == '__main__':
    rings_and_traps()
    records()
    first_return()
    energy_counts()
    print('All checks passed.')
