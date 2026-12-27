"""Finite illustrations of the decision and grouping identities. No dependencies."""
from fractions import Fraction as F
from math import log2, fsum
from random import Random
from itertools import product
rng = Random(21122026)


def distribution(n):
    a = [rng.randint(0,6) for _ in range(n)]
    if sum(a)==0:
        a[0]=1
    return tuple(F(x,sum(a)) for x in a)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def mean(p,q):
    return tuple((x+y)/2 for x,y in zip(p,q,strict=True))


def H(p):
    return -fsum(x*log2(x) for x in p if x)


def gini(p):
    return 1-dot(p,p)


def gain(fun,p,q):
    return fun(mean(p,q))-(fun(p)+fun(q))/2


def value(p,menu):
    return max(dot(p,x) for x in menu)


def recurring(p,rows):
    return tuple(m*s for m,r in zip(p,rows,strict=True) for s in r)


def response(menu,rows):
    coarse = []
    for action in menu:
        i = 0
        entry = []
        for row in rows:
            entry.append(dot(row,action[i:i+len(row)]))
            i+=len(row)
        coarse.append(entry)
    return coarse


n_test=0
for j in range(360):
    n=rng.randint(2,6)
    p,q=distribution(n),distribution(n)
    rows=[distribution(rng.randint(1,5)) for _ in p]
    x,y = recurring(p,rows),recurring(q,rows)
    assert abs(H(x)-H(p)-sum(m*H(r) for m,r in zip(p,rows)))<1e-12
    assert abs(gain(H,x,y)-gain(H,p,q))<1e-12
    for k in range(3):
        menu=[[F(rng.randrange(11),10) for _ in x] for _ in range(rng.randint(2,6))]
        coarser = response(menu,rows)
        for f,c in ((x,p),(y,q),(mean(x,y),mean(p,q))):
            assert value(f,menu)==value(c,coarser)
        assert -gain(lambda w:value(w,menu),x,y)>=0
        n_test+=1
print(f"{n_test} exact menu comparisons, 360 conditional refinements and entropy recursions passed.")
p,q=(F(1),F(0)),(F(0),F(1))
rows=[(F(1,2),F(1,2)),(F(1),)]
x,y=recurring(p,rows),recurring(q,rows)
print("Full breadth before/after refinement in bits:",H(mean(p,q)),H(mean(x,y)))
print("Fair signal, Shannon:",gain(H,p,q),gain(H,x,y))
print("Fair signal, Gini:",gain(gini,p,q),gain(gini,x,y))
assert gain(gini,p,q)==F(1,2) and gain(gini,x,y)==F(3,8)
assert gain(H,p,q)==gain(H,x,y)==1.
for n in range(2,9):
    p,q=distribution(n),distribution(n)
    d=[x-y for x,y in zip(p,q)]
    assert sum(dot(f,d) for f in product([0,1],repeat=n))==0
print("All event sums cancel for each tested alphabet, 2 through 8.")
print("All checks passed.")
