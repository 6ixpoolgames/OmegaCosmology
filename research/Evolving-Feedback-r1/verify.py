"""Finite and analytical certificates for note 58. Python 3.10+, standard library."""
from fractions import Fraction as F
from functools import lru_cache

p, u, v = F(1,16), F(1,2), F(1,64)
a, b = u-p, u+p-2*v
H = p+a/2
Y = F(527,2000)
BASE = F(26252096,10**8)
# Q(x) is the maximum expected terminal advantage over A in units
# of B*(B-1) times the score z-x*q. All transitions round down.
PREC = 90


def premium(t,x,cap=None,first_wait=False):
    m = t+1
    B = t*m
    maxk = t if cap is None else min(cap,t)
    scale = x.denominator*4096*(1<<PREC)
    norm = B*(B-1)*scale
    # For s past splits with 2*s >= (B-1)*x, A is optimal at
    # every remaining turn, by the one-decision identity. All higher
    # entries are zero. Full tables are used to test the cap separately.
    full = cap is not None
    cut = (x.numerator*(B-1))//(2*x.denominator)+1
    # Use a tight exact denominator for each one-round kernel.
    @lru_cache(None)
    def kernel(k,move):
        row = [1]
        for stay in [1]*(k+1-move)+[15]*(t-k-move)+[63]*(2*move):
            row = [stay*left+right for left,right in zip(row+[0],[0]+row)]
        shift = k+1-move+4*(t-k-move)+12*move
        assert sum(row)==1<<shift
        return tuple(row),shift

    def integrate(values,k,move,n):
        weights,shift = kernel(k,move)
        # A packed non-negative integer product gives all sliding dot products.
        # Each field is wide enough to contain max(values)*sum(weights).
        low, high = min(values), max(values)
        if low==high:
            return [low]*n
        size = ((high-low).bit_length()+shift+7)//8
        pack = int.from_bytes(b''.join((w-low).to_bytes(size,'little') for w in values),'little')
        wpack = int.from_bytes(b''.join(w.to_bytes(size,'little') for w in reversed(weights)),'little')
        out = (pack*wpack).to_bytes((len(values)+m)*size,'little')
        return [low+(int.from_bytes(out[i:i+size],'little')>>shift)
                for i in range(m*size, (m+n)*size, size)]

    vals = [[0]*(B+1 if full else cut+1)]*(maxk+1)
    for t0 in range(t-1,-1,-1):
        j=t-t0-1
        amove=int(j>=2)
        n= t0*m+1 if full else min(t0*m+1,cut)
        nxt=[]
        step = 2*abs(28*j-34)*64*x.denominator*(1<<PREC)
        for k in range(min(t0,maxk)+1):
            # Remaining sum of split probabilities in 64ths for WAIT then A.
            count = max(j-2,0)
            r0=(j+1)*(4*m+28*(k+1))+28*count*(j+1)//2-34*count
            diff=28*j-34
            fdiff=(32**2-4**2)*j-(32**2+4**2-2)
            shift0 = ((abs(diff)*64*(B-1)*x.numerator -
                      (abs(diff)*(2*r0+diff)-(fdiff if diff>0 else -fdiff))*x.denominator)
                      <<PREC)
            wait = integrate(vals[k],k,0,n)
            if k<maxk and not (first_wait and t0==0):
                build=integrate(vals[k+1],k,1,n)
                ref,other=(build,wait) if amove else (wait,build)
                row=[max(z,w+shift0-i*step) for i,(z,w) in enumerate(zip(ref,other))]
            elif amove:
                row=[w+shift0-i*step for i,w in enumerate(wait)]
            else:
                row=wait
            if not full and n==cut:
                row.append(0)
            nxt.append(row)
        vals=nxt
    return F(vals[0][0],norm), F(vals[0][0]+t,norm)

def logbounds(x):
    """Log of x >= 1 by the series for 2 atanh(y)."""
    assert x >= 1
    y = (x-1)/(x+1)
    n = 24
    lo = 2*sum(y**(2*i+1)/(2*i+1) for i in range(n))
    return lo, lo+2*y**(2*n+1)/((2*n+1)*(1-y**2))


def entropy(d):
    x = F(1, 2**d)
    lo, hi = logbounds(1/(1-x))
    l2, h2 = logbounds(F(2))
    return d*x+(1-x)*lo/h2, d*x+(1-x)*hi/l2


