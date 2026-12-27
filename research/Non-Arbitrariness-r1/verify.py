"""Finite numerical checks for the non-arbitrariness audit. Standard library."""
from math import fsum, log2, isclose
from random import Random
rng = Random(20261221)


def law(n):
    w = [rng.uniform(.06,1) for _ in range(n)]
    return [x/fsum(w) for x in w]


def transpose(a):
    return list(zip(*a))


def mm(a,b):
    return [[fsum(x*y for x,y in zip(row,col,strict=True))
             for col in transpose(b)] for row in a]


def direct(j,b):
    pr = [fsum(row) for row in j]
    terms = [fsum(p*(x/p)**(1/b) for x,p in zip(col,pr) if p)**b
             for col in transpose(j)]
    return log2(fsum(terms))/(1-b)


def score(j,b):
    return (direct(j,b)+direct(transpose(j),b))/2


def entropy(p,b):
    if b==1:
        return -fsum(x*log2(x) for x in p if x)
    return log2(fsum(x**b for x in p))/(1-b)


def agree(x,y):
    assert isclose(x,y,rel_tol=1e-9,abs_tol=1e-10),(x,y)


orders=(.5,.8,.99,1.01,1.25,2)
count=0
for it in range(100):
    n,m,d = (rng.randrange(2,6) for _ in range(3))
    p = law(n)
    j = [[w*t for t in law(m)] for w in p]
    k = [[z*w for w in row] for row in j for z in law(rng.randrange(1,4))]
    garble = mm(j,[law(d) for _ in range(m)])
    read = [[x*int(a==i) for i in range(n)] for a,x in enumerate(p)]
    prod = [[x*y for x in row for y in r] for row in j for r in read]
    for b in orders:
        s = score(j,b)
        agree(score(k,b),s)
        agree(score(read,b),entropy(p,b))
        agree(score(prod,b),s+entropy(p,b))
        assert 0<=score(garble,b)+1e-10<s
        count+=1
print(f"{count} checks each: conditional refinement, perfect reading, independent additivity, noisy degradation.")


def total(r,t,b):
    if b==1:
        return log2(len(r))+t*fsum(r)/len(r)
    terms = [(1-b)*t*x for x in r]
    mx = max(terms)
    return (mx+log2(fsum(2**(x-mx) for x in terms))-b*log2(len(r)))/(1-b)


A=(1,5,5)
B=(2,2,6)
for t in (1,2,3):
    for r in (A,B):
        complete=[1/(3*2**(t*x)) for x in r for _ in range(2**(t*x))]
        for b in (.5,1,2):
            agree(entropy(complete,b),total(r,t,b))
for b in (.5,1,2):
    print(f"Two rounds, order {b}: A {total(A,2,b):.9f}  B {total(B,2,b):.9f}")
for b in (.5,.75,.99,.9999,1.0001,1.01,1.25,2):
    t = int(log2(3)/abs(b-1))+1
    assert total(A,t,b)<total(B,t,b)
    agree((total(A,t*10000,b)-total(B,t*10000,b))/(t*10000),
          -1+log2(2)/(abs(1-b)*t*10000))
print("Eight orders verified above the sufficient reversal threshold.")
for b in (.5,1,2):
    f=entropy([.5,.25,.25],b)
    print(f"Left-only extra bit, order {b}: full {f:.9f}, excess over early signal {f-1:.9f}")
def trials(a,b):
    c=4-a-b-1
    # X=1,2,3 in rows; first column is S=stop, others S=live with yes/no.
    return [[.25,a/4,0],[0,0,b/4],[0,0,c/4]], [[.25,0,a/4],[0,b/4,0],[0,0,c/4]]


for beta in orders:
    l,r=trials(1,1)
    c=2**(1-1/beta)
    agree(score(l,beta),(beta+1-2*beta)/(1-beta))
    agree(score(r,beta),(log2((1+c)**beta+1+c**beta)-2*beta)/(1-beta))
    assert (beta-1)*(score(l,beta)-score(r,beta))>0
for beta in (.5,2):
    a,b=(1.03,1) if beta<1 else (1,1.03)
    l,r=trials(a,b)
    x,y=score(l,beta),score(r,beta)
    u,v=entropy([a/3,1-a/3],beta),entropy([b/3,1-b/3],beta)
    assert (x-y)*(u-v)<0
    print(f"Order {beta}: plans A {x:.6f}, B {y:.6f}; live A {u:.6f}, B {v:.6f}")
print("All checks passed.")
