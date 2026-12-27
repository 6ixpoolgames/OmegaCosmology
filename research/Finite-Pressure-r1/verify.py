"""Research note 29. Finite deadline test. Python 3.10+ and NumPy."""
from itertools import product
from math import fsum, log2, isclose, prod
from fractions import Fraction
import numpy as np


def H(p):
    return -fsum(x*log2(x) for x in p if x>0)


def check(x,y):
    assert isclose(x,y,rel_tol=2e-11,abs_tol=2e-11),(x,y)


def cost(p,q,L):
    return fsum(x*min(L,-log2(y) if y>0 else L) for x,y in zip(p,q))


def candidate(p,s,L):
    w=fsum(p[i] for i in s)
    return (1-w)*L+(w*H(p[i]/w for i in s) if w>0 else 0.)


def optimum(p,L):
    x=sorted(p,reverse=True)
    return min(candidate(x,range(k),L) for k in range(len(x)+1))


def subsets(p,L):
    # Independent evaluation on the actual clipped objective: take each
    # subset, renormalise, then compute the times directly from the loads.
    best=L
    for mask in range(1,1<<len(p)):
        q=[x if mask>>i&1 else 0. for i,x in enumerate(p)]
        z=fsum(q)
        if z:
            best=min(best,cost(p,[y/z for y in q],L))
    return best


def classical():
    print('Doubled pressure. Equal sites. Extra life in doubling times.')
    print('deadline       two fair          A                B')
    a=[.7,.1,.1,.1]
    b=[.49,.49,.01,.01]
    for L in [.25,.5,1,1.5,2,3,4,8,16]:
        vals=[optimum(p,L) for p in ([.5,.5],a,b)]
        check(vals[0],min(L/2,1.))
        print('%6g        %11.8f    %11.8f       %11.8f'%(L,*vals))
    assert H(a)>H(b)
    check(optimum(a,1),.30)
    check(optimum(b,1),.51)
    check(cost(a,[1,0,0,0],1),.30)
    check(cost(b,[1,0,0,0],1),.51)
    print('Uncapped H(A) %.10f bits. H(B) %.10f bits.'%(H(a),H(b)))
    n=0
    for counts in product(range(5),repeat=4):
        if sum(counts)==0:continue
        p=[x/sum(counts) for x in counts]
        for L in [0,.5,1,1.25,2,2.9,4,10]:
            val=optimum(p,L)
            check(val,subsets(p,L))
            if L<=1:check(val,L*(1-max(p)))
            if not -1e-11<=H(p)-val<=log2(1+3*2**(-L))+1e-11:
                raise AssertionError((p,L,val))
            n+=1
    print('Prefix formula versus all subsets, including zero weights:',n,'cases.')
    for D in [1,2,4,7,25,256]:
        for L in [.1,1,2,4,8,17]:
            e=2**(-L)
            z=1+(D-1)*e
            p=[1/z]+[e/z]*(D-1)
            check(H(p)-optimum(p,L),log2(z))
            check(optimum(p,L),cost(p,[1.]+[0.]*(D-1),L))
    print('Sharp universal loss bound attained in 36 constructed examples.')


def tie_and_reversal():
    # Integer identity for the equality of the full Shannon profiles.
    a,b,c=(12,3,3),(9,8,1),(10,4,4)
    assert prod(x**x for x in a)==prod(x**x for x in b)>prod(x**x for x in c)
    print('Three routes, one categorical draw. Exact profile tie and strict reversal.')
    for counts,target in [(a,Fraction(1,3)),(b,Fraction(1,2)),(c,Fraction(4,9))]:
        assert sum(counts)==18
        p=[x/18 for x in counts]
        assert Fraction(18-counts[0],18)==target
        check(optimum(p,1),float(target))
        check(cost(p,[1,0,0],1),float(target))
        if counts!=c:
            check(H(p),log2(3)-1/3)
        print('%s / 18: H %.10f, one doubling %.10f.'%(counts,H(p),optimum(p,1)))
    def joint(weights,branches):
        law=[weights[0]/18]
        for n in weights[1:]:
            law.extend([n/(18*branches)]*branches)
        check(sum(law),1)
        ans=H(law)
        check(ans,H([x/18 for x in weights])+(1-weights[0]/18)*log2(branches))
        return ans
    ratio=Fraction(prod(x**x for x in b),prod(x**x for x in c))
    assert ratio==Fraction(99179645184,10**10) and 9<ratio<10
    print('Productive response. Break-even %.10f bits, %.10f equiprobable outcomes.'%(log2(ratio),ratio))
    for n in [2,4,8,9,10,16,32]:
        A,B,C=[joint(w,n) for w in (a,b,c)]
        assert B>A and (C>B)==(n<=9)
        print('%d possible answers when running. A %.10f B %.10f C %.10f.'%(n,A,B,C))


def quantum():
    rng=np.random.default_rng(20261214)
    n=0
    for D in (2,3,4,7):
        for _ in range(8):
            p=rng.dirichlet(np.ones(D))
            # Rotate the measurement basis by a complex unitary.
            for _ in range(20):
                z=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D))
                U,_=np.linalg.qr(z)
                out=(abs(U)**2)@p
                check(sum(out),1.)
                for L in (.25,1.,2.,4.,10.):
                    assert optimum(out,L)>=optimum(p,L)-1.e-11
                    n+=1
    print('Finite checks of eigenbasis optimality:',n,'rotated-basis comparisons.')
    print('All checks passed.')


if __name__=='__main__':
    classical()
    tie_and_reversal()
    quantum()
