"""Research note 36. Python 3.10+ with NumPy. No external inputs."""
from itertools import product
from math import log2, sqrt
import numpy as np


def entropy(p):
    p = np.asarray(p, dtype=float).ravel()
    assert np.min(p) > -1e-11 and abs(p.sum() - 1) < 1e-10
    p = p[p > 1e-14]
    return -float(p @ np.log2(p))


def h(t):
    return entropy([t, 1 - t])


def check_priorities():
    # Two missions. S determines which route reaches mission 0.
    # A disturbance may exchange the routes for a second delivery.
    for g, s, disturbance in product((0, 1), repeat=3):
        states = (s, s ^ disturbance)
        chosen = [u ^ g for u in states]
        assert all((a ^ u) == g for a, u in zip(chosen, states))
        assert chosen[0] ^ chosen[1] == disturbance
        assert all(a != (u ^ (1-g)) for a, u in zip(chosen, states))
    # Explicit command tables for all allowed sets on the two rails.
    choices = ((0,), (1,), (0, 1))
    cases = list(product(choices, repeat=2))
    assert len(cases) == 9
    assert max(sum(map(len, t)) for t in cases if (0,) in t) == 3
    assert max(sum(map(len, t)) for t in cases if (0,) in t and (1,) in t) == 2
    print('Eight priority and route tests. Nine possible two-message support tables.')
    print('Maximum pair counts: unrestricted 4, retain veto 3, dictate either end 2.')
    print('Recorded rail. Capacity gap %.10f. Gap for 75%% alignment %.10f.' %
          (2-log2(3), 1+h(.25)-log2(3)))
    # Counts for a binary prefix tree allowing different tables at every past.
    all_words = veto_words = 1
    for n in range(1, 11):
        all_words *= 4
        veto_words = max(veto_words*sum(map(len, t)) for t in cases if (0,) in t)
        assert all_words == 4**n and veto_words == 3**n


def block_checks():
    for d, k in ((2, 2), (3, 2), (3, 3), (4, 3), (4, 4)):
        sets = list(range(1, 2**k))
        maxima = [0]*(min(k, d)+1)
        for table in product(sets, repeat=d):
            forced = len({s for s in table if s.bit_count() == 1})
            w = sum(s.bit_count() for s in table)
            for j in range(forced+1):
                maxima[j] = max(maxima[j], w)
        assert maxima == [d*k-j*(k-1) for j in range(len(maxima))]
    print('Exhaustive block tables through four messages and four ends checked.')
    print('Cells    fresh veto    one block veto    all orders    all orders with one spare bit')
    for n in (1, 2, 4, 8, 16):
        k = d = 2**n
        print('%5d  %12.8f    %14.10f    %10d   %12.8f' %
              (n, n*log2(4/3), log2(d*k/(d*k-k+1)), n, log2(2*k/(k+1))))


I = np.eye(2)
Xbasis = np.array([[1, 1], [1, -1]])/sqrt(2)


def read_law(amplitudes, r):
    # Rows are the message rail and columns the end. The detector reads
    # the message in Z or X. The end is read in the same basis in both cases.
    return (r*entropy(abs(amplitudes)**2) +
            (1-r)*entropy(abs(Xbasis @ amplitudes)**2))


def marked_law(amplitudes):
    # Copy M in its control basis to a blank, always read the original in X.
    marked = np.einsum('im,mg,wm->igw', Xbasis, amplitudes, I)
    return entropy(abs(marked)**2)


def controlled_rotation(u):
    # M=0 freezes the blank. M=1 is locally writable.
    alpha = sqrt((1-u)/2)
    beta = sqrt((1+u)/2)
    a, b = alpha/beta, sqrt(u)/beta
    U = np.eye(4)
    U[2:, 2:] = [[a, -b], [b, a]]
    assert np.max(abs(U.T @ U-np.eye(4))) < 1e-13
    psi = U @ np.array([alpha, 0, 1j*beta, 0])
    assert np.allclose(psi, [alpha, 0, 1j*alpha, 1j*sqrt(u)])
    assert np.allclose(U @ [1, 0, 0, 0], [1, 0, 0, 0])
    return psi.reshape((2, 2))


def quantum():
    # Centre can dictate both values. Blank standard, controlled NOT.
    cx = np.eye(4)[[0,1,3,2]]
    assert np.allclose(cx @ [1,0,0,0], [1,0,0,0])
    assert np.allclose(cx @ [0,0,1,0], [0,0,0,1])
    bell = (cx @ np.array([1,0,1,0])/sqrt(2)).reshape((2,2))
    print('Read weight r   veto capacity   gap to 2   gap for 75% alignment   both ends dictated')
    for i in range(101):
        r = i/100
        u = 1/(1+2**r)
        cap = 1+log2(1+2**(-r))
        assert abs(read_law(bell,r)-(2-r)) < 1.e-12
        for state in (bell, controlled_rotation(u)):
            assert abs(marked_law(state)-1-entropy(abs(state)**2)) < 1.e-12
        assert abs(read_law(controlled_rotation(u),r) - cap) < 1e-12
        for p in (.25, .5, .75):
            v = np.outer([1, 1j], [sqrt(1-p), sqrt(p)])/sqrt(2)
            assert abs(read_law(v,r)-1-h(p)) < 1e-12
        if i in (0, 10, 25, 50, 75, 100):
            print('%13.2f   %.10f   %.9f   %+.9f                %.5f' %
                  (r, cap, 2-cap, 1+h(.25)-cap, read_law(bell,r)))
    rng = np.random.default_rng(20261214)
    for _ in range(2000):
        psi = rng.normal(size=4)+1j*rng.normal(size=4)
        psi[1] = 0
        psi = psi.reshape((2,2))/np.linalg.norm(psi)
        r = rng.random()
        assert read_law(psi,r) <= 1+log2(1+2**(-r))+1.e-11
    print('101 detector mixtures, explicit rotations and 2000 random complex veto states checked.')
    # Always grant in the ordinary run. Test the veto by changing only the input.
    psi = np.array([[0.,0.],[1.,1.]])/sqrt(2)
    assert abs(read_law(psi,0)-2)<1.e-12
    print('Always-grant coherent bypass with full two-bit output verified.')
    print('Full central control, no local writing: all four final records equiprobable in X.')
    print('External control-basis copy plus X readout: one further bit on marked cells checked.')


if __name__ == '__main__':
    check_priorities()
    block_checks()
    quantum()
    print('All checks passed.')
