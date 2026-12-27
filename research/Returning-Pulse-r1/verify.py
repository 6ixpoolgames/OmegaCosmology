"""Checks for research note 17. Standard library. Time n means after n updates."""
from fractions import Fraction
from math import isclose, log2


MODES = ('I0', 'I1', 'O0', 'O1', 'W1', 'W2', 'P0', 'P1', 'Z0', 'Z1',
         'U0', 'U1', 'V0', 'V1')
HUB = ('D', 'F0', 'F1', 'A')
SPEED = {q: {'I': -3, 'O': 3}.get(q[0], 0) for q in MODES}
PROGRAMS = ('01', '00', '11', '10', 'bypass')


def charge(h, q):
    return int(h != 'D') + int(q[0] not in ('P', 'Z'))


def permutation(program):
    # One incoming signal and a relay. First specify the columns that are used.
    table = {('D', 'W2'): ('D', 'W1'), ('D', 'W1'): ('D', 'O1')}
    for i, c in enumerate('01'):
        out = 'O0' if i == 0 else 'W2'
        if program == 'bypass':
            table['D', 'I'+c] = ('D', 'U'+c)
            table['D', 'U'+c] = ('D', 'V'+c)
            table['D', 'V'+c] = ('D', out)
        else:
            table['D', 'I'+c] = ('F'+c, 'P'+c)
            table['F'+c, 'P'+c] = (('A', 'Z'+c) if program[i] == c else ('D', 'I'+c))
            table['A', 'Z'+c] = ('D', out)
    assert len(table) == len(set(table.values()))
    # Each open path in the partial injection becomes a cycle.
    for start in set(table) - set(table.values()):
        end = start
        while end in table:
            end = table[end]
        table[end] = start
    space = {(h, q) for h in HUB for q in MODES}
    for z in space:
        table.setdefault(z, z)
    assert set(table) == set(table.values()) == space
    assert all(charge(*i) == charge(*o) for i, o in table.items())
    return table


def mirror_columns(q):
    if q[0] in ('I', 'O'):
        opposite = 'I' if q[0] == 'O' else 'O'
        return ((opposite+'0', 1), (opposite+'1', -1 if q[1] == '1' else 1))
    return ((q, 1),)


def check_mirror():
    # All coefficients in a column have the same magnitude, 1/sqrt(length).
    for a in MODES:
        x = dict(mirror_columns(a))
        assert all(charge('D', a) == charge('D', y) for y in x)
        for b in MODES:
            y = dict(mirror_columns(b))
            inner = sum(v*y.get(k, 0) for k, v in x.items())
            assert inner == (len(x) if a == b else 0)


def prediction(n):
    m = (n+2)//3
    k = m.bit_length()-1
    return m+1, k+Fraction(m-2**k+1, 2**k)


