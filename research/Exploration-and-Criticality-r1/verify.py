"""Notes 70 and 71. Python 3 standard library. Use python -I -B verify.py."""
from fractions import Fraction as Q
from itertools import permutations
from math import sin, cos, cosh, exp, log, log2, pi, sqrt, fsum, isclose, expm1, log1p


def h(p):
    return -p*log2(p)-(1-p)*log2(1-p) if 0<p<1 else 0.


def lnunit(x):
    z = (x-1)/(x+1)
    assert 0 <= z <= Q(1,3)
    s = 2*sum(z**i/i for i in range(1,57,2))
    return s,s+2*z**57/(57*(1-z*z))


def lg(x):
    k = 0
    while x<1:
        x *= 2
        k -= 1
    while x>=2:
        x /= 2
        k += 1
    a,b = lnunit(x)
    c,d = lnunit(Q(2))
    return k+a/d,k+b/c


def carrier():
    # Exact enclosures at the threshold for note 68, followed by limiting checks.
    c = Q(2,3)
    m = Q(167306,164025)
    r = 1/m
    D = [sum(x*lg(x/y)[i] for x,y in ((r,c),(1-r,1-c))) for i in (0,1)]
    lower,upper = [x/(10*(r-c)) for x in D]
    assert Q(".14832332699") < lower < upper < Q(".14832332701")
    vlo = -(1+10*upper+lg(m-1)[1])/m
    vhi = -(1+10*lower+lg(m-1)[0])/m
    assert Q('3.09842509')<vlo<vhi<Q('3.09842511')
    g = float(lower)
    m,r,c = map(float,(m,r,c))
    vc = float(vlo)
    L = 1+10*g
    assert isclose(m/(1+2**(-L-m*vc)),1)
    v = 0.
    mean_n = 1.
    s = 1.
    kit = [6144,26880,21504,4320,200,1]
    print("Carrier threshold: .14832332699 < g_c < .14832332701, 3.09842509 < V_c < 3.09842511")
    print("Critical finite deadline tree, numerical: n, n(1-mean), n^2 E X_n, n^2 P(X_n>0)")
    for n in range(1,100001):
        x = L+m*v
        q = 1/(1+2**(-x))
        mean_n *= m*q
        s = q*fsum(w*(-expm1(j*log1p(-.72*s))) for j,w in enumerate(kit))/59049
        v = x+log2(1+2**(-x))-h(c)-L*c
        if n in (100,1000,10000,100000):
            print(f"{n:6d} {n*(1-m*q):.8f} {n*n*mean_n:.8f} {n*n*s:.8f}")
    assert abs(n*(1-m*q)-2)<.01 and s>0


def finite():
    # Counts until the first exploration, before taking any fractional powers.
    # At x=0 compare 4 H0^(3/4) H1^(1/4) with 5 H0.
    assert 4**4 < 5**4 and 4**4*10 < 5**5
    assert 4**4*55 < 5**6 and 4**4*325 > 5**7
    assert Q(4,5)**4 * 2 < 1
    assert Q(3,2)**4 / 3 == Q(27,16)
    assert Q(1)-Q(16,27)==Q(11,27)
    assert 3*4**2 > 6**2 and 3*4**4 < 6**4
    print("First probe at horizon 4, disconnected probe always loses, both signs checked exactly.")
    # Equation (10). Bound pi by 22/7 and -ln(1-y) by y/(1-y).
    y = Q(22,7*257)**2 / 2
    assert 200*y/(1-y) < Q(15,1000)
    assert min(log2(6/5),log2(6/4)-.25*log2(3)) > .01/(2*log(2))
    print("K=256, r=1/4: fraction outside 0.9 to 1.1, including all nonwork, bounded by 0.015 at optimum.")
    # Check permutation robustness for representative nonuniform probe laws.
    for p in [(1,0,0,0),(.1,.2,.3,.4),(.25,)*4]:
        for k in (1,2,3):
            vals = [sum(x[:k]) for x in permutations(p)]
            assert isclose(fsum(vals)/len(vals),k/4)
            assert (min(vals)==k/4)==(p==(.25,)*4)


