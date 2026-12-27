"""Research note 28. Python 3.10+, NumPy. Finite checks, no sampling."""
from itertools import product,combinations
from math import comb,log2,sqrt,fsum,prod,isclose
import numpy as np


p,v=1/16,1/64
a=2*sqrt(p*(1-p))
K=(1+a)/a


def H(ps):
    return -fsum(x*log2(x) for x in ps if x>0)


def f(s,u):
    z=4*u*(1-u)*(1-s)*(1+s)
    l=z/(2*(1+sqrt(max(0.,1-z))))
    return H([l,1-l])


def verify_pair():
    # One actual contact. Command, two first bits and two disagreement bits.
    words=list(product([0,1],repeat=5))
    ps=[]
    for b,_,_,x,y in words:
        u,w=(v,v) if b else (.5,p)
        ps.append(.125*(u if x else 1-u)*(w if y else 1-w))
    assert isclose(sum(ps),1.) and min(ps)>0
    print('One contact. Entropy bounds and direct diagonalisation of all 32 labels.')
    print('overlap      lower      Holevo      upper    fixed readout')
    for s in [0.,.2,.5,.9,.99,.9999,1.]:
        # Gram matrix of pure product marks with overlap s per changed bit.
        G=np.array([[sqrt(pi*pj)*s**sum(a!=b for a,b in zip(x,y))
                     for y,pj in zip(words,ps)] for x,pi in zip(words,ps)])
        eig=np.linalg.eigvalsh(G)
        assert min(eig)>-1e-12
        exact=H(eig)
        low=3*f(s,.5)+.5*(f(s,.5)+f(s,p)+2*f(s,v))
        high=3*f(s,.5)+f(s,(.5+v)/2)+f(s,(p+v)/2)
        assert low-1e-11<=exact<=high+1e-11
        accessible=0.
        for k in range(6):
            for sub in combinations(range(5),k):
                marg={}
                for word,pr in zip(words,ps):
                    j=tuple(word[i] for i in sub)
                    marg[j]=marg.get(j,0.)+pr
                accessible+=((1-s)**k*s**(5-k))*H(marg.values())
        assert (1-s)*H(ps)-1e-11<=accessible<=exact+1e-11
        print('%7.4f   %9.6f   %9.6f  %9.6f     %9.6f'%(s,low,exact,high,accessible))


def depth():
    print('\nBound after dividing by the single-site increment g(s), s<1.')
    print('cap   growth rounds  sites      lower      rival upper    margin')
    for d,n in [(1,11),(2,18),(3,26)]:
        t=2*n
        z=1.5**n
        low=(n-1)*z+1
        upper=K*sum(comb(t,j+1) for j in range(d+1))
        assert low>upper
        print('%3d   %7d    %9d   %10.3f   %10.3f  %10.3f'
              %(d,n,2**n,low,upper,low-upper))
        if d==2:
            for s in [0.,.5,.9,.99,.9999]:
                gain=f(s,.5)-f(s,p)
                print('   overlap %.4f    g %.10f    guaranteed margin %.7f bits'
                      %(s,gain,(low-upper)*gain))
    for i in range(501):
        s=i/500
        gain=f(s,.5)-f(s,p)
        cost=f(s,.5)+f(s,p)-2*f(s,v)
        assert cost<=3*gain+1e-11 and cost>=-1e-12
        for j in range(501):
            r=j/500
            u=p+(.5-p)*r
            assert f(s,u)-f(s,p)<=K*gain*r+1e-11
    print('All checks passed. The continuum result uses the analytic inequalities.')


if __name__=='__main__':
    verify_pair()
    depth()
