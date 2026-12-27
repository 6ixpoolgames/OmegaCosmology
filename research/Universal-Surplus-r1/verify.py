"""Research notes 68-69. Python 3 standard library.

All sign certificates use fractions. The final Bellman illustrations use floats.
"""
from fractions import Fraction as Q
from math import comb, log2, isclose, sqrt, expm1, log1p
from itertools import product

q0, s = Q(2,3), Q(18,25)
n = 10
N = 3**n
counts = [sum(comb(n,k)*2**(n-k) for k in range(n+1) if k//2==j)
          for j in range(6)]
nu = sum(j*Q(c,N) for j,c in enumerate(counts))
m = nu*s
r = 1/m
assert 0 < m*q0 < 1 < m and q0 < r < 1


def lnunit(x):
    z = (x-1)/(x+1)
    assert 0 <= z <= Q(1,3)
    v = 2*sum(z**i/i for i in range(1,57,2))
    return v,v+2*z**57/(57*(1-z*z))


def logbounds(x):
    i = 0
    while x < 1:
        i -= 1
        x *= 2
    while x >= 2:
        i += 1
        x /= 2
    a,b = lnunit(x)
    c,d = lnunit(Q(2))
    return i+a/d,i+b/c


def entropy(ps):
    pairs = [(-p*y,-p*x) for p in ps if p for x,y in [logbounds(p)]]
    return tuple(sum(row) for row in zip(*pairs))


def h(x):
    return entropy((x,1-x))


def gap(q,g):
    l,u = h(q)
    a,b = h(q0)
    return l-b+(1+10*g[0])*(q-q0),u-a+(1+10*g[1])*(q-q0)


def survival(p):
    return sum(Q(w,N)*(1-(1-s*p)**j) for j,w in enumerate(counts))


def test():
    print("Kit counts on separated jobs:",counts)
    print(f"nu={nu}, m={m}, r={r}")
    assert nu == Q(83653,59049)
    assert survival(Q('.06429650'))>Q('.06429650')
    assert survival(Q('.06429651'))<Q('.06429651')
    print("Best survival between .06429650 and .06429651.")
    for beta in (Q(1,16), Q(1,2)):
        probs = ((1-beta)*q0,beta*q0,1-q0)
        assert sum(probs)==1
        # Full coherent rotation on the two sectors.
        a,b = sqrt(2/3),sqrt(1/3)
        u,v = sqrt(float(1-beta)),sqrt(float(beta))
        cols = [(a*u,a*v,b),(-v,u,0),(-b*u,-b*v,a)]
        assert all(abs(sum(i*j for i,j in zip(cols[x],cols[y]))-(x==y)) < 1e-14
                   for x,y in product(range(3),repeat=2))
        assert all(isclose(p,z*z,abs_tol=1e-14) for p,z in zip(probs,cols[0]))
        # Direct sum over physical histories by multiplicity.
        dist = {}
        for i in range(n+1):
            for j in range(n-i+1):
                k = n-i-j
                mass = comb(n,i)*comb(n-i,j)*probs[0]**i*probs[1]**j*probs[2]**k
                dist[k] = dist.get(k,Q(0))+mass
        assert all(dist[k]==Q(comb(10,k)*2**(10-k),N) for k in range(n+1))
        g = tuple(a-1 for a in entropy(probs))
        assert g[0]>0
        C = gap(Q(1),g)
        dr = gap(r,g)
        print(f"beta={beta}, working extra {float(g[0]):.12f}, full net {float(C[0]):+.12f}, replacement net {float(dr[0]):+.12f}")
        if beta==Q(1,16):
            slope = logbounds(m-1)
            w = (-(1+10*g[1]+slope[1])/m,-(1+10*g[0]+slope[0])/m)
            assert Q('.14315587') < g[0] < g[1] < Q('.14315589')
            assert Q('-.107777') < C[0] <= C[1] < Q('-.107776')
            assert Q('-.016212') < dr[0] < dr[1] < Q('-.016211')
            assert Q('3.14908') < w[0] < w[1] < Q('3.14909')
            assert w[1]/(-dr[1]) < Q('194.26')
            assert gap(Q(5,6),g)[0] > Q('.13')
            x = Q('.957')
            grad = logbounds((1-x)/x)
            a,b = 1+10*g[0]+2*m+grad[0],1+10*g[1]+2*m+grad[1]
            assert a<b<0 and gap(x,g)[1]+2*(m*x-1)+a*(q0-x)<Q('-.002')
            assert (m*x)**1000 < Q(4,10**11)
            print("Fixed and finite optimisers: T(2)<2, q<.957, P(live at 1000)<4e-11.")
            print(f"Potential {float(w[0]):.12f} bits, jobs bound {float(w[1]/(-dr[1])):.9f}")
        else:
            assert C[0]*(r-q0)/(1-q0)>Q('1.28461')
            print("Strong contact lower bound >1.28461 bits/job at replacement.")
    odd = sum(Q(comb(10,k)*2**(10-k),N) for k in (3,5,7,9))
    kappa = odd*(1-1/nu)
    assert 12*kappa<Q(3,2)<13*kappa
    print("Repair thresholds unchanged for both contacts.")


def portfolios():
    # Jobs A, B. Output, offspring minus input in the two capacities.
    d = [-1,2]
    changes = [(-1,2),(1,Q(-1,2))]
    lo,hi = Q(1,2),Q(7,5)
    assert all(g == lo+Q(3,2)*v[0] == hi-Q(6,5)*v[1]
               for g,v in zip(d,changes))
    for x,answer in ((Q(1,2),lo),(Q(1,5),hi)):
        flows = [x*a+(1-x)*b for a,b in zip(*changes)]
        assert min(flows)==0 and x*d[0]+(1-x)*d[1]==answer
    print("Two-type primal and dual certificates:",lo,hi)


def bellman():
    print("Floating-point Bellman illustration for beta=1/16.")
    def hb(p):
        return -p*log2(p)-(1-p)*log2(1-p)
    g = hb(1/3)+(2/3)*hb(1/16)-1
    def extra(q):
        return hb(q)-hb(2/3)+(1+10*g)*(q-2/3)
    M = float(m)
    v,p = 0.,1.
    for t in range(1,3001):
        x = 1+10*g+M*v
        q = 1/(1+2**(-x))
        v2 = extra(q)+M*q*v
        if t in (1,20,500):
            assert max(extra(i/300)+M*(i/300)*v for i in range(200,300)) <= v2+1e-10
        assert v2 >= v-1e-12 and M*q < 1
        p = q*sum(w*(-expm1(j*log1p(-.72*p))) for j,w in enumerate(counts))/N
        v = v2
        if t in (1,10,100,1000,3000):
            print(f"n={t}, q={q:.10f}, bits={v:.10f}, survival={p:.10g}")
    assert 0<v<3.14909 and p<1.e-9
    print(f"limiting mean approximately {M*q:.9f}")


if __name__ == "__main__":
    test()
    portfolios()
    bellman()
    print("Checks passed.")
