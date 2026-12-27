"""Checks for note 21. Run with python -B verify.py. Requires NumPy."""
from math import pi,acos
from itertools import product
from pathlib import Path
import importlib.util
import numpy as np


spec=importlib.util.spec_from_file_location('separation',Path(__file__).with_name('separation.py'))
s=importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
rng=np.random.default_rng(21021)


def near(a,b,tol=1.e-9):
    np.testing.assert_allclose(a,b,atol=tol,rtol=tol)


def random_vectors(m,n):
    return np.linalg.qr(rng.normal(size=(m,n))+1j*rng.normal(size=(m,n)))[0]


def basis(d,i):
    x=np.zeros(d)
    x[i]=1
    return x


def classical():
    # Saturate the monoid of available reset operations, including all strings.
    costs={(0,1,2):0,(0,0,2):1,(0,2,2):1,(0,0,0):100}
    while True:
        old=costs.copy()
        for f,g in product(old,repeat=2):
            z=tuple(g[i] for i in f)
            costs[z]=min(costs.get(z,np.inf),old[f]+old[g])
        if old==costs:
            break
    c=[min(v for f,v in costs.items() if f[i]==f[j]) for i,j in [(0,1),(1,2),(0,2)]]
    assert c==[1,1,100]
    print('Unrestricted pair reset, all finite compositions: AB=1 BC=1 AC=100.')
    # Exhaust all monotone support patterns on four labelled systems.
    count=0
    for bits in range(1<<16):
        family=[a for a in range(16) if bits>>a & 1]
        if len(s.minimal(family))!=len(family):
            continue
        fam=s.minimal(family)
        assert s.blocker(s.blocker(fam,4),4)==fam
        count+=1
    assert count==168
    print('Double blocker verified on all 168 antichains of four systems, including empty cases.')


def examples():
    for n in range(2,9):
        x,y=basis(2**n,0),basis(2**n,-1)
        ghz=[(x+y)/np.sqrt(2),(x-y)/np.sqrt(2)]
        for labels,expected in [([x,y],(1,n)),(ghz,(n,1))]:
            v=s.visibility_table(*labels,(2,)*n)
            w,a=s.geometry(v,n)
            cost=tuple(s.cheapest(h,[1]*n)[0] for h in (w,a))
            assert cost==expected
            assert a==s.blocker(w,n)
            near(s.parallel_duration(v,range(1,n+1),n),expected[1],2.e-7)
    print('2 to 8 sites: copies cost (read 1, align n), relative phase costs (read n, align 1).')
    near(s.parallel_duration([1/np.sqrt(2),1],[8],10),4)
    near(s.parallel_duration([0,1],[np.inf],3),3)
    near(s.parallel_duration([0,1],[0],3),0)
    # Ternary example with every pair informative and no informative singleton.
    v=[]
    for b in [0,1]:
        u=np.zeros((3,3,3))
        for j in range(3):
            u[j,(j+b)%3,(j+2*b)%3]=1/np.sqrt(3)
        v.append(u.ravel())
    w,a=s.geometry(s.visibility_table(*v,(3,3,3)),3)
    assert w==a==(3,5,6)
    assert s.cheapest(a,[1,3,7])[0]==4
    assert s.cheapest(a,[1,3,7],parallel=True)[0]==3
    print('Three-share code: any two suffice. Prices 1,3,7 give additive 4 and parallel 3.')
    for n in range(2,6):
        for _ in range(10):
            local=rng.uniform(.08,.99,n)
            y=np.array([1.])
            for q in local:
                y=np.kron(y,[q,np.sqrt(1-q*q)])
            vs=s.visibility_table(basis(2**n,0),y,(2,)*n)
            for mask,z in enumerate(vs):
                near(z,np.prod([q for i,q in enumerate(local) if not (mask>>i & 1)]))
    print('40 product records: recovered all residual visibility products by singular values.')
    for p in [1.e-6,.01,.25,.5]:
        x=np.array([np.sqrt(1-p),0,0,np.sqrt(p)])
        y=x.copy()
        y[-1]*=-1
        v=s.visibility_table(x,y,(2,2))
        near(v,[1-2*p,1,1,1])
        near(2*acos(v[0]),4*np.arcsin(np.sqrt(p)))
        print(f'Rare phase p={p:g}: full action/hbar={2*acos(v[0]):.7f} one-site exact action/hbar={pi:.7f}')
    # Reference remains a spectator. One unitary has to repair both columns.
    old=np.column_stack([basis(4,0),basis(4,3)])
    changed=old @ np.diag([1.,-1.])
    assert np.allclose(old[:,0],changed[:,0])
    x,y=map(s.choi_vector,[old,changed])
    vis=s.visibility_table(x,y,(2,2,2))
    near(vis[:4],[0,1,1,1])
    print('One fixed input hides a phase. A protected reference exposes it.')


