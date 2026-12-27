"""Checks for Omega research note 18. Requires Python 3 and NumPy only."""
from collections import defaultdict
from math import isqrt, log2, sqrt
import numpy as np


def close(x, y, eps=3e-10):
    np.testing.assert_allclose(x, y, atol=eps, rtol=eps)


def boundary(n):
    return n*(n+2)


def logical(m):
    return isqrt(m+1)-1


def clock_step(c):
    """Coordinates are moving marker, head, direction. Relay site is 0."""
    r, x, d = c
    if d == 1:
        if x == r:
            return r+1, x+1, -1
        if x+1 != 0:
            return r, x+1, 1
    elif x == 0:
        if r != 0:
            return r, x, 1
    elif x-1 != r:
        return r, x-1, -1
    return None


def check_clock():
    pred = defaultdict(list)
    for r in range(-3, 70):
        for x in range(-3, 70):
            for d in (-1, 1):
                z = r, x, d
                pred[clock_step(z)].append(z)
    c, prev = (0, 0, 1), None
    for m in range(boundary(64)+1):
        r, x, d = c
        assert pred[c] == ([] if prev is None else [prev])
        assert 0 <= x <= r
        if d == 1 and x == 0:
            assert m == boundary(r) and logical(m) == r
        assert logical(m) == (r if d == 1 else r-1)
        prev, c = c, clock_step(c)
    print('Local clock: unique predecessors including guards, through 64 complete sweeps.')


MODES = ('I0','I1','O0','O1','P0','P1','Z0','Z1','W2','W1')
V = {q: {'I': -3, 'O': 3}.get(q[0], 0) for q in MODES}


def relay():
    p = {('D', 'W2'): ('D', 'W1'), ('D', 'W1'): ('D', 'O1')}
    for b in '01':
        p['D','I'+b] = ('F'+b,'P'+b)
        p['F'+b,'P'+b] = ('A','Z'+b)
        p['A','Z'+b] = ('D','O0' if b=='0' else 'W2')
    for start in set(p)-set(p.values()):
        y = start
        while y in p:
            y = p[y]
        p[y] = start
    assert set(p) == set(p.values())
    return p


TABLE = relay()
BACK = {v: k for k, v in TABLE.items()}


def scatter(c, z, inv):
    r, x, _ = c
    y, b, h, q = z
    if b == 0 and y == x:
        if x == 0:
            h, q = (BACK if inv else TABLE).get((h,q), (h,q))
        elif x == r and q[0] in 'IO':
            u = 'I' if q[0]=='O' else 'O'
            return [((y,b,h,u+'0'), 1/sqrt(2)),
                    ((y,b,h,u+'1'), (-1 if q[1]=='1' else 1)/sqrt(2))]
    return [((y,b,h,q), 1.)]


def swap(c, z):
    r, x, d = c
    y, b, h, q = z
    if d == -1:
        return y, b ^ (y==x), h, q
    if b==0 and y==x:
        return x+V[q], 1, h, q
    if b==1 and y==x+V[q]:
        return x, 0, h, q
    return z


def apply(c, state, inv=False):
    result = defaultdict(float)
    for z, a in state.items():
        pre = swap(c, z) if inv else z
        images = scatter(c, pre, inv) if c[2]==1 else [(pre, 1.)]
        for key, amp in images:
            if not inv:
                key = swap(c, key)
            _, _, h, q = key
            assert int(h!='D') + int(q[0] not in 'PZ') == 1
            result[key] += a*amp
    return {k: v for k, v in result.items() if abs(v)>1e-14}


def check_sweeps():
    state = {(0,0,'D','I0'):1/sqrt(2), (0,0,'D','I1'):1/sqrt(2)}
    c = (0,0,1)
    for m in range(boundary(80)+1):
        r, x, d = c
        if d==1 and x==0 and r:
            assert all(b==0 and 0<=y<=r for y,b,_,_ in state)
            splits = (r+2)//3
            k = splits.bit_length()-1
            h = sum(-a*a*log2(a*a) for a in state.values())
            assert len(state)==splits+1
            close(h,k+(splits-2**k+1)/2**k)
        forward = apply(c,state)
        restored = apply(c, forward, True)
        assert set(state)==set(restored)
        assert max(abs(a-restored[k]) for k,a in state.items()) < 2e-13
        state, c = forward, clock_step(c)
    print('80 logical ticks: every local gate and adjoint, charge, routing and note 17 breadth verified.')


def dst(a):
    # Normalised type-I discrete sine transform, also for complex coefficients.
    x = np.concatenate(([0], a, [0], -a[::-1]))
    return 1j*np.fft.fft(x)[1:len(a)+1]/sqrt(2*(len(a)+1))


