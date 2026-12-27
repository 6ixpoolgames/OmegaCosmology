"""Research note 49. Python 3.10+, standard library only."""
from math import comb, fsum, log2, pi, sin, sqrt, isclose, ceil

def check(x,y):
    assert isclose(x,y,abs_tol=2e-10,rel_tol=2e-10),(x,y)

def entropy(ps):
    return -fsum(p*log2(p) for p in ps if p>0)

def h(x):
    return entropy([x,1-x])

def C(n):
    return entropy([comb(n,j)/2**n for j in range(n+1)])

def angle_p(n,K):
    return sin(n*pi/(4*K))**2

def splitters():
    for t in (0,.02,.13,.25,.5,.73,.98,1):
        # Expand (sqrt(t) a' + sqrt(1-t) b') (-sqrt(1-t) a' + sqrt(t) b')
        amps=(-sqrt(2*t*(1-t)),t-(1-t),sqrt(2*t*(1-t)))
        ps=[a*a for a in amps]
        q=4*t*(1-t)
        check(sum(ps),1)
        check(ps[1]+2*ps[2],1)
        check(entropy(ps),h(q)+q)
    check(C(1),1)
    check(C(2),1.5)
    for b in (7,8,12):
        p1,p2=sin(pi/6)**2,sin(pi/3)**2
        f=[C(i)+C(2-i)+h(p)+p*b for i,p in enumerate((0,p1,p2))]
        D=(f[0]+f[2])/2-f[1]
        check(D,-.5-h(.25)/2+b/8)
        q=1/(1+2**(-1-D))
        score=lambda x:h(x)+x*(1+D)
        assert max(score(i/10000) for i in range(10001))<=score(q)+1e-12
        check(score(q),log2(1+2**(1+D)))
        print(f"Two inputs, {b} slots: conditional difference {D:+.9f}, full endpoint difference {1+D:+.9f}, best q {q:.9f}")
    for b in (0,1,3,8,16):
        for theta in (0,.02,.1,pi/6,pi/4,pi/2):
            for n in (0,1,2,5,12):
                end=sin(min(n*theta,pi/2))**2
                p=min(end,1/(1+2**(-b)))
                assert max(h(end*i/1024)+b*(end*i/1024) for i in range(1025))<=h(p)+b*p+1e-11

def tables(K):
    return ([C(j) for j in range(K+1)],[angle_p(j,K) for j in range(K+1)])

def thresholds(K,d,bank,rate=False):
    c,p=bank
    a=[d*c[j]+(0 if rate else h(p[j])) for j in range(K+1)]
    costs=[(K*a[j]-j*a[K])/(j*p[K]-K*p[j]) for j in range(1,K)]
    return costs[0],max(costs),costs.index(max(costs))+1

def best(K,d,b,bank,rate=False):
    c,p=bank
    w=[d*c[j]+(0 if rate else h(p[j]))+b*p[j] for j in range(K+1)]
    dyn=[(0,())]
    for n in range(1,K+1):
        dyn.append(max((dyn[n-j][0]+w[j],dyn[n-j][1]+(j,)) for j in range(1,n+1)))
    return dyn[K][0]/K,dyn[K][1],w[1],w[K]/K

def fixed():
    for K in list(range(2,55))+[64,80,100,128,200,256]:
        bank=tables(K)
        c,p=bank
        for j in range(1,K):
            assert p[j+1]-p[j]>p[j]-p[j-1]-1e-13
            assert c[j+1]-c[j]<c[j]-c[j-1]+1e-13
        for d in (1,K):
            lo,hi,where=thresholds(K,d,bank)
            assert best(K,d,hi+1e-4,bank)[1]==(K,)
            if K in (2,5,10,50,100,200):
                print(f"K={K:3}, d={d:3}: vs spread {lo:.7f}, sufficient vs every placement {hi:.7f} (n={where}), ratio {hi/(d*K):.7f}")
            if K==100:
                check(lo,hi)
                for b in (int(lo),int(lo)+1,200*d):
                    v,part,x,y=best(K,d,b,bank)
                    assert part==((K,) if b>hi else (1,)*K)
                    print(f"  b={b}: spread {x:.9f}, concentrated {y:.9f}, best occupied sites {len(part)}")
                a,z,_=thresholds(K,d,bank,True)
                check(a,z)
                v,part,x,y=best(K,d,200*d,bank,True)
                assert part==(K,)
                print(f"  Repeated service threshold {z:.8f}, rate difference at {200*d} = {y-x:+.9f}")
                s=1/K+(1-1/K)*K*(log2(comb(2*K-1,K))+d+1-(d*c[K]+1)/K)/(1e7*(p[K]-K*p[1]))
                print(f"  Activity ceiling including placement entropy, b=10^7: {s:.8f}")

