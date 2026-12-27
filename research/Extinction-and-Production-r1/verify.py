"""Reproducible checks for research note 63, Python 3.10+, standard library.
Rational enclosures test the 96-site winners. Finite-horizon illustrations
use floats and a separate serial backward induction.
"""
from fractions import Fraction as Q
from math import comb, isqrt
from collections import Counter

K = 96


def lg(x):
    shift = 0
    while x < 1:
        x *= 2
        shift -= 1
    while x >= 2:
        x /= 2
        shift += 1

    def ln(y):
        r = (y-1)/(y+1)
        t = 2*sum(r**j/j for j in range(1, 50, 2))
        return t, t+2*r**51/(51*(1-r*r))

    l, u = ln(x)
    c, d = ln(Q(2))
    return shift+l/d, shift+u/c


def ent(p):
    q = 1-p
    al, ah = lg(p)
    bl, bh = lg(q)
    return -p*ah-q*bh, -p*al-q*bl


def certified_values():
    r = isqrt(3*10**40)
    h_low = ent((2-Q(r+1, 10**20))/4)[0]
    h_high = ent((2-Q(r, 10**20))/4)[1]
    # Use outward rounded down parameters, each with error < 10^-12.
    nums = (Q(".116115075304"), Q(".354578902665"), Q(".811278124459"))
    for z, (lo, hi) in zip(nums, (ent(Q(1, 64)), (h_low, h_high), ent(Q(1, 4)))):
        assert z < lo <= hi < z+Q(1, 10**12)
    return nums


b, h1, h2 = certified_values()
ERR = Q(1, 10**12)


def table(case, base=b):
    u, v = h1-2*base, h2-3*base
    assert v > u > 0
    if case == "triple":
        assert 1-4*base > v
        return (0, u, v, 1-4*base)
    p = Q(2, 5)
    both = {"forward": v, "opposed": u,
            "late": max(u, (1-p)*h2-3*base),
            "early": (1-p)*v+p*u}
    return (0, u, both[case])


def packet(k, x, g):
    m = len(g)-1
    return Q(k//m, comb(k, m))*sum(comb(x, j)*comb(k-x, m-j)*g[j]
                                    for j in range(m+1))


def work(k, x, g):
    return x+packet(k, x, g)


def rank(k, g, r=Q(1)):
    w, rows = Q(0), []
    for x in range(1, k+1):
        w += r**(x-1)
        rows.append((work(k, x, g)/w, x, 1/w))
    return sorted(rows, reverse=True)


def certify():
    print("K=96. Conditional packet information in bits above ordinary uses.")
    print("case           f(1)        f(2)        f(3)       x   survival     rate gain")
    for base, cases in ((b, {"forward": 96, "opposed": 1, "triple": 65,
                             "late": 1, "early": 96}),
                        (Q(0), {"forward": 96, "opposed": 1, "triple": 40})):
        for case, x0 in cases.items():
            g = table(case, base)
            rows = rank(K, g)
            rate, x, prob = rows[0]
            # Every f(j) is accurate within 4 ERR and g(0)=0.
            # Expected nonempty groups <= x, so rate error <=4 ERR at r=1.
            assert x == x0 and rate-rows[1][0] > 8*ERR
            vals = " ".join(f"{float(z):.8f}" for z in g[1:])
            print(f"{case+('' if base else '*'):11s} {vals:32s} {x:3d}  "
                  f"{float(prob):.8f}  {float(rate):.9f}")
            for val, i, _ in rows:
                j = i-1
                d = g[2]-2*g[1]
                if len(g)==3:
                    assert val == 1+g[1]+d*j/(2*(K-1))
                else:
                    e = g[3]-3*g[2]+3*g[1]
                    assert val == 1+g[1]+d*j/(K-1)+e*j*(j-1)/(3*(K-1)*(K-2))
    print("* uses inactive apparatus with no independent discharge.")
    lo = (h2-2*(h1+ERR)+b)/(h2+ERR)
    hi = (h2+ERR-2*h1+b+ERR)/h2
    assert Q(".26900") < lo <= hi < Q(".26901")
    lo = (h2-2*(h1+ERR)+b)/(h2+ERR-h1-b)
    hi = (h2+ERR-2*h1+b+ERR)/(h2-(h1+ERR)-(b+ERR))
    assert Q(".64076") < lo <= hi < Q(".64077")
    print("Fault crossovers in (0.26900,0.26901), (0.64076,0.64077).")
    u, v = table("forward")[1:]
    threshold = 1+(v-2*u)/((K-1)*(1+u))
    assert Q("1.00204679")+ERR < threshold < Q("1.00204680")-ERR
    print("Loss-to-gain odds crossover in (1.00204679,1.00204680).")
    for r in (Q(1,2), Q(99,100), Q(1), Q(1001,1000), Q(1003,1000)):
        rows = rank(K, table("forward"), r)
        rate, x, prob = rows[0]
        assert rate-rows[1][0] > 8*K*ERR
        print(f"Odds {float(r):.3f}, target {x:2d}, continuation {float(prob):.9f}")


