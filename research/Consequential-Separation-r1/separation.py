"""Finite record geometry for Omega research note 21. Python 3 and NumPy.

Each bit in a mask designates one tensor factor, in array-axis order.
State vectors are normalised. A process can be supplied as a normalised
Choi vector with an extra, protected input reference. Exponential in n.
Thresholds on floating-point matrices are diagnostic, not proofs of equality.
"""
from math import acos, pi
import numpy as np


def adj(a):
    return a.conj().T


def amplitude(v, dims, left):
    order = [i for i in range(len(dims)) if (left >> i) & 1]
    other = [i for i in range(len(dims)) if not ((left >> i) & 1)]
    shape = int(np.prod([dims[i] for i in order],dtype=int))
    return np.asarray(v).reshape(dims).transpose(order+other).reshape(shape,-1)


def local_overlap(x,y,dims,s):
    """Highest absolute overlap after a unitary on s and an attaining unitary."""
    a,b = (amplitude(u,dims,s) for u in (x,y))
    l,sv,r = np.linalg.svd(a @ adj(b))
    return float(np.clip(sum(sv),0,1)), adj(r) @ adj(l)


def minimal(sets):
    out=[]
    for t in sorted(sets,key=lambda u:(u.bit_count(),u)):
        if not any(s&t==s for s in out):
            out.append(t)
    return tuple(out)


def blocker(family,n):
    """All minimal sets meeting every member. Empty cases included."""
    return minimal(s for s in range(1<<n) if all(s&t for t in family))


def visibility_table(x,y,dims):
    for u in (x,y):
        if np.size(u)!=np.prod(dims) or abs(np.linalg.norm(u)-1)>1e-10:
            raise ValueError('Supply two unit vectors matching the declared factors')
    return [local_overlap(x,y,dims,s)[0] for s in range(1<<len(dims))]


def geometry(visibility,n,minimum=1.,tol=1.e-11):
    """Compare exact or approximate alignment to the family of witnesses.

    minimum is the required root fidelity, in [0,1]. Witnesses can include
    protected tensor factors even if no controller can ever reach them.
    """
    if not 0<=minimum<=1 or len(visibility)!=1<<n:
        raise ValueError('Invalid threshold or table size')
    all_bits=(1<<n)-1
    reveals=minimal(t for t in range(1<<n) if visibility[all_bits^t]+tol<minimum)
    aligns=minimal(s for s,v in enumerate(visibility) if v+tol>=minimum)
    return reveals,aligns


def cheapest(family,prices,parallel=False):
    """Use infinity for protected systems. A parallel price is a reach time."""
    if any(x<0 for x in prices):
        raise ValueError('Nonnegative prices required')
    def cost(s):
        bills=[p for j,p in enumerate(prices) if s>>j & 1]
        return max(bills,default=0) if parallel else sum(bills)
    return min(((cost(s),s) for s in family),default=(float('inf'),None))


def frontier(visibility,prices):
    """Pairs of additive cost and residual Bures angle in radians."""
    best=float('inf')
    for bill,v in sorted((cheapest([s],prices)[0],-z) for s,z in enumerate(visibility)):
        if np.isinf(bill):
            continue
        angle=acos(min(1,max(0,-v)))
        if angle<best-1.e-12:
            yield bill, angle
            best=angle


def parallel_duration(visibility, arrivals, horizon):
    """Integrate the remaining angle exactly over a finite arrival schedule.

    Time zero is allowed. Use infinity for a permanently protected site.
    Gates on the whole acquired support are assumed available together.
    """
    if len(visibility)!=1<<len(arrivals) or not np.isfinite(horizon) or horizon<0:
        raise ValueError('Check table size and finite nonnegative horizon')
    events={}
    for j,t in enumerate(arrivals):
        if np.isnan(t) or t<0:
            raise ValueError('Arrival times must be nonnegative')
        if t<horizon:
            events[t]=events.get(t,0) | (1<<j)
    events[horizon]=0
    start=mask=area=0
    for t in sorted(events):
        area+=(t-start)*acos(float(np.clip(visibility[mask],0,1)))
        mask|=events[t]
        start=t
    return 2*area/pi


def choi_vector(isometry):
    """Input reference is the last axis and must be left out of the control set."""
    v=np.array(isometry)
    if not np.allclose(adj(v)@v,np.eye(v.shape[1]),atol=1e-10,rtol=1e-10):
        raise ValueError('Expected an isometry')
    return v.reshape(-1)/np.sqrt(v.shape[1])
