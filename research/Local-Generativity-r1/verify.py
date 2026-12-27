"""Research note 30. Local production. Python 3.10+ standard library."""
from itertools import product
from math import fsum, log2, sqrt, comb, isclose
from functools import lru_cache


def check(a,b):
    assert isclose(a,b,rel_tol=1e-10,abs_tol=1e-11),(a,b)


def h(x):
    return -fsum(t*log2(t) for t in (x,1-x) if t>0)


def small(s,u):
    k=4*u*(1-u)*(1-s)*(1+s)
    return k/(2*(1+sqrt(max(0.,1-k))))


def profile(s,L=None):
    def f(u):
        z=small(s,u)
        return h(z) if L is None else min(h(z),L*z)
    return f


p,v=1/16,1/64


def constants(f):
    g=f(.5)-f(p)
    c=f(.5)+f(p)-2*f(v)
    return g,c


def compare(T,d,f):
    g,c=constants(f)
    start=T+T*(T-1)/4
    lower=g*start-c*T/2
    upper=g*T*(d+1)
    return lower-upper


def paths(T):
    # One command at the moving boundary each round. Other command bits
    # remain fair, affect no site and cancel with the common benchmark.
    tot=0
    uses=0
    counts=[0]*(T+1)
    for word in product([0,1],repeat=T):
        x=1
        for y in word:
            assert 1<=x<=T
            tot+=x
            uses+=y
            x+=y
        counts[x-1]+=1
    assert counts==[comb(T,k) for k in range(T+1)]
    check(tot/2**T,T+T*(T-1)/4)
    check(uses/2**T,T/2)
    print('%d histories of the moving boundary. Expected workshop-rounds %.5f, conversions %.5f.'
          %(2**T,tot/2**T,uses/2**T))


def optimum(T,d):
    # A recorded command with any conditional bias is allowed. Only at the
    # boundary does that choice affect production. Optimise over all biases,
    # including the option to leave the contact entirely unarmed.
    g,c=constants(profile(0))
    @lru_cache(None)
    def V(t,k):
        if t==0:return 0.
        wait=g*(k+1)+V(t-1,k)
        if k>=d:return wait
        go=g*(k+1)-c+V(t-1,k+1)
        # Trade command entropy against commissioning. The reference
        # already receives one full bit. Leaving the contact off is legal.
        return max(wait,log2(2**wait+2**go)-1)
    return V(T,0)


def slot_marginals(T,s,L):
    # For the uniform position experiment compute every one-bit marginal
    # directly, allowing pressure to learn the position, not the input bit.
    f=profile(s,L)
    g,c=constants(f)
    approx=0.
    for t in range(T):
        # k sites converted after t complete rounds, with k+1 active.
        P=[comb(t,k)/2**t for k in range(t+1)]
        for j in range(T+1):
            def bias(k):
                if j<k: return .5
                if j==k:return (.5+v)/2
                if j==k+1:return (p+v)/2
                return p
            u=fsum(pk*bias(k) for k,pk in enumerate(P))
            approx+=f(u)-f(p)
    lower=g*(T+T*(T-1)/4)-c*T/2
    assert approx>=lower-1e-11
    return approx


def main():
    T,d=16,2
    paths(T)
    M=T+1
    N=T*(2*M+M-1)
    g,c=constants(profile(0))
    baseline=T*(M*(1+h(p))+M-1)
    fair=baseline+g*(T+T*(T-1)/4)-c*T/2
    print('Complete source record:',N,'bits of storage.')
    print('Fair policy entropy %.9f. Depth-two ceiling %.9f. Exact optimum with cap %.9f.'
          %(fair,baseline+g*T*(d+1),baseline+optimum(T,d)))
    assert baseline+optimum(T,d)<=baseline+g*T*(d+1)<fair
    for cap in range(T+1):
        assert optimum(T,cap)<=g*T*(cap+1)+1e-10
    print('overlap    Holevo margin   readout margin    one doubling margin    directly checked lower bound')
    for s in [0,.5,.9,.99,.9999,1.]:
        chi=compare(T,d,profile(s))
        read=(1-s)*compare(T,d,profile(0))
        duration=compare(T,d,profile(s,1.))/N
        gs,_=constants(profile(s,1.))
        tighter=(slot_marginals(T,s,1.)-gs*T*(d+1))/N
        print('%7.4f   %13.9f   %13.9f   %18.12f    %20.12f'%(s,chi,read,duration,tighter))
        assert tighter>=duration-1e-12
    check(compare(T,d,profile(0,1))/N,.01)
    n=0
    for i in range(501):
        s=i/500
        for L in [None,.01,.25,1.,1.5,2.,5.,20.,100.]:
            f=profile(s,L)
            gain,cost=constants(f)
            assert 0<=cost<=3*gain+1e-12
            if s<1:
                assert gain>0 and compare(T,d,f)>0
            else:
                check(gain,0.)
            for j in range(101):
                r=j/100
                assert f(v*(1-r)+r*.5)+1e-11>=(1-r)*f(v)+r*f(.5)
            n+=1
    print(n,'overlap and deadline checks. All passed.')


if __name__=='__main__':
    main()
