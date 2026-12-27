"""Exact certificates and regression checks for research note 57.
Python 3.10+, standard library. No population simulation or fitted parameters.
"""
from fractions import Fraction as F
from math import comb
from itertools import product

p, u, v = F(1, 16), F(1, 2), F(1, 64)
a, b = u-p, u+p-2*v
pmax, h, mu = p+a/2, p+a/4, F(1, 100)
assert (pmax, h) == (F(9, 32), F(11, 64))


def logbounds(x):
    """Log of x >= 1 by the series for 2 atanh(y)."""
    assert x >= 1
    y = (x-1)/(x+1)
    n = 24
    lo = 2*sum(y**(2*i+1)/(2*i+1) for i in range(n))
    return lo, lo+2*y**(2*n+1)/((2*n+1)*(1-y**2))


def entropy(d):
    x = F(1, 2**d)
    lo, hi = logbounds(1/(1-x))
    l2, h2 = logbounds(F(2))
    return d*x+(1-x)*lo/h2, d*x+(1-x)*hi/l2


pl, pu = entropy(4)
vl, vu = entropy(6)
gl, gu, cl, cu = 1-pu, 1-pl, 1+pl-2*vu, 1+pu-2*vl
assert F('.66270') < gl < gu < F('.66272')
assert F('1.105') < cl < cu < F('1.106')
print('57 | Expanding crossbar')
print('g = %.12f, c = %.12f' % (gl, cl))


def width(f):
    return (p*p+f*(h*h-p*p))/(p+f*(h-p))


def ratio(x):
    return 1+(h-p)*(h+p-x)/(1+p*p+(1-p)*x)


def drift(f):
    return (ratio(width(f))-1)*f*(1-mu-f)-mu*(2*f-1)


def m(q, x):
    return 1+q*(q-x)/(1+x)


# Uniform bounds for the feedback of frequency on load and back.
wp = (h-p)*p*h/((h+p)/2)**2
rp = (h-p)*(1+p*p+(1-p)*(h+p))/(1+p*p)**2
assert wp < F('.086') and rp < F('.134')
assert 8*(1-2*mu)/(1-mu)**4 > 8
assert wp*rp/(8*mu) < F('.15')
lo, hi = F(1, 2), 1-mu
for _ in range(90):
    mid = (lo+hi)/2
    if drift(mid) > 0:
        lo = mid
    else:
        hi = mid
assert drift(lo) > 0 > drift(hi)
xl, xu = width(lo), width(hi)
zl, zu = [p*p+t*(h*h-p*p) for t in (lo, hi)]
assert F('.59460833497') < lo < hi < F('.59460833498')
assert F('.15014586010') < xl < xu < F('.15014586011')
assert F('.01914889530') < zl < zu < F('.01914889531')
assert F('.09784910655')**2 < zl/2 < zu/2 < F('.09784910656')**2
xs, fs = width(F(1,2)), F(1,2)
zs = (p*p+h*h)/2
assert xs == F(137,960) < F(1,7) < xl
assert F('.99523724') < m(p,xu) < m(p,xl) < F('.99523725')
assert F('1.00324714') < m(h,xu) < m(h,xl) < F('1.00324716')
print('W slope <= %.9f, |r slope| <= %.9f, product bound %.9f' %
      (wp,rp,wp*rp/(8*mu)))
print('enabled fraction %.12f, pressure %.12f, twin rate %.12f' % (lo,xl,zl))
print('shuffled pressure %s = %.12f, twin rate %.12f' % (xs,xs,zs))
print('absolute replacement, disabled %.12f, enabled %.12f' % (m(p,xl),m(h,xl)))
print('K/sqrt(s) %.12f' % float(zl/2)**.5)


def ceiling(r):
    return p + a*(r-r*r/2)


assert ceiling(F('.22583386')) < xl < xu < ceiling(F('.22583387'))
assert xs < ceiling(F('.215')) < xl
print('21.5 percent depth, early schedule w limit %.12f' % ceiling(F('.215')))
print('replacement depth fraction in (0.22583386, 0.22583387)')
def minimum_bits(x, g):
    return g/a*p*(x-p)/(p+pmax-x)


assert F('.04285901718') < minimum_bits(xl,gl) < minimum_bits(xu,gu) < F('.04285901719')
assert F('.09851321251') < lo*gl/4 < hi*gu/4 < F('.09851321252')
print('limiting minimum, observed and maximum extra bits per station-round')
print('%.12f, %.12f, %.12f' % (minimum_bits(xl,gl),lo*gl/4,gl/2))
# Ancestral exponent. Use the larger of the two means at the lower load.
theta = logbounds(m(h,xl)/m(p,xu))[1]
logloss = logbounds(1/m(p,xl))[0]
assert logloss/theta > F('.59557') > F('.59')
print('lower bound on log-loss ratio %.12f' % (logloss/theta))
# Check coefficients after squaring, to avoid numerical square roots.
def coeffsq(x,f,z,g):
    return ((1+x)*f*g/10)**2*(z/2)**3


al, au = coeffsq(xl,lo,zl,gl), coeffsq(xu,hi,zu,gu)
sl, su = coeffsq(xs,fs,zs,gl), coeffsq(xs,fs,zs,gu)
assert F('.00004245980419')**2 < al < au < F('.00004245980420')**2
assert F('1.46655436')**2 < al/su < au/sl < F('1.46655437')**2
print('direct and shuffled excess coefficients %.14f, %.14f' %
      (float(al)**.5,float(sl)**.5))
