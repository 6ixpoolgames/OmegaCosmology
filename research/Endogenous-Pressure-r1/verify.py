"""Certificates for research note 56. Python 3.10+, standard library only.
All inequalities are checked using integers and rational bounds. Decimal
output is for reading. No large population is simulated.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

T, B, K = 16, 272, 10**8
p, u, v = F(1,16), F(1,2), F(1,64)
a, b = u-p, u+p-2*v
mu = F(1,100)
alpha, h, floor_weight = F('.145'), F('.1696'), F('.002')
V = [F(x,10**8) for x in (203145,549047,1607962,4102978,8828662,
     16288014,26321361,38043215,50186575,61621070,71676021,80121020,
     86965823,92293843,96193422,98742184,100000000)]


def log_interval(x):
    assert x > 0
    z = (x-1)/(x+1)
    n = 22
    y = 2*sum(z**(2*i+1)/(2*i+1) for i in range(n))
    err = 2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z))
    return y-err, y+err


def entropy(k):
    x = F(1,2**k)
    lo, hi = log_interval(1/(1-x))
    l2, h2 = log_interval(F(2))
    return k*x+(1-x)*lo/h2, k*x+(1-x)*hi/l2


pl, ph = entropy(4)
vl, vh = entropy(6)
gl, gh, cl, ch = 1-ph, 1-pl, 1+pl-2*vh, 1+ph-2*vl
SCALE = 10**18
G, C = int(gl*SCALE), int(ch*SCALE)+1


def fixed(d, t=T):
    """Build in the first d rounds, irrespective of commands."""
    B0 = t*(t+1)
    W = t + d*t - d*(d+1)//2
    A = B0*p + a*W - b*d
    S = (W-d)*u*(1-u)+(B0-W-d)*p*(1-p)+2*d*v*(1-v)
    return (A/B0, (A*A+S-A)/(B0*(B0-1)), gl*W-ch*d, gh*W-cl*d)


def fair_rates():
    # Conditional on each fair boundary word, count workshop and conversion
    # slots. Combine the second factorial moments, including word variance.
    totals = [[0,0,0,0] for _ in range(17)]
    for word in range(1<<16):
        gains = [15-i for i in range(16) if word & (1 << i)]
        W = T
        for d,row in enumerate(totals):
            if 0 < d <= len(gains):
                W += gains[d-1]
            D = min(d,len(gains))
            A64 = 4*B+28*W-34*D
            squares = (W-D)*32**2+(B-W-D)*4**2+2*D
            row[0] += A64
            row[1] += A64*A64-squares
            row[2] += W
            row[3] += D
    result = []
    for row in totals:
        A64, fact2, W, D = [F(i,1<<16) for i in row]
        result.append((A64/(B*64),fact2/(B*(B-1)*64**2),gl*W-ch*D))
    return result


rates = fair_rates()


@lru_cache(None)
def poly(k,j):
    """One round of split count weights, denominator 64**17."""
    row = [1]
    for x in [32]*(k+1-j) + [1]*(2*j) + [4]*(16-k-j):
        old, row = row, [0]*(len(row)+1)
        for i,val in enumerate(old):
            row[i] += (64-x)*val
            row[i+1] += x*val
    assert len(row)==18 and sum(row)==64**17
    return tuple(row)


def dp(d,x,price=1,charge=False):
    """Upper bound on sup price*(z-x*q) minus extra bits if charged."""
    den = B*(B-1)*x.denominator
    final = [price*SCALE*s*((s-1)*x.denominator-x.numerator*(B-1))
             for s in range(B+1)]
    prev = [final]*(d+1)
    unit = 1
    for t in reversed(range(T)):
        unit *= 64**17
        out = []
        for k in range(min(d,t)+1):
            row = []
            choices = [(poly(k,j), prev[k+j],
                        den*unit*(G*(1+k)-C*j) if charge else 0)
                       for j in range(2 if k<d else 1)]
            for s in range(17*t+1):
                row.append(max(sum(w*n for w,n in zip(weights, dst[s:s+18]))-cost
                               for weights,dst,cost in choices))
            out.append(row)
        prev = out
    return F(prev[0][0],den*unit*SCALE)


def controls():
    capped = dp(2,F('.131'))
    triple = dp(3,F('.16'))
    assert capped < 0 and triple < F('-.0016')
    assert fixed(7)[1] / fixed(7)[0] > F('.20')
    assert fixed(4)[1] / fixed(4)[0] > F('.166')
    assert fixed(2)[3] < F('27.62')
    print("Max z - .131 q, cap two     % .12f" % capped)
    print("Max z - .160 q, cap three   % .12f" % triple)
    q,z,jlo,jhi = fixed(14)
    w = z/q
    print("Early 14: q %.12f  w %.12f  J %.12f" % (q,w,jlo))
    for x,L,threshold in [(F('.16'),2200,F('22.98')),
                          (F('.20'),2800,F('36.59')),
                          (F('.24'),4000,F('62.13')),
                          (F('.25'),4500,F('72.15')),
                          (w,80000,jhi-F(2,10**9))]:
        lower = -dp(T,x,L,True)
        assert lower > threshold
        print("x %.12f, price %5d, certified J >= %.12f" % (x,L,lower))
    upper = dp(T,w)
    assert 0 < upper < F(45,10**16)
    print("Best unrestricted z - w q at early-14 pressure %.10g" % upper)
    assert F(1,1)<b/a<2 and gh<cl<ch<2*gl
    assert ch-gl<5*(b-a) and ch<5*b and gh<5*a
    av = u*(1-u)-p*(1-p)
    bv = u*(1-u)+p*(1-p)-2*v*(1-v)
    assert 1 < bv/av < 2
    assert 0 < jhi-jlo < F(1,10**14)


def tangent_test():
    # Check log(m_i(x)*(P V)_i/V_i) >= alpha*(h-x), over the continuum.
    # Each left side is convex. Lower-bound by a tangent near its minimum
    # after adding alpha*x. Even the location is found by rational operations.
    gaps = []
    for i,(q,z,j) in enumerate(rates):
        next_v = (1-2*mu)*V[i]+mu*(V[max(i-1,0)]+V[min(i+1,16)])
        def slope(x):
            return alpha-(q+z)/((1+x)*((1-q)*(1+x)+q+z))
        left, right = F(0),F(1)
        for _ in range(27):
            point = (left+right)/2
            if slope(point)>0:
                right = point
            else:
                left = point
        m = 1-q+(q+z)/(1+point)
        y = log_interval(m*next_v/V[i])[0] + alpha*(point-h)
        gaps.append(y+min(-point*slope(point),(1-point)*slope(point)))
        assert q>=F('.088') and q<=F('.17') and z/q<=F('.1722')
        assert j >= 41-4200*(F('.1722')*q-z)
        assert q-z>F(1,16)
    assert min(gaps)>0 and min(V)>=floor_weight and max(V)<=1
    print("All 17 continuum inequalities, least tangent slack %.11f" % min(gaps))
    print("Fair caps d, q, w, J")
    for i,(q,z,j) in enumerate(rates):
        print("%2d   %.10f   %.10f   %.8f" % (i,q,z/q,j))


def exp_below(x):
    # Positive Taylor polynomial. A lower bound on exp(x) for x >= 0.
    assert x>=0
    term = s = F(1)
    for j in range(1,240):
        term *= x/j
        s += term
    return s


def fast():
    # Conditional log correction, bounded population and uniform season.
    assert exp_below(F(7)) > 1000 and exp_below(F(8)) > 2000
    assert 8 < 10*(1-F(1,2000))**2
    penalty = F(28,1)/(K*floor_weight)
    low = h - (penalty+F(7,100000))/alpha
    assert low >= F('.16815')
    error = F('.00041')
    assert 2 < error**2*K*(1-F(15,16)**2)
    W = F('.1722')
    def band(x):
        return (low-x-error)/(W-x) - (error/(F('.20')-W))**2
    min1, min2 = band(F(1,7)),band(F('.164'))
    cap = (error/(F(1,7)-F('.131')))**2
    assert min1 > F('.84') and min2 > F('.45') and cap < F('.0012')
    j_floor = 41*(1+low)-2*4200*F('.17')*(W-low+error)
    j_cap = F('27.62')*(1+F('.131')+error)
    assert j_floor-j_cap > 10
    print("Fast reuse. Average expected load >= %.10f" % low)
    print("Frequency bounds, broad band >= %.9f, two-build control <= %.9f" %
          (min1,cap))
    print("Narrow band >= %.9f" % min2)
    print("Joint excess bits per slot-season >= %.8f, capped <= %.8f" %
          (j_floor,j_cap))


def blind():
    phi = [z-F('.1602')*q for q,z,_ in rates]
    mean = sum(phi)/len(phi)
    assert all(sum(phi[:i])<0 for i in range(1,18))
    # Inverse of the path Laplacian on centred vectors, via edge flows.
    energy = sum((sum(phi[:i])-i*mean)**2 for i in range(1,17))
    series = energy/(mu*(2-4*mu))
    assert series < F('.1634')
    sigma = F('.0000572')
    noise = F('.000345')
    qmin = F('.088')
    assert sigma**2*K >= 2*series
    assert noise**2*K*(1-(1-qmin)**2) >= 2
    rms = sigma/qmin + noise
    upper = (rms/(F('.164')-F('.1602')))**2
    assert rms < F('.001') and upper < F('.07')
    print("Blind assignment. Energy bound %.9f  frequency <= %.9f" %
          (series, upper))


def slow():
    start = F('.164')
    lim = F('.1665')
    delta, lam = F('.0008'), F('.0004')
    assert alpha*(h-start)>=delta
    growth = (1+delta)*(1-lam)
    # 1,000-step blocks use a rational floor to keep denominators short.
    block = F(int(growth**1000 * 10**10), 10**10)
    assert block**25>20000
    A = lam*K*(floor_weight-(1+start)/20000)
    late = 1/exp_below(A)
    diff = lim-start-F('.17')*(F('.1722')-start)
    over = 25000/exp_below(K*diff**2/(2*(1+start)))
    capped = 25000/exp_below(K*F('.00185')**2/(2*(1+start)))
    assert late+over<F(1,10**18) and capped < F(1,10**59)
    assert start-F(8*50000,K)>=F('.16')
    assert (1+alpha*(h-lim))*(1-lam)>1
    fail = 50001/exp_below(lam*K*floor_weight)
    assert F('.0016')/F('1.16')>F('.00137')
    escape = 2*K/exp_below(F('.00137')*50000)
    assert fail<F(1,10**29) and escape < F(4,10**22)
    assert escape*2**24 < F(6,10**15)
    print("Slow release. Late <= %.5g, overshoot <= %.5g, cap-three hit <= %.5g"
          % (late, over, capped))
    print("From the crossing. Continued edits, extinction <= %.5g" % fail)
    print("All stop past three, survival <= %.5g" % escape)
    print("Any descendant with <=24 actual depth-four seasons <= %.5g" %
          (escape*2**24))


def global_optimum():
    aq,bq = u*u-p*p,u*u+p*p-2*v*v
    assert all(0 < val < 1 for val in
               (bq/b, (bq-aq)/(b-a), (2*aq-bq)/(2*a-b), aq/a))
    assert B == T*(T+1) and (T+1)*p+a-b > F(1,2)
    assert (cl/gl) > b/a and (cl-gh)/(b-a) > F('.63')
    assert min((2*gl-ch)/(2*a-b),cl/b,gl/a)>F('.63')
    assert gh/(4*(p+a/2)) < F('.59')
    q,z,lo,hi = fixed(T-2)
    assert hi/(2*q) < F('.59')*B
    # A profitable change in the final round, conditional on zero earlier splits.
    init = (T+1)*p+(T-1)*a
    assert 2*init-b-bq/b < (B-1)*z/q
    # Independent checks of the continuation values in units of J.
    def binom(n, rate):
        return [comb(n,i)*rate**i*(1-rate)**(n-i) for i in range(n+1)]
    total = 0
    for k in range(1,7):
        old = [F(0)]*(k+1)
        for _ in range(5):
            future=[]
            for extra in range(k+1):
                y=k+extra
                for i,born in enumerate(binom(k,z)):
                    for j,held in enumerate(binom(extra,1-q)):
                        y+=born*held*old[min(i+j,k)]
                future.append(y)
            assert all(0 <= y-x <= 1/q for x,y in zip(future, future[1:]))
            total+=k
            old=future
    print("Common optimum and Lipschitz checks: %d marginal continuation values." % total)


def general():
    # Conditional lower tail, station law and distinct phase boundaries.
    assert F(1,2)*F(2,5)**2*p == F(1,200)
    assert F(1,5)*p*272-1 >= p*272/8
    for t in (32,48,64,80,100):
        size=t*(t+1)
        L = p*size
        U = size*F(9,32)-b*t+F(5,8)
        bound = 5*8/L*(U+1+L/8)*(U-L)/exp_below(F(size,200))
        print("T %3d, maximum possible loss bound <= %.9g bits" % (t,bound))
        if t==64:
            assert bound<F('.00021')


if __name__=="__main__":
    controls()
    tangent_test()
    fast()
    blind()
    slow()
    global_optimum()
    general()
    print("All assertions passed. Values shown in decimal are rounded.")
