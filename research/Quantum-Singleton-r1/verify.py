"""Research note 35. Python 3.10+ and NumPy. Run python -I -B verify.py."""
from math import log2, sqrt, cos, sin, radians
from itertools import product
import numpy as np


def entropy(p):
    p=np.asarray(p,dtype=float).ravel()
    assert p.min()>-1.e-10 and abs(p.sum()-1)<2.e-10
    p=p[p>1.e-14]
    return -p@np.log2(p)


def h(x):
    return entropy([x,1-x])


def geometry(c):
    s=sqrt(1-c*c)
    z,a,v=np.eye(3)
    b=c*a+s*v
    d=-s*a+c*v
    A,B=np.outer(a,a),np.outer(b,b)
    return A,B,np.stack((z,b,d))


def operators(c):
    # Conditional on first and second disagreements, return the linear
    # maps on the route for each terminal pair of correction flags.
    I=np.eye(3)
    A,B,Z=geometry(c)
    for x,y in product((0,1),repeat=2):
        for f,g in product((0,1),repeat=2):
            K=(y*B if g else I-y*B)@(x*A if f else I-x*A)
            yield x,y,f,g,Z@K


def tests(c,rng):
    I=np.eye(3)
    G=np.zeros_like(I)
    effects=np.zeros((2,2,3,3))
    ops=list(operators(c))
    for x,y,f,g,K in ops:
        effects[x,y]+=K.T@K
        if not(f or g):
            G+=K.T@K/4
        if g:
            assert np.linalg.norm(K[[0,2]])<1.e-12
        elif y:
            assert np.linalg.norm(K[1])<1.e-12
    assert np.max(abs(effects-I))<1.e-12
    beta=(4-c*c-sqrt(4*c*c+5*c**4))/8
    assert abs(np.linalg.eigvalsh(I-G)[1]-beta)<1.e-12
    r=1+h(c*c)/2
    cap=log2(1+2**r)
    def stats(psi):
        law=np.array([abs(K@psi)**2/4 for *_,K in ops]).reshape(2,2,2,2,3)
        p=1-abs(psi[0])**2
        contrary=1-law[:,:,0,0,:].sum()
        assert contrary+1.e-12>=beta*p
        assert abs(p-law[:,:,:,:,1:].sum())<1.e-12
        H=entropy(law)-2
        assert H<=h(p)+p*r+1.e-11 and H<=cap+1.e-11
        return H,law.sum(axis=(2,3))
    p=2**r/(1+2**r)
    H,_=stats(np.array([sqrt(1-p),sqrt(p/2),1j*sqrt(p/2)]))
    assert abs(cap-H)<1.e-11
    _,m=stats(np.array([1.,1.,1j])/sqrt(3))
    assert np.max(abs(m-1/12))<1.e-12
    for _ in range(100):
        psi=rng.normal(size=3)+1j*rng.normal(size=3)
        stats(psi/np.linalg.norm(psi))
    return I-G,cap,beta


def copies():
    def g(degrees):
        return h(sin(radians(degrees))**2)
    def count(k):
        return log2(1+2**k)
    # In A's frame B is rotated by angle b-a, terminal Z by -a.
    def measure(a,b,mask,cmd=(0,0),rules=((0,1),(0,1)),return_k=False):
        t=radians(-a)
        Z=np.array([[1.,0.,0.],[0.,cos(t),sin(t)],[0.,-sin(t),cos(t)]])
        _,A,V=np.eye(3)
        B=cos(radians(b-a))*A+sin(radians(b-a))*V
        P=np.outer(A,A)*mask[0]
        Q=np.outer(B,B)*mask[1]
        I=np.eye(3)
        # The two rules map local target to alternative command.
        signals=[((cmd[0]^x)*mask[0],(cmd[1]^y)*mask[1])
                 for x,y in product(*rules)]
        k=1+sum((g(a) if u else 0) if not v else
                (g(b)+(g(b-a) if u else 0)) for u,v in
                signals)/4
        p=2**k/(1+2**k)
        psi=np.array([sqrt(1-p),sqrt(p/2),1j*sqrt(p/2)])
        law=[]
        for (x,y),f,r in product(signals,(0,1),(0,1)):
            K=(y*Q if r else I-y*Q)@(x*P if f else I-x*P)
            law.extend(abs(Z@K@psi)**2/4)
        assert abs(entropy(law)-2-count(k))<1.e-11
        return k if return_k else count(k)
    for a,b in product(range(0,91,5),repeat=2):
        for mask in product((0,1),repeat=2):
            measure(a,b,mask)
    # Varying the second setting after a first outcome still satisfies
    # the analytic 10-degree bound, which is checked here for fixed pairs.
    one=measure(45,0,(1,0))
    pair=measure(30,30,(1,1))
    best_equal=measure(45,45,(1,1))
    upper=count(1.75+g(10)/4)
    distinct=measure(30,60,(1,1))
    assert one<pair<best_equal<upper<distinct
    print('Fixed terminal detector. 1444 settings and masks. Bits above the four input bits.')
    for name,value in [('neither',measure(0,0,(0,0))),('best one',one),
                       ('two at 30 degrees',pair),('best identical setting',best_equal),
                       ('same 10-degree menu, upper bound',upper),
                       ('30 and 60 degrees',distinct),('certified margin over menu bound',distinct-upper)]:
        print('%s  %.10f'%(name,value))
    print('Permanent off switch. Exact suppression gap %.10f. At one percent, at least %.10f.'
          %(distinct-log2(3),distinct-log2(3)-h(.01)-.01*log2(3)))
    best=[0.]*3
    for cmd in product((0,1),repeat=2):
        for rules in product(list(product((0,1),repeat=2)),repeat=2):
            local=sum(int(x!=y) for x,y in rules)
            val=measure(30,60,(1,1),cmd,rules,True)
            assert val<=1+(2-local/2)*g(30)+1.e-11
            best[local]=max(best[local],count(val))
    print('All 64 pairs of binary response rules and command contexts at 30 and 60 degrees.')
    for n,value in enumerate(best):
        assert abs(value-count(1+(2-n/2)*g(30)))<1.e-11
        print('Revisable local inputs %d   best excess entropy %.10f'%(n,value))
    print('Precommitted advantage over the best with at least one revisable input %.10f.'
          %(best[0]-best[1]))