pl, pu = entropy(4)
vl, vu = entropy(6)
gl, gu, cl, cu = 1-pu, 1-pl, 1+pl-2*vu, 1+pu-2*vl
assert F('.66270') < gl < gu < F('.66272')
assert F('1.105') < cl < cu < F('1.106')


def early(t,d):
    j = min(d,t-2)
    B = t*(t+1)
    W = t+j*t-j*(j+1)//2
    Q = p*B+a*W-b*j
    F2 = (W-j)*u*u+(B-W-j)*p*p+2*j*v*v
    assert Q >= p*B and W<=B/2
    return Q/B,(Q**2-F2)/(B*(B-1)),W,j


def scores(d):
    # T=16 plus the number of extra cells before a geometric stop.
    # Every term is exact. Enclose each partial sum on a fixed grid.
    scale = 10**30
    upto, beta = 1024, F(15,16)
    sums = [0]*4
    mass = 1-beta
    for t in range(16,upto+1):
        q,z,W,D = early(t,d)
        for i,y in enumerate((q,z,W,D)):
            sums[i] += int(y*mass*scale)
        mass *= beta
    n = upto-15
    tail = beta**n
    assert mass==(1-beta)*tail
    # Conditional on T>=upto+1, T=upto+1+G, EG=15, Var(G)=240.
    tbar = upto+1+15
    Bt = tbar*(tbar+1)+240
    eps = F(n,scale)
    q,z,W,D = (F(y,scale) for y in sums)
    q1,z1,W1,D1 = (y+eps+tail*bound for y,bound in
                    zip((q,z,W,D),(1,1,Bt,tbar)))
    return q,q1,z,z1,z/q1,z1/q,gl*W-cu*D1,gu*W1-cl*D



def expbound(t):
    # Taylor lower sum for exp(t), t positive.
    term = F(1)
    total = term
    for i in range(1,161):
        term *= t/i
        total += term
    return 1/total


def certify():
    ql,qu,zl,zu,wl,wu,jl,ju = scores(10**6)
    print('A  q=%.16f z=%.16f w=%.16f J=%.12f' % (ql,zl,wl,jl))
    assert BASE < wl < wu < F('.262520960775')
    assert F('.25') < ql and ju/ql < 1430 and ju<376
    assert F('.0689') < zl
    assert (u*(1-u)-p*(1-p)) < (u*(1-u)+p*(1-p)-2*v*(1-v)) < 2*(u*(1-u)-p*(1-p))
    assert H+(H+H/p-1)/271 < F('.296')
    # The suffix advantage tail at Y for lengths 56 and above.
    n=56
    B0=n*(n+1)
    assert H-b/(n+1)-1/B0-Y >= F('.008')
    assert F(B0,B0-1)*H**2 < F('.08')
    assert 1-expbound(F('.8'))-F('.4') > F('.15')
    assert F('.15')*p+F('.8')*F('.004')>F(1,80)
    beta=F(15,16)
    tail=beta**(n-16)*F('.08')*expbound(F(B0,80))
    G, BG = tail, B0*tail
    Glo, Ghi = F(0), tail
    print('T | upper advantage at y=.2635')
    for t in range(16,n):
        mass=(1-beta)*beta**(t-16)
        low,high=premium(t,Y)
        if t<20 or t in (22,28,40,55):
            print(t, '%.12g' % high, flush=True)
        G += mass*high
        BG += t*(t+1)*mass*high
        if t<=24:
            Glo += mass*premium(t,BASE)[0]
            Ghi += mass*premium(t,F('.262520960775'))[1]
        else:
            Ghi += mass*high
    assert G < (Y-wu)*ql
    assert wu+G/ql < F('.262520960775')
    dl, dh=Glo/qu, Ghi/ql
    print('tail E[premium; T>=56]       <= %.10g' % tail)
    print('E[premium(Y)]                <= %.12g' % G)
    print('E[B*premium(Y)]              <= %.12g' % BG)
    print('live w minus blind w         [%.15g, %.15g]' % (dl,dh))
    assert F('7e-15') < dl < dh < F('1e-14')
    qloss=G/(Y-wu-dh)
    Jloss=5*BG/(Y-wu-dh)
    zloss=(wu+dh)*qloss
    # Relative leading excess coefficient gap in the two populations.
    gaplow=F('.04')*F('.63')*272*dl*ql/((wu+dh)*ju)
    gaphigh=zloss/zl+Jloss/jl
    print('upper losses q %.12g z %.12g J %.12g' % (qloss,zloss,Jloss))
    print('relative coefficient loss    [%.12g, %.12g]' % (gaplow,gaphigh))
    assert F('8.1669e-15')<dl<dh<F('8.1671e-15')
    assert Jloss < F('3.47e-9')
    assert zl>F('.06895') and zu<F('.06896') and ql>F('.26266') and qu<F('.26268')
    assert qloss<F('2.527e-12') and zloss<F('6.633e-13')
    assert G<F('2.474e-15') and BG<F('6.784e-13') and tail<F('2.842e-20')
    assert gaplow>F('1.49e-16') and gaphigh<F('1.89e-11')
    print('benchmark without extra wiring charge %.12f' % ((1+wl)*zl*jl/4))
    # Strictness on the 16-round job, even against early schedules.
    assert premium(16,BASE)[0] > F('3e-14')
    assert F(17,271) < BASE
    return dl,dh