def pairings(k, phase):
    return [(i, (i+1)%k) for i in range(phase, k, 2)]


def toggle(s, i, j):
    return s ^ (1<<i) ^ (1<<j)


def group_pay(s, k, g):
    m = len(g)-1
    return sum(g[((s>>i) & ((1<<m)-1)).bit_count()] for i in range(0, k, m))


def direct_checks():
    for k in (2, 4, 6, 8, 10, 12):
        for i in range(k+1):
            states = [s for s in range(1<<k) if s.bit_count()==i]
            for case in (("late", "early", "triple") if k%3==0 else ("late", "early")):
                g = table(case)
                assert sum(group_pay(s,k,g) for s in states)/Q(len(states)) == packet(k,i,g)
            for phase in (0,1):
                dist = Counter({s:1 for s in states})
                for a, b0 in pairings(k, phase):
                    out = Counter()
                    for s, w in dist.items():
                        t = toggle(s,a,b0) if (s>>a ^ s>>b0)&1 else s
                        out[s] += w
                        out[t] += w
                    dist = out
                assert all(w==2**(k//2) for w in dist.values())
    print("Enumerated occupation sets and both safe matchings through 12 sites.")
    for k in (2, 6, 12):
        for r in (Q(0), Q(1,2), Q(1), Q(3,2)):
            w = [sum(r**j for j in range(i)) for i in range(k+1)]
            for x in range(1, k):
                for u, d in ((Q(0), Q(0)), (1/(1+r), r/(1+r)),
                             (1/(2+2*r), r/(2+2*r)), (Q(0), Q(1,2))):
                    delta = u*(w[x+1]-w[x])+d*(w[x-1]-w[x])
                    assert delta <= 0
                    if d == r*u:
                        assert delta == 0
    print("Population potential and target hitting equations passed.")



def finite(k, case, lease, mode, p):
    # Production precedes routing. The flag is available at most once per round.
    # Time goes backwards. For each matching, serialise its decisions.
    g = table(case)
    states = range(1<<k)
    work_now = [float(group_pay(s, k, g))+s.bit_count() for s in states]
    v = [0.]*(1<<k)
    for t in reversed(range(lease)):
        old0, old1 = v[0], v[1]
        flag = v.copy()
        for i, j in reversed(pairings(k, t%2)):
            plain, charged = v.copy(), flag.copy()
            mask = (1<<i)+(1<<j)
            for s in states:
                if s & mask in (0,mask):
                    continue
                z = s & ~mask
                two = z+mask
                for later, earlier in ((v,plain),(flag,charged)):
                    safe = (later[s]+later[s^mask])/2
                    gamble = (later[z]+later[two])/2
                    earlier[s] = max(safe, gamble, 1+(safe+gamble)/2)
                if mode == "pre":
                    charged[s] = max(charged[s], v[two]-1)
            v, flag = plain, charged
        if mode == "post":
            flag[0] = old1
        assert v[0] == old0
        v = [work_now[s]+(1-p)*v[s]+p*flag[s] for s in states]
    return v[1]


def finite_checks():
    # Independent two-site count recursion, no flags. The final gamble is optimal.
    for case in ("late", "early"):
        g = table(case)
        one = 1+float(g[1])
        both = 2+float(g[2])
        val = 0.
        for n in range(1,33):
            val = one + max(val, (n-1)*both/2, 1+val/2+(n-1)*both/4)
            assert abs(val-finite(2,case,n,"none",0)) < 1e-9
    print("Two-site backward induction agrees for 64 finite problems.")
    print("K=6 late report, p=1/16. Optimal finite excess per round over empty use.")
    print("rounds    no route      before       after")
    g = table("late")
    z = float(work(6,6,g))
    one = float(work(6,1,g))
    for n in (8, 32, 128, 512):
        a,b0,c = [finite(6,"late",n,t,1/16)/n for t in ("none","pre","post")]
        assert one <= a+1e-9 <= min(b0,c)+2e-9
        assert max(b0,c) <= z+1e-9
        print(f"{n:6d} {a:12.7f} {b0:12.7f} {c:12.7f}")
    print(f"limit  {one:12.7f} {z:12.7f} {z:12.7f}")
    print("All checks passed.")


if __name__ == "__main__":
    certify()
    direct_checks()
    finite_checks()
