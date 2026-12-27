"""Return and excision, research note 33. Python 3.10+, standard library.
All policy differences are calculated with rational numbers. No simulation.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import prod, log2, fsum

GAIN=Q(1,4)
LAUNCH=Q(1,2)
COST=1


def entropy(p):
    return -fsum(float(a)*log2(float(a)) for a in p)


def line(M):
    @lru_cache(None)
    def V(n,k):
        # Units of extra productive station-rounds, k workshops ready.
        if n==0:
            return 0
        wait=k+V(n-1,k)
        if k==M:
            return wait
        build=k-1+V(n-1,k+1)
        return max(wait,build)

    @lru_cache(None)
    def dormant(n):
        if n==0:
            return Q(0)
        return (V(n-1,1)+dormant(n-1))/2

    def area(n):
        return 2*(1-Q(1,2**max(n,0)))

    for n in range(1,81):
        exact=n+sum(max(0,n-j-1) for j in range(1,M))
        assert V(n,1)==exact
        excess=area(n)+sum(area(n-j-1) for j in range(1,M))
        assert exact-dormant(n)==excess
        assert exact-dormant(n)==sum((V(n-i,1)-V(n-i-1,1))*Q(1,2**i)
                                      for i in range(n))
        if M==8 and n in (1,5,6,8,16,32):
            gap=GAIN*LAUNCH*excess-COST
            print(f'  T={n:2d}  access gap {float(LAUNCH/2**n):.10f}'
                  f'  protect minus release {float(gap):+.10f} bits')
    assert 0<2*M-V(80,1)+dormant(80)<Q(1,10**12)


def spread(a,M,mode):
    # Bit zero is the initial site. Candidate parents include self.
    full=(1<<M)-1
    if mode=='none':
        return a
    z=a if mode=='all' else a&1
    return (a | z<<1 | z>>1 | z>>(M-1) | z<<(M-1)) & full


def transition(M,r,d,mode,permission=Q(1)):
    # P(active) is r without support and 1-(1-r)*d with support.
    N=1<<M
    P=[]
    for a in range(N):
        potential=spread(a,M,mode)
        row=[]
        p=[r+(1-r)*(1-d)*(1 if a>>j&1 else permission)
           if potential>>j&1 else r for j in range(M)]
        for b in range(N):
            row.append(prod(x if b>>j&1 else 1-x for j,x in enumerate(p)))
        assert min(row)>0 and sum(row)==1
        P.append(row)
    return P


def backward_matrix(M,r,d):
    # From one target, conditional on the damage masks, count possible
    # ancestors. A layer contributes only when no fresh start occurs in it.
    N=1<<M
    P=[]
    for a in range(N):
        row=[Q(0)]*N
        for mask in range(N):
            live=mask.bit_count()
            row[spread(a&mask,M,'all')]+=(1-d)**live*d**(M-live)
        assert sum(row)==1
        P.append([x*(1-r)**a.bit_count() for x in row])
    return P


def times(P,v):
    return [sum(x*y for x,y in zip(row,v) if x and y) for row in P]


def limit(P,activity,rate=False):
    # Sum of future activity differences against the all-off start.
    N=len(P)
    a=[[Q(int(i==j))-P[i][j]+P[0][j] for j in range(1,N)]
       +[Q(activity[i]-activity[0])] for i in range(1,N)]
    for i in range(N-1):
        pivot=next(j for j in range(i,N-1) if a[j][i])
        a[i],a[pivot]=a[pivot],a[i]
        q=a[i][i]
        a[i]=[x/q for x in a[i]]
        for j in range(N-1):
            if i==j or not a[j][i]:
                continue
            q=a[j][i]
            a[j]=[x-q*y for x,y in zip(a[j],a[i])]
    f=[Q(0)]+[row[-1] for row in a]
    y=times(P,f)
    assert all(f[i]==activity[i]-activity[0]+y[i]-y[0] for i in range(N))
    if rate:
        return activity[0]+y[0]
    return f[1]


def ring(M,r,d,mode,T=16):
    P=transition(M,r,d,mode)
    B=backward_matrix(M,r,d) if mode=='all' else None
    values=[Q(a.bit_count()) for a in range(1<<M)]
    back=values
    remaining=limit(P,values)
    ceiling=1+3*(1-d)*(1-r)/r
    if B:
        assert remaining<=ceiling
    K=Q(0)
    margins=[]
    for t in range(T):
        term=values[1]-values[0]
        assert term>=0
        if B:
            assert back[1]==term
            back=times(B,back)
        K+=term
        assert K<=remaining
        values=times(P,values)
        margins.append(K*GAIN*LAUNCH-COST)
    if mode=='none':
        assert remaining==1/(1-(1-r)*(1-d))
    net=remaining*GAIN*LAUNCH-COST
    print(f'{str(r):>5} {str(d):>5} {mode:>4}   '+
          ' '.join(f'{float(x):+.8f}' for x in [margins[3],margins[7],margins[15],net]))
    return margins,net


def recurrent():
    M,r,d=5,Q(1,16),Q(3,8)
    v=[Q(a.bit_count()) for a in range(1<<M)]
    lo,hi=Q(1,4),Q(3,4)
    Ps=[transition(M,r,d,'all',p) for p in (lo,hi)]
    bound=M*GAIN*r*(1-r)**2*d*(1-d)*(hi-lo)
    rates=[limit(P,v,True) for P in Ps]
    rate=GAIN*(rates[1]-rates[0])
    assert rate>=bound>0
    print('Continuing restriction. Mean active sites at low and high permission:',
          *(f'{float(z):.10f}' for z in rates))
    print('Bits per round. Lower bound',f'{float(bound):.10f}',
          'limiting gain',f'{float(rate):.10f}')
    a,b=v,v
    total=Q(-1)
    first=None
    for t in range(32):
        diff=[GAIN*(y-x) for x,y in zip(a,b)]
        assert min(diff)>=(bound if t>=2 else 0)
        total+=diff[0]
        if first is None and total>0:
            first=t+1
        if t+1 in (8,16,32):
            print(f'{t+1} rounds from idle, net of 1 bit: {float(total):+.9f}')
        a,b=times(Ps[0],a),times(Ps[1],b)
    assert first is not None
    print('First winning deadline from idle, net of 1 bit:',first)


def main():
    ordinary=(Q(1,2),Q(1,4),Q(1,8),Q(1,8))
    assert entropy([Q(1,4)]*4)-entropy(ordinary)==GAIN
    print('Line. Eight sites, one fair rebuilding attempt per lost round.')
    for M in range(1,17):
        line(M)
    print('1,280 line comparisons agree with optimal control by backward induction.')
    print('Five-site ring. Net bits for protection over release.')
    print(' r      d    mode     T=4         T=8         T=16        limit')
    for r,d in [(Q(1,16),Q(3,8)), (Q(1,8),Q(3,8)), (Q(5,32),Q(1,8))]:
        values=[ring(5,r,d,m) for m in ('none','root','all')]
        if r==Q(1,16):
            assert values[0][1]<0 and values[1][1]<0
            assert values[2][0][3]<0<values[2][0][15]<values[2][1]
            first=next(i+1 for i,x in enumerate(values[2][0]) if x>0)
            print('First winning deadline with all links in the first environment:',first)
        elif r==Q(1,8):
            assert all(v[1]<0 for v in values)
        else:
            assert values[1][0][-1]>0 and values[2][1]<0
    print('Exact rational checks of the late crossover at d = 3/8.')
    for h,lo,hi in [(16,87232,87233), (None,87396,87397)]:
        for num in (lo,hi):
            P=transition(5,Q(num,10**6),Q(3,8),'all')
            v=[Q(a.bit_count()) for a in range(32)]
            if h is None:
                K=limit(P,v)
            else:
                K=Q(0)
                for _ in range(h):
                    K+=v[1]-v[0]
                    v=times(P,v)
            assert K>8 if num==lo else K<8
        print(f'T={h or "limit"}: threshold between {lo/10**6:.6f} and {hi/10**6:.6f}.')
    # Check the no-damage expression separately, including wrap-around.
    for M in (3,4,5):
        for r in (Q(1,16),Q(1,3),Q(3,4)):
            B=backward_matrix(M,r,Q(0))
            v=[Q(a.bit_count()) for a in range(1<<M)]
            volume=0
            for i in range(10):
                size=min(2*i+1,M)
                assert v[1]==size*(1-r)**volume
                volume+=size
                v=times(B,v)
    print('Forward and reverse calculations agree. All 32 states communicate in each positive-damage test.')
    recurrent()
    print('All checks passed.')


if __name__=='__main__':
    main()