def price_certificates():
    # Compare to A conditional on the same history, then use A for the suffix.
    C=F(1430)
    x=F('.30')
    # U and V increments. For remaining j>=2 all checks extend linearly.
    for j in (0,1,2,None):
        dq=a if j is None else a*j-b
        dv=(u*u-p*p) if j is None else (u*u-p*p)*j-(u*u+p*p-2*v*v)
        gj=gl if j is None else (gl*j-cu if j>=2 else gu*j-cl)
        gjhi=gu if j is None else (gu*j-cl if j>=2 else gl*j-cu)
        assert 0<dv/dq<1 and F('.63')<gj/dq<gjhi/dq<5
    assert F('.96')*F('.63')*23*24>C*x/(1+x)
    for t in range(16,23):
        B=t*(t+1)
        smallest=F(1000)
        for j in range(t):
            for k in range(t-j):
                count=max(j-2,0)
                r0=(j+1)*(p*(t+1)+a*(k+1))+a*count*(j+1)/2-b*count
                dq=a*j-b
                rmin=(2*r0+dq-1)/(B-1)
                assert rmin>0
                cost=gl*j-cu if j>=2 else cl-gu*j
                margin=F('.96')*cost-C*abs(dq)*max(0,x-rmin)/((1+x)*B)
                # Each earlier missed build can fund .014 of the
                # exceptional shortfall on the j=2 step.
                margin += (t-3-k)*F('.014') if j==2 else -F('.014') if j>=3 else 0
                smallest=min(margin,smallest)
        assert smallest>0
        print('T=%d spare margin after charges >= %.9f bits' % (t,smallest))



def independent_checks():
    # Independent 16-round maximum for the best placement without observation:
    # all 65,536 timetables, and the unconstrained DP with/without truncation.
    t=16
    m=t+1
    B=t*m
    best=(-(1<<90),-1)
    maxZ, maxQ, bestfirst=-1,-1,-(1<<90)
    for mask in range(1<<t):
        w=t+sum(t-1-j for j in range(t) if mask&(1<<j))
        d=mask.bit_count()
        r=4*B+28*w-34*d
        f=(w-d)*32**2+(B-w-d)*4**2+2*d
        z=r*r-f
        val=Y.denominator*z-Y.numerator*(B-1)*r*64
        best=max(best,(val,mask))
        maxQ=max(r,maxQ)
        maxZ=max(z,maxZ)
        if not (mask&1):
            bestfirst=max(bestfirst,val)
    qa,za,_,_=early(t,t-2)
    assert best[1]==(1<<14)-1 and qa==F(maxQ,B*64) and za==F(maxZ,B*(B-1)*4096)
    assert bestfirst < best[0]
    assert premium(16,Y)==premium(16,Y,16)
    assert premium(17,Y)==premium(17,Y,17)
    # Check against a separate direct terminal-payoff recursion.
    zcheck=direct(16,Y)
    lo,hi=premium(16,Y)
    assert lo<=zcheck-(za-Y*qa)<=hi
    for t in (16,17,18):
        no_first = premium(t,Y,first_wait=True)[1]
        print('T=%d forced first WAIT premium <= %.12f' % (t,no_first))
        assert no_first < 0
        if t==16:
            assert no_first < -F('.00484')
            assert F('2.474e-15')-F(3,4)*F('2.2e-11')*F('.00484')/32<0
    cells=lambda T: sum(2*(t+1)*(1+t*(T+1)) for t in range(T))
    assert cells(16)==46512 and sum(cells(t) for t in range(16,32))==4170400
    print('Table entries through lengths 16 and 31: 46,512 and 4,170,400')
    print('Injected resampling at 2.2e-11 exceeds the live threshold gain.')
    for d in (0,1,2,3,8,15):
        low,hi=premium(16,Y,d)
        alt=direct(16,Y,d)
        assert low<=alt-(za-Y*qa)<=hi
    print('All 65,536 blind timetables and direct integer DP checks passed.')


