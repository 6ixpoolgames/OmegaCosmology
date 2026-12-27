"""Finite checks for Omega research note 19. Python 3 with NumPy."""
from math import log2, sqrt
from fractions import Fraction as Q
from collections import Counter
import numpy as np


def near(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-11, atol=1e-12)


def records():
    eye = np.eye(2)
    z = np.diag([1.,-1.])
    x = np.array([[0.,1.],[1.,0.]])
    v = np.eye(4)[:,[0,3]]
    idle = np.eye(4)[:,[0,2]]
    for isometry in (v, idle):
        near(isometry.T@isometry,eye)
    # Compute the entire two output effect spans from the four matrix units.
    def pull(V, op, a):
        return V.T@(np.kron(op, eye) if a else np.kron(eye,op))@V
    for side in (0,1):
        for m in np.eye(4).reshape((4,2,2)):
            near(pull(v,m,side), np.diag(np.diag(m)))
            near(pull(idle,m,side), m if side else m[0,0]*eye)
        near(pull(v,z,side),z)
        near(pull(v,x,side),np.zeros((2,2)))
    plus = np.array([1.,1.])/sqrt(2)
    cp = v@plus
    near(cp@np.kron(x,x)@cp,1.)
    near(cp@np.kron(z,z)@cp,1.)
    print('All matrix units: both outputs see the diagonal, a lone idle wire has no shared bit.')
    povm = {(a,b):(eye+(a*z+b*x)/sqrt(2))/4 for a in (1,-1) for b in (1,-1)}
    near(sum(povm.values()),eye)
    assert min(np.linalg.eigvalsh(op).min() for op in povm.values()) > -1e-13
    eps = (1-1/sqrt(2))/2
    for k, observable in enumerate((z,x)):
        marginal = sum(op for t,op in povm.items() if t[k]==1)
        near(np.linalg.norm(marginal-(eye+observable)/2,2),eps)
    print('Joint qubit readout attains worst-case probability error',round(eps,9))
    # Copy and undo. Compare final + outcome with and without the distinction.
    u = np.eye(4)[:,[0,1,3,2]]
    psi = np.kron(plus,[1.,0.])
    yes = np.kron(np.outer(plus,plus),eye)
    proj = np.kron((eye+z)/2,eye)
    paths = [yes@u@q@u@psi for q in (proj,np.eye(4)-proj)]
    p = np.linalg.norm(sum(paths))**2
    measured = sum(w@w for w in paths)
    near([p,measured,paths[0]@paths[1]], [1.,.5,.25])
    print('Erasure control: final + probability',round(p,6),'vs',round(measured,6))
    # The unchanged pulse is at site 3 on tick three exactly for input 0.
    # Pull this position effect back through each permitted relay setting.
    h = np.array([[1,1],[1,-1]])/sqrt(2)
    y = np.array([[0,-1j],[1j,0]])
    effects=[eye]
    for gate, axis in [(eye,z),(h,x),(h@np.diag([1,-1j]),y)]:
        near(gate.conj().T@gate,eye)
        e = gate.conj().T@np.diag([1,0])@gate
        near(2*e-eye,axis)
        effects.append(e)
    assert np.linalg.matrix_rank(np.array(effects).reshape(4,4))==4
    minus = z@plus
    near([[a@e@a for a in (plus,minus)] for e in effects[1:]],[[.5,.5],[1,0],[.5,.5]])
    print('One position question, three relay settings: full Hermitian span on the input qubit.')


def entropy(m):
    if m == 0:
        return Q()
    k = m.bit_length()-1
    return k+Q(m-2**k+1,2**k)


