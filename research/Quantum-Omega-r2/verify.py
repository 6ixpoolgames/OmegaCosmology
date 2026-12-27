"""Checks for note 20. Run with Python 3 and NumPy in this directory."""
from pathlib import Path
import importlib.util
from math import sqrt, log2
import numpy as np


def sibling(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


q = sibling('quantum_omega')
rng = np.random.default_rng(20261214)


def near(a,b):
    np.testing.assert_allclose(a,b,atol=3.e-10,rtol=3.e-10)


def mat(d):
    return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))


def unit(d):
    return np.linalg.qr(mat(d))[0]


def state(d):
    m = mat(d)
    a = m @ q.adj(m)
    return a/a.trace()


def pure(v):
    return np.outer(v,v.conj())


def pvm(n):
    return [pure(v) for v in np.eye(n)]


def entropy(a):
    return q.bits(np.linalg.eigvalsh(a))


def mean(p,states):
    return sum(w*a for w,a in zip(p,states))


def chi(p,states):
    return entropy(mean(p,states))-sum(w*entropy(a) for w,a in zip(p,states))


def resolution():
    for n in range(2,34):
        for offset in (0,.013,.874):
            grid = offset + np.arange(n)/n
            f = np.exp(2j*np.pi*np.outer(grid,np.arange(n)))/sqrt(n)
            near(f @ q.adj(f),np.eye(n))
            v=unit(n)[:,0]
            near(q.adj(f) @ (f @ v),v)
        for phase in np.linspace(0,np.pi,41):
            angles = np.linspace(-phase/2,phase/2,n)
            p = rng.dirichlet(np.ones(n))
            assert abs(p @ np.exp(1j*angles))+1.e-13 >= np.cos(phase/2)
            proj = [pure(np.exp(1j*a)/sqrt(2)) for a in (angles[[0,-1]],np.zeros(2))]
            near(np.linalg.eigvalsh(proj[0]-proj[1])[-1],np.sin(phase/2))
            near(chi([.5,.5],proj),q.bits([np.sin(phase/4)**2,np.cos(phase/4)**2]))
    print('Resolution: 96 translated grids and 1,312 phase arcs. Binary endpoints attain the bound.')
    count = 0
    for d in range(2,7):
        w = [np.roll(np.diag(np.exp(2j*np.pi*j*np.arange(d)/d)),i,axis=0)
             for i in range(d) for j in range(d)]
        pw = np.ones(d*d)/(d*d)
        for _ in range(12):
            p = rng.dirichlet(np.ones(3))
            states = [state(d),pure(unit(d)[0]),state(d)]
            e = mean(p,states)
            u = unit(d)
            x = chi(p,states)
            near(chi(p,[u @ a @ q.adj(u) for a in states]),x)
            def g(a):
                images = [r @ a @ q.adj(r) for r in w]
                near(mean(pw,images),np.eye(d)/d)
                z = chi(pw,images)
                near(z,log2(d)-entropy(a))
                return z
            near(sum(pi*g(a) for pi,a in zip(p,states))-g(e),x)
            near(chi(np.kron(p,pw),[r @ a @ q.adj(r) for a in states for r in w]),g(e)+x)
            mass = rng.uniform(.005,.995)
            for rest in ([state(d)],[state(d),state(d)]):
                tail = (1-mass)*rng.dirichlet(np.ones(len(rest)))
                near(chi([*(mass*p),*tail],states+rest)-chi([mass,*tail],[e]+rest),mass*x)
            count += 1
    print(f'Twirl and grouping: {count} mixed ensembles in dimensions 2 to 6. Both backgrounds pass.')
    h = np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    messages = pvm(2)+[pure(v) for v in h]
    p = np.ones(4)/4
    near(chi(p,messages),1)
    def info(effects):
        joint = np.array([[p[i]*np.trace(e @ a).real for e in effects] for i,a in enumerate(messages)])
        return q.bits(p)+q.bits(joint.sum(axis=0))-q.bits(joint.ravel())
    near(info(pvm(2)),.5)
    for _ in range(200):
        a = unit(6)[:,:2]
        effects = [pure(v.conj()) for v in a]
        assert info(effects)<=.5+1.e-11
    print('Four messages: chi = 1, Z extraction = 0.5. 200 random six-outcome tests obey the bound.')