def placements(total,length):
    if length==1:
        yield (total,)
    else:
        for x in range(total+1):
            for v in placements(total-x,length-1):
                yield (x,)+v

def partition(K,a):
    # Each entry is log2(sum of weights), expected occupied sites.
    # One more site is filled on each pass, with total supply fixed.
    row=[(0.0,0.0)]
    for i in range(K):
        out=[]
        for t in range(K+1):
            terms=[(row[t-j][0]+a[j],row[t-j][1]+(j>0))
                   for j in range(max(0,t-len(row)+1),t+1)]
            peak=max(x for x,_ in terms)
            z=fsum(2**(x-peak) for x,_ in terms)
            out.append((peak+log2(z),fsum(r*2**(x-peak) for x,r in terms)/z))
        row=out
    return row[K][0],row[K][1]/K

def stochastic():
    count=0
    for K in range(2,10):
        c,p=tables(K)
        delta=p[K]-K*p[1]
        xs=list(placements(K,K))
        count+=len(xs)
        assert len(xs)==comb(2*K-1,K)
        bins=[0]*(K+1)
        occ=[]
        for v in xs:
            r=sum(j>0 for j in v)
            bins[r]+=1
            occ.append(r)
            assert sum(p[j] for j in v)<=p[K]-delta*(r-1)/(K-1)+1e-12
            assert sum(c[j] for j in v)<=r*log2(1+K/r)+1e-12
        for r in range(1,K+1):
            assert bins[r]==comb(K,r)*comb(K-1,r-1)
        for d in (1,K):
            for b in (0,K,2*K*K,10*K*K,100*K*K):
                a=[(c[j]*d+h(p[j])+b*p[j])/K for j in range(K+1)]
                scores=[sum(a[j] for j in v) for v in xs]
                m=max(scores)
                z=fsum(2**(x-m) for x in scores)
                ps=[2**(x-m)/z for x in scores]
                s=fsum(x*r for x,r in zip(ps,occ))/K
                opt=entropy(ps)+fsum(x*y for x,y in zip(ps,scores))
                check(opt,m+log2(z))
                lz,occ_rate=partition(K,a)
                check(opt,lz)
                check(s,occ_rate)
                assert entropy(ps)<=log2(K)+2*K*h(s)+1e-10
                assert opt<=log2(K)+2*K*h(s)+d*s*log2(1+1/s)+s+b/(2*K)+1e-10
                assert (s*K-1)/(K-1)*(b*delta/K)<=log2(len(xs))+d+1-(d*c[K]+1)/K+1e-10
                assert opt>=b/(2*K)+(K-1)*log2(1+2**(-pi*b/(4*K*K)))-1e-10
                if K==9 and d==1:
                    print(f"All stochastic placements, K=9, d=1, b={b:4}: optimum {opt:.7f}, activity {s:.7f}")
    print(f"Enumerated {count:,} placements through K=9. Partition recursion matches direct summation.")
    K=100
    c,p=tables(K)
    for d in (1,K):
        for b in ((192,20000,100000,1_000_000) if d==1 else (19364,20000,100000,1_000_000)):
            v,s=partition(K,[(d*c[j]+h(p[j])+b*p[j])/K for j in range(K+1)])
            print(f"K={K}, d={d:3}, b={b:7}, random placement optimum {v:.7f}, activity {s:.9f}")
    for K in (3,6,11,30):
        for theta in (.001,.05,.2,.7,pi/2):
            for b in (0,.1,1,5,10):
                p=[min(sin(min(theta*n,pi/2))**2,1/(1+2**(-b))) for n in range(K+1)]
                for d in (1,K):
                    _,part,_,_=best(K,d,b,([C(i) for i in range(K+1)],p))
                    assert max(part)<=ceil(pi/(2*theta))
    print("Fixed coupling and saturation checks passed.")

if __name__=="__main__":
    splitters()
    fixed()
    stochastic()
