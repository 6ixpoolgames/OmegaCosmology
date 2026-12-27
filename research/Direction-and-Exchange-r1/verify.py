"""Finite checks of the two-way completion bound. Python standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from math import log2, fsum, comb


def entropy(ps):
    return fsum(-p*log2(p) for p in ps if p)


def ceil_bits(x):
    assert x >= 1
    return ((x.numerator+x.denominator-1)//x.denominator-1).bit_length()


def check(p,q):
    p,q=sorted(p,reverse=True),sorted(q,reverse=True)
    i=j=0
    left,right=p[0],q[0]
    rows=[[] for _ in p]
    cols=[[] for _ in q]
    gap=charge=F(0)
    while i<len(p) and j<len(q):
        w=min(left,right)
        assert w>0
        rows[i].append(w)
        cols[j].append(w)
        gap+=float(w)*abs(log2(p[i])-log2(q[j]))
        charge+=min(p[i],q[j])
        left-=w
        right-=w
        if left==0:
            i+=1
            if i<len(p):
                left=p[i]
        if right==0:
            j+=1
            if j<len(q):
                right=q[j]
    assert [sum(row) for row in rows]==p
    assert [sum(row) for row in cols]==q
    assert charge<=2
    # Independent integral by thresholds of surprise.
    grid=sorted(set(p+q),reverse=True)
    g=fsum(float(abs(sum(x for x in p if x>=r)-sum(y for y in q if y>=r))) *
           (log2(r)-log2(s)) for r,s in zip(grid,grid[1:]))
    assert abs(g-gap)<1e-11
    def cost(masses,tab):
        answer=F(0)
        for x,row in zip(masses,tab):
            depths=[ceil_bits(x/w) for w in row]
            assert sum(F(1,2**d) for d in depths)<=1
            answer+=sum(w*d for w,d in zip(row,depths))
        return answer
    x,y=cost(p,rows),cost(q,cols)
    bound=(gap+abs(entropy(p)-entropy(q)))/2
    assert bound-1e-10<=max(x,y)<=bound+2+1e-10
    return x,y


def examples():
    laws=set()
    for d in range(1,13):
        for k in range(min(d,4)):
            for cuts in combinations(range(1,d),k):
                a=(0,)+cuts+(d,)
                laws.add(tuple(sorted(F(b-a,d) for a,b in zip(a,a[1:]))))
    for p,q in product(laws,repeat=2):
        check(p,q)
    print(len(laws)**2,"pairs of finite laws passed.")
    for t in range(1,5):
        p=[F(1,2)]+[F(1,2**(4*t+1))]*(2**(4*t))
        q=[F(1,2**(2*t+1))]*(2**(2*t+1))
        assert check(p,q)==(t,t)
    print("Extinction example. Exact T calls each way for T from 1 to 4.")
    # A has one half and eight sixteenths. B plus surplus is flat at 2.5n bits.
    # Given j short symbols, A has surprise 4n-3j. Aligned dyadic partitions
    # achieve the conditional surprise exactly in each direction.
    print("Independent batches. Copies, mean calls each direction, calls per copy")
    for n in (2,16,64,256,1024):
        cost=F(sum(comb(n,j)*max(0,3*j-3*n//2) for j in range(n+1)),2**n)
        assert cost**2 <= F(9*n,16)
        print(f"{n:4} {float(cost):12.6f} {float(cost/n):12.6f}")


if __name__=="__main__":
    examples()
