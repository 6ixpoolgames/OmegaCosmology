"""Research note 48. Python 3.10+, standard library only."""
from math import comb, log2, pi, sqrt, fsum, isclose, log, exp

def close(a,b):
    assert isclose(a,b,abs_tol=2e-10,rel_tol=2e-10),(a,b)

def C(m,n):
    return log2(comb(m+n-1,n))

def g(x):
    return (1+x)*log2(1+x)-x*log2(x) if x>0 else 0

def H(ps):
    return -fsum(p*log2(p) for p in ps if p)

def occupation_checks():
    for m in range(2,35):
        d=log2(2*m/(m+1))
        for n in range(1,129):
            close(C(m,n)-C(m,n-1),log2(1+(m-1)/n))
            assert C(m,n)<=n*log2(m)-d*(n-1)+1e-10
    print("4224 finite occupation counts and tangent bounds checked.")
    for k in (1,2,4,10,100,1000):
        print(f"{k:4} excitation(s) on fraction 1/{k:<4} | one packet {C(2,k)/k:.9f} | separate packets {k/k:.1f}")
    for m in (2,3,8):
        for k in (2,3,10,21,100):
            for a in (0,.1,.5,.9,1):
                # Mixture of one active and a 0-or-k process, same mean 1.
                s=a+(1-a)/k
                y=a*C(m,1)+(1-a)*C(m,k)/k
                assert y<=log2(m)-(1-s)*log2(2*m/(m+1))+1e-10
    for m in (1,2,4):
        for n in (1,10,100,1000):
            v=C(m*n,n)/n
            assert v<=m*g(1/m)
        print(f"{m} modes/round, block 1000 rate {v:.9f}, limit {m*g(1/m):.9f}")
        for s in (.75,.5,.1,.01):
            assert s*m*g(1/(s*m))<m*g(1/m)

def records():
    for q in (.5,.25,.01):
        joint={(x,x^y):.5*(q if y else 1-q) for x in (0,1) for y in (0,1)}
        close(H(joint.values()),1+H([q,1-q]))
        close(fsum(v for (x,y),v in joint.items() if y==0),.5)
        print(f"Reversible interaction q={q}: joint bits {H(joint.values()):.9f}, shared bits {2-H(joint.values()):.9f}")
    # Two positions. At q=1/2, the expected single population is 1;
    # from 0 or 2 the population no longer changes.
    d=log2(4/3)
    prob=[0.,1.,0.]
    total=0.
    for n in range(1,101):
        total+=prob[1]*3+prob[2]*(2+log2(3))
        prob=[prob[0]+prob[1]/4,prob[1]/2,prob[2]+prob[1]/4]
        lead=(2+d)*(1-.5**n)-d*n/2
        close(total-2*n,lead)
        if n in (1,10,11,12,100):
            print(f"Two positions, round {n}: independent policy lead {lead:.9f} bits")

def broadband():
    # Coefficient of integer partitions. For a single lossless travelling
    # family the excitation energy is n times 2*pi*hbar/T.
    nmax=4096
    ways=[1]+[0]*nmax
    for j in range(1,nmax+1):
        for n in range(j,nmax+1):
            ways[n]+=ways[n-j]
    assert ways[5]==7 and ways[100]==190569292
    for n in (32,128,512,2048,4096):
        exact=log2(ways[n])
        cap=pi*sqrt(2*n/3)/log(2)
        assert exact<cap
        print(f"Level {n}: log2 partitions {exact:.6f}, leading upper bound {cap:.6f}")
    for s in (.5,.1,.01,.0001):
        print(f"Activity {s}: fixed-line fraction {sqrt(s):.8f}, fixed-volume leading fraction {s**.25:.8f}")
    # Weighted upper bound from the local nuclearity argument in a
    # diagonal finite test instrument. nu <= sum exp(-beta energy).
    for n in (2,5,13):
        for beta in (.01,.1,1):
            ps=[(i+1)*2/(n*(n+1)) for i in range(n)]
            for start in range(n):
                s=sum(ps[start:])
                left=H([p/s for p in ps[start:]])*s*log(2)
                energy=sum(i*ps[i] for i in range(start,n))
                norm=sum(exp(-beta*i) for i in range(n))
                right=2*beta*energy+2*s*log(norm)+s*log(1/s)
                assert left<=right+1e-12
    print("Finite diagonal checks of the local record inequality passed.")

if __name__=="__main__":
    records()
    occupation_checks()
    broadband()
