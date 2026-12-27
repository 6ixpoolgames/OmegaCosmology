"""Exact checks for notes 60 through 62. Python 3.10+, standard library only.

The decimals in the output are for orientation. Tests of inequalities in the
full-size example use integers and fractions. horizon.py is a separate
floating-point illustration.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, log2

T, K, PRICE = 1536, 960, 32
TAIL = "VH" * 4
L = T - len(TAIL)
ROWS, COLS = ((0, 1), (2, 3)), ((0, 2), (1, 3))
EDGES = {"H": ROWS, "V": COLS}
STATES = list(combinations(range(4), 2))


def category(x):
    return 0 if x in ROWS else 1 if x in COLS else 2


def outputs(x, pairing):
    """Labelled products and outgoing positions for one exact layer."""
    choices = []
    for i, j in pairing:
        b = (i in x) + (j in x)
        choices.append("AB" if b != 1 else "AB" + ("+" if j in x else "-"))
    for labels in product(*choices):
        y = set(x)
        for code, edge in zip(labels, pairing):
            if code in "+-":
                y.symmetric_difference_update(edge)
        yield labels, tuple(sorted(y)), sum(c in "+-" for c in labels)


def suffix(schedule):
    # Count completions by number of delivered components for each start.
    d = {x: Counter({0: 1}) for x in STATES}
    for step in reversed(schedule):
        e = {x: Counter() for x in STATES}
        for x in STATES:
            for _, y, r in outputs(x, EDGES[step]):
                for m, v in d[y].items():
                    e[x][m + r] += v
        d = e
    return d


def counts(schedule):
    # Class 0 is in the same row, 1 same column, 2 on a diagonal.
    j, c, d = 1, 1, 1
    for step in reversed(schedule):
        if step == "H":
            j, c, d = 4*j, 5*c+4*d, 4*c+5*d
        else:
            j, c, d = 5*j+4*d, 4*c, 4*j+5*d
    return j, c, d


def all_paths(prefix=L, tail=TAIL):
    """Weight by delivered components, including all six launches."""
    d = suffix(tail)
    hot, cold = Counter(), Counter()
    for x in STATES:
        (cold if x in ROWS else hot).update(d[x])
    out = [0]*(2*(prefix+len(tail))+1)
    for m, w in cold.items():
        out[m] += w << (2*prefix)
    v = 1 << (2*prefix)
    for m in range(2*prefix+1):
        for b, w in hot.items():
            out[b+m] += w*v
        if m < 2*prefix:
            v = v*(2*prefix-m)//(2*(m+1))
    return out


def ceiling(prefix=L, tail=TAIL):
    j, c, d = counts("H"*prefix+tail)
    assert c+d > 2*j
    # F is the best conditional launch entropy with average split <= 2/3.
    return 2*(j+c+d), 54*j*(c+d)**2


def local_checks():
    # Verify the size of each charge- and number-preserving output sector.
    for path in product(range(2), repeat=2):
        n, right = sum(path), path[1]
        allowed = [(z, code) for z in product(range(2), repeat=2)
                   for code, q in zip("AB+-", (0, 0, 1, -1))
                   if sum(z) == n and z[1]+q == right]
        assert len(allowed) == 2 + (n == 1)
    for pairing in EDGES.values():
        for x in STATES:
            for record, y, r in outputs(x, pairing):
                back = set(y)
                for code, edge in zip(record, pairing):
                    if code in "+-":
                        back.symmetric_difference_update(edge)
                assert tuple(sorted(back)) == x
                assert (len(list(outputs(x, pairing))) == 4) == (x in pairing)
    for n in range(6):
        for letters in product("HV", repeat=n):
            s = "".join(letters)
            q, d = counts(s), suffix(s)
            assert all(sum(d[x].values()) == q[category(x)] for x in STATES)
            exact = sum(d.values(), Counter())
            for prefix in range(n+1):
                if s[:prefix] == "H"*prefix:
                    assert [exact[i] for i in range(2*n+1)] == all_paths(prefix, s[prefix:])
    # The 2-step horizontal and vertical chain has a strictly positive square.
    for x in STATES:
        reached = {x}
        for pairing in (ROWS, COLS)*2:
            reached = {y for z in reached for _, y, _ in outputs(z, pairing)}
        assert reached == set(STATES)
    print("Conservation sectors, reversibility and all 63 short schedules passed.")


def atan_inv(n):
    z = F(1, n)
    s = sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(16))
    return s, s+z**33/33


def log_interval(x):
    """Bit logarithm for small rationals via the atanh series."""
    x, k = F(x), 0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1

    def ln(y):
        v = (y-1)/(y+1)
        a = 2*sum(v**j/j for j in range(1, 41, 2))
        return a, a+2*v**41/(41*(1-v*v))
    lo, hi = ln(x)
    a, b = ln(F(2))
    return k+lo/b, k+hi/a


def constants():
    # Machin's formula. Bound cos(pi/sqrt(2)) by alternating partial sums.
    al, ah = atan_inv(5)
    bl, bh = atan_inv(239)
    lo, hi = F("3.14159265358979323"), F("3.14159265358979324")
    assert lo < 16*al-4*bh < 16*ah-4*bl < hi

    def cos_series(x, n):
        return sum((-x*x/2)**i/factorial(2*i) for i in range(n+1))

    a, b = F("0.40142496676"), F("0.40142496678")
    assert a < (1-cos_series(lo, 14))/4 < (1-cos_series(hi, 15))/4 < b
    # H(a,a,1-2a) is decreasing here.
    g = -2*b*log_interval(b)[1]-(1-2*b)*log_interval(1-2*b)[1]-1
    upper_g = -2*a*log_interval(a)[0]-(1-2*a)*log_interval(1-2*a)[0]-1
    assert F("0.5190414118") < g < upper_g < F("0.5190414121")
    beta = F("1.29299733")
    assert beta < g/b < upper_g/a < F("1.29299734")
    assert log_interval(6)[1] < F("2.584963")
    assert log_interval(F(3, 2))[1] < F("0.584963")
    print("Physical hop probability in (0.40142496676, 0.40142496678)")
    print("Excess bits per expected delivered part in (1.29299733, 1.29299734)")
    return a, b, beta


def binomial_less(n, p, k):
    v, w = p.numerator, p.denominator
    a, z = (w-v)**n, 0
    for t in range(k):
        z += a
        a = a*(n-t)*v//((t+1)*(w-v))
    return F(z, w**n)



def root3(x):
    t = 1 << ((x.bit_length()+2)//3)
    while True:
        u = (2*t+x//(t*t))//3
        if u >= t:
            assert t**3 <= x < (t+1)**3
            return t
        t = u


def bits(x):
    """Outward interval using 60 leading bits and exact integer powers."""
    shift = max(0, x.bit_length()-60)
    top = x >> shift
    return (shift+F((top**1000).bit_length()-1, 1000),
            shift+F(((top+1)**1000).bit_length(), 1000))


def frontier(n, f3, weights):
    lower, upper = bits(n)
    a, b = (x/3 for x in bits(f3))
    assert F("4272.992") < a and b < F("4272.994")
    assert F("595.199") < lower-b and upper-a < F("595.202")
    assert F("1.29299733")*K+2*T-b-PRICE > F("8.28")
    assert (n**3) > f3*2**(3*595) and n**3 < f3*2**(3*596)
    # An independent choice between operation and retirement adds a lottery.
    # At price 596 the relative partition factor is < 3/5.
    assert (5*n)**3 < 27*(f3 << (3*596))
    z = F("1.001446")
    assert z**K > 4
    assert z**16*((2+z)/3)**(2*L) < F(9, 2)
    assert 1+F(3, 5)*F(9, 2) < 4
    print("Independent lottery, price >=596: all-horizon root advantage <=2 bits.")
    assert weights[-1] == 2
    assert 2*T*5 == 16*K
    def characteristic(x):
        return x**5 - 2*sum(x**i for i in range(1, 5))-4
    assert characteristic(F("3.00818554")) < 0 < characteristic(F("3.00818555"))
    print("Threshold in (595.199, 595.202). Growth factor in (3.00818554, 3.00818555).")

    # Certify three seasons by bounding 2^V by integer intervals.
    root = root3(f3 << (3*PRICE))
    z1 = [n//(root+1), 1+n//root]
    prefix = [0]
    for v in weights:
        prefix.append(prefix[-1]+v)
    z2 = [[], []]
    for side in (0, 1):
        powers = [z1[side]**i for i in range(5)]
        for carry in range(K):
            bins = [prefix[max(0, min(len(weights), i*K-carry))] for i in range(6)]
            value = sum((bins[i+1]-bins[i])*powers[i] for i in range(5))
            z2[side].append(value//(root+1-side)+side)
            assert z2[side][-1] > 1
    assert bits(z2[0][0])[0] > 1126
    sums, central, two, peak = [], [], [], []
    for z in z2:
        powers = [z[0]**i for i in range(3)]
        future = [1 if m < K else powers[m//K-1]*z[m % K]
                  for m in range(len(weights))]
        masses = [p*v for p, v in zip(weights, future)]
        sums.append(sum(masses))
        two.append(sum(masses[2*K:3*K]))
        central.append(sum(masses[2*K:2*K+24]))
        peak.append(max(future[2*K:2*K+24]))
    assert (sums[1]-two[1])*2**125 < sums[0]
    assert (sums[1]-central[1])*2**35 < sums[0]
    lv = bits(sums[0])[0]-b-PRICE
    uv = bits(sums[1])[1]-a-PRICE
    low_h = (1-F(1, 2**35))*(bits(sums[0])[0]-bits(peak[1])[1])-b-PRICE
    # The event of missing two children has mass e < 2^-125.
    # h(e)+e log N < 2^-100 by h(e)<=e log2(euler/e).
    high_h = bits(sum(weights[2*K:3*K]))[1]+F(1, 2**100)-a-PRICE
    print("Three-season horizon, initial net strictly between -230.022 and -230.008 bits.")
    print("Full three-season gain in [2022.769, 2022.771] bits.")
    assert F("2022.769") <= lv < uv < F("2022.771")
    assert F("-230.022") < low_h < high_h < F("-230.008")
    print("Two builders in season one under the three-season optimum with error < 2^-125.")

def survival_bounds(a, b, beta):
    k = 837
    rho = F(1001, 1000)
    g_lo, g_hi = F(".5190414118"), F(".5190414121")
    beta_hi = F("1.29299734")
    assert F(4, 3)*T*b < k
    fail = binomial_less(2*L, F(2, 5), k)
    assert fail < F(1, 10**22) and 2*L*a/k-1-fail > F(".46")
    assert 4*k <= 2*T+k-1 < 5*k and 2*k-1 <= 2*L
    assert 2*T - 2*L < k
    log6_lo, log6_hi = log_interval(6)
    slow = (1 + beta_hi*(k+2*k*(rho-1)+16*b+k*fail)
            - log6_lo - F(4, 3)*T*g_lo - PRICE)
    fast = (2*L-F(4, 3)*T)*g_lo-log6_hi-PRICE
    assert slow < F("-3.87") and fast > F("488.60")
    print(f"837 parts, slow upper {float(slow):.7f}, fast lower {float(fast):.7f} bits/job")
    chi = F(PRICE, T)
    for name, qlo, qhi, cut in (
            ("uniform fixed", g_lo, g_hi, F(".55134")),
            ("optimised unsorted", *log_interval(F(3, 2)), F(".61932"))):
        lo, hi = (F(4, 3)*qlo+chi)/beta_hi, (F(4, 3)*qhi+chi)/beta
        assert cut < lo < hi < cut+F(".00001")
        print(f"Sharp boundary with {name} rival, k/T in ({float(cut):.5f}, {float(cut+F(1, 100000)):.5f})")


def main():
    local_checks()
    a, b, beta = constants()
    upper = F("2.584963")+(F(4, 3)*T+F(2, 3)*len(TAIL))*F("0.584963")
    gain = beta*K-upper-PRICE
    print(f"Simple lower bound at replacement after {PRICE} bits: {float(gain):.8f}")
    assert gain > 5
    for p in (F(2, 5), F(1, 3)):
        fail = binomial_less(2*L, p, K)
        drift = 2*L*p/K-1-fail
        print(f"Early split p >= {p}: shortfall probability <= {float(fail):.9g}, "
              f"net growth bound {float(drift):.8f}")
        assert drift > F("0.04")
    assert F(4, 3)*T*b/K < F(".857")
    assert 2*L*a/K-1-binomial_less(2*L, F(2, 5), K) > F(".277")
    n, f3 = ceiling()
    j, c, d = counts("H"*L+TAIL)
    print(f"Live maximum {log2(n):.9f}  unsorted {log2(f3)/3:.9f}  "
          f"threshold {log2(n)-log2(f3)/3:.9f}")
    print(f"Uniform launch rival {log2(216*j*c*d)/3:.9f}")
    print(f"Sharper replacement margin >= {float(beta)*K-(log2(f3)/3-2*T)-PRICE:.8f}")
    paths = all_paths()
    assert sum(paths) == n
    assert 2*j*2**1770 < n
    loss = F(sum(paths[:K]), n)
    rate = F(sum(m*w for m, w in enumerate(paths)), K*n)
    assert loss < F(".008") and rate-1-loss > F(".057")
    assert F("0.99228") < F(sum((m//K)*w for m, w in enumerate(paths)), n) < F("0.99229")
    assert F("0.5185")/F(".402")*K+F(".9999")*2*T-F("4272.994")-PRICE > 4
    print(f"Last season, loss {float(loss):.9g}, mean parts / k {float(rate):.9f}")
    print(f"Last season, expected complete copies at zero carry "
          f"{float(F(sum((m//K)*w for m, w in enumerate(paths)), n)):.9f}")
    frontier(n, f3, paths)
    survival_bounds(a, b, beta)
    print("Checks passed.")


if __name__ == "__main__":
    main()
