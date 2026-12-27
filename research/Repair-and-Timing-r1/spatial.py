"""Check the fixed spatial programme for the two-plan comparison.
The infinite patterned substrate is a premise. Python 3 standard library only.
"""
from math import sqrt, log2, isclose, fsum
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path

formulas=run_path(str(Path(__file__).with_name('check.py')))
h,increments,c=(formulas[name] for name in ('h','increments','c'))

K=8
V=9
U=7


def decode(x):
    assert x%63==0
    address=1+x//63
    word=[]
    while address>=64:
        word.append(address%8)
        address//=8
    assert address==8
    return list(reversed(word))


def setting(prefix,build):
    pos=1
    n=None
    for i,z in enumerate(prefix,1):
        if n is None:
            pos+=1 if z>=4 else -1
            if pos==0:
                n=i
    if not n:
        return True,False
    t=len(prefix)+1
    u=t-3*n
    on=((2*n<t<=3*n or (u>0 and u&(u-1)==0)) if build else n<t<=2*n)
    return False,on


def coeff(p,i,j):
    # Rows i, columns j. First column is the prepared binary law.
    a,b=sqrt(1-p),sqrt(p)
    return ((a,-b),(b,a))[i][j]


def amplitude(settings,raw,old,y):
    step,on=settings
    k=old^raw
    return (coeff(.5 if step else 0,y>>2,k>>2)
        * coeff(.5,(y>>1)&1,(k>>1)&1)
        * coeff(.5 if on else .25,(y^(y>>1))&1,k&1))


@lru_cache(None)
def kernel(settings,raw):
    columns=[[amplitude(settings,raw,z,j) for j in range(8)] for z in range(8)]
    for i,j in product(range(8),repeat=2):
        assert abs(fsum(a*b for a,b in zip(columns[i],columns[j]))-int(i==j))<1e-12
    return [a*a for a in columns[raw]]


def advance(t,old):
    delay=2*(K-1+old)
    d=t+delay
    a=9*d//2
    x=7*a
    t2=8*d
    assert 9*(a-d)==x==9*(t2-a)
    assert (1+t2//16)==8*(1+t//16)+old
    assert (1+x//63)%8==old
    for n in [d+1,a]:
        assert n-V*(n-d)//V==d
    for n in [a+1,t2]:
        assert (n+V*(t2-n)//V)//8==d
    return a+1,x,t2


def inspect(level,build,horizon=None):
    stack=[(0,0,(),1.)]
    leaves=[]
    while stack:
        t,old,prefix,p=stack.pop()
        when,x,t2=advance(t,old)
        assert decode(x)==list(prefix)
        if len(prefix)>=level or (horizon and when>horizon):
            leaves.append((p,len(prefix)))
            continue
        raw=(1+x//63)%8
        for j,q in enumerate(kernel(setting(decode(x),build),raw)):
            if q:
                stack.append((t2,j,prefix+(j,),p*q))
    assert isclose(fsum(p for p,n in leaves),1.,abs_tol=1e-10)
    lengths=set(n for p,n in leaves)
    assert max(lengths)-min(lengths)<=1
    return -fsum(p*log2(p) for p,n in leaves),len(leaves),lengths


def main():
    for settings in ((False,False),(False,True),(True,False)):
        for raw in range(8):
            ps=kernel(settings,raw)
            H=-sum(p*log2(p) for p in ps if p)
            assert abs(H-((1 if settings[0] else 0)+(2 if settings[1] else 1+h(.25))))<1e-12
    print('All 24 eight-dimensional scattering tables passed orthogonality and entropy checks.')
    print('Matched logical rounds, last split by tick, prefixes per plan, Build minus Early bits')
    from math import comb
    for j in range(1,7):
        last=9*(9*8**(j-1)-2)+1
        a,na,la=inspect(j+1,False,last)
        b,nb,lb=inspect(j+1,True,last)
        assert na==nb and la==lb=={j}
        expected=c*sum(comb(2*k,k)*increments(j,2*k+1)/((k+1)*2**(2*k+1)) for k in range((j+1)//2))
        assert abs(expected-(b-a))<1e-10
        print(j,last,na,round(b-a,9))
    for t in [64,585,4750,40000,314000,2470000]:
        a,na,la=inspect(7,False,t)
        b,nb,lb=inspect(7,True,t)
        assert na==nb and la==lb
    print('Mixed-length horizons, site decoding and travel equations passed.')


if __name__=='__main__':
    main()