def direct(t,x,d=None):
    # This reference recursion uses the terminal count itself, with no
    # advantage formula, no packed products and no rounding or pruning.
    d=t if d is None else d
    m=t+1
    B=t*m
    @lru_cache(None)
    def weights(k,e):
        poly=[1]
        for a0 in [32]*(k+1-e)+[4]*(t-k-e)+[1]*(2*e):
            tmp=[0]*(len(poly)+1)
            for j,v0 in enumerate(poly):
                tmp[j]+=(64-a0)*v0
                tmp[j+1]+=a0*v0
            poly=tmp
        return poly
    rows=[[s*((s-1)*x.denominator-(B-1)*x.numerator)
           for s in range(B+1)]]*(d+1)
    for j in range(t-1,-1,-1):
        prev=[]
        for k in range(min(j,d)+1):
            dest=[(weights(k,c),rows[k+c]) for c in range(1+int(k<d))]
            prev.append([max(sum(a*b for a,b in zip(poly,row[s:s+m+1]))
                             for poly,row in dest) for s in range(j*m+1)])
        rows=prev
    return F(rows[0][0],64**B*B*(B-1)*x.denominator)


def gate_checks():
    x=F('.24')
    # A hidden polarity permits at most a fair chance of building.
    qi=p+a/4
    assert qi==F(11,64)
    assert a*a/(12*16)<F('.001')
    # Even if the controller never observes pulses, the variance of the
    # random commands has to be counted in the double-split chance.
    z0=(qi**2+F('.001'))*272/271
    assert z0 < F('.031')
    j0=(gu*615-cl*29 + 31*gu)/2
    assert j0 < F('198.04')
    # Uniform adaptive w bound. E[(U-(x-p))_+] <= sd(U)/2 < .016.
    assert qi < x-p and 4*F('.016')**2>F('.001')
    assert F('.0252')**2 > qi/272
    e=p*(p-x)+(H-p)*F('.016')+(H-p)*F('.0252')+qi/272
    assert e < F('-.001')
    print('hidden routing: E[P^2-xP]+error bound at .24 <= %.9f' % e)
    print('hidden routing: upper z %.9f, upper J %.9f' % (z0,j0))
    ql,qu,zl,zu,wl,wu,jl,ju=scores(10**6)
    ratio=(1+wl)*zl*jl*(1-F('2e-11'))/((1+x)*z0*j0)
    assert ratio>F('4.33')
    print('live / hidden leading excess ratio lower bound %.9f' % ratio)
    assert 1/(16*(1+F('.30')))>F('.048')
    # A length with a strictly better extension for every d.
    tc=64
    bc=tc*(tc+1)
    bd=p+a/64
    assert bd+(bd+bd/p-1)/(bc-1)<F('.070')
    assert H-b/65 > F('.27')
    gain=F('.27')*(F('.27')-F('.296'))-F(1,bc-1)-p*(F('.070')-F('.296'))
    assert gain > F('.006')
    print('minimum pressure-score improvement on the long job %.9f' % gain)
    # Optional charge for the inherited storage. Each new place and its two
    # input lines must be funded, including when the page count grows.
    def ledger(k,bits):
        return 2*k*(1+bits*(k.bit_length()-1))
    for bits in (1,64,4096):
        for k in range(16,800):
            diff=ledger(k+1,bits)-ledger(k,bits)
            pages=(k+1).bit_length()-1
            extra=int((k+1)&k==0)
            assert diff==2+2*bits*(pages+k*extra)
    print('Paid memory accounting passed, including level crossings.')

if __name__=='__main__':
    independent_checks()
    gate_checks()
    price_certificates()
    certify()
    print('All checks passed.')
