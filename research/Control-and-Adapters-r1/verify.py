"""Note 38. Python 3.10+ with NumPy. All 16 response tables on the same circuit."""
from itertools import product
from math import log2, sqrt
import numpy as np

bits=(0,1)
pairs=list(product(bits,repeat=2))
tables=list(product(bits,repeat=4))
labels=('central','local','joint')
axes=[tuple(pair[j] for pair in pairs) for j in range(2)]
axes.append(tuple(c^l for c,l in pairs))
H=np.array([[1,1],[1,-1]])/sqrt(2)
read=np.kron(H,H)


def entropy(p):
    p=np.asarray(p).ravel()
    assert p.min()>-1e-12 and abs(p.sum()-1)<1e-10
    p=p[p>1.e-14]
    return -float(p@np.log2(p))


def kind(f):
    for i,a in enumerate(axes):
        if f in (a,tuple(1-v for v in a)):
            return i
    return 3


def law(f,j,c,l):
    # Physical order: C,L, priority and mark. Compute both outputs
    # by controlled XOR, then phase the unpinned input and read both in X.
    psi=np.zeros((4,2,2),complex)
    perm=set()
    for i,(x,y) in enumerate(pairs):
        for g,w in pairs:
            perm.add((i,g^f[i],w^axes[j][i]))
        phase=(1j)**(y if j==0 else x)
        psi[i,f[i],axes[j][i]]=phase*sqrt((c if x else 1-c)*(l if y else 1-l))
    assert len(perm)==16
    out=abs(np.einsum('uv,vij->iju',read,psi))**2
    joint=out.sum(axis=2)
    assert np.max(abs(out-joint[:,:,None]/4))<1.e-12
    assert abs(entropy(out)-entropy(joint)-2)<1.e-11
    return entropy(out)


def run():
    caps=[]
    for f in tables:
        idx=kind(f)
        sizes=[len(set(zip(f,a))) for a in axes]
        if idx==3:
            assert max(sizes)<=3
        else:
            assert sizes==[2 if j==idx else 4 for j in range(3)]
        vals=np.array([law(f,j,.5,.5) for j in range(3)])
        if idx!=3:
            assert np.allclose(vals,[3 if j==idx else 4 for j in range(3)])
        else:
            assert np.max(vals)<=2+log2(3)+1.e-11
        for c,l in product((0.,.2,.4,.5,.6,.9,1.),repeat=2):
            for j in range(3):
                assert law(f,j,c,l)<=2+log2(sizes[j])+1.e-10
        caps.append(vals)
    print('All 16 tables, 3 possible marks, 49 product preparations. XOR permutations and joint Born laws checked.')
    scores=np.array(caps)
    print('Bits conditional on mark type, including both final carrier readings.')
    for p in ((.1,.6,.3),(.6,.1,.3),(.6,.3,.1),(1/3,1/3,1/3)):
        best=np.max(scores@p)
        assert abs(best-(4-min(p)))<1.e-11
        print('p=',p,'  optima',[(labels[j],round(float(scores[tables.index(a)]@p),6)) for j,a in enumerate(axes)])
    tests=0
    for a in range(51):
        for b in range(51-a):
            p=np.array((a,b,50-a-b))/50
            assert abs(max(scores@p)-(4-min(p)))<1.e-11
            tests+=1
    print('Verified optimum at %d grid points. Universal upper bound for unbalanced rules %.10f.'%
          (tests,2+log2(3)))
    biased=2+1.8*entropy([.4,.6])
    assert biased>3.7
    for c,l in product((.4,.6),repeat=2):
        v=[law(axes[0],j,c,l) for j in range(3)]
        assert abs(np.dot(v,[.2,.4,.4])-biased)<1.e-11
    print('Central rule with 60 percent alignment, guaranteed floor %.10f. Best local-influence ceiling 3.7000000000.'%biased)
    # Both proposals separately recorded before the final readout.
    for f in tables:
        for j in range(3):
            joint=np.zeros((4,2,2,4))
            for i in range(4):
                joint[i,f[i],axes[j][i],:]=abs(read[:,i])**2/4
            assert abs(entropy(joint)-4)<1.e-11
    print('Both proposals already recorded: all 16 rules tie at four bits with independent fair inputs.')
    print('All checks passed.')


if __name__=='__main__':
    run()