def general():
    # Check reduced density matrices independently from the overlap formula.
    for dims in [(2,2,2),(2,3,2),(3,3),(2,2,2,2)]:
        d=int(np.prod(dims))
        for _ in range(8):
            x,y=(random_vectors(d,1)[:,0] for j in range(2))
            for mask in range(1<<len(dims)):
                a,b=[s.amplitude(t,dims,mask) for t in (x,y)]
                v,u=s.local_overlap(x,y,dims,mask)
                near(s.adj(u) @ u,np.eye(len(u)))
                near(abs(np.vdot(b,u @ a)),v)
                # B's two reduced states have common complex conjugation here.
                r,t=s.adj(a) @ a,s.adj(b) @ b
                near(v>1-1e-11,np.linalg.norm(r-t)<1e-10)
            vs=s.visibility_table(x,y,dims)
            for target in (.05,.45,.7,.9,1):
                w,a=s.geometry(vs,len(dims),target)
                assert s.blocker(w,len(dims))==a
                assert s.blocker(a,len(dims))==w
                t=np.arange(1,len(dims)+1)
                near(s.cheapest(a,t,parallel=True)[0],
                     max((min(b for i,b in enumerate(t) if mask>>i&1) for mask in w),default=0))
            g=list(s.frontier(vs,list(range(1,len(dims)+1))))
            assert all(q[0]>p[0] and q[1]<p[1] for p,q in zip(g,g[1:]))
    print('32 general pairs: polar unitaries, untouched reductions, 160 threshold families and timing pass.')
    for trial in range(25):
        basisv=random_vectors(8,1)[:,0]
        xyz=[basisv]
        for _ in range(2):
            q=random_vectors(8,1)[:,0]
            a=basisv+.3*q
            xyz.append(a/np.linalg.norm(a))
        triangles=[np.arccos(s.visibility_table(xyz[i],xyz[j],(2,2,2)))
                   for i,j in ((0,1),(1,2),(0,2))]
        for a,b in product(range(8),repeat=2):
            assert triangles[2][a|b]<=triangles[0][a]+triangles[1][b]+2e-7
        times=[(0,2,2),(1,2,4),(3,np.inf,1),(6,1,0),(3,1,2)][trial%5]
        durations=[]
        for table in triangles:
            v=np.cos(table)
            area=s.parallel_duration(v,times,5)
            cuts=sorted(set([0,pi/2,*table]))
            total=0
            for low,high in zip(cuts,cuts[1:]):
                if high-low<1.e-7:
                    continue
                _,usable=s.geometry(v,3,np.cos((low+high)/2),tol=1.e-15)
                first=s.cheapest(usable,times,parallel=True)[0]
                total+=(high-low)*min(first,5)
            near(area,2*total/pi,1.e-6)
            durations.append(area)
        assert durations[2]<=durations[0]+durations[1]+2.e-7
    print('1,600 union and angle triangle checks pass.')
    print('75 integrated threshold identities and 25 duration triangles pass, including protected sites.')
    # Channel, input dimension 2, accessible modes 3, protected output 2.
    for _ in range(25):
        x=random_vectors(6,2)
        y=np.kron(random_vectors(3,3),np.eye(2)) @ x
        v,u=s.local_overlap(s.choi_vector(x),s.choi_vector(y),(3,2,2),1)
        near(v,1)
        near(np.kron(u,np.eye(2)) @ x,y)
    print('25 isometry pairs: one local unitary aligns the entire input map.')