def coherence():
    h = np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    rho = pvm(2)[0]
    first = (h,pvm(2))
    rows,d = q.matrix(rho,[first])
    both,b = q.matrix(rho,[first,first])
    near(np.diag(d),[.5,.5])
    final = [x[-1] for x in both]
    early = [x[0] for x in both]
    near(q.grouped(b,final)[1],np.diag([1.,0.]))
    near(q.grouped(q.readout(b,early),final)[1],np.diag([.5,.5]))
    near(q.finest(rows,d)[1],[.5,.5])
    groups, p = q.finest(rows,d,[(both,b,[0])])
    assert len(groups)==1
    near(p,[1.])
    # A path-preserving sector has two permanent labels if every future
    # propagator and every native test preserves the two sectors.
    hold = (np.eye(2),pvm(2))
    future,f = q.matrix(rho,[first,hold,hold])
    near(q.finest(rows,d,[(future,f,[0])])[1],[.5,.5])
    print('Interferometer: untouched output (1,0), measured routes (1/2,1/2). Future merge detected.')
    maxerr = 0.
    for n in (2,3,4):
        for _ in range(12):
            s = state(n)
            p = pvm(n)
            if n>2:
                p = [p[0],sum(p[1:])]
            slots=[(unit(n),pvm(n)),(unit(n),p),(unit(n),pvm(n))]
            paths,a = q.matrix(s,slots)
            f,v = q.controls(s,slots)
            restored = q.recover(f,v)
            maxerr = max(maxerr,float(np.max(abs(restored-a))))
            near(restored,a)
            near(np.diag(v),1.)
            near(a.trace(),1.)
            near(a.sum(),1.)
            assert np.linalg.eigvalsh(a).min()>-1.e-10
            # Coherent omission of the middle slot equals unbroken evolution.
            hand = [slots[0],(slots[2][0] @ slots[1][0],slots[2][1])]
            names,small = q.matrix(s,hand)
            near(q.grouped(a,[(x,z) for x,y,z in paths])[1],small)
            blocks,pr=q.finest(names,small,[(paths,a,[0,2])])
            near(sum(pr),1.)
            assert all(x[-1]==block[0][-1] for block in blocks for x in block)
            # Test a general occupation-controlled ancillary evolution.
            vs = [[unit(2) for _ in ps] for _,ps in slots]
            anc = state(2)
            live = np.kron(s,anc)
            for gates,(u,ps) in zip(vs,slots):
                gate = sum(np.kron(proj @ u,g) for proj,g in zip(ps,gates))
                live = gate @ live @ q.adj(gate)
            acc = np.trace(live.reshape(n,2,n,2),axis1=0,axis2=2)
            arms = [vs[2][z] @ vs[1][y] @ vs[0][x] for x,y,z in paths]
            out = sum(a[i,j]*(l @ anc @ q.adj(r)) for i,l in enumerate(arms) for j,r in enumerate(arms))
            near(out,acc)
    print(f'36 complex phase reconstructions, coherent deletions and controller contractions. Max error < 1e-12: {maxerr<1.e-12}.')


