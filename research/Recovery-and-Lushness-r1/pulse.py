"""Local reversible realisation of the recurrent repair comparison (NumPy)."""
import math
import itertools
import numpy as np

K, groups = 12, 10
V, U = K+1, K-1
N = K*groups
alpha = math.pi/6  # sin^2 alpha = 1/4
modes = {'C':5, 'D':4}  # Number of waiting groups in each programme.
hn = math.log2(K)
binary = lambda e: -e*math.log2(e)-(1-e)*math.log2(1-e)
gap = 1-binary(.25)


def active(p,tag):
    return tag//K>=modes[p]


def restored(p,b,j):
    # j=4*shock_trit + 2*A + B. Shock on trit 2, after the tick.
    return j//4!=2 and (b>=modes[p] or j%4 in (2,3) or (p=='D' and j%4==1))


def label_table(p):
    # Map each (old group, raw output) to a distinct arrival label for the next tick.
    # The new group decodes the restored flag. The whole permutation is reversible.
    order = sorted(range(N),key=lambda x:restored(p,*divmod(x,K)))
    perm = np.argsort(order)
    assert sorted(perm.tolist())==list(range(N))
    assert all(active(p,perm[x])==restored(p,*divmod(x,K)) for x in range(N))
    return perm


def block(theta):
    # Input subcolumn k packs an old trit and two old bits. At work the last
    # old bit can interchange agreement and opposition. Conditional entropy is fixed.
    h = np.array([[1,1],[1,-1]])/math.sqrt(2)
    c,s=math.cos(theta),math.sin(theta)
    r=np.array([[c,-s],[s,c]])
    f=np.exp(2j*math.pi*np.outer(range(3),range(3))/3)/math.sqrt(3)
    return np.kron(f,np.kron(h,r)[[0,1,3,2],:])


def build(p,theta):
    perm=label_table(p)
    mat=np.zeros((N,N),dtype=complex)
    for b in range(groups):
        i=slice(b*K,(b+1)*K)
        mat[perm[i],i] = block(theta if active(p,b*K) else math.pi/4)
    assert np.max(np.abs(mat.conj().T @ mat-np.eye(N)))<1e-12
    prob=np.abs(mat)**2
    logs=np.zeros_like(prob)
    np.log2(prob,out=logs,where=prob>0)
    ent=-np.sum(prob*logs,axis=0)
    mask=np.array([active(p,x) for x in range(N)])
    info=1-binary(math.sin(theta)**2)
    assert np.max(np.abs(ent-(hn-info*mask)))<1e-12
    assert np.max(np.abs(prob[mask].sum(axis=0)-np.where(mask,2/3, 1/3 if p=='C' else 1/2)))<1e-12
    for x in range(N):
        table=prob[perm[K*(x//K):K*(x//K+1)],x].reshape(3,2,2)
        assert np.allclose(table.sum(axis=(1,2)),1/3)
        for axis in (1,2):
            assert np.allclose(table.sum(axis=(0,axis)),.5)
    # At the relay I -> first parked state by mat. Check the remaining basis
    # permutation from parked lanes and O back to the chain or to I.
    digit=np.argsort(perm)%K
    images=set()
    for tag,j in enumerate(digit):
        delay=2*(K-1+int(j))
        images.update([('park',tag,k) for k in range(1,delay+1)])
        images.update([('out',tag,0),('in',tag,0)])
    targets=set()
    for kind,z,k in images:
        delay=2*(K-1+int(digit[z]))
        if kind=='in':
            # After the unitary mixing of the incoming bundle.
            dest=('park',z,delay)
        elif kind=='out':
            dest=('in',z,0)
        elif k==1:
            dest=('out',z,0)
        else:
            dest=('park',z,k-1)
        targets.add(dest)
    assert targets==images
    return prob,ent,mask,perm


def check_positions():
    # Enumerate every possible 4-letter word. The departure inferred from any
    # moving state, or a parked countdown, fixes the entire history up to the letter.
    parents={1}
    checked=0
    for depth in range(4):
        nxt=set()
        for s in parents:
            t=2*K*(s-1)
            for j in range(K):
                delay=2*(K-1+j)
                d=t+delay
                a=V*d//2
                t2=K*d
                s2=t2//(2*K)+1
                assert t2-t>delay and s2==K*s+j and s2 not in nxt
                assert V*(a-d)==U*a==V*(t2-a)
                assert d==2*(s2-1)
                for n in [t+1,d-1,d]:
                    remaining=d-n+1
                    assert 1<=remaining<=delay and n+remaining-1==d
                for n in [d+1,(a+d)//2,a]:
                    x=V*(n-d)
                    assert n-x//V==d
                for n in [a+1,(t2+a)//2,t2]:
                    x=V*(t2-n)
                    assert (n+x//V)//K==d
                nxt.add(s2)
                checked+=1
        assert len(nxt)==K**(depth+1)
        parents=nxt
    return checked


def exact_at_tick(p,model,n):
    # Explicit weighted tree with the physical time of each split. No mass cutoff.
    prob,ent,mask,perm=model
    stack=[(1,0,1.)]
    leaves=[]
    jobs=0.
    while stack:
        s,x,weight=stack.pop()
        if 2*K*(s-1)>=n:
            leaves.append(weight)
        else:
            jobs+=weight*mask[x]
            for j in range(K):
                y=perm[(x//K)*K+j]
                stack.append((K*s+j,y,weight*prob[y,x]))
    assert abs(math.fsum(leaves)-1)<1e-11
    return -math.fsum(w*math.log2(w) for w in leaves),jobs,len(leaves)


def main():
    print('Arrival and departure checks:',check_positions(),'extensions to depth four.')
    models={p:build(p,alpha) for p in modes}
    for p in modes:
        build(p,math.pi/4)
        prob,ent,mask,perm=models[p]
        w=np.zeros(N)
        w[0]=1.
        hh,jobs=0.,0.
        for n in range(1,201):
            jobs+=float(mask @ w)
            hh+=float(ent @ w)
            w=prob @ w
            assert abs(hh-(n*hn-gap*jobs))<1e-9
            if n<=4:
                # Latest split on level n-1, plus first time step needed to see it.
                until=2*K*(2*K**(n-1)-2)+1
                observed,observed_jobs,L=exact_at_tick(p,models[p],until)
                assert L==K**n
                assert abs(hh-observed)<1e-10 and abs(jobs-observed_jobs)<1e-10
        limit=.5 if p=='C' else .6
        assert abs(float(mask @ w)-limit)<1e-10
        print(p,'mean work fraction at logical tick 201:',round(float(mask @ w),9),
              'limiting breadth/round:',round(hn-gap*limit,12))
    print('Physical tick, prefixes (each), C bits, D bits, C minus D, D minus C work')
    for n in [1,289,529,6865,82921,120000,240000]:
        c,jc,lc=exact_at_tick('C',models['C'],n)
        d,jd,ld=exact_at_tick('D',models['D'],n)
        assert lc==ld
        print(n,lc,*(round(x,9) for x in [c,d,c-d,jd-jc]))
    print('Asymptotic C lead per log2(physical tick):',gap/(10*hn))
    print('Asymptotic D extra work per log2(physical tick):',1/(10*hn))
    print('All tests passed.')


if __name__=='__main__':
    main()