def moving_records():
    # One known leak.
    cnot=np.eye(4)[[0,1,3,2]]
    x,y=basis(4,0),basis(4,2)
    near(s.local_overlap(x,y,(2,2),1)[0],1)
    near(s.local_overlap(cnot @ x,cnot @ y,(2,2),1)[0],0)
    near(cnot @ np.kron(np.eye(2)[::-1],np.eye(2)) @ cnot,
         np.kron(np.eye(2)[::-1],np.eye(2)[::-1]))
    # S grows from site 0 to sites 0 & 1. All outgoing influence is captured.
    for _ in range(32):
        x,y=(random_vectors(8,1)[:,0] for j in range(2))
        u=np.kron(random_vectors(2,2),np.eye(4))
        w=np.kron(random_vectors(4,4),np.eye(2)) @ np.kron(np.eye(2),random_vectors(4,4))
        vis=lambda a,b,mask: s.local_overlap(a,b,(2,2,2),mask)[0]
        near(vis(w @ x,w @ u @ x,3),1)
        assert vis(w @ x,w @ y,3)>=vis(x,y,1)-1.e-10
        near(np.vdot(w @ y,(w @ u @ s.adj(w))@(w @ x)),np.vdot(y,u @ x))
        # For arbitrary W a later observable whose pullback mixes the
        # earlier controlled site yields an explicit pair that escapes.
        w=random_vectors(8,8)
        o=np.kron(np.eye(4),np.diag([1.,-1.]))
        h=s.adj(w) @ o @ w
        ev,vectors=np.linalg.eigh(s.adj(u) @ h @ u-h)
        a=vectors[:,np.argmax(abs(ev))]
        assert max(abs(ev))>1.e-5
        near(vis(a,u @ a,1),1)
        assert vis(w @ a,w @ u @ a,3)<1-1.e-9
    print('Moving frames: copying example, 32 transported controls and 32 explicit leakage witnesses pass.')


def completion():
    # Verify the Cayley construction for arbitrary isometries and phases.
    for d,k in [(3,2),(4,1),(4,3),(6,3),(5,5)]:
        for _ in range(20):
            x,y=random_vectors(d,k),random_vectors(d,k)*np.exp(1j*rng.uniform(-pi,pi))
            c=s.adj(x) @ y
            bound=np.linalg.eigvalsh((c+s.adj(c))/2)[0]
            r=np.sqrt((1-bound)/(1+bound))
            a=x+y
            q=np.linalg.qr(a,mode='complete')[0]
            left=s.adj(q)@(1j*(x-y)) @ np.linalg.inv(s.adj(q[:,:k]) @ a)/r
            b=(left[:k]+s.adj(left[:k]))/2
            off=left[k:]
            h=-off @ b @ np.linalg.pinv(np.eye(k)-b @ b,rcond=1.e-10) @ s.adj(off)
            herm=r*q @ np.block([[b,s.adj(off)],[off,h]]) @ s.adj(q)
            u=np.linalg.solve(np.eye(d)-1j*herm,np.eye(d)+1j*herm)
            near(u @ x,y,2.e-7)
            near(s.adj(u) @ u,np.eye(d),2.e-7)
            near(np.max(abs(np.angle(np.linalg.eigvals(u)))),acos(bound),2.e-7)
    print('100 unitary completions: prescribed columns, unitarity and spectral cap pass.')


if __name__=='__main__':
    classical()
    examples()
    general()
    moving_records()
    completion()
    print('All finite checks passed.')
