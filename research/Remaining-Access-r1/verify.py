"""Finite checks for research note 26. Python 3.10+, standard library only.
Bellman optimisation, explicit joint histories, analytic bounds and pulse timing.
"""
from math import fsum, log2, sin, asin, cos, sqrt, pi, comb, isclose
from itertools import product
from collections import defaultdict


def H(ps):
    return -fsum(p*log2(p) for p in ps if p>0)


def h(q):
    return H([1-q,q])


def check(a,b,tol=1e-10):
    assert isclose(a,b,rel_tol=tol,abs_tol=tol),(a,b)


def continuity():
    # Common-alphabet upper bound. Use the smallest permitted angle, from
    # the observed overlap, for all four-label laws on a 1/8 grid.
    laws=[(i/8,j/8,k/8,(8-i-j-k)/8) for i in range(9)
          for j in range(9-i) for k in range(9-i-j)]
    for a,b in product(laws,repeat=2):
        ov=fsum(sqrt(x*y) for x,y in zip(a,b))
        v=.5*fsum(abs(x-y) for x,y in zip(a,b))
        u=sqrt(max(0.,1-ov**2))
        assert v<=u+1e-12
        z=min(.75,u)
        assert H(b)-H(a)<=min(2-H(a),h(z)+z*log2(3))+1e-11
    print('Common record bound checked on',len(laws)**2,'pairs of four-label distributions.\n')


def gate():
    print('1. One gate, 12 slots, 8 spare bits, gate angular speed pi/24 per slot')
    print('control   output    optimal q   H(bits)')
    values=[]
    for t in range(13):
        b=min(8,12-t)
        q=min(sin(pi*t/24)**2,1/(1+2**(-b)))
        v=h(q)+q*b
        # Explicit state vector after a gate rotation and b conditional equal splits.
        a=asin(sqrt(q))
        amps=[cos(a)]+[sin(a)/sqrt(2**b)]*2**b
        check(fsum(x*x for x in amps),1.)
        check(H(x*x for x in amps),v)
        assert a<=pi*t/24+1e-12
        values.append(v)
        print('%5d %8d %12.7f  %10.7f'%(t,b,q,v))
    assert values.index(max(values))==7
    check(max(values),4.098172010978026)
    lo,hi=0.,.5
    for _ in range(64):
        mid=(lo+hi)/2
        if h(mid)+8*mid>3:
            hi=mid
        else:
            lo=mid
    print('For 8 full output slots, the 3-bit break-even q is %.9f, angle %.9f rad.'
          %(hi,asin(sqrt(hi))))


p=.01                    # flip the gate at the uncontrollable step
e=.01
rho=1-2*p
d=(.5-p)*(1-h(e))


def row(g):
    u=.5 if g else e
    return [.5,p,(.5-p)*u,(.5-p)*(1-u)]


check(H(row(1))-H(row(0)),d)


def R(n):
    return d*(1-rho**n)/(2*p)


def W(n,g):
    return n/2+(.5-g)*(1-rho**n)/(2*p)


def greedy(n,g,m):
    if m<1:
        return 0.
    target=m-1-(1-g)
    def cdf(t):
        return fsum(comb(t,j)*p**j*(1-p)**(t-j) for j in range(min(t,target)+1))
    return (1-g)*R(n)+fsum(p*cdf(t-1)*R(n-t) for t in range(1,n))


def bellman(n,m,lottery=False,qmax=1.,record_actions=True):
    # Absolute entropy, including the common passive row entropy.
    V={(0,g,k):0. for g,k in product(range(2),range(m+1))}
    action={}
    for t in range(1,n+1):
        def do(g,k):
            return H(row(g))+(1-p)*V[t-1,g,k]+p*V[t-1,1-g,k]
        for g,k in product(range(2),range(m+1)):
            wait=do(g,k)
            q=0.
            value=wait
            if g==0 and k>0:
                fix=do(1,k-1)
                if lottery:
                    assert record_actions
                    q=min(qmax,1/(1+2**(wait-fix)))
                elif fix>wait:
                    q=1.
                value=(1-q)*wait+q*fix+(h(q) if record_actions else 0.)
            V[t,g,k]=value
            action[t,g,k]=q
    return V,action


