"""Exact finite identities, plus numerical checks for the information comparisons."""
from fractions import Fraction as F
from math import log2, fsum, isclose, sqrt
from random import Random
from itertools import product

rng = Random(211203)


def law(n):
    raw = [rng.randint(1,10) for _ in range(n)]
    return tuple(F(x,sum(raw)) for x in raw)


def transpose(j):
    return tuple(zip(*j))


def marg(j):
    return tuple(map(sum,j))


def classes(j):
    keys = []
    for row in j:
        if sum(row):
            keys.append(tuple(x/sum(row) for x in row))
        else:
            raise ValueError("Discard null labels first")
    unique = list(dict.fromkeys(keys))
    return [unique.index(t) for t in keys]


def reduce_joint(j):
    a,b = classes(j),classes(transpose(j))
    m = [[F(0) for _ in set(b)] for _ in set(a)]
    for i,row in enumerate(j):
        for k,x in enumerate(row):
            m[a[i]][b[k]] += x
    u,v = marg(j),marg(transpose(j))
    p,q = marg(m),marg(transpose(m))
    for i,row in enumerate(j):
        for k,x in enumerate(row):
            assert x == m[a[i]][b[k]] * u[i]/p[a[i]] * v[k]/q[b[k]]
    return tuple(map(tuple,m))


def refine_rows(j,rows):
    return tuple(tuple(w*x for x in r) for ws,r in zip(rows,j,strict=True) for w in ws)


def H(p):
    return -fsum(x*log2(x) for x in p if x)


def Hhalf(p):
    return 2*log2(fsum(sqrt(x) for x in p))


def I(j):
    return H(marg(j))+H(marg(transpose(j)))-H(x for row in j for x in row)


def R(j):
    return I(j)*Hhalf(marg(j))/H(marg(j))


def same(x,y):
    assert isclose(x,y,abs_tol=1e-10,rel_tol=1e-10),(x,y)


def trial(n,m):
    # Start with any law; decorate both ends independently.
    raw = law(n*m)
    j = tuple(raw[k:k+m] for k in range(0,n*m,m))
    a = [law(rng.randint(1,3)) for _ in range(n)]
    b = [law(rng.randint(1,3)) for _ in range(m)]
    fine = refine_rows(j,a)
    both = transpose(refine_rows(transpose(fine),b))
    core = reduce_joint(j)
    assert reduce_joint(both)==core
    assert reduce_joint(transpose(both))==transpose(core)
    same(I(both),I(core))
    # Compare the entire consequence distribution for a random response test.
    g = [law(3) for r in fine]
    coarse = []
    start = 0
    for weights in a:
        coarse.append(tuple(sum(w*g[start+h][i] for h,w in enumerate(weights))
                            for i in range(3)))
        start += len(weights)
    def results(j,f):
        return tuple(tuple(sum(x*y[k] for x,y in zip(col,f,strict=True))
                           for k in range(3)) for col in transpose(j))
    assert results(j,coarse)==results(fine,g)
    # Maximum for every linear price can be computed at a deterministic subset.
    z = [rng.randint(-5,5) for i in range(m)]
    def support(j):
        return sum(max(0,sum(x*y for x,y in zip(row,z))) for row in j)
    assert support(j)==support(fine)
    return I(j),H(marg(j))

def perfect(p):
    return tuple(tuple(x*int(i==k) for k in range(len(p))) for i,x in enumerate(p))


def combine(x,y):
    return tuple(tuple(a*b for a,b in product(r,s)) for r,s in product(x,y))


def reference(p,t):
    return tuple((x*(1-t),)+tuple(t*z for z in row) for x,row in zip(p,perfect(p)))


def blank(q):
    return tuple((x,) for x in q)

for trial_id in range(200):
    trial(rng.randint(2,5),rng.randint(2,5))
print("200 finite tables: exact reconstruction, transpose, response laws and binary envelopes passed.")


def read(n,m):
    x = law(n*m)
    return tuple(x[i:i+m] for i in range(0,n*m,m))


for k in range(120):
    a,b = read(3,4),read(2,3)
    if I(a)<I(b):
        a,b = b,a
    p,q = marg(a),marg(b)
    t = F((I(a)-I(b))/(2*H(p))).limit_denominator(10**7)
    assert t>0
    c,d = reference(p,t),blank(q)
    same(I(c),float(t)*H(p))
    same(I(combine(c,b)),I(c)+I(b))
    same(I(combine(a,d)),I(a))
    assert I(combine(a,d))>I(combine(c,b))>I(combine(d,b))
    assert I(combine(a,d))>I(combine(b,d))
print("120 product comparisons with a strictly interior positive reference passed.")

p=(F(49,100),F(49,100),F(2,100))
q=(F(3,4),F(1,8),F(1,8))
a,b = perfect(p),perfect(q)
assert R(a)<R(b) and I(a)>I(b)
c,d=reference(p,F(1,50)),blank(q)
assert I(a)>I(b)+I(c)
print("Rescaled rule: first alone %.9f, second alone %.9f" % (R(a),R(b)))
print("Rescaled rule after common blank: first %.9f, second %.9f" %
      (R(combine(a,d)),R(combine(b,d))))
# More direct common blank reversal uses a large uniform target.
for n in (2,10,100,1000):
    def appended(j):
        u = marg(j)
        return I(j)*(Hhalf(u)+log2(n))/(H(u)+log2(n))
    if appended(a)>appended(b):
        print("Reversal after identical blank on",n,"uniform cases: %.9f vs %.9f" %
              (appended(a),appended(b)))
        break
else:
    raise AssertionError()
j = ((F(1,2),F(0)),(F(0),F(1,2)))
k = refine_rows(j,[(F(1,2),F(1,2)),(F(1),)])
assert reduce_joint(k)==j
same(I(j),I(k))
print("Unreported private split: fixed information %.6f -> %.6f, rescaled %.6f -> %.6f"%
      (I(j),I(k),R(j),R(k)))
print("All checks passed.")
