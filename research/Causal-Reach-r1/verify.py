"""Numerical and finite checks for Omega research note 42. Python 3.10+, stdlib."""
from itertools import product
from math import cosh, dist, fsum, isclose, log, log2, log1p, pi, sin, sinh, sqrt

def close(x, y):
    assert isclose(x, y, rel_tol=1e-11, abs_tol=1e-11), (x, y)

def entropy(probs):
    close(fsum(probs), 1)
    return -fsum(p*log2(p) for p in probs if p)

def geometry():
    # Unit conformal light budget. Axes and vertices of the cube on a sphere.
    points = [tuple(i/sqrt(sum(k*k for k in v)) for i in v)
              for v in product((-1,0,1), repeat=3) if any(v)]
    for beta in (1., .5, .25, .1):
        D = beta/(1+2*beta)
        ball = [tuple(t*D for t in v) for v in points]
        worst = max(dist((0,0,0),x)/beta + dist(x,y) for x,y in product(ball,repeat=2))
        close(worst, 1)
        # Increasing radius violates the bound for opposite sites.
        assert worst*(1+1e-4)>1
        for extent in (D, (beta+D)/2, beta):
            core = min(extent, beta*(1-extent)/(1+beta))
            close(core/beta+core+extent, 1)
        print(f"speed {beta:.2f} c   radius {D:.8f} R   fraction of deployment volume {(D/beta)**3:.8f}")
    # Every admissible set on a one-dimensional grid, departure speed c.
    grid = range(-6,7)
    feasible = 0
    biggest = 0
    for mask in range(1,1<<len(grid)):
        s = [x for i,x in enumerate(grid) if mask>>i&1]
        if all(abs(x)+abs(x-y)<=6 for x,y in product(s, repeat=2)):
            feasible += 1
            biggest=max(biggest,max(s)-min(s))
    assert biggest == 4
    print(f"Grid: {feasible} feasible nonempty sets, max diameter {biggest} at R=6")

def integrand(u, matter):
    return 1/sqrt(1-matter+matter*u**3)

def simpson(lo, m, n):
    step = (1-lo)/n
    return step/3*fsum((1 if i in (0,n) else 4 if i%2 else 2)
                       * integrand(lo+i*step,m) for i in range(n+1))

def distances():
    # Flat, matter + positive constant Lambda, normalise a(now)=1.
    m, H0, c = .315, 67.4, 299792.458
    hubble = c/H0*.003261563777   # c/H0 in Gly, equivalently 1/H0 in Gyr
    print("Flat matter-Lambda example, comoving Gly from now")
    print("Gyr        R          R/2         R/3")
    for t in (1,10,50,None):
        if t is None:
            lo = 0
        else:
            z = 1.5*sqrt(1-m)*t/hubble
            lo = (cosh(z)+sinh(z)/sqrt(1-m))**(-2/3)
        R = hubble*simpson(lo,m,4096)
        close(R, hubble*simpson(lo,m,2048))
        # Independent check for infinity via expansion of integrand at u=0.
        if t is None:
            a = 1.
            terms = []
            for i in range(72):
                terms.append(a/(3*i+1))
                a *= -m/(1-m)*(i+.5)/(i+1)
            close(R, hubble/sqrt(1-m)*fsum(terms))
        tag = 'inf' if t is None else str(t)
        print(f"{tag:>3}   {R:10.6f}  {R/2:10.6f}  {R/3:10.6f}")

def ghz(n, xbasis):
    # Enumerate absolute squares of GHZ amplitudes under local X,Z readings.
    out = list(product((0,1), repeat=n))
    def amp(bits, source):
        a = 1/sqrt(2)
        for i,b in enumerate(bits):
            a *= (-1)**(source*b)/sqrt(2) if i in xbasis else float(b==source)
        return a
    probs = [(amp(bits,0)+amp(bits,1))**2 for bits in out]
    for i in range(n):
        close(sum(p for p,bits in zip(probs,out) if bits[i]), .5)
    return entropy(probs)

def records():
    for n in range(2,9):
        z = ghz(n,set())
        mixed = ghz(n,set(range(1,n)))
        close(z,1)
        close(mixed,n)
        close(mixed-z,n-1)
    print("GHZ 2..8: all local entropies 1, joint 1 vs n, redundancy bound attained")
    # Two noisy observations of a shared latent fair bit.
    # Posterior over the latent bit depends only on total count of 1s.
    from math import comb
    def h_block(n):
        p = .8
        def prob(k):
            return (p**k*(1-p)**(n-k) + p**(n-k)*(1-p)**k)/2
        return -fsum(comb(n,k)*prob(k)*log2(prob(k)) for k in range(n+1))
    C = [2*h_block(t)-h_block(2*t) for t in range(101)]
    assert all(a<=b+1e-11 and b<=1+1e-11 for a,b in zip(C,C[1:]))
    assert 1-C[-1]<1e-8
    print("Repeated noisy reads, total redundancy (cap 1 bit)")
    print("  ".join(f"t={t}: {C[t]:.9f}" for t in (0,1,5,10,25,100)))

def d(r, b):
    return -log1p(-(1-2**(-r))*2**(-b))/log(2)

def verify_cones(masks, B):
    N = len(masks)
    r = max(1,max(sum((mask>>j)&1 for mask in masks) for j in range(B)))
    # The veto word is 0, without loss by relabeling each bit.
    count = sum(1<<sum(bool(mask&word) for mask in masks) for word in range(1<<B))
    actual = B+N-log2(count)
    local = fsum(d(r,mask.bit_count()) for mask in masks)/r
    coarse = N/r*d(r,B*r/N)
    assert actual+1e-12>=local and local+1e-12>=coarse, (masks,actual,local,coarse)
    return actual, local, coarse

def veto():
    N, B = 4, 3
    for masks in product(range(1<<B), repeat=N):
        verify_cones(masks,B)
    print(f"Overlapping cones: all {2**(B*N)} binary incidences for N={N}, B={B} passed")
    for r in range(1,5):
        masks = tuple(3<<(2*j) for j in range(3) for i in range(r))
        actual,local,coarse = verify_cones(masks,6)
        close(actual,local)
        close(local,coarse)
    print("Equal disjoint groups attain both bounds (r=1..4)")
    for r in (1,2,3,4):
        gain = fsum(2**j/min(r,2**j)*d(min(r,2**j),2*min(r,2**j)) for j in range(4))
        print(f"4 generations, reach <= {r}: gain >= {gain:.9f}, after 2.3928705901 >= {gain-2.3928705901:.9f}")
    # Last iteration r=4. Direct witness in note 41 without invoking a
    # numerical threshold or taking the best continuation after the fact.
    def J(x,m):
        p = sin(x)**2
        return entropy((p,1-p))+m*p
    t, a = 9*pi/64, .65
    gain_needed = 32*(J(t,1)-J(t-a/32,1))-J(a,1.5)
    def lead(g):
        return sin(a)**2*g-gain_needed
    pooled = sum(d(2**j,2*2**j) for j in range(4))
    assert lead(gain) > .00015 and lead(pooled)<0
    print(f"a={a}, transfer probability={sin(a)**2:.9f}, initial deficit={gain_needed:.9f}")
    print(f"Net bits: reach <=4 at least {lead(gain):.9f}, pooled {lead(pooled):.9f}")

if __name__ == "__main__":
    geometry()
    distances()
    records()
    veto()
