"""Notes 66-67. Standard library only. Run python -I -B verify.py.

Exact enumeration, rational sign checks, and directed survival bounds.
Bellman and two-type illustrations are labelled floating point.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, log, log2, isclose

q0 = Q(2,3)
N = 3**10
counts = [0]*6
for k in range(11):
    counts[k//2] += comb(10,k)*2**(10-k)
assert sum(counts) == N
nu = sum(j*Q(c,N) for j,c in enumerate(counts))
assert nu == Q(17,12)+Q(1,4*N)
second = sum(comb(j,2)*Q(c,N) for j,c in enumerate(counts))
p_any = 1-Q(counts[0],N)
upper = second/(nu*p_any)
assert 0 < upper < 1


def board_check():
    # Carry positions explicitly, including the sign on each delivered part.
    tot, blocked = [0]*6, 0
    for start in combinations(range(4), 2):
        states = {(sum(1<<i for i in start),0):1}
        for left in [0,2]*5:
            nxt = {}
            mask = 3<<left
            for (sites,j),w in states.items():
                sector = (sites & mask)>>left
                outcomes = [(sites,j),(sites,j)]
                if sector in (1,2):
                    new = sites ^ mask
                    charge = ((sites>>(left+1))&1)-((new>>(left+1))&1)
                    assert abs(charge) == 1 and new ^ mask == sites
                    outcomes.append((new,j+1))
                for item in outcomes:
                    nxt[item] = nxt.get(item,0)+w
            states = nxt
        if start in [(0,1),(2,3)]:
            assert all(j==0 for sites,j in states)
            blocked += sum(states.values())
        else:
            for (sites,j),w in states.items():
                tot[j//2] += w
    assert blocked == 2*2**10 and tot == [4*c for c in counts]
    print("Conditional separated counts, 0..5 kits:", counts)
    print("nu =",nu,"=",float(nu)," 1/nu =",float(1/nu))
    print("reciprocal correction upper bound:",float(upper))


def ln_unit(x):
    z = (x-1)/(x+1)
    assert 0 <= z <= Q(1,3)
    v = 2*sum(z**i/i for i in range(1,57,2))
    return (v,v+2*z**57/(57*(1-z*z)))


def lg(x):
    x = Q(x)
    n = 0
    while x < 1:
        x *= 2
        n -= 1
    while x >= 2:
        x /= 2
        n += 1
    l,h = ln_unit(x)
    a,b = ln_unit(Q(2))
    return n+l/b,n+h/a


def bounds(q):
    # Enclose F(q)-F(q0) without floating point.
    a = -q*lg(q)[1]-(1-q)*(lg(1-q)[1] if q<1 else 0)
    b = -q*lg(q)[0]-(1-q)*(lg(1-q)[0] if q<1 else 0)
    lo,hi = lg(Q(3,2))
    # h(2/3) = log(3/2) + 1/3.
    return (a-hi-Q(1,3)+(1+10*lo)*(q-q0),
            b-lo-Q(1,3)+(1+10*hi)*(q-q0))


def success(x):
    return sum(Q(c,N)*(1-(1-x)**j) for j,c in enumerate(counts))


def root(s):
    lo,hi = Q(0),Q(1)
    assert nu*s>1
    for _ in range(60):
        m = (lo+hi)/2
        if success(s*m)>m:
            lo=m
        else:
            hi=m
    assert success(s*lo)>lo and success(s*hi)<hi
    return lo,hi


def costs():
    c,d = bounds(Q(1))
    assert Q('1.36491') < c < d < Q('1.36492')
    star = Q(4*N,4*N+2*2**10)
    maximum = bounds(star)
    assert Q('1.37736') < maximum[0] < maximum[1] < Q('1.37737')
    print(f"C = {float(c):.12f}, peak = {float(maximum[0]):.12f}, q* = {float(star):.12f}")
    print("s, best mean, passive mean, B-, B+, minimum sorting fraction, best survival")
    for s in (Q('.9'),Q('.72'),Q('.71'),Q('.707'),Q('.706')):
        m = s*nu
        a = q0*m
        lower = (1-a)/(m-a)
        high = bounds(max(star,1/m))
        frac = lg(1/a)[0]/lg(1/q0)[1]
        assert a < 1 < m
        if s == Q('.72'):
            assert Q('1.28461')<lower*c<lower*d<Q('1.28462')
            assert frac>Q('.95115')
            assert lg(1/q0)[0]/lg(1/a)[1] > Q('1.05135')
        if s == Q('.707'):
            assert Q('1.37108') < high[0] < high[1] < Q('1.37109')
            assert high[1] < Q('1.375') < maximum[0]
        ends = root(s)
        print(f"{float(s):.3f}  {float(m):.8f}  {float(a):.8f}  {float(lower*c):.9f}  "
              f"{float(high[0]):.9f}  {float(frac):.8f}  {float(ends[0]):.10f}")
    # One eligible binary opportunity plus a biased binary contact.
    b0,b1 = 1-Q(1,14)*lg(Q(1,14))[1]-Q(13,14)*lg(Q(13,14))[1], 1-Q(1,14)*lg(Q(1,14))[0]-Q(13,14)*lg(Q(13,14))[0]
    assert b0>bounds(1/(nu*Q('.707')))[1] and b1<maximum[0]
    print("physical high price 1+h(1/14) =",float(b0))


def shrinking():
    # The power-2 schedule has M_n=(n+6)(n+7)/42.
    # The infinite tail survival from n lies in [1/(n+7),1].
    scale = 1<<80
    denom = N*scale**4
    def output(k, up):
        # 2**80 g(k/2**80) with outward rounding.
        fail = sum(w*(scale-k)**j*scale**(5-j) for j,w in enumerate(counts))
        return scale-((fail+(1-up)*(denom-1))//denom)
    k = 50000
    l,h = scale//(k+7),scale
    for t in range(k-1,-1,-1):
        a,b = (t+8)*nu.denominator,(t+6)*nu.numerator
        assert 0 < a <= b
        l,h = output(l*a//b,0),output((h*a+b-1)//b,1)
    assert 0<l<h<scale and (h-l)*1000 < scale
    print("power 2, rigorous survival enclosure:",
          l*10**8//scale/10**8,(h*10**8+scale-1)//scale/10**8)
    # First generation starts off. Require at least one on child with an
    # unbroken all-on lineage. For c=1/2 the tail at t=1 is >= 1/22.
    p0 = q0*success(Q(8,6)/nu*Q(1,12)/22)
    assert p0>Q('.003')
    print("initially off, c=1/2, certified lower bound >",int(p0*10**9)/1e9)
    # Coefficient checks of the products, sums and the tail bound.
    for power in (1,2):
        m,tot = Q(1),Q(0)
        for n in range(1,101):
            z = n+5
            tot += m
            m *= Q(z+power,z)
            assert m == (Q(n+6,6) if power==1 else Q((n+6)*(n+7),42))
            assert tot == (Q(n*(n+11),12) if power==1 else Q(n*(n*n+18*n+107),126))
            assert Q(z+2,z)*(1-Q(1,2*z)) >= 1+Q(4,3*z)
    print("linear and quadratic product identities checked")


def spares():
    # One actual orphan C can repair only child 1, and only if the
    # prespecified link fault occurs and the repair address is connected.
    shot = 1/nu
    spare_mass = sum(Q(comb(10,k)*2**(10-k),N) for k in (3,5,7,9))
    assert spare_mass==Q(24404,N)
    kappa = spare_mass*(1-shot)
    assert 8*kappa < 1 < 9*kappa and 12*kappa<Q(3,2)<13*kappa
    # Every available kit has its own independent basic failure.
    # For disabled as well as enabled parents, given separation,
    # sum all outcomes and verify the reward of each repair.
    print("spare mass =",spare_mass," kappa =",kappa,"=",float(kappa))
    print("w, gamma, power of expected population with c=1/2")
    for w in (8,9,12,13):
        gamma = w*kappa
        print(f"{w:2d} {float(gamma):.10f} {float(gamma-Q(1,2)):.10f}")
        for t in (0,5,700):
            total = base = repaired = Q(0)
            for k in range(11):
                pj = Q(comb(10,k)*2**(10-k),N)
                j = k//2
                for flags in product((0,1),repeat=j):
                    prob = pj*shot**sum(flags)*(1-shot)**(j-sum(flags))
                    total += prob
                    base += prob*sum(flags)
                    if j>0 and k%2 and not flags[0]:
                        repaired += prob*Q(w,t+13)
            assert total == base == 1
            assert repaired == gamma/(t+13)
    # Reciprocal upper bound for all-on offspring (before independent thinning).
    assert second < p_any*shot
    beta = Q('1.019')
    assert gamma-Q(1,2)-gamma/26 > beta
    tail = (beta-1)/(14+beta-1)
    bound = q0*p_any*shot*Q(1,26)*tail
    assert bound>Q(2,100000)
    assert Q(3,2)-gamma/2 > ln_unit(Q(2))[1]
    assert 1-9*kappa/2 > Q('0.65')*ln_unit(Q(2))[1]
    print("w=13, c=1/2, initially off, rigorous lower bound >",int(bound*10**9)/1e9)
    print("ancestry coefficients 1 and .65 checked")
    # Independent finite-deadline calculation. A usable repair changes
    # g(z) by z*(1-shot)*Pr(odd) times the failure of the other kits.
    shot_f = float(shot)
    def fresh(z, u):
        d = 1-shot_f*z
        a = sum(jobs*(1-d**j) for j,jobs in enumerate(counts))/N
        b = z*u*(1-shot_f)*sum(comb(10,k)*2**(10-k)*d**(k//2-1) for k in (3,5,7,9))/N
        return a+b
    print("Illustrative finite horizons. Positive entries do not certify survival forever.")
    for w in (12,13):
        for n in (10,1000,100000):
            on = off = 1.
            for t in range(n-1,-1,-1):
                u,e = w/(t+13),.5/(t+13)
                on,off = fresh((1-e)*on+e*off,u),(2/3)*fresh((1-e)*off+e*on,u)
            print(f"w={w}, c=.5, n={n}, initially off, P(live)={off:.9f}")


def numerics():
    def survive(x):
        return sum(c*(1-(1-x)**j) for j,c in enumerate(counts))/N
    def F(q):
        return 11+q*(1+10*log2(1.5))-q*log2(q)-((1-q)*log2(1-q) if q<1 else 0)
    print("Numerical cross-checks (floating point)")
    for s,b in ((.72,1.),(.707,1+log2(14)-13/14*log2(13))):
        m = s*float(nu)
        v,p = 0.,1.
        for n in range(1,2001):
            x = 1+10*log2(1.5)+m*v
            q = 1/(1+2**(-x))
            score = F(q)-F(2/3)-b+m*q*v
            direct = 11+x+log2(1+2**(-x))-F(2/3)-b
            assert isclose(score,direct,abs_tol=1e-12)
            v,p = score,q*survive(s*p)
            if n in (1,100,2000):
                print(f"s={s}, cost={b:.6f}, n={n}, start q={q:.10f}, excess={v:.9g}, survival={p:.10g}")
        if s==.72:
            assert abs(p-float(root(Q('.72'))[0]))<1e-10
        else:
            assert m*q<1 and v<(-log2(m-1)-1-10*log2(1.5))/m
    for c in (.5,1.):
        for horizon in (100,10000,100000):
            on,off = 1.,1.
            for t in range(horizon-1,-1,-1):
                e = c/(t+6)
                s = (t+8)/(t+6)/float(nu)
                on,off = survive(s*((1-e)*on+e*off)),(2/3)*survive(s*((1-e)*off+e*on))
            A,B = 0.,1.
            for t in range(horizon):
                e = c/(t+6)
                m = (t+8)/(t+6)
                A,B = m*((1-e)*A+(2/3)*e*B),m*(e*A+(2/3)*(1-e)*B)
            print(f"initially off, c={c:.1f}, n={horizon}, P(live)={off:.9f}, mean={A+B:.6g}, "
                  f"off share of mean={B/(A+B):.8g}")


if __name__ == "__main__":
    board_check()
    costs()
    shrinking()
    spares()
    numerics()
    print("Checks passed.")