def solve(K,r,a=9,b=1,M=4):
    # Work with natural logs of the trigonometric and hyperbolic shapes.
    base = 2*sqrt(a*b)
    lt = log(a/b)/2
    def shape(i,x):
        if x == 0:
            return log(i)
        if x > 0:
            return log(sin(i*x))
        u = -i*x
        return u + log(-expm1(-2*u))-log(2)
    def lam(x):
        return base*(cos(x) if x>=0 else cosh(x))
    def residual(x):
        return log(lam(x)/M)-r*(lt+shape(K,x)-shape(K+1,x))
    if abs(residual(0))<1e-14:
        x = 0.
    else:
        lo,hi = -2.,pi/(K+1)*(1-1e-12)
        assert residual(lo)>0 and residual(hi)<0
        for _ in range(90):
            x=(lo+hi)/2
            if residual(x)>0:
                lo=x
            else:
                hi=x
    assert abs(residual(x))<2e-9
    f = [shape(K+1-i,x) for i in range(K+1)]
    V = [(i*lt+t-f[0])/log(2) for i,t in enumerate(f)]
    rates = log2(lam(x))
    up = [r]+[exp(f[i+1]-f[i])*sqrt(a*b)/lam(x) for i in range(1,K)]+[0.]
    def hit(j):
        return exp(f[j]-f[1]+shape(1,x)-shape(j,x))
    T = lam(x)/sqrt(a*b)*fsum(exp(2*t-f[0]-f[1]) for t in f[1:])
    return rates,V,up,T,hit