def late_axis(rng):
    I=np.eye(2)
    sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    def projector(axis):
        return (I+np.tensordot(axis,sigma,axes=1))/2
    def outcomes(r,a,j):
        rho=projector(r)
        law=[]
        for u,v in product((-1,1),repeat=2):
            P=projector(u*a)
            Z=projector(v*np.eye(3)[j])
            law.append(np.trace(Z@P@rho@P).real)
        return entropy(law)
    r=np.array([0.,0.,1.])
    for j,axis in enumerate((1,0,0)):
        assert abs(outcomes(r,np.eye(3)[axis],j)-2)<1.e-12
    cap=1+h((1+1/sqrt(3))/2)
    a=np.ones(3)/sqrt(3)
    r=np.array([1.,-1.,0])/sqrt(2)
    assert abs(sum(outcomes(r,a,j) for j in range(3))/3-cap)<1.e-12
    axes=rng.normal(size=(5000,3))
    axes/=np.linalg.norm(axes,axis=1)[:,None]
    prob=(1+axes)/2
    avg=np.mean(-prob*np.log2(prob)-(1-prob)*np.log2(1-prob),axis=1)
    assert max(avg)<cap-1+1.e-12
    print('Three late axes. Both optima verified by Born probabilities. 5000 comparison axes.')
    print('Responsive 2.0000000000. Precommitted %.10f. Gap %.10f bits per cell.'%(cap,2-cap))


def weak_marks(s,rng):
    # Isometric two-dimensional form of the two pure marks.
    a,b=sqrt((1+s)/2),sqrt((1-s)/2)
    marks=np.array([[a,a],[b,-b]])
    M=marks
    for _ in range(4):
        M=np.kron(M,marks)
    safe=[v or all(i*j==0 for i,j in zip(w,w[1:]))
          for v,*w in product((0,1),repeat=5)]
    assert sum(safe)==24
    gap=max((1-s)**5*log2(4/3),(1-s)**3*log2(8/7))
    cap=5*h(b*b)
    assert abs(entropy(np.linalg.eigvalsh(M@M.T/32))-cap)<1.e-10
    for k in range(10):
        w=np.ones(32) if k==0 else rng.random(32)
        w*=safe
        w/=w.sum()
        assert cap-entropy(np.linalg.eigvalsh((M*w)@M.T))>=gap-1.e-10
    return gap


def run():
    rng=np.random.default_rng(261214)
    for c in np.linspace(0,1,51):
        tests(c,rng)
    print('51 mode overlaps. Complete instruments, eigenvalue formula, optimal laws and 5100 pure states checked.')
    F,cap,beta=tests(sqrt(.5),rng)
    assert abs(beta-(7-sqrt(13))/16)<1.e-13
    for n in range(1,5):
        T=sum(np.kron(np.eye(3**j),np.kron(F,np.eye(3**(n-j-1)))) for j in range(n))
        eig=np.linalg.eigvalsh(T)
        assert np.sum(abs(eig)<1.e-10)==1
        assert abs(eig[1]-beta)<1.e-11
    print('One to four jointly controlled cells. Dimension of the common zero subspace is one.')
    print('Balanced contacts. Minimum correction probability per unit of live weight %.10f.'%beta)
    print('Optimal additional record entropy %.10f bits per cell.'%cap)
    for e in (0,.001,.01,.05,.1):
        p=min(e/beta,2**1.5/(1+2**1.5))
        print('Allowed disagreement %.4f. Maximum live weight bounded by %.9f. Gap at least %.10f bits per cell.'
              %(e,min(1,e/beta),cap-h(p)-1.5*p))
    copies()
    late_axis(rng)
    print('Separate receiver model: lower bounds on lost carried bits per four rounds.')
    for s in (0,.25,.5,.9,.99,.999,1):
        print('Mark overlap %.3f   %.12g'%(s,weak_marks(s,rng)))
    print('All checks passed.')


if __name__=='__main__':
    run()
