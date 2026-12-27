"""Finite checks of the common-room argument. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import prod, log2, factorial, lcm, isclose
from random import Random

def verify_rates():
    def effective(x,y):
        return 4/(F(1,2**x)+F(1,2**y))
    small = [effective(*ab) for ab in ((1,4),(2,2),(2,4),(3,2))]
    assert small == [F(64,9),F(8),F(64,5),F(32,3)]
    print("Two-case collision counts:", " ".join(map(str,small)))
    def gaps(M,T,j,w):
        a = [T+j,4*T]+[2*T]*(M-2)
        b = [2*T+j]+[2*T]*(M-1)
        ca = sum((F(1,2**a_i) for a_i in a),F())/(M*M)
        cb = sum((F(1,2**b_i) for b_i in b),F())/(M*M)
        dh = F(sum(a)-sum(b),M)
        d2 = log2(cb/ca)
        assert dh == F(T,M)
        assert cb/ca == (M-1+F(1,2**j))/(M-2+2**(T-j)+F(1,2**(2*T)))
        return float(dh),d2,float((1-w)*dh)+float(w)*d2
    before = gaps(100,10,0,F(3,100))
    after = gaps(100,10,1,F(3,100))
    print("A minus B (M=100, T=10, concentration weight 0.03)")
    print("extra bits   H             H2            mixed")
    for j,res in enumerate((before,after)):
        print(str(j).ljust(13)+" ".join(f"{v:+.9f}" for v in res))
    assert before[2]<0<after[2]
    for m in [5,20,100,250]:
        w=F(1,m)
        T=200
        assert gaps(2*m,T,0,w)[2] < 0 < gaps(2*m,T,T,w)[2]
    print("Rate witness signs at T=200 checked for 4 concentration weights.")

def floor_ratio(a,b):
    # Integer arithmetic also for negative exponents
    e=a.bit_length()-b.bit_length()
    if F(2)**e * b > a:
        e-=1
    assert F(2)**e * b <= a < F(2)**(e+1)*b
    return e

def cycle(a,b,reserve=0):
    assert len(a)==len(b)
    next_b=b[1:]+b[:1]
    d=[floor_ratio(x,y)-reserve for x,y in zip(a,next_b)]
    assert sum(d)>0
    e=[0]
    for j in d[:-1]:
        e.append(e[-1]+j)
    off=min(e)
    e=[j-off for j in e]
    A=[x*2**t for x,t in zip(a,e)]
    B=[y*2**t for y,t in zip(b,e)]
    paired=list(zip(A,B[1:]+B[:1]))
    assert all(x>=y*2**reserve for x,y in paired)
    assert paired[-1][0] > paired[-1][1]*2**reserve
    return paired

def selectors():
    rng=Random(73)
    tests=0
    for M in range(3,19):
        K=factorial(M)
        def one():
            cuts=[0]+[x for x in range(1,M) if rng.random()<.35]+[M]
            sizes=[r-l for l,r in zip(cuts,cuts[1:])]
            slot=[]
            H=0
            for r in sizes:
                n=K*M//r
                assert n*r==M*K
                assert F(1,n*M)==F(r,M)/(M*K)
                slot.extend([n]*r)
                H-=r/M*log2(r/M)
            rng.shuffle(slot)
            return slot,H
        for _ in range(18):
            a,ha=one()
            b,hb=one()
            if prod(a)==prod(b):
                continue
            if prod(a)<prod(b):
                a,b,ha,hb=b,a,hb,ha
            assert isclose((log2(prod(a))-log2(prod(b)))/M,ha-hb,abs_tol=1e-12)
            k=[prod(a[:i])*prod(b[i+1:]) for i in range(M)]
            assert all(a[i]*k[i]==b[i+1]*k[i+1] for i in range(M-1))
            assert a[-1]*k[-1]==prod(a)>prod(b)==b[0]*k[0]
            tests+=1
    print("Exact selector lifting and single residual comparison:",tests,"unequal rational pairs.")
    tests=0
    for _ in range(320):
        m=rng.randint(2,45)
        b=[rng.randrange(1,45) for i in range(m)]
        a=[rng.randrange(1,180) for i in range(m)]
        if prod(a) > 2**m * prod(b):
            cycle(a,b)
            tests+=1
    print("Exact fair-bit cyclic construction:",tests,"cases with gap above one bit.")

def packing():
    # Check large multiplicities as counts rather than enumerating leaves.
    # Integer inequalities below test the divisibility and capacity step directly.
    tests=0
    for L in [3,6,10,15]:
        for n in [30,51,68]:
            D=2**(1+(L**n-1).bit_length())*L**n
            k=floor_ratio(D,n*n)
            eta=F(2**k,D)
            assert F(1,2*n*n)<eta<=F(1,n*n) and k*eta<1
            for x,y in [(L**n,1),(L**n,L**(n//2)),(L**n,L**n),(1,L**n)]:
                # Choose a legal link with a large adjusted excess.
                gain=n//2
                d=floor_ratio(x,y)-gain
                A=x*2**max(-d,0)
                B=y*2**max(d,0)
                if 2*B>=eta*A:
                    continue
                assert (D*A)%(2*B)==0
                assert k*2**k*B < D*B
                # Bin multiplicity and capacity in units 1/(D^2 A).
                bins=[(D*B-k*2**k*B,D*A//B),(2*k*2**k*B,D*A//(2*B))]
                assert sum(m*u for m,u in bins)==D**2*A
                big=D-2**k
                assert sum(m*(u//big) for m,u in bins)>=D*A
                assert D**2*A-big*D*A==D*A*2**k
                tests+=1
    assert tests>=32
    print("Exact integer capacity and refinement checks:",tests,"links.")

def routing():
    def H(xs):
        return sum(-p*log2(p) for p in (xs.count(x)/len(xs) for x in set(xs)))
    for selector in (0,1):
        a=[(i,bits if selector==i else sum(bits)%2)
           for i in (0,1) for bits in product((0,1),repeat=4)]
        b=[(i,bits) for i in (0,1) for bits in product((0,1),repeat=3)]
        assert len(a)==32 and len(b)==16
        assert (H(a),H(b))==(3.5,4)
    print("Both advance selectors checked by enumeration. Whole 5 vs 4, readable 3.5 vs 4.")

if __name__=="__main__":
    verify_rates()
    selectors()
    packing()
    routing()