def checks(K,r,a=9,b=1,M=4,F=5):
    rate,V,up,T,hit = solve(K,r,a,b,M)
    assert rate>log2(F)
    slopes = [v-u for v,u in zip(V[1:],V)]
    assert all(y<x+1e-11 for x,y in zip(slopes,slopes[1:]))
    assert abs(rate-log2(M)-r*V[1])<1e-9
    for i in range(1,K+1):
        p = up[i]
        hwork = h(p)+(1-p)*log2(a)+p*log2(b)
        delta = (1-p)*(V[i-1]-V[i])+p*(V[min(i+1,K)]-V[i])
        assert abs(rate-hwork-delta)<1e-8
        assert rate>log2(M)+r*(V[min(i+1,K)]-V[i])-1e-10
        if i<K:
            assert abs(log2(p/(1-p))-log2(b/a)-V[i+1]+V[i-1])<1e-8
    # Independent first-step equations for the mean duration and hitting probabilities.
    time = diff = 1.
    for i in range(K-1,0,-1):
        diff = (1+up[i]*diff)/(1-up[i])
        time = diff
    assert isclose(time,T,rel_tol=5e-9)
    for L in (2,K//2,K):
        w = 1.
        denom = 1.
        for i in range(1,L):
            w *= (1-up[i])/up[i]
            denom += w
        assert isclose(hit(L),1/denom,rel_tol=5e-9)
    # Average entropy computed from state occupancy, with no value function.
    mass = [1.]
    for i in range(K):
        mass.append(mass[-1]*up[i]/(1-up[i+1]))
    rhs = log2(M)+fsum(mass[i]*(h(up[i])+up[i]*log2(b)+(1-up[i])*log2(a))
                       for i in range(1,K+1))
    assert isclose(rate,rhs/fsum(mass),abs_tol=2e-10)
    return rate,up,T,hit


def backward(K,r,a=9,b=1,M=4,F=5):
    # Complete dynamic program with no assumption on the best action.
    rate,V,_,_,_ = solve(K,r,a,b,M)
    v = [0.]*(K+1)
    first_probe = 0
    for n in range(1,6001):
        w,action = [],[]
        for i in range(K+1):
            choices = [log2(F)+v[i],log2(M)+(1-r)*v[i]+r*v[min(K,i+1)]]
            if i>0:
                choices.append(log2(a*2**v[i-1]+(b*2**v[i+1] if i<K else 0)))
            w.append(max(choices))
            action.append(choices.index(w[-1]))
        if action[0]==1 and not first_probe:
            first_probe=n
        if n==3 and r==.25:
            # Ratio normalised by the previous value at zero.
            assert isclose(2**(w[1]-w[0]),325/125)
        v = [x-w[0] for x in w]
    assert action==[1]+[2]*K
    assert abs(w[0]-rate)<1e-9 and max(abs(x-y) for x,y in zip(v,V))<1e-8
    if r==.25:
        assert first_probe==4


def several_offspring():
    # Sixteen terminal records, two one-child, two two-child, one three-child.
    steps = (-1,0,1,2)
    counts = (16,2,2,1)
    M,D = 13,16
    def law(w):
        a = [k*2**(w*s) for s,k in zip(steps,counts)]
        Z = fsum(a)
        q = [v/Z for v in a]
        return log2(Z),q,fsum(s*x for s,x in zip(steps,q))

    def root(f,lo,hi):
        assert f(lo)<0<f(hi)
        for _ in range(80):
            mid = (lo+hi)/2
            if f(mid)<0:
                lo=mid
            else:
                hi=mid
        return (hi+lo)/2

    w0 = root(lambda w:law(w)[2],0.,2.)
    rc = (law(w0)[0]-log2(M))/w0
    assert .25<rc<.85 and log2(M)<log2(D)<law(w0)[0]
    print(f"\nOffspring 0/1/2/3. r_c={rc:.9f}. r, mean children, limiting rate, constructive rate at K=64, residual in bits")
    for r in (.25,rc,.85):
        w = w0 if r<=rc else root(lambda w:log2(M)+r*w-law(w)[0],0.,w0)
        R,q,drift = law(w)
        entropy = -fsum(v*log2(v/k) for v,k in zip(q,counts))
        assert abs(R-entropy-w*drift)<1e-12
        assert (abs(drift)<1e-12 if r<=rc else drift<0)
        K,n = 64,6000
        m = [1.]+[0.]*K
        S,upper,bits = 0.,0.,0.
        for _ in range(n):
            S += m[0]
            upper += m[K-1]+m[K]
            bits += m[0]*log2(M)+entropy*fsum(m[1:K-1])
            t = [0.]*(K+1)
            t[0] += m[0]*(1-r)
            t[1] += m[0]*r
            for i in range(1,K-1):
                for s,p in zip(steps,q):
                    t[i+s] += m[i]*p
            for i in (K-1,K):
                t[i-1] += m[i]
            m = t
        last = fsum(i*p for i,p in enumerate(m))
        assert abs(fsum(m)-1)<1e-10 and upper/n<=4/(2*(K-2))
        loss = w*last+(R-log2(M)-r*w)*S+(R+w)*upper
        residual = abs(n*R-bits-loss)
        assert residual<1e-6
        print(f"{r:.9f} {1+drift:.9f} {R:.9f} {bits/n:.9f} {residual:.2g}")


if __name__=="__main__":
    carrier()
    finite()
    rc = log(1.5)/log(3)
    for r in (.25,rc,.5):
        backward(8,r)
        print(f"\nr={r:.10f}. K, bits/tick, mean offspring at x=1, at x=K/2, P(reach half), mean work ticks per seed")
        for K in (8,16,32,64,128,256):
            rate,p,T,hit=checks(K,r)
            print(f"{K:3d} {rate:.9f} {2*p[1]:.7f} {2*p[K//2]:.7f} {hit(K//2):.9g} {T:.9g}")
    rate,p,T,hit=checks(2048,.25)
    assert abs(hit(1024)-11/27)<1e-4 and abs(hit(2048)-(11/27)**2)<1e-4
    assert isclose(T/2048**3,121/(432*pi*pi),rel_tol=.01)
    for K in (6,10,30,64):
        for r in (.08,.15,.3,rc,.4,.7,1.,log(1.5)/log(3*K/(K+1))):
            checks(K,r)
        checks(K,.2,16,2,6,7)
    several_offspring()
    print("\nAll checks passed. Common target records excluded once from the tabulated rates.")
