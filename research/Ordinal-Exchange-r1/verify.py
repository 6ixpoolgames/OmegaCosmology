"""Finite illustrations of the ordinal reconstruction. Uses only the standard library."""
from fractions import Fraction as F
from random import Random
from math import log2, fsum, sqrt, isclose

rng=Random(2112)


def same(x,y):
    assert isclose(x,y,abs_tol=2e-10,rel_tol=1e-10),(x,y)


def H(p):
    return -fsum(x*log2(x) for x in p if x)


def half(p):
    return 2*log2(fsum(sqrt(x) for x in p if x))


def weights(n):
    a=[rng.randrange(1,12) for _ in range(n)]
    return [F(i,sum(a)) for i in a]


def mat(n,m):
    return [weights(m) for _ in range(n)]


def cols(j):
    return [list(t) for t in zip(*j)]


def posterior(x):
    return [a/sum(x) for a in x]


def gain(j,h=H):
    return h([sum(row) for row in j])-fsum(sum(c)*h(posterior(c)) for c in cols(j) if sum(c))


def cut(j):
    return gain(j)/H([sum(row) for row in j])


def read(n):
    return [[F(i==k) for k in range(n)] for i in range(n)]


def signal(p,k):
    return [[x*y for y in row] for x,row in zip(p,k,strict=True)]


def flagged(joints,w):
    return [[t*x for t,j in zip(w,joints,strict=True) for x in j[i]]
            for i in range(len(joints[0]))]


def erasure(z):
    n=len(z)
    return [[a]+[(F(1,n)-a)*int(i==k) for k in range(n)] for i,a in enumerate(z)]


def posterior_law(j):
    d={}
    for c in cols(j):
        if sum(c)>0:
            q=tuple(posterior(c))
            d[q]=d.get(q,0)+sum(c)
    return d


def lift(j,rows):
    return [[w*a for a in row] for row,r in zip(j,rows,strict=True) for w in r]


def residual(q):
    n=len(q)
    return n*(1-cut(erasure([x/n for x in q])))


def trial(n,m):
    p=weights(n)
    k=mat(n,m)
    j=signal(p,k)
    trigger=[x/n for x in p]
    gate=[row[1:]+col for row,col in zip(erasure(trigger),signal(trigger,k),strict=True)]
    same(1-cut(gate),(1-cut(erasure(trigger)))*(1-cut(j)))
    same(1-cut(gate),fsum(1-cut(erasure(c)) for c in cols(signal(trigger,k))))
    same(residual(p),H(p)/log2(n))
    same(cut(j),1-fsum(sum(c)*residual(posterior(c)) for c in cols(j))/residual(p))
    # Two ways to obtain exactly the same posterior distribution using only a benchmark.
    prior=[F(1,n)]*n
    w=[F(1,m)]*m
    left=flagged([signal(prior,k)]+[signal(prior,read(n))]*(m-1),w)
    right=flagged([erasure(z) for z in cols(signal(prior,k))],w)
    assert posterior_law(left)==posterior_law(right)
    rows=[weights(rng.randint(1,3)) for _ in p]
    same(gain(lift(j,rows)),gain(j))
    same(gain(cols(j)),gain(j))
    same(cut(lift(j,rows)),cut(lift(signal(p,read(n)),rows))*cut(j))
    same(log2(len(lift(j,rows)))*residual([sum(row) for row in lift(j,rows)]),
         log2(n)*residual(p)+sum(t*H(r) for t,r in zip(p,rows,strict=True)))
    other=signal(p,mat(n,2))
    f=weights(2)
    same(cut(flagged([j,other],f)),f[0]*cut(j)+f[1]*cut(other))
    # A common target is the product of two signal labels.
    b=signal(weights(3),mat(3,2))
    r=[sum(c) for c in cols(b)]
    s=[sum(c) for c in cols(j)]
    first=[[t*z for z in x] for x in cols(j) for t in r]
    second=[[t*z for z in x] for t in s for x in cols(b)]
    assert list(map(sum,first))==list(map(sum,second))
    same(gain(first),gain(j))
    same(gain(second),gain(b))

for _ in range(140):
    trial(rng.randint(2,5),rng.randint(2,5))
print("140 finite trials of posterior identities, mixture, trigger, refinement, and exchange passed.")

# Independent-target invariance alone does not imply conditional-target invariance.
p=[F(33,100),F(34,100),F(33,100)]
E=signal(p,[[1,0],[0,1],[0,1]])
G=signal(p,[[0,1],[1,0],[0,1]])
rows=[[F(1,2)]*2,[F(1)],[F(1)]]
assert gain(E,half)<gain(G,half) and gain(lift(E,rows),half)>gain(lift(G,rows),half)
print("Half-order residual scores before refinement:",gain(E,half),gain(G,half))
print("Half-order residual scores after refinement: ",gain(lift(E,rows),half),gain(lift(G,rows),half))
for j in [E,G]:
    same(gain(j,half),gain(lift(j,[[F(1,2)]*2]*3),half))


def rescaled(j):
    return cut(j)*half([sum(row) for row in j])


p=[F(49,100),F(49,100),F(2,100)]
q=[F(3,4),F(1,8),F(1,8)]
assert H(p)>H(q) and half(p)<half(q)
print("Different priors, perfect readings: Shannon",H(p),H(q),"rescaled",half(p),half(q))
X=[[x*y for x in p] for y in q]
# Joint target (i,j) with marginal p on i and q on j.
xread=[[X[j][i]*int(k==i) for k in range(3)] for j in range(3) for i in range(3)]
yread=[[X[j][i]*int(k==j) for k in range(3)] for j in range(3) for i in range(3)]
assert rescaled(xread)>rescaled(yread)
assert rescaled(cols(xread))<rescaled(cols(yread))
print("Rescaled before exchange:",rescaled(xread),rescaled(yread))
print("Rescaled after exchange: ",rescaled(cols(xread)),rescaled(cols(yread)))
print("All checks passed.")