def tree():
    # Generate histories by actual encounter times. Each hypothesis carries a
    # string of input labels observed at the receiver, not mirror outcomes.
    leaves = {1: Q(1)}
    for s in range(1,257):
        weight = leaves.pop(s)
        for b in (0,1):
            t = 4*(s-1)
            flight = t+2+2*b
            next_t = 2*flight
            index = 1+next_t//4
            assert index == 2*s+b and index not in leaves
            leaves[index] = weight/2
        assert set(leaves)==set(range(s+1,2*s+2))
        near(sum(-float(p)*log2(p) for p in leaves.values()),float(entropy(s)))
    # Exact common dyadic denominator through the declared range.
    maximum, arg, N = 0, 0, 1_000_000
    scale = 2**N.bit_length()
    native = shared = 0
    for n in range(1,N+1):
        m,r = (n+2)//3,(n+3)//4
        if n%3==1:
            native += scale >> (m.bit_length()-1)
        if n%4==1:
            shared += scale >> (r.bit_length()-1)
        diff = native-shared
        assert 0 <= 2*diff <= scale
        if diff>maximum:
            maximum,arg=diff,n
        if n in (1,4,7,19,100,1000,N):
            assert Q(native,scale)==entropy(m) and Q(shared,scale)==entropy(r)
            print(f'n={n:7d}   full={native/scale:.9f}   receipts={shared/scale:.9f}   gap={diff/scale:.9f}')
    assert maximum*2==scale and arg==4
    print('Exact gap checked at every tick through 1,000,000. First maximum at tick 4.')


def positions(bypass, ticks=512):
    # Direct propagation on the occupied columns of note 17. For the working
    # programme the hub state is fixed by the pulse mode (P_b -> F_b, Z_b -> A,
    # otherwise D). The bypass hub is always D. Path sign need not be stored
    # because disjoint basis supports are checked at every step.
    park, ready = ('U','V') if bypass else ('P','Z')
    def scatter(x, q, t):
        if x == 0:
            if q[0]=='I':
                return [park+q[1]]
            if q[0]==park:
                return [ready+q[1]]
            return [{ready+'0':'O0',ready+'1':'W2','W2':'W1','W1':'O1'}[q]]
        if x == t:
            assert q[0]=='O'
            return ['I0','I1']
        return [q]
    def bits(law):
        return sum(-float(p)*log2(p) for p in law.values())
    old = {(0,'I0'):(Q(1,2),0),(0,'I1'):(Q(1,2),0)}
    max_same = max_raw = 0
    for t in range(ticks):
        nxt, hist, snapshot = {}, Counter(), Counter()
        raw = Counter(x for x,q in old)
        for (x,q),(p,past) in sorted(old.items()):
            outs = scatter(x,q,t)
            destinations = {x+{'I':-3,'O':3}.get(r[0],0) for r in outs}
            assert len(destinations)==1
            y = destinations.pop()
            # One physical cursor gate per source site on the outward sweep.
            # Old data live in bank 0. Moved data live in bank 1.
            raw[x] -= 1
            raw[y] += 1
            for r in outs:
                assert (y,r) not in nxt
                code = 2*past + (y==0)
                nxt[y,r] = (p/len(outs),code)
                hist[code] += p/len(outs)
                snapshot[y] += p/len(outs)
            max_raw = max(max_raw,raw[y])
        old = nxt
        n = t+1
        max_same = max(max_same,max(Counter(x for x,q in old).values()))
        assert max_same<=3 and max_raw<=9 and sum(hist.values())==1
        h = entropy((n+2)//3)
        near(bits(hist),float(entropy((n+1)//4)))
        assert -1e-10<=float(h)-bits(hist)<=1+1e-10
        assert -1e-10<=float(h)-bits(snapshot)<=log2(3)+1e-10
        if not bypass:
            assert sum(p for (_,q),(p,_) in old.items() if q[0]=='P') == (
                Q(1,2**(((n+3)//4).bit_length()-1)) if n%4==1 else Q(0))
    print(('Bypass' if bypass else 'Relay')+f': {ticks} ticks, position history and snapshot bounds pass. '
          f'Maximum multiplicities at boundaries / during sweep: {max_same} / {max_raw}.')


if __name__ == '__main__':
    records()
    tree()
    positions(False)
    positions(True)
    print('All checks passed.')