def distance(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def binary(x):
    return q.bits([x,1-x])


def frame():
    # Conditional gain bound, noncommuting memory tags, arbitrary channels.
    def remaining(prior,markers,channel):
        y = prior @ channel
        out = [mean(prior*channel[:,i]/w,markers) for i,w in enumerate(y) if w>0]
        return q.bits(y)-chi(y[y>0],out)
    for _ in range(48):
        p=rng.dirichlet(np.ones(4))
        states=[state(3) for i in p]
        r=q.bits(p)-chi(p,states)
        for chan in [np.eye(4),np.ones((4,1)),rng.dirichlet(np.ones(3),size=4)]:
            lost = remaining(p,states,chan)-sum(w*q.bits(c) for w,c in zip(p,chan))
            assert -1e-10 <= lost <= r+1e-10
            if chan.shape[1] in (1,4):
                near(lost,0 if chan.shape[1]==1 else r)
    p=np.array([.45,.45,.10])
    phi=np.diag(np.sqrt(p)).ravel()
    rho=pure(phi)
    i3=np.eye(3)
    local=pvm(3)
    left=[np.kron(a,i3) for a in local]
    right=[np.kron(i3,a) for a in local]
    choices=[]
    for j in (2,1):
        u=i3.copy()
        u[np.ix_([0,j],[0,j])]=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
        la=(np.eye(9),left)
        rb=(np.kron(i3,u),right)
        _,d1=q.matrix(rho,[la,rb])
        _,d2=q.matrix(rho,[rb,la])
        near(d1,d2.reshape(3,3,3,3).transpose(1,0,3,2).reshape(9,9))
        joint=p[:,None]*u.T**2
        near(d1,np.diag(joint.ravel()))
        choices.append(u.T**2)
    marginal = [q.bits(p @ c) for c in choices]
    conditional = [sum(a*q.bits(row) for a,row in zip(p,ch)) for ch in choices]
    near(conditional,[.55,.9])
    def gap(c):
        states=[pure(np.sqrt(c)*np.eye(4)[3]+np.sqrt(1-c)*v) for v in np.eye(4)[:3]]
        a,b=[remaining(p,states,ch) for ch in choices]
        ea=.45*(1-c)
        eig=np.linalg.eigvalsh([[.45*(1+c),.30*c],[.30*c,.10]])
        s=q.bits([ea,*eig])
        near(s,entropy(mean(p,states)))
        near(a,marginal[0]-s+.55*binary((1-np.sqrt(1-72/121*(1-c*c)))/2))
        near(b,marginal[1]-s+.9*binary((1-c)/2))
        return a-b
    near(gap(0),-.35)
    near(gap(1),marginal[0]-marginal[1])
    lo,hi=.875,.90
    for _ in range(36):
        mid=(lo+hi)/2
        if gap(mid)>0:
            hi=mid
        else:
            lo=mid
    print(f'Frames: ordering agrees, full gap = {gap(0):.6f}, omitted = {gap(1):.6f}, crossing {lo:.9f}.')
    print('48 noncommuting memory examples: loss bound and both saturation cases pass.')
    for b in np.linspace(-.5,.5,101):
        xl,xr=-1/(1+b),1/(1-b)
        near([1+b*xl,1+b*xr],[-xl,xr])
        v=.6
        t=np.sqrt((1-b*b)*(1-v*v))/(1-b*np.array([v,-v]))
        assert np.sign(t[0]-t[1])==np.sign(b)
    print('101 spacelike tilts: null intersections and opposite proper-time rankings pass.')


def eraser():
    def norm(a):
        return np.linalg.svd(a,compute_uv=False).sum()
    def root(a):
        w,v=np.linalg.eigh(a)
        return (v*np.sqrt(w.clip(0))) @ q.adj(v)
    for n in [2,3,4,5]:
        for _ in range(25):
            x,y=mat(n),mat(n)
            x,y=x/np.linalg.norm(x),y/np.linalg.norm(y)
            # Each marker is a coefficient array with accessible index first.
            cross=y @ q.adj(x)
            v=norm(cross)
            outside=[a.T @ a.conj() for a in (x,y)]
            near(v,norm(root(outside[0]) @ root(outside[1])))
            assert v*v+distance(*outside)**2<=1+1.e-10
            l,s,r=np.linalg.svd(cross)
            best=q.adj(r) @ q.adj(l)
            near(abs(np.trace(best @ cross)),v)
            _,basis=np.linalg.eig(best)
            near(q.adj(basis) @ basis,np.eye(n))
            near(sum(abs(np.diag(q.adj(basis) @ cross @ basis))),v)
    h=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    undo=np.eye(4)[:,[0,1,3,2]]
    for ph in np.linspace(0,2*np.pi,181):
        e=np.array([1,0,0,np.exp(1j*ph)])/sqrt(2)
        both=abs(np.kron(h,h) @ e).reshape(2,2)**2
        near(both.sum(axis=1),[.5,.5])
        near(2*both[0],[(1+np.cos(ph))/2,(1-np.cos(ph))/2])
        single=abs(np.kron(h,np.eye(2)) @ undo @ e).reshape(2,2)**2
        near(single.sum(axis=1),2*both[0])
    print('Eraser: 100 entangled marker pairs, fidelity, optimal sorting and controlled recovery agree.')
    print('181 phases: unsorted singles stay flat. Coherent reversal restores the fringe.')
    from itertools import combinations
    for n in range(1,11):
        overlaps=np.sort(rng.uniform(.01,.99,n))
        for k in range(n+1):
            direct=max(np.prod(sub) for sub in combinations(overlaps,n-k))
            near(direct,np.prod(overlaps[k:]))
    print('65 marker budgets: optimal visibility agrees with exhaustive subset comparison.')
    for _ in range(60):
        a,b=rng.dirichlet(np.ones(5),size=2)
        c=np.sqrt(a*b)
        for y in range(5):
            z=c.copy()
            z[y]=0.
            t=min(z.sum(),c[y])
            z*=-t/z.sum()
            z[y]=t
            effects=[np.array([[l,m],[m,r]]) for l,m,r in zip(a,z,b)]
            matv=np.vstack([root(effect) for effect in effects])
            near(q.adj(matv) @ matv,np.eye(2))
            assert np.all(abs(z)<=c+1.e-11)
            for phase in (0,np.pi):
                p=abs(matv @ np.array([1.,np.exp(1j*phase)])/sqrt(2)).reshape(5,2)**2
                near(p.sum(axis=1),.5*(a+b)+z*np.cos(phase))
    c=np.sqrt(np.array([.3,.7,0.])*np.array([0.,.4,.6]))
    near(np.minimum(c,c.sum()-c),np.zeros(3))
    print('Merging: 300 sharp two-input bounds attained and the lone common output has zero modulation.')


def action():
    for d in range(2,9):
        for angle in np.linspace(0,np.pi/2,19):
            prob=min(np.sin(angle)**2,1-1/d)
            e=np.eye(d)
            states=[pure(np.sqrt(1-prob)*e[0]+s*np.sqrt(prob)*v) for v in e[1:] for s in (1,-1)]
            weights=np.ones(len(states))/len(states)
            limit=binary(prob)+prob*log2(d-1)
            near(chi(weights,states),limit)
            near(mean(weights,states),np.diag([1-prob]+[prob/(d-1)]*(d-1)))
    for _ in range(60):
        psi=unit(3)[:,0]
        u,v=psi,psi
        ang=0
        for j in range(5):
            x,y=[.06*state(3) for _ in range(2)]
            def step(h):
                s,w=np.linalg.eigh(h)
                return (w*np.exp(-1j*s)) @ q.adj(w)
            ang+=np.ptp(np.linalg.eigvalsh(x-y))/2
            u,v=step(x) @ u,step(y) @ v
        assert np.arccos(np.clip(abs(u.conj() @ v),0,1))<=ang+1.e-10
    print('Action: 133 optimal finite alphabets and 60 time-dependent generator pairs pass.')


def threshold(r):
    n=3*2**r-5
    return n*(n+2)


def pulse():
    a=sibling('note18')
    a.check_clock()
    a.check_spectrum()
    # Map each basis state to (amplitude, binary digits after leading 1).
    # Audit digits never enter a gate. Test every partial sweep, not just
    # completed logical ticks. Each accepted vector must keep its prefix.
    history=[]
    configs={(0,0,'D','I0'):(1/sqrt(2),2),(0,0,'D','I1'):(1/sqrt(2),3)}
    c=(0,0,1)
    seen=set()
    total=0
    for m in range(a.boundary(98)+1):
        assert c not in seen
        seen.add(c)
        total+=len(configs)
        assert total <= 4*(m+1)**1.5
        assert abs(sum(v*v for v,w in configs.values())-1.)<1e-11
        for r in (1,2,3,4,5):
            if m<threshold(r):
                continue
            mass=[0.]*2**r
            for amp,w in configs.values():
                assert w.bit_length()>r
                slot=(w >> (w.bit_length()-1-r))-2**r
                mass[slot]+=amp*amp
            assert max(abs(z-2.**(-r)) for z in mass)<1e-12
        if m in [threshold(1),threshold(2),threshold(3),threshold(4),threshold(5),9800]:
            # Apply V_m^* to one cylinder (first digit 0) on the initial
            # programme. This vector has to be unchanged at every later cut.
            prior={z:v for z,(v,w) in configs.items() if w>>(w.bit_length()-2)==2}
            for cc in reversed(history):
                prior=a.apply(cc,prior,inv=True)
            assert set(prior)=={(0,0,'D','I0')}
            near(list(prior.values()),[1/sqrt(2)])
        new={}
        for z,(amp,w) in configs.items():
            outputs=a.apply(c,{z:amp})
            for y,v in outputs.items():
                assert y not in new
                child=2*w+int(y[-1][-1]) if len(outputs)==2 else w
                new[y]=(v,child)
        configs=new
        history.append(c)
        c=a.clock_step(c)
    print('Pulse: 9,801 cursor positions. No merging. Five prefix depths and six reverse transports pass.')
    print('T      bits sought   early/cold      early/hot       H(cold)    H(hot)')
    for T in [256,1024,4096,16384,65536]:
        r=max(1,int(.5*log2(T)-log2(log2(T))))
        def sample(L):
            cold,run,jam=a.clock_amplitudes(L,T,1.)
            p=np.array([abs(cold)**2,abs(run)**2+abs(jam)**2])
            near(p.sum(axis=1),np.ones(2))
            assert np.max(p @ np.arange(L)) <= 2*T+1e-8
            return p[:,:threshold(r)].sum(axis=1)
        early=sample(4*T-1)
        near(early,sample(8*T-1))
        h=[]
        for e in early:
            dist=[e]+[(1-e)*2.**(-r)]*2**r
            h.append(q.bits(dist))
            near(h[-1],q.bits([e,1-e])+(1-e)*r)
        print(f'{T:5d}       {r:d}         {early[0]:.8f}      {early[1]:.8f}      {h[0]:.6f}   {h[1]:.6f}')
    print('Two finite clock cutoffs agree at every sampled date. Samples illustrate the limit only.')


def obstruction():
    # A two-site clock with H = X. The possible paths at an intermediate
    # date look classical until a later return test is included.
    x=np.array([[0.,1.],[1.,0.]])
    def evo(t):
        return np.cos(t)*np.eye(2)-1j*np.sin(t)*x
    for t in (.2,.39,.9,1.35):
        first=(evo(t),pvm(2))
        histories,d=q.matrix(pvm(2)[0],[first])
        assert len(q.finest(histories,d)[0])==2
        ref,b=q.matrix(pvm(2)[0],[first,(evo(.31),pvm(2))])
        assert len(q.finest(histories,d,[(ref,b,[0])])[0])==1
    print('Return-cell test: four initially resolved pairs all recombine under a later question.')


if __name__=='__main__':
    resolution()
    action()
    coherence()
    obstruction()
    pulse()
    frame()
    eraser()
    print('All checks passed.')
