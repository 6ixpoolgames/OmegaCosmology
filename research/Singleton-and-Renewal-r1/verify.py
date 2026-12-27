"""Note 34. Python 3.10+ standard library. All counts and path laws are exact."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import log2, sqrt, isclose, fsum, comb, cos, sin

bits=(0,1)


def reversible_step(values):
    # V=1 veto. S previous pulse. R local target. Y prepared actuator slot.
    v,s,r,p,c,x,y=values
    r ^= x
    active=(1-v)*s*p
    y ^= c ^ (active & (c ^ r))
    return v,s,r,p,c,x,y


def inverse_step(values):
    v,s,r,p,c,x,y=values
    y ^= c ^ (((1-v)*s*p) & (c ^ r))
    return v,s,r ^ x,p,c,x,y


def elementary():
    word=list(product(bits,repeat=7))
    assert {reversible_step(w) for w in word}==set(word)
    for w in word:
        assert inverse_step(reversible_step(w))==w
    for v,s,r,p,c in product(bits,repeat=5):
        y0,y1=[reversible_step((v,s,r,p,c,x,0))[-1] for x in bits]
        assert y0^y1==(1-v)*s*p
        if y0==y1:
            assert y0==c
    print('Step permutation: 128 inputs, exact inverse. All 32 local intervention tests passed.')


def counts(m):
    # Each row corresponds to the previous pulse. Track the last pulse.
    a,b=1,0
    c,d=1,0
    for _ in range(m):
        a,b=4*(a+b),4*a
        c,d=4*(c+d),4*c+2*d
    return a+b,c+d


def enumerate_words(m):
    # V=0. The veto branch allows all 8**m records.
    blocked=quiet=0
    for w in product(bits,repeat=3*m):
        s=r=0
        ever=overruled=False
        for t in range(m):
            p,c,x=w[3*t:3*t+3]
            v,s0,r,p,c,x,y=reversible_step((0,s,r,p,c,x,0))
            ever |= bool(s*p)
            overruled |= c!=y
            s=p
        blocked+=not ever
        quiet+=not overruled
    return blocked,quiet


@lru_cache(None)
def completions(n,prev):
    if n==0:
        return 1
    return completions(n-1,0)+(1-prev)*completions(n-1,1)


def rotation_check(q):
    # Real 2 by 2 rotation sending a blank to (sqrt(1-q), sqrt(q)).
    u,v=sqrt(float(1-q)),sqrt(float(q))
    assert isclose(u*u+v*v,1,abs_tol=1e-14)
    assert isclose(v*v,float(q),abs_tol=1e-14)


def physical_schedule(m):
    # Veto first, then route pulses. C and X are independent fair draws
    # on both sides, so they cancel when checking uniformity.
    a=completions(m,0)
    total=2**m+a
    pv=Q(2**m,total)
    rotation_check(pv)
    positive=0
    for v in bits:
        for w in product(bits,repeat=m):
            mass=pv if v else 1-pv
            prev=0
            for t,p in enumerate(w):
                n=m-t
                q=Q(1,2) if v else Q((1-prev)*completions(n-1,1),completions(n,prev))
                rotation_check(q)
                mass*=q if p else 1-q
                prev=p
            valid=v or all(a*b==0 for a,b in zip(w,w[1:]))
            assert mass==(Q(1,total) if valid else 0)
            positive+=int(bool(mass))
    assert positive==total


def soft(e,p):
    return fsum(float(a)*log2(float(a/b)) for a,b in ((e,p),(1-e,1-p)) if a)


def persistent_latch():
    # Each block has k incoming carriers. Flip only when all k are high.
    # Row is the inherited veto, column is the next veto.
    for k in range(1,6):
        trans=[[0,0],[0,0]]
        for old in bits:
            for batch in product(bits,repeat=k):
                new=old ^ int(all(batch))
                assert new ^ int(all(batch))==old
                for w in product(bits,repeat=4):
                    if new or all(a*b==0 for a,b in zip(w,w[1:])):
                        trans[old][new]+=1
        assert trans==[[8*(2**k-1),16],[8,16*(2**k-1)]]
        assert max(map(sum,trans))==16*2**k-8
        if k==1:
            assert trans==[[8,16],[8,16]]
        # Always retain a closed veto by excluding only the all-high batch.
        assert trans[1][1]==16*(2**k-1)
    print('Persistent reversible veto, 1 to 5 carriers: all transition counts and bounds passed.')


def clock():
    # Dimensionless time z=gamma*t/L. Test the Schrodinger equation
    # on the line and verify the exact endpoint by the binomial formula.
    residual=0.
    for L in (1,2,4,9,17,65,129):
        def amplitudes(s,c):
            return [sqrt(comb(L,j))*(-1j)**j*s**j*c**(L-j) for j in range(L+1)]
        assert amplitudes(0,1)==[1]+[0]*L
        assert amplitudes(1,0)==[0]*L+[(-1j)**L]
        for z in (.06,.34,.71,1.19,1.54):
            s,c=sin(z),cos(z)
            a=amplitudes(s,c)
            assert abs(fsum(abs(v)**2 for v in a)-1)<1e-12
            for j,v in enumerate(a):
                left=sqrt(j*(L-j+1))*a[j-1] if j else 0
                right=sqrt((j+1)*(L-j))*a[j+1] if j<L else 0
                deriv=v*(j*c/s-(L-j)*s/c)
                residual=max(residual,abs(1j*deriv-left-right))
    assert residual<1e-11
    print('Clock through 129 edges: endpoints exact. Maximum equation residual %.3g.'%residual)


def run():
    elementary()
    persistent_latch()
    clock()
    for m in range(1,6):
        assert counts(m)==enumerate_words(m)
    for m in range(1,11):
        physical_schedule(m)
    print('Exhaustive counts through five rounds. Causal schedule uniform through ten rounds.')
    print('Rounds  total  no local control  no contrary outcome  gap/control  gap/contrary (bits per round)')
    for m in (2,4,8,16,32):
        h,q=counts(m)
        n=8**m
        assert h==4**m*completions(m,0)
        print(m,2*n,n+h,n+q,'%.10f'%(log2(2*n/(n+h))/m),'%.10f'%(log2(2*n/(n+q))/m))
    h,q=counts(4)
    assert (8192,4096+h,4096+q)==(8192,6144,6944)
    print('Four rounds. One percent of units allowed to open: %.10f bits per round.'
          %(soft(Q(1,100),Q(1,4))/4))
    print('No separate veto. Rate gaps %.10f %.10f.'
          %(1-log2((1+sqrt(5))/2),3-log2(3+sqrt(17))))
    print('Four-round units. Bits lost by precluding all local correction.')
    print('Units   fresh veto    doubling intervals    one shared veto')
    for k in range(1,11):
        N=2**k-1
        avoid=Q(1)
        for j in range(k):
            L=2**j
            avoid*=Q(1,2)*(1+Q(1,2**L))
        assert avoid==Q(2,N+1)*(1-Q(1,2**(N+1)))
        always=Q(1,2)*(1+Q(1,2**N))
        if k in (1,2,4,6,8,10):
            print('%5d %14.8f %15.8f %18.8f' %
                  (N,N*log2(4/3),-log2(float(avoid)),-log2(float(always))))
    print('All checks passed.')


if __name__=='__main__':
    run()