print('ratio %.10f' % float(al/su)**.5)


def audit_dock():
    # Enumerate possible protected and unprotected families, including
    # overflow. The first protected parent is the randomly inspected one.
    count = 0
    for k in range(2,6):
        for cost in (1, 4*k+5):
            for bank in range(cost+1):
                for n in range(k,2*k+1):
                    for protected in product((1,2),repeat=k):
                        for other in product((0,1),repeat=n-k):
                            twin = int(protected[0]==2)
                            paid = int(twin and bank<cost)
                            add = twin-paid
                            next_bank = bank+paid-add*cost
                            raw = sum(protected)+sum(other)
                            accepted = min(raw-paid,2*(k+add))
                            assert 0 <= next_bank <= cost
                            assert (cost+1)*add+next_bank-bank==twin
                            assert k+add <= accepted <= 2*(k+add)
                            count += 1
    print('small batch conservation cases:',count)


audit_dock()
for k in range(16,200):
    assert 2*(k+1)*(k+2)-2*k*(k+1)+1==4*k+5
    assert 2*(k+1)**2+4*(k+1)-2*k*k-4*k==4*k+6

print('\n57 | Fixed distribution of jobs')
# Single changes to a service-blind, pulse-blind timetable.
for j in (0,1,2,None):
    A = a if j is None else a*j-b
    S = u*u-p*p if j is None else (u*u-p*p)*j-(u*u+p*p-2*v*v)
    lower = gl if j is None else gl*j-cu
    upper = gu if j is None else gu*j-cl
    assert 0 < S/A < 1
    assert all(0 < J/A < 5 for J in (lower,upper))
assert F(9,32)-b/17+F(5,8*272) > F(1,4)
assert (F(5,16)*272-1)/271 - pmax > F(1,36)
assert 2*a-b==F(11,32)
# Neutral distribution and variable editing kernel.
def pi(i):
    return F(3,(i+1)*(i+3))-F(3,(i+2)*(i+4))


def up(i):
    return 2*mu*F(i+1,2*i+5)


def down(i):
    return 2*mu*F(i+4,2*i+5)


for i in range(1000):
    assert up(i)+down(i)==2*mu
    assert pi(i)*up(i)==pi(i+1)*down(i+1)
    assert (1-2*mu)**2 > up(i)*down(i+1)
assert F(3,2)*(F(1,2)+F(1,3))==F(5,4)
print('neutral tail 3/((d+1)(d+3)), mean 1.25')


def early(t,d):
    j = min(d,t-2)
    B = t*(t+1)
    W = t+j*t-j*(j+1)//2
    Q = p*B+a*W-b*j
    F2 = (W-j)*u*u+(B-W-j)*p*p+2*j*v*v
    assert Q >= p*B and W<=B/2
    return Q/B,(Q**2-F2)/(B*(B-1)),W,j


def scores(d):
    # T=16 plus the number of extra cells before a geometric stop.
    # Every term is exact. Enclose each partial sum on a fixed grid.
    scale = 10**30
    upto, beta = 640, F(15,16)
    sums = [0]*4
    mass = 1-beta
    for t in range(16,upto+1):
        q,z,W,D = early(t,d)
        for i,y in enumerate((q,z,W,D)):
            sums[i] += int(y*mass*scale)
        mass *= beta
    n = upto-15
    tail = beta**n
    assert mass==(1-beta)*tail
    # Conditional on T>=upto+1, T=upto+1+G, EG=15, Var(G)=240.
    tbar = upto+1+15
    Bt = tbar*(tbar+1)+240
    eps = F(n,scale)
    q,z,W,D = (F(y,scale) for y in sums)
    q1,z1,W1,D1 = (y+eps+tail*bound for y,bound in
                    zip((q,z,W,D),(1,1,Bt,tbar)))
    return q,q1,z,z1,z/q1,z1/q,gl*W-cu*D1,gu*W1-cl*D


star = scores(10**6)  # no truncation of the schedule on the enumerated part
ql, qu, za, zb, wl, wu, jl, ju = star
assert all(0 < hi-lo < F(1,10**10) for lo,hi in zip(star[::2],star[1::2]))
assert p < wl < wu < pmax
assert jl <= gl*615-cu*29 <= gu*615-cl*29 <= ju
# E T=31, E B=1232, E W*=E B/2-1. The leading coefficient
# at optimality for the fixed distribution is (1+W) z J / 4.
print('A: q %.12f, z %.12f, W %.12f, J %.10f' % (ql,za,wl,jl))
print('leading coefficient for excess / S^2 %.12f' % ((1+wl)*za*jl/4))
print('d | w of inherited timetable | J | upper w of any blind timing | mass needing more')
for d in (0,2,8,14,25,40,62,110):
    q0,q1,z0,z1,w0,w1,j0,j1 = scores(d)
    if d == 0:
        assert wu-F(5,8)*(wl*q0-z1)/qu < F('.236')
    upper = wu-(ql-q1)/(36*qu)
    tail = F(15,16)**max(0,d-13)
    assert q1 < ql and z1 < za and w1 < upper < wl and j1 < jl
    assert max(w1-w0,j1-j0) < F(1,10**10)
    print('%3d   %.12f    %11.6f    %.12f    %.10f' % (d,w0,j0,upper,tail))
print('All certificates passed.')
