"""Finite checks for Omega Cosmology research note 15. Standard library, Python 3."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, fsum, isclose, isqrt, log2, pi, sqrt


def equal(a, b):
    assert isclose(a, b, abs_tol=2e-11, rel_tol=2e-11), (a, b)


def entropy(law):
    return fsum(-float(p) * log2(p) for p in law if p)


def assemble(n, feedback, d):
    # Count completed histories at each probability. Inactive stretches can
    # be grouped since they have a known number of equiprobable continuations.
    masses = defaultdict(int)
    living = defaultdict(Q)

    def follow(table, left, p):
        if not left:
            masses[p] += 1
            living[table] += p
            return
        for x in (0, 1):
            if table[x if feedback else 0] == x:
                follow(table, left-1, p/2)
            else:
                tails = 2**(d*(left-1))
                masses[p/(2*tails)] += tails

    for table in product((0, 1), repeat=2):
        follow(table, n, Q(1, 4))
    assert sum(p*k for p, k in masses.items()) == 1
    h = fsum(-float(p*k)*log2(p) for p, k in masses.items())
    return h, sum(living.values()), living[0, 1]


def check_assembly():
    for n in range(1, 11):
        for d in (0, 1, 2):
            ha, pa, identity = assemble(n, True, d)
            hb, pb, _ = assemble(n, False, d)
            assert pa == (1+Q(2, 2**n))/4 and pb == Q(1, 2**n)
            assert identity/pa == 1/(1+Q(2, 2**n))
            equal(ha-hb, (1-d)*(n/4-3/4+2**-n))
            if d == 1:
                equal(ha, 2+n)
            if n == 10:
                print(f'Assembly at tick 10, d={d}: P(A live)={pa}, P(B live)={pb}, '
                      f'P(match | A live)={identity/pa}, gap={ha-hb:.9f} bits')


def check_replay():
    # Adding a neutral stimulus compatible with either response permits
    # different histories to share a successful script.
    law = [Q(1, 4), Q(1, 2), Q(1, 4)]
    for n in range(1, 9):
        script_pass = defaultdict(Q)
        response_mass = defaultdict(Q)
        truncated = defaultdict(Q)
        full = []
        for x in product(range(3), repeat=n):
            prob = Q(1)
            for z in x:
                prob *= law[z]
            full.append(prob)
            for u in product(*[(0, 1) if z == 2 else (z,) for z in x]):
                script_pass[u] += prob
            u = tuple(0 if z == 2 else z for z in x)
            response_mass[u] += prob
            y = x[:x.index(2)+1] if 2 in x else x
            truncated[y] += prob
        assert sum(full) == sum(truncated.values()) == sum(response_mass.values()) == 1
        b = max(script_pass.values())
        assert b == Q(3, 4)**n
        assert all(p <= script_pass[u] <= b for u, p in response_mass.items())
        h = entropy(full)
        assert h >= -log2(b)
        hy = entropy(truncated.values())
        equal(hy, 1.5*sum(.75**k for k in range(n)))
        equal(h, 1.5*n)
        if n >= 3:
            # Seven stopped histories by tick 3 have combined mass 1-(3/4)^3.
            chosen = [p for y, p in truncated.items() if len(y) <= 3 and y[-1] == 2]
            assert len(chosen) == 7 and sum(chosen) == 1-Q(3, 4)**3
            assert h-hy >= -sum(chosen)*log2(b)-log2(8)
    print('Replay and stopping checked by enumeration through 8 ternary stimuli and 256 scripts.')


def check_markov():
    # The initial law puts p on a repeated circuit, the remainder on an
    # inert state. Each active round draws a bit, records the response
    # then deterministically returns to the branching row via a delay.
    cases = 0
    for delay, q, p in product(range(7), (Q(1, 7), Q(1, 2), Q(3, 4)), (Q(1, 5), Q(1))):
        rows = {'off': {'off': Q(1)}, 'start': {'L': q, 'R': 1-q}}
        for side in ('L', 'R'):
            rows[side] = {delay if delay else 'start': Q(1)}
        for i in range(1, delay+1):
            rows[i] = {i-1 if i>1 else 'start': Q(1)}
        mass = {'start': p, 'off': 1-p}
        h0 = h = entropy(mass.values())
        hr = entropy(rows['start'].values())
        for n in range(1, 101):
            dest = defaultdict(Q)
            for state, weight in mass.items():
                h += float(weight)*entropy(rows[state].values())
                for nxt, prob in rows[state].items():
                    dest[nxt] += weight*prob
            mass = dest
            assert sum(mass.values()) == 1
            equal(h, h0 + float(p)*hr*(1+(n-1)//(delay+2)))
            assert h + 1e-10 >= float(p)*hr*(n//len(rows))
        cases += 1
    print(f'Finite-chain bound checked for {cases} chains through 100 transitions.')


def check_return():
    # Integer propagation with paths removed at their first return.
    paths = {0: 1}
    h = Q(0)
    for n in range(1, 301):
        h += Q(sum(paths.values()), 2**(n-1))
        dest = defaultdict(int)
        for pos, count in paths.items():
            for nxt in (pos-1, pos+1):
                if nxt:
                    dest[nxt] += count
        paths = dest
        m = n//2
        c = Q(comb(2*m, m), 4**m)
        assert Q(sum(paths.values()), 2**n) == c
        assert h == (4*m+n%2)*c
    print('First-return tail and accumulated breadth exact through tick 300.')
    c = 1.0
    for m in range(1, 500001):
        c *= (2*m-1)/(2*m)
        n = 2*m
        if n in (100, 10000, 1000000):
            a = int(sqrt(n))
            b = 4*m*c
            print(f'n={n:>7}: B survival {c:.9f}, A {a} bits, B {b:.6f} bits')
            assert b > a
    assert abs(b/a - sqrt(8/pi)) < 1e-6


def check_checkpoints():
    # A has one draw at each square. The checkpoint law pays for closure
    # by using that tick's own draw. Work in units of 2^-8 bits.
    slots = {4**(j+1): j for j in range(1, 9)}
    live, h, j = 256, 0, 0
    for n in range(1, 4**10):
        h += live
        if n in slots:
            live //= 2
            j = slots[n]
        if j:
            assert h - 256*isqrt(n) >= 256 * 2**(j-1)
    # A second A alternates long quiet intervals with full-rate bursts.
    # B leads along the checkpoints, A leads at the ends of late bursts.
    a, b, last = 0, Q(0), 0
    for j in range(1, 21):
        n = max(4**j, 2**j*(a+1))
        assert n > 2*last
        b += Q(n-last, 2**(j-1))
        assert b-a >= 2**j
        a += n
        if j >= 3:
            assert a > b+Q(n, 2**j)
        last = n
    print('Permanent checkpoint lead through 1,048,575 ticks and 20 alternating bursts checked.')


if __name__ == '__main__':
    check_assembly()
    check_replay()
    check_markov()
    check_return()
    check_checkpoints()
    print('All checks passed.')
