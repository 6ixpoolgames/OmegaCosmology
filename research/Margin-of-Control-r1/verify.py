"""Note 37. Python 3.10+, NumPy. All linear algebra outside the Born check is exact."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import comb, log2, sqrt
import numpy as np


def rank(rows, q):
    if not rows:
        return 0
    a=[list(row) for row in rows]
    w=len(a[0])
    k=0
    for j in range(w):
        p=next((i for i in range(k,len(a)) if a[i][j]%q),None)
        if p is None:
            continue
        a[k],a[p]=a[p],a[k]
        inv=pow(a[k][j]%q,-1,q)
        a[k]=[(v*inv)%q for v in a[k]]
        for i in range(k+1,len(a)):
            z=a[i][j]
            a[i]=[(x-z*y)%q for x,y in zip(a[i],a[k])]
        k+=1
    return k


def subsets(indices):
    for m in range(len(indices)+1):
        yield from combinations(indices,m)


def rows(n,d,q):
    return [[pow(x,j,q) for j in range(d)] for x in range(n)]


def commands(d,k):
    return [[int(i==j) for j in range(d)] for i in range(d-k,d)]


def check_ranks(n,d,k,q):
    a=rows(n,d,q)
    g=commands(d,k)
    count=0
    for ontime in combinations(range(n),d):
        assert rank([a[x] for x in ontime],q)==d
        for marked in subsets(ontime):
            r=rank(g+[a[x] for x in marked],q)
            assert r==min(d,k+len(marked))
            count+=1
    return count


def enumerate_words(n,d,k,q):
    a=rows(n,d,q)
    inputs=list(product(range(q),repeat=d))
    words=[tuple(sum(v*t for v,t in zip(row,z))%q for row in a) for z in inputs]
    for received in combinations(range(n),d):
        assert len({tuple(w[j] for j in received) for w in words})==q**d
    for marked in subsets(range(n)):
        if len(marked)>d:
            continue
        for released in range(k+1):
            b=k-released
            records=Counter(z[d-b:]+tuple(w[j] for j in marked) for z,w in zip(inputs,words))
            assert len(records)==q**min(b+len(marked),d)
            assert len(set(records.values()))==1
            gap=max(len(marked)-(d-k)-released,0)
            assert len(records)*q**released == q**(k+len(marked)-gap)
    print('Enumerated %d codewords and all release counts, n=%d d=%d k=%d q=%d.'%(q**d,n,d,k,q))


def readout():
    # n=3, d=2, k=1, q=3. After the late pulse arrives undo the
    # evaluation map. Conditional on G and the marked labels, express
    # coefficients in a basis consisting of the constrained rows first.
    n,d,k,q=3,2,1,3
    a=rows(n,d,q)
    g=commands(d,k)
    vals=list(product(range(q),repeat=d))
    for marked in subsets(range(n)):
        if len(marked)>d:
            continue
        rows0=g+[a[x] for x in marked]
        basis=[]
        for row in rows0+commands(d,d):
            if rank(basis+[row],q)>len(basis):
                basis.append(row)
        r=rank(rows0,q)
        bins={}
        def apply(mat,z):
            return tuple(sum(v*t for v,t in zip(row,z))%q for row in mat)
        for z in vals:
            key=apply(rows0,z)
            bins.setdefault(key,[]).append(apply(basis,z)+(0,)*(n-d))
        assert len(bins)==q**r
        for words in bins.values():
            wave=np.zeros((q,)*n,dtype=complex)
            for w in words:
                wave[w]=1/sqrt(len(words))
            for j in list(range(r))+list(range(d,n)):
                wave=np.fft.fft(wave,axis=j,norm='ortho')
            assert np.max(abs(abs(wave)**2-1/q**n))<1.e-12
    print('Three qutrits: all conditional readout laws uniform over 27 carrier outcomes.')


def excess(d,s,p):
    return sum(F(comb(d,m))*p**m*(1-p)**(d-m)*max(0,m-s) for m in range(d+1))


def uncertainty():
    n,d,k,q=10,8,6,11
    s=d-k
    p=F(1,4)
    exp=excess(d,s,p)
    assert exp==d*p*(1-p)*comb(d-1,s)*p**s*(1-p)**(d-1-s)
    print('Ten carriers, eight timely, six priorities, alphabet 11. Mean two marks.')
    for label,loss in [('bounded at two',0),('independent',float(exp)),('all or none',float(p*k))]:
        print('%-20s  %.10f symbols    %.10f bits'%(label,loss,loss*log2(q)))
    print('Late local release. Independent marks. Expected number released, remaining deficit in symbols.')
    for cap in (0,1,2,k):
        released=sum(F(comb(d,m))*p**m*(1-p)**(d-m)*min(cap,max(0,m-s))
                     for m in range(d+1))
        assert released+excess(d,s+cap,p)==exp
        print('cap %d:  %.10f  %.10f'%(cap,float(released),float(exp-released)))
    print('Release at least one to attain the ceiling on %.10f of blocks.'%float(exp-excess(d,s+1,p)))
    print('Fixed total 4 marks across two cells: pooling 0, separated 4+0 costs two symbols.')
    print('Same p=1/4 with independent timely marks, d=8, extra capacity charged against k.')
    for reserve in range(2,6):
        print('s=%d: k=%d, expected loss %.10f symbols'%
              (reserve,d-reserve,float(excess(d,reserve,p))))
    print('Independent timely marks p=1/4. Expected lost symbols as timely block size grows.')
    print('d    s/d=1/8       s/d=1/4       s/d=3/8')
    for d in (8,32,128,512):
        x,y,z=[excess(d,s,p) for s in (d//8,d//4,3*d//8)]
        assert x>=d//8 and y<=sqrt(float(d*p*(1-p)))/2+1.e-10
        print('%d  %.9g      %.9g      %.9g'%(d,float(x),float(y),float(z)))
    # With fixed mean, maximal expected overflow occurs at an endpoint law.
    for d in range(1,25):
        for s in range(d+1):
            for m in range(d+1):
                assert max(m-s,0)*d<=m*(d-s)
    print('Correlated upper envelope checked through 24 timely carriers.')


if __name__=='__main__':
    for params in ((3,2,1,3),(4,3,2,5),(5,4,2,5)):
        enumerate_words(*params)
    for n,d,k,q in ((5,4,2,5),(10,8,6,11)):
        print('Rank and recovery checks n=%d d=%d k=%d q=%d: %d deadline and mark patterns.'%
              (n,d,k,q,check_ranks(n,d,k,q)))
    readout()
    uncertainty()
    print('All checks passed.')
