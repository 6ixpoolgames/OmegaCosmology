"""Exact checks for Omega research note 55. Standard library only, Python 3.10+."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product

p, u, v = F(1, 16), F(1, 2), F(1, 64)
a, b = u - p, u + p - 2*v
rho = F(7, 8)
T = 16
M = T + 1
B = T * M


def log_bounds(x):
    """Natural log on [1, 2] from the atanh series, first 18 terms."""
    assert 1 <= x <= 2
    z = (x - 1)/(x + 1)
    y = 2*sum(z**(2*i+1)/(2*i+1) for i in range(18))
    return y, y + 2*z**37/(37*(1-z*z))


def entropy_bounds(n):
    """Binary entropy of 2**(-n)."""
    x = F(1, 2**n)
    lo, hi = log_bounds(1/(1-x))
    l2, h2 = log_bounds(F(2))
    return n*x + (1-x)*lo/h2, n*x + (1-x)*hi/l2


lp, hp = entropy_bounds(4)
lv, hv = entropy_bounds(6)
gl, gh, cl, ch = 1-hp, 1-lp, 1+lp-2*hv, 1+hp-2*lv
SCALE = 10**11
G = int(gl*SCALE)
C = int(ch*SCALE) + 1
assert F(G, SCALE) <= gl <= gh and F(C, SCALE) >= ch >= cl
assert cl - gh*b/a > 0


def bits(w, d):
    return gl*w-ch*d, gh*w-cl*d


def offspring(q, z):
    """q = probability of a split at firing, z = probability of two splits."""
    p2 = rho*rho*z
    p0 = (1-rho)*(q-rho*z)
    m = 1 + p2 - p0
    assert 0 <= p0 <= 1-p2 <= 1 and m == 1 + rho*z - (1-rho)*q
    return p0, p2, m


def check_receiver():
    # Direct enumeration of the two addresses and both reserve losses.
    for x, y in product((v, p, u), repeat=2):
        out = [0, 0, 0]
        for i, j, keep0, keep1 in product(range(3), range(3), range(2), range(2)):
            w = ((1-x)/2, x, (1-x)/2)[i]*((1-y)/2, y, (1-y)/2)[j]
            for keep in (keep0, keep1):
                w *= rho if keep else 1-rho
            left = j + min(i, 1)*keep0
            right = 2-j + min(2-i, 1)*keep1
            out[(left >= 2)+(right >= 2)] += w
        zero, two, m = offspring(y, x*y)
        assert sum(out) == 1 and out[0] == zero and out[2] == two
        assert out[1]+2*out[2] == m
    print("All 9 pairs of station modes agree with the receiver formula.")


@lru_cache(None)
def poly(m, k, j):
    """Split count weights, denominator 64**m, k conversions before this round."""
    assert k + 1 + j <= m
    row = [1]
    for x in [32]*(k+1-j) + [1]*(2*j) + [4]*(m-k-1-j):
        updated = [0]*(len(row)+1)
        for i, val in enumerate(row):
            updated[i] += (64-x)*val
            updated[i+1] += x*val
        row = updated
    assert sum(row) == 64**m
    return tuple(row)


def fair(t, d):
    """Propagate mass, first and factorial second moment, workshops and builds."""
    m = t+1
    size = t*m
    h = {0: (1, 0, 0, 0, 0)}
    for _ in range(t):
        out = {}
        for k, (w, first, second, work, builds) in h.items():
            for j in range(2 if k < d else 1):
                factor = F(1, 2) if k < d else 1
                mean = m*p + a*(k+1)-b*j
                m2 = mean*mean - (k+1-j)*u*u - (m-k-1-j)*p*p - 2*j*v*v
                next_values = (w, first+w*mean, second+2*first*mean+w*m2,
                               work+w*(k+1), builds+w*j)
                old = out.get(k+j, (0,)*5)
                out[k+j] = tuple(x+y*factor for x,y in zip(old, next_values))
        h = out
    w, first, second, work, builds = map(sum, zip(*h.values()))
    assert w == 1
    return F(first, size), F(second, size*(size-1)), F(work), F(builds)


def count_direct(t, d):
    """Independent forward recursion on the entire realised split count."""
    m, size = t+1, t*(t+1)
    hist = {(0, 0): 1}
    for _ in range(t):
        nxt = {}
        for (k, s), count in hist.items():
            for j in range(2 if k < d else 1):
                for l, weight in enumerate(poly(m, k, j)):
                    key = (k+j, s+l)
                    nxt[key] = nxt.get(key, 0) + count*weight*(1 if k < d else 2)
        hist = nxt
    denom = (2*64**m)**t
    assert sum(hist.values()) == denom
    first = sum(x*s for (_, s), x in hist.items())
    second = sum(x*s*(s-1) for (_, s), x in hist.items())
    return F(first, denom*size), F(second, denom*size*(size-1))


def optimum(d, price, charge_bits, ancestry=False):
    """Exact Bellman recursion. A state stores the selected rule's three totals.

    Return mean offspring surplus, expected workshop-rounds and conversions.
    For the ancestry bound, return scaled marked offspring in the first slot.
    Otherwise optimise price * (mean-1) minus a rigorous lower bound on extra bits if
    charge_bits is true. Otherwise optimise expected offspring only.
    """
    rate_denom = 8*B*(B-1)
    price = F(price)
    def objective(cell):
        r, w, builds = cell
        cost = G*w - C*builds if charge_bits else 0
        return price.numerator*SCALE*r - price.denominator*rate_denom*cost
    terminal = [(7*s*(s-1) - s*(B-1), 0, 0) for s in range(B+1)]
    if ancestry:
        assert price == 1 and not charge_bits
        prev = [[((r+rate_denom)*(973 if k >= 3 else 1000), 0, 0)
                 for r, _, _ in terminal] for k in range(d+1)]
        rate_denom *= 1000
    else:
        prev = [terminal]*(d+1)
    unit = 1
    for t in reversed(range(T)):
        unit *= 64**M
        rows = []
        for k in range(min(d, t)+1):
            row = []
            for s in range(M*t+1):
                opts = []
                for j in range(2 if k < d else 1):
                    r, w, builds = 0, (k+1)*unit, j*unit
                    dst = prev[k+j]
                    for l, wt in enumerate(poly(M, k, j)):
                        z, oldw, oldd = dst[s+l]
                        r += z*wt
                        w += oldw*wt
                        builds += oldd*wt
                    opts.append((r, w, builds))
                row.append(max(opts, key=objective))
            rows.append(row)
        prev = rows
    surplus, work, builds = prev[0][0]
    return F(surplus, rate_denom*unit), F(work, unit), F(builds, unit)


def check_adaptive():
    rec = []
    for d in range(4):
        f, w, dbar = optimum(d, 1, False)
        rec.append(f)
        print("Max mean at depth %d   %.12f" % (d, float(1+f)))
    assert rec[2] < F(-1444, 10**6) and rec[3] > F(827, 10**6)
    price = F(228727, 100)
    surplus, work, builds = optimum(T, price, True)
    low = (G*work-C*builds)/SCALE - price*surplus
    assert low > F(1890428, 100000)
    # A realisable lottery over two explicit optimal tables at nearby prices.
    low_rule, high_rule = (optimum(T, x, True) for x in (2287, 2288))
    assert low_rule[0] < 0 < high_rule[0]
    weight = F(14595327, 10**8)
    surplus, w, builds = [(1-weight)*x+weight*y for x, y in zip(low_rule, high_rule)]
    upper = bits(w, builds)[1]
    assert surplus > 0 and low < upper < F(1890431, 100000)
    print("Replacement lower certificate %.10f, feasible upper %.10f bits" %
          (float(low), float(upper)))
    print("Mixture mean minus one %.12g" % float(surplus))


def compare():
    print("Depth    Pr(split A | split B)   usable reserve   offspring   "
          "survival (no cap)   added bits")
    for d in range(T+1):
        q, z, w, builds = fair(T,d)
        assert (q,z) == count_direct(T,d)
        zero, two, m = offspring(q,z)
        assert (m > 1) == (d >= 4)
        print("%5d     %.10f              %.9f      %.9f    %.9f        %.7f" %
              (d, z/q, rho*(1+z/q)/2, m, max(0, 1-zero/two), bits(w, builds)[0]))
    print("All 17 moment calculations match full split count distributions.")
    q, z, w, builds = fair(T, T)
    zero, two, m = offspring(q,z)
    r = zero/two
    assert w == T+F(T*(T-1), 4) and builds == F(T, 2)
    assert F(19,100) < 1-r < F(20,100)
    assert F(996,1000)*m > 1
    assert rho*p < 1-rho
    print("With an independent ordinary charging pair, mean %.10f" %
          float(1+q*(rho*p-(1-rho))))
    upper = p + a/8 + (a-a/8-b/8)/17
    ubar = (B*upper+upper/p-1)/(B-1)
    low = (B*(F(11,64)-F(3,64*17))-1)/(B-1)
    beta = 1 - p*((1-rho)-rho*ubar)
    assert ubar < F(1,7) < low
    assert beta < F(999879,10**6)
    print("Uniform ceilings and floors   %.10f  <  1/7  <  %.10f" % (ubar, low))
    print("Adaptive shallow mean upper bound %.12f" % beta)
    decay = r**128/(1-r)
    assert decay < F(54,10**13)
    assert 1-decay > beta
    assert (1-r)*(1-10**9*decay) > F(1928,10**4)
    assert bits(w, builds)[0]-gh*3*T > F(9715,1000)
    print("128 available lines, bound on loss factor %.12g" % float(decay))
    print("Survival after a billion seasons at least %.9f (Bernoulli bound)" %
          float((1-r)*(1-10**9*decay)))
    print("First-season guaranteed lead %.9f bits" % float(bits(w,builds)[0]-gh*3*T))


def dormant_start():
    # Candidate survival lower bounds found by iterating from all ones, shrinking
    # and rounding. The proof only uses the 17 direct rational inequalities.
    v_num = [1410917, 2025280, 3346920, 5442451, 8172485, 11142555,
             13869439, 16014267, 17483803, 18375925, 18865993, 19117149,
             19242081, 19304483, 19335982, 19351462, 19357819]
    x = [F(n, 10**8) for n in v_num]
    margins = []
    for i, y in enumerate(x):
        step = (98*y + x[max(i-1,0)] + x[min(i+1,T)])/100
        zero, two, m = offspring(*fair(T, i)[:2])
        margins.append(m*step - two*step*step - y)
    assert min(margins) > F(1, 10**9)
    assert min(x) == x[0] and max(x) < F(194,1000)
    cap_error = (1-min(x))**2048
    reserve = x[0]-10**9*cap_error
    assert reserve > F(1387,10**5)
    print("Smallest exact survival certificate slack %.12g" % float(min(margins)))
    print("Dormant founder, 2048 lines, billion-season survival >= %.10f" %
          float(reserve))
    delta = F(9,2048)
    assert delta == p*(1-rho-rho*p)
    assert (1-delta)**10000 < F(8,10**20)
    # Finite record comparison. A price is charged once for the founder.
    slope = F(1890428,100000)*F(1387,10**5)/F(194,1000)
    shadow = gh*B/(2*delta)
    capped = gh*3*T/F(1444,10**6)
    price = F(228727,100)
    assert slope > F(135,100)
    assert price+shadow < 23000 and price+capped < 24500
    print("Slope certificate %.9f. Overheads < 23000 and < 24500 bits." % slope)
    print("Ordinary charger survival after 10000 seasons < 8e-20.")
    print("At 20000 seasons field leads exceed 4000 and 2500 bits respectively.")


def repeated_construction():
    weighted = optimum(16, 1, False, ancestry=True)[0]
    t, beta = F(973,1000), F(998574,10**6)
    live = F(1387,10**5)
    assert weighted < beta
    # Each 1000-season block contributes the same multiplicative upper factor.
    ratio20 = beta**20000/(t**375*live)
    assert ratio20 < F(84,10**8)
    block = beta**1000/t**50
    upward = F(int(block*10**12)+1, 10**12)
    ratio_million = upward**1000/live
    assert ratio_million < F(3,10**24)
    print("Max weighted mean (factor 0.973 at 3+ conversions) %.12f" % weighted)
    print("Conditional chance of any survivor with <= 375 deep seasons in 20000 "
          "at most %.10g" % ratio20)
    print("With <= 50000 in a million at most %.10g" % ratio_million)


def asymptotic():
    f = lambda x: rho*x*x - (1-rho)*x
    top = p+a/2
    assert top == F(9,32)
    assert 1/(1+top) == F(32,41) and 1/(1+p) == F(16,17)
    weight = -f(p)/(f(top)-f(p))
    assert weight == F(4,35)
    assert (f(top)-f(p))/(top-p) == F(45,256)
    print("Asymptotic infimum %.12f bits per station-round" % (gl*weight/2))
    assert gl*weight/2 > F(37869,10**6)
    assert rho*(1+F(11,64)) > 1
    print("Checks passed. Every bound above was compared using rational arithmetic.")


if __name__ == "__main__":
    check_receiver()
    check_adaptive()
    compare()
    dormant_start()
    repeated_construction()
    asymptotic()