def run(prog, ticks):
    # Configurations contain all varying physical states. The relay is at
    # x=0, the mirror at x=t. The integer w and sign are audit metadata:
    # w is binary 1 followed by the path, amplitude sign*2^(-depth/2).
    # Neither w nor sign enters the physical transition rule.
    table = permutation(prog)
    state = {(0, 'D', 'I0'): (2, 1), (0, 'D', 'I1'): (3, 1)}
    splits = repairs = 0
    for t in range(ticks):
        after = {}
        for (x, h, mode), (w, sign) in state.items():
            if x == 0:
                if mode[0] == 'I':
                    assert t == 4*((w//2)-1) and mode[1] == str(w % 2)
                nh, out = table[h, mode]
                options = ((out, 1),)
                if nh == 'A':
                    repairs += 1
            elif x == t:
                assert mode[0] == 'O' and t == 3*(w-1)
                nh = h
                options = mirror_columns(mode)
                splits += 1
            else:
                nh = h
                options = ((mode, 1),)
            for out, phase in options:
                key = (x+SPEED[out], nh, out)
                # If a collision occurred between distinct paths, we could
                # no longer infer probabilities by summing path weights.
                assert key not in after, (prog, t, key)
                assert charge(nh, out) == 1
                nw = 2*w+int(out[1]) if len(options) == 2 else w
                after[key] = (nw, sign*phase)
        state = after
        n = t+1
        max_depth = max(w.bit_length()-1 for w, _ in state.values())
        total = bits = 0
        for w, sign in state.values():
            depth = w.bit_length()-1
            unit = 2**(max_depth-depth)
            total += unit*sign**2
            bits += depth*unit
        assert total == 2**max_depth
        breadth = Fraction(bits, total)
        if prog in ('01', 'bypass'):
            count, expected = prediction(n)
            assert len(state) == count and expected == breadth
            assert {w for w, _ in state.values()} == set(range(count, 2*count))
            if prog == 'bypass':
                assert all(h == 'D' for _, h, _ in state)
            if prog == '01' and n in (1, 4, 7, 19, 100, 1000, ticks):
                print(f'Tick {n}: {count} records, H={float(breadth):.9f} bits, L={2**float(breadth):.6f}')
        elif prog in ('00', '11'):
            assert breadth == 2-Fraction(1, 2**splits)
        else:
            assert breadth == 1
    print(f'{prog}: {ticks} updates, {splits} mirror splits, {repairs} repair transitions, '
          f'final H={float(breadth):.9f}')
    return {w: s for w, s in state.values()}


def check_scripts():
    # Every length-j fixed response script has exactly one matching word.
    # Check all pairs through j=9 and the literal elapsed time to failure.
    clamp = (permutation('00'), permutation('11'))
    for j in range(1, 10):
        for script in range(2**j):
            surviving = 0
            for word in range(2**j):
                for i in range(j):
                    setting = (script >> i) & 1
                    label = str((word >> i) & 1)
                    contact = clamp[setting]['F'+label, 'P'+label]
                    if contact[0] != 'A':
                        break
                else:
                    surviving += 1
            assert surviving == 1
    for fixed in (0, 1):
        expected = Fraction()
        for j in range(30):
            s = (1+fixed)*2**j-fixed
            failure_tick = 4*(s-1)+2
            contribution = Fraction(failure_tick, 2**(j+1))
            assert contribution >= 1
            expected += contribution
        assert expected >= 30
    print('Fixed scripts through 9 rounds checked. Both constant programs have divergent mean failure time.')


def check_streaming_and_bias():
    for speed in (1, 3):
        # Two layers of swaps on a periodic test lattice. Tokens label
        # the starting lane and site, so each column is checked.
        size = 29
        lanes = {(i, v): (i, v) for i in range(size) for v in (-1, 1)}
        for i in range(size):
            lanes[i, 1], lanes[i, -1] = lanes[i, -1], lanes[i, 1]
        for i in range(size):
            j = (i+speed) % size
            lanes[i, -1], lanes[j, 1] = lanes[j, 1], lanes[i, -1]
        for (pos, sign), src in lanes.items():
            assert src == ((pos-sign*speed) % size, sign)
    for p in (.02, .25, .5, .75, .98):
        h = -p*log2(p)-(1-p)*log2(1-p)
        mass = {2: .5, 3: .5}
        for s in range(2, 4096):
            prior = mass.pop(s)
            a = p if s % 2 == 0 else 1-p
            mass[2*s], mass[2*s+1] = prior*a, prior*(1-a)
            if (s+1) & s == 0:
                depth = (s+1).bit_length()-1
                actual = -sum(q*log2(q) for q in mass.values())
                assert isclose(actual, 1+(depth-1)*h, abs_tol=1e-10)
    print('Shift by paired swaps checked. Five reflector biases checked through 12 full levels.')


def check_atomic_examples():
    # Completed trajectories indexed by j=1,... with p_j=1/(j(j+1)).
    # Resolving the first N and grouping the rest uses N+1 records.
    h = 0.
    for n in range(1, 100001):
        p = 1/(n*(n+1))
        h -= p*log2(p)
        tail = 1/(n+1)
        Hb = h-tail*log2(tail)
        for m in (1, min(10, n), min(100, n)):
            assert Hb <= log2(m+1)+log2(n+1)/(m+1)+1e-12
    records, h = prediction(10**6)
    assert records == 333335
    assert isclose(float(h), 18+71191/262144)
    print(f'At 1,000,000 ticks by formula: {records} records, H={float(h):.9f} bits.')


if __name__ == '__main__':
    check_mirror()
    print('Mirror columns orthonormal. Checking local permutations and conserved charge.')
    paths = {p: run(p, 1536) for p in PROGRAMS}
    assert paths['01'] == paths['bypass']
    check_scripts()
    check_streaming_and_bias()
    check_atomic_examples()
    print('All checks passed.')
