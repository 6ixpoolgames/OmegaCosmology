"""Note 14. Finite quantum continuation and pressure checks. Python 3.10+ and NumPy."""
import numpy as np
from math import log2


def check(a, b):
    assert np.allclose(a,b,atol=2e-10,rtol=2e-10), (a,b)


def h(x):
    p = np.asarray(x).ravel()
    p = p[p>1.e-14]
    return float(-p @ np.log2(p))


def eh(a):
    return h(np.linalg.svd(a,compute_uv=False)**2)


def out(a):
    return h(np.abs(a)**2)


def grouped(probs,b):
    return np.add.reduceat(np.sort(np.ravel(probs))[::-1],np.arange(0,np.size(probs),b))


def mono(p):
    return h([p,1-p])


def random_unitary(d,rng):
    x = rng.standard_normal((d,d))+1j*rng.standard_normal((d,d))
    return np.linalg.qr(x)[0]


def gate(x,axes,u):
    # Put affected wires first. Other wires index the columns.
    axes = tuple(axes)
    order = axes + tuple(i for i in range(x.ndim) if i not in axes)
    y = x.transpose(order)
    block = u @ y.reshape(2**len(axes),-1)
    return block.reshape(y.shape).transpose(np.argsort(order))


def controlled(u):
    a = np.eye(4)
    a[2:,2:] = u
    return a


X = np.array([[0,1],[1,0]])
H = np.array([[1,1],[1,-1]])/np.sqrt(2)
CX = controlled(X)
CH = controlled(H)


def launch(n,p):
    # Left and right each have a gate flag and n spare qubits.
    w = n+1
    rot = np.array([[np.sqrt(1-p),-np.sqrt(p)],[np.sqrt(p),np.sqrt(1-p)]])
    ops = [((0,),rot), ((0,w),CX)]
    for j in range(1,w):
        ops += [((0,j),CH), ((j,w+j),CX)]
    x = np.zeros((2,)*(2*w),complex)
    x.flat[0] = 1
    for axes,u in ops:
        x = gate(x,axes,u)
    a=x.reshape(2**w,2**w)
    expected = np.zeros(2**w)
    expected[0]=1-p
    expected[2**n:]=p/2**n
    check(a,np.diag(np.sqrt(expected)))
    check(eh(a),mono(p)+n*p)
    check(out(a),eh(a))
    # Full coherent inverse under the same program.
    y = x
    for axes,u in reversed(ops):
        y = gate(y,axes,u.conj().T)
    check(y.flat[0],1)
    check(np.linalg.norm(y.ravel()[1:]),0)
    return x


def pair_off(x,n,k):
    # Each exchange makes two crossing Bell pairs local on the active branch.
    w=n+1
    y=x
    for a in range(1,2*k,2):
        b=a+1
        y=y.swapaxes(a,w+b)
        for flag in (0,w):
            y=gate(y,(flag+a,flag+b),CX)
            y=gate(y,(flag,flag+a),CH)
    return y.reshape(2**w,2**w)


def test_channel():
    z=np.diag([1,0])
    plus = np.ones((2,2))*.5
    minus = np.array([[1,-1],[-1,1]])*.5
    check(np.trace(z @ plus),np.trace(z @ minus))
    check(np.trace(plus @ plus),1)
    check(np.trace(plus @ minus),0)
    for a in np.linspace(0,1,11):
        e=(np.eye(2)+a*X)/2
        disturbed=np.diag(np.diag(e))
        check(np.linalg.norm(e-disturbed,ord=2),a/2)
        check(np.trace((e-disturbed) @ plus),a/2)
    print('Coherent test and eleven disturbance checks passed.')


def test_survival(rng):
    for d in (2,3,5,8):
        for _ in range(20):
            a=random_unitary(d,rng)
            p=rng.dirichlet(np.ones(d))
            rho=a @ np.diag(p) @ a.conj().T
            u=random_unitary(d,rng)
            q=rng.dirichlet(np.ones(d))
            prob=np.diag(u.conj().T @ rho @ u).real
            lifetime=-prob @ np.log2(q)
            assert lifetime>=h(prob)-1e-10 and h(prob)>=h(p)-1e-10
            # Integrate the survival probabilities of nested projectors directly.
            t=-np.log2(q)
            grid=sorted([0.0]+list(t))
            area=0
            last=np.eye(d)
            for lo,hi in zip(grid,grid[1:]):
                live=u @ np.diag((t>(lo+hi)/2).astype(float)) @ u.conj().T
                check(live @ last,live)
                area+=(hi-lo)*np.trace(rho @ live).real
                last=live
            check(area,lifetime)
            check(-np.trace(rho @ a @ np.diag(np.log2(p)) @ a.conj().T).real,h(p))
    print('80 mixed-state tests of pressure, survival and spectral minimum passed.')


if __name__=='__main__':
    rng=np.random.default_rng(1413)
    test_channel()
    test_survival(rng)
    num=0
    for n in range(7):
        w=n+1
        for p in (0,.125,.5,.8,1,2**n/(1+2**n)):
            x=launch(n,p)
            num+=1
            init=mono(p)+n*p
            for k in range(n//2+1):
                a=pair_off(x,n,k)
                check(out(a),mono(p)+p*(n-2*k))
                check(eh(a),out(a))
                if 2*k==n:
                    b=gate(a.reshape(x.shape),(0,w),CX)
                    check(eh(b.reshape(a.shape)),0)
                if n==6 and p in (.5,1):
                    print(f'n={n}, p={p:g}, k={k}, lower {max(0,init-2*k):.4f}, achieved {out(a):.4f}')
            if p==.5:
                a=x.reshape(2**w,2**w)
                check(np.diag(a @ a.conj().T).real.reshape(2,-1).sum(axis=1),[.5,.5])
    print(num,'unitary preparations and full inverses passed.')
    trials=0
    for n in range(1,5):
        w=n+1
        d=2**w
        for p in (.5,1):
            x=launch(n,p)
            for _ in range(14):
                a=x.reshape(d,d)
                a=random_unitary(d,rng) @ a @ random_unitary(d,rng).T
                check(eh(a),mono(p)+n*p)
                assert out(a)>=eh(a)-1e-10
                weights=np.linalg.svd(a,compute_uv=False)**2
                for width in (1,2,3,2**n):
                    best=h(grouped(weights,width))
                    assert h(grouped(np.abs(a)**2,width))>=best-1e-10
                    assert best>=eh(a)-log2(width)-1e-10
                for j in range(3):
                    y=gate(a.reshape(x.shape),(int(rng.integers(w)),w+int(rng.integers(w))),random_unitary(4,rng))
                    b=y.reshape(d,d)
                    assert abs(eh(b)-eh(a))<=2+1e-10
                    assert out(b)>=mono(p)+n*p-2*(j+1)-1e-10
                    a=b
                    trials+=1
    print(trials,'random crossing gates checked.')
    for p in (1,.5):
        n=6
        a=launch(n,p).reshape(128,128)
        curve=[h(grouped(np.abs(a)**2,b)) for b in (1,2,4,8,16,32,64,128)]
        print(f'p={p:g}, widths 1 to 128:',[round(x,9) for x in curve])
        check(curve[-2],0 if p==1 else mono(1/128))
        # Reorder the left labels by decreasing weight, then test only its first bit.
        order=np.argsort(-np.sum(np.abs(a)**2,axis=1))
        flag=np.sum(np.abs(a[order,:].reshape(2,64,128))**2,axis=(1,2))
        check(h(flag),curve[-2])
    print('All checks passed.')