def joint_histories(n,m,g,action):
    # No discarded coins. The recorded action (if present) and the four true
    # jump labels determine the history of the three-bit device.
    def visit(t,k,state,weight):
        if t==0:
            yield weight
            return
        old=state>>2
        prob=action[t,old,k]
        for u,pu in enumerate([1-prob,prob]):
            if pu==0:
                continue
            assert u<=k and (not u or not old)
            j=state^(4*u)
            for mask,w in zip([0,4,2,1],row(j>>2)):
                yield from visit(t-1,k-u,j^mask,weight*pu*w)
    out=list(visit(n,m,4*g,1.))
    check(fsum(out),1.)
    return H(out),len(out)


def forward(n,m,g,action):
    # Independent calculation by propagating physical probabilities.
    mass={(g,m):1.}
    change=0.
    for t in range(n,0,-1):
        new=defaultdict(float)
        for (z,k),w in mass.items():
            q=action[t,z,k]
            change+=w*(h(q)+q*R(t))
            for u,pu in enumerate([1-q,q]):
                if pu:
                    new[z+u,k-u]+=w*pu*(1-p)
                    new[1-z-u,k-u]+=w*pu*p
        mass=new
    check(fsum(mass.values()),1.)
    return change


def furnace():
    print('\n2. Furnace. d = %.10f bits per open tick, R(infinity) = %.10f bits.'%(d,d/(2*p)))
    nmax=48
    kmax=48
    deterministic,Vpol=bellman(nmax,kmax)
    randomised,Qpol=bellman(nmax,kmax,True)
    tight,Tpol=bellman(nmax,kmax,True,.25)
    for n in range(1,nmax+1):
        for m in range(n+1):
            if m:
                assert Vpol[n,0,m]==1.
            for g in [0,1]:
                base=deterministic[n,g,0]
                expected=greedy(n,g,m)
                check(deterministic[n,g,m]-base,expected)
                alt=randomised[n,g,m]-base
                assert alt+1e-10>=expected
                assert alt<=min(d*W(n,g),m*R(n))+min(W(n,g),log2(sum(comb(n,i) for i in range(m+1))))+1e-10
                if n in (1,5,16,32,48) and m in (0,1,2,n):
                    check(alt,forward(n,m,g,Qpol))
                    check(expected,forward(n,m,g,Vpol))
                    check(tight[n,g,m]-base,forward(n,m,g,Tpol))
    for g in [0,1]:
        for V,pol in [(deterministic,Vpol),(randomised,Qpol),(tight,Tpol)]:
            value,size=joint_histories(6,3,g,pol)
            check(value,V[6,g,3])
            print('6 ticks, g=%d, %6d histories, entropy %.9f'%(g,size,value))
    print('N      initial     m   deterministic    recorded coin    coin q<=1/4    gain in bits')
    for n,g in product([16,32],[0,1]):
        for m in [1,2,n]:
            base=deterministic[n,g,0]
            vals=[v[n,g,m]-base for v in [deterministic,randomised,tight]]
            print('%2d %10s %5d   %12.7f    %12.7f   %12.7f'%(n,['shut','open'][g],m,*vals))
    print('Open, 16 ticks: all-policy bound %.9f, gate-only bound %.9f'%((1+d)*W(16,1),d*W(16,1)))
    print('Deterministic one-token recovery of three bits, starting shut, first tick:',
          next(i for i in range(1,100) if R(i)>3))
    assert (1+d)*W(16,1)<3<R(16)
    # Original shared uniform thermal launch with rewiring only at that launch.
    for n in (5,16,100):
        check(R(n)/2-3,{5:-1.9181,16:.1101,100:6.7670}[n],.0001)
    print('Original one-shot furnace offsets reproduced.')


def pulse():
    # Note 17, compressed into positions at a common deadline.
    print('\n3. Returning pulse. Exact encounter times, one fair digit at each split.')
    print('tick   smallest depth    largest depth   entropy   log2(tick+1)')
    for T in [16,128,1024,8192,65536]:
        stack=[(1,0)]
        leaves=[]
        while stack:
            j,r=stack.pop()
            # Note 20 threshold n_r = 3*2^r-5 for the slowest rth split.
            split=3*j-2
            if split>T:
                leaves.append(2.**(-r))
            else:
                stack.extend([(2*j,r+1),(2*j+1,r+1)])
        check(sum(leaves),1.)
        Ht=H(leaves)
        depths=[-log2(w) for w in leaves]
        assert max(depths)-min(depths)<=1 and abs(Ht-log2(T+1))<2
        print('%5d %12d %15d   %10.6f %12.6f'%(T,min(depths),max(depths),Ht,log2(T+1)))
    print('This checks the original discrete pulse. The autonomous bound in the note is analytic.')


if __name__=='__main__':
    continuity()
    gate()
    furnace()
    pulse()
    print('\nAll checks passed.')