def clock_amplitudes(L,t,g):
    # J = hbar = 1. Omit the constant energy phase in each sector.
    k = np.pi*np.arange(1,L+1)/(L+1)
    c, v = np.cos(k), sqrt(2/(L+1))*np.sin(k)
    cold = dst(v*np.exp(2j*c*t))
    om = np.sqrt(c*c+g*g)
    a = v*np.exp(1j*c*t)
    run = dst(a*(np.cos(om*t)+1j*c*np.sin(om*t)/om))
    jam = dst(-1j*a*g*np.sin(om*t)/om)
    return cold, run, jam


def check_spectrum():
    for L in (9, 24, 41):
        line = np.diag(-np.ones(L-1),1)
        line += line.T.copy()
        for g in (.17,1.,2.):
            hot = np.block([[line,g*np.eye(L)],[g*np.eye(L),np.zeros_like(line)]])
            for t in (0., .3, 3.5, 14.):
                cold, run, jam = clock_amplitudes(L,t,g)
                for mat, vec in ((line,cold),(hot,np.concatenate((run,jam)))):
                    e, u = np.linalg.eigh(mat)
                    close(vec,u @ (np.exp(-1j*t*e)*u[0]))
    print('72 direct finite Hamiltonian evolutions agree with the sine transform.')


def statistics(L,t,g=1.):
    cold, run, jam = clock_amplitudes(L,t,g)
    a = abs(cold)**2
    b = abs(run)**2+abs(jam)**2
    close([a.sum(),b.sum()],[1.,1.])
    m = np.arange(L)
    n = np.floor(np.sqrt(m+1)).astype(int)-1
    u = (n+2)//3
    k = np.floor(np.log2(np.maximum(1,u)))
    bits = k+(u-2**k+1)/2**k
    assert bits[0] == 0
    # r=3 requires tick n=19 i.e. cursor m=399
    return np.array([a[399:].sum(), b[399:].sum(), np.sum(a*bits),
                     np.sum(b*bits), np.sum(abs(jam)**2)])


def check_heat():
    print('Jt     P(3 bits cold)   P(3 bits hot)     bits cold       bits hot     P(jam | hot)')
    for t in (64,256,1024,4096,16384,65536):
        L = 4*t-1
        s = statistics(L,t)
        close(s,statistics(2*L+1,t),eps=1e-8)
        print(f'{t:5}', ' '.join(f'{x:15.9f}' for x in s))
    # Cesaro mean conditional jam occupancy for g=J=1
    k = np.pi*np.arange(1,4096)/4096
    avg = np.sum(np.sin(k)**2/(1+np.cos(k)**2))/4096
    close(avg,sqrt(2)-1)
    print('Long-run jam fraction in the hot sector:', round(avg,9))


def check_flag():
    # Exact correlated error and reversible correction, with a noncommuting logical gate.
    x = np.array([[0.,1.],[1.,0.]])
    i = np.eye(2)
    up = np.array([[0.,0.],[1.,0.]])
    one = up @ up.T
    W = np.kron(i,i-one)+np.kron(x,one)
    K = np.array([[.2,.6],[.6,-.7]])
    delta = 1.4
    full = W @ (np.kron(K,i)+delta*np.kron(i,one)) @ W.T
    error = np.kron(x,up)
    close(full@error-error@full,delta*error)
    close(W.T@error@W,np.kron(i,up))
    bare = np.kron(x,i)
    close(W.T@bare@W,bare)
    print('Thermal flag: transition energy, protected control and unflagged leakage checked.')


def check_readout_and_tails():
    # Coherent clock motion versus an intervening clock-position measurement.
    L = 31
    hop = np.diag(-np.ones(L-1),1)
    e,u = np.linalg.eigh(hop+hop.T)
    t = .001
    half = (u*np.exp(-.5j*t*e))@u.T
    moved = np.sum(abs((half@half)[1:,0])**2)
    measured = np.sum((abs(half)**2@abs(half[:,0])**2)[1:])
    close([moved/t**2, measured/t**2],[1.,.5],1e-6)
    # Check the tail entropy argument for orthogonal position records.
    for n in (16, 64, 1024, 4096):
        x = np.arange(n,dtype=float)
        p = 1/((1+x)*(2+x))
        p[-1] += 1/(n+1)
        close(p.sum(),1.)
        h = -p@np.log2(p)
        lam = 1/(n+1)
        z = 1/np.tanh(lam/2)
        for k in (1,5,12):
            q = sum(p[k:])
            assert h <= log2(k+1)+lam*(x@p)/np.log(2)+q*log2(z)
    print('Intervening clock measurement and 12 displacement/entropy bounds checked.')


if __name__ == '__main__':
    check_clock()
    check_sweeps()
    check_spectrum()
    check_heat()
    check_flag()
    check_readout_and_tails()
    print('All checks passed.')
