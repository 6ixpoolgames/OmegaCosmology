"""Research note 64. Python 3.10+, standard library. Run with -I -B.
Survival bounds use rational arithmetic. The two-slot physical probability
is bracketed by dyadic rationals. A floating-point search is followed by rational sign checks.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import log2, isqrt, sqrt, comb

alpha = Q(81, 256)
scale = 2**60
L2 = Q(3, 8)+Q(isqrt(2*scale**2), 4*scale)
U2 = L2+Q(1, 4*scale)


def pulse(seq):
    # A, bright +, bright -. Bright amplitudes carry a common phase -i.
    a, v = 1., [0., 0.]
    for j in seq:
        a, v[j] = (a-v[j])/sqrt(2), (a+v[j])/sqrt(2)
    return a*a, (v[0]-v[1])**2/2, (v[0]+v[1])**2/2


def h(vals):
    return -sum(p*log2(p) for p in vals if p > 0)


options = []
for width in range(1, 4):
    best = 0
    for seq in product((0, 1), repeat=width):
        probs = pulse(seq)
        assert abs(sum(probs)-1) < 1e-12
        best = max(best, probs[2])
        if seq[0] == 0:
            p = min(1., max(0., round(probs[2], 15)))
            # Held input: one fresh contact is used, extra fuel units bypass.
            loss = 1.5*width-(width-1)-h(probs)
            options.append((width, p, loss, seq))
    assert abs(best-[.25, (3+2*sqrt(2))/8, 1][width-1]) < 1e-12
assert pulse((0,1,1))[2] > 1-1e-12


def optimise(k, slots, p2, odds=Q(1), safe=False):
    """Maximise odds*P(two)-P(zero), or P(two) subject to P(zero)=0."""
    d = {}
    for left in range(slots+1):
        for i in range(2*k, -1, -1):
            if safe and left < 3*(k-i):
                continue
            stop = (Q(i<k), Q(i>=2*k))
            best = stop if not safe or i >= k else None
            for w, p in enumerate((Q(1,4), p2, Q(1)), 1):
                if w > left or i >= 2*k:
                    break
                y = d.get((left-w, i+1))
                n = d.get((left-w, i)) if p < 1 else y
                if y is None or n is None:
                    continue
                val = tuple(q+p*(s-q) for q, s in zip(n, y))
                if best is None or odds*val[1]-val[0] > odds*best[1]-best[0]:
                    best = val
            assert best is not None
            d[left,i] = best
    return d.get((slots,0))


def check_pulses():
    assert Q(7,10) < L2 < U2 < Q(73,100)
    # The exponential moment bound and the negative-slack comparison.
    for w, p in enumerate((Q(1,4), Q(73,100), Q(1)), 1):
        assert 1+5*p <= Q(9,4)**w
    for w, p in enumerate((Q(1,4), Q(3,5)), 1):
        assert (1-p+p*Q(6,5)**3) <= Q(6,5)**w
    assert Q(27,100)/Q(2,5) == Q(27,40)
    assert Q(27,40)**3 > alpha**2
    assert Q(27,600)*Q(27,40)**9 > alpha**6
    print("All 14 pulse words checked. Max C by duration: .25, .728553390593..., 1.")
    for k in range(1, 6):
        d, u = optimise(k, 3*k, Q(73,100))
        assert d >= u
    print("At 3k slots, no positive drift even at p2=.73 for k=1..5.")
    print("Exponential comparisons checked for the remaining k >= 6.")


def critical_odds(k, p, risk):
    """Best ratio including the critical ring option. Exact fractional iteration."""
    r = Q(1)
    for _ in range(100):
        d,u = optimise(k,3*k+1,p,r)
        d,u = risk+(1-risk)*d,(1-risk)*u
        if d >= r*u:
            return r
        r = d/u
    raise ArithmeticError("fractional iteration")


def safe_checks():
    print("At 3k+1: k, P(safe extra), expected attempts, upper P(any extra), hazard cutoff")
    for k in (1,2,3,4,5,6,8,12,16,24,32):
        l = 3*k+1
        assert optimise(k,l-1,U2,safe=True)==(0,0)
        low = optimise(k,l,L2,safe=True)[1]
        high = optimise(k,l,U2,safe=True)[1]
        d,u = optimise(k,l,L2)
        j0 = u-d
        d,u = optimise(k,l,U2)
        j1 = u-d
        assert low <= high <= j1 and low <= j0 <= j1
        lb = Q(comb(3*k,2*k)*3**k, 3*k*4**(3*k))
        assert alpha**k/(3*k*(3*k+1)) <= lb <= low
        ub = Q(9,4)*alpha**k
        assert j1 <= ub and high/low < 1+Q(1,10**13)
        assert j1/j0 < 1+Q(1,10**13)
        print(f"{k:2d}  {float(low):.10g}  {float(1/low):.9g}  {float(ub):.8g}  {float(j0/(1+j0)):.9g}")
    print("Production failure chance .001, K=96: k, odds, optimal survival")
    for k in (1,2,3,4,5,6,8):
        r0, r1 = [critical_odds(k,p,Q(1,1000)) for p in (U2,L2)]
        assert r0 <= r1 <= r0 + Q(1,10**13)
        if k>=6:
            assert r0==1
        s = lambda r: (1-r)/(1-r**96) if r<1 else Q(1,96)
        assert s(r0)-s(r1) < Q(1,10**12)
        print(f"{k:2d}  {float(r0):.11f}  {float(s(r1)):.10f}")


def fence(k):
    # Certify that no assembly policy beats the ordinary gates for this many rounds.
    # Full-pair excess < 2.463. Any assembly gives up >= (2-log_2 3)/8 > .051.
    assert 3**100 < 2**159
    return int(Q(51,2463)/(Q(9,4)*alpha**k))


def construction(k, x, y):
    # Terminal scores relative to one ordinary continuation. Rate y if two,
    # -x if none, zero otherwise, less the slot entropy displaced.
    d = []
    for left in range(3*k+2):
        row = []
        for parts in range(2*k+1):
            best = -x if parts<k else y if parts>=2*k else 0.
            if parts<2*k:
                for width,p,loss,_ in options:
                    if width <= left:
                        later = d[left-width]
                        best = max(best, (1-p)*later[parts]+p*later[parts+1]-loss)
            row.append(best)
        d.append(row)
    return d[-1][0]


def deadline_checks():
    bg = h([1/64,63/64])
    one = 1+h([(2-sqrt(3))/4,(2+sqrt(3))/4])-2*bg
    two = 2+h([.25,.75])-3*bg
    gap = two/2-one
    assert 0 < gap < 1 and two < 2.463
    assert fence(16)>900000
    # Numerical first strict crossing. Up to that crossing the old gate wins.
    def change(k, n):
        m = n-1
        offset = (2-2*gap)*(1-2.**(-m))
        z = m*two/2
        return construction(k,z+offset+1,z-offset-1)-(1-offset/2)
    print("k, certified first rounds with ordinary gamble, first assembly horizon (interval check below)")
    for k in (2,4,6,8,12,16):
        left, right = max(fence(k),1), max(2,2*fence(k))
        while change(k,right) <= 0:
            left,right = right,right*2
        while right > left+1:
            m = (left+right)//2
            if change(k,m) > 0:
                right=m
            else:
                left=m
        assert change(k,right)>0>change(k,left)
        print(f"{k:2d}  {fence(k):11d}   {right:14d}")



# Separate outward integer arithmetic for the finite-horizon changes.
S = 2**96


def fl(x):
    return int(x*S//1)


def up(x):
    return -fl(-x)


def lg(x):
    n = 0
    while x < 1:
        x *= 2
        n -= 1
    while x >= 2:
        x /= 2
        n += 1

    def ln(y):
        z = (y-1)/(y+1)
        v = 2*sum(z**j/j for j in range(1,69,2))
        return v, v+2*z**69/(69*(1-z*z))
    l,u = ln(x)
    a,b = ln(Q(2))
    return n+l/b, n+u/a


@lru_cache(None)
def info(x):
    # -x log2(x) for p in [x,x+1/S]. Inputs used here are all <1-1/S.
    y = x+Q(1,S)
    return fl(-x*lg(y)[1]), up(-y*lg(x)[0])


def entropy(*terms):
    bounds = [info(Q(fl(x),S)) for x in terms]
    return sum(t[0] for t in bounds), sum(t[1] for t in bounds)


def root(n):
    return Q(isqrt(n*S*S),S)


q = Q
x = root(2)
# Each listed p here agrees with the exact algebraic p to <=1/S after
# flooring except for downward cancellation. Enlarge by a few guard units.
def algebraic(*terms):
    e = entropy(*terms)
    return e[0]-1000, e[1]+1000


def kernels():
    jobs = []
    for width,probs in [
            (1,(q(1,2),q(1,4),q(1,4))),
            (2,(q(1,2),q(1,2))),
            (2,(q(1,4),(3-2*x)/8,(3+2*x)/8)),
            (3,(q(1,2),q(1,4),q(1,4))),
            (3,(q(1,2),q(1,2))),
            (3,((3-2*x)/8,q(1,16),(9+4*x)/16))]:
        l,h = algebraic(*probs)
        p = fl(probs[-1])
        jobs.append((width,p-2,p+2,(width+2)*S//2-h,(width+2)*S//2-l))
    jobs.append((3,S,S,5*S//2,5*S//2))
    return jobs


def compare(k,n,jobs,one,two):
    m = n-1
    # Bound the base case above and below. Units of 1/S.
    z = (m*two[0]//2, (m*two[1]+1)//2)
    f = S-(S>>m)
    D = ((2*S-two[1]+2*one[0])*(f-1)//S, ((2*S-two[0]+2*one[1])*f+S-1)//S+2)
    out = []
    for j in (0,1):
        # Round towards minus infinity for the lower end, upwards for upper.
        bias = (S-1)*j
        loss = z[1-j]+D[1-j]+S
        win = z[j]-D[1-j]-S
        d = []
        for left in range(3*k+2):
            row = []
            for parts in range(2*k+1):
                val = -loss if parts<k else win if parts>=2*k else 0
                if parts<2*k:
                    for width,p0,p1,c0,c1 in jobs:
                        if width <= left:
                            t = d[left-width]
                            base = t[parts]
                            diff = t[parts+1]-base
                            # Monotonicity of the exact row supports bounding p.
                            p = p1 if j else p0
                            val = max(val, base+(diff*p+bias)//S-(c0 if j else c1))
                row.append(val)
            d.append(row)
        out.append(2*d[-1][0]-2*S+D[j])
    return out


def interval_check():
    b = algebraic(q(1,64),q(63,64))
    h1 = algebraic((2-root(3))/4,(2+root(3))/4)
    h2 = algebraic(q(1,4),q(3,4))
    one = (S+h1[0]-2*b[1],S+h1[1]-2*b[0])
    two = (2*S+h2[0]-3*b[1],2*S+h2[1]-3*b[0])
    assert two[1]*1000 < 2463*S
    assert 0 < two[0]-2*one[1] and two[1]-2*one[0] < 2*S
    assert fence(16) >= 900000
    assert 900000*(two[0]-2*one[1]) > 2*98000*S
    kernel = kernels()
    for k,n in [(2,40),(4,835),(6,14418),(8,214867),(12,37815758),(16,5652574389)]:
        before, after = compare(k,n-1,kernel,one,two),compare(k,n,kernel,one,two)
        assert before[0] <= before[1] < 0 < after[0] <= after[1]
    print("All six first strict changes enclosed independently with rational bounds.")


if __name__ == "__main__":
    check_pulses()
    safe_checks()
    deadline_checks()
    interval_check()
    print("All checks passed.")
