"""Finite checks for One_field.md. Python 3, NumPy. No file or network I/O."""
from fractions import Fraction as Q
from math import comb, log2, isclose, fsum
import numpy as np

rng = np.random.default_rng(112358)


def entropy(v):
    return -fsum(p*log2(p) for p in v if p > 0)


def ethical():
    # The law with one heavy atom vs four equal records.
    assert entropy([.5]+[1/16]*8) == 2.5 and Q(9,32)>Q(1,4)
    for n in [3,8,32,64,256]:
        # Marginal chance vs squared mass share of a rare record.
        star = Q(1,n)
        rest2 = (1-star)**2/n**4
        assert star**2 > rest2
        assert Q(1,2)*star**2 + rest2 < Q(3,4)*(star**2+rest2)

    # Compare the same A to B via common 16-way uniform records.
    # u_A=1.5 and u_B=2. Take u=1.625, v=1.875, s=n/16, k=64.
    for n in (16,64,256,1024):
        low, high, s = 13*n//8, 15*n//8, n//16
        assert low+2*s+1 <= high and high+1<=2*n
        rare = Q(0)
        for j in range(n+1):
            # j occurrences of the heavy atom in the A classification.
            block_log = 3*j
            if low < block_log+1:
                rare += Q(comb(n,j),2**n)
                assert low+64*s >= block_log+1
        print(f"Rational proof. Batch {n}, exceptional probability {float(rare):.9g}")
    # Real laws, compare binomial type multiplicities directly.
    a,b = np.sqrt(2)/3, np.sqrt(2)/16
    assert entropy([a,1-a])-entropy([b,1-b]) > .4
    for n in (20,80,320):
        s=n//10
        cols = [(comb(n,j),comb(n,j)*b**j*(1-b)**(n-j)) for j in range(n+1)]
        bad=0.
        for i in range(n+1):
            x = comb(n,i)
            px = x*a**i*(1-a)**(n-i)
            for y,py in cols:
                if x < 2**(3*s+1)*y:
                    bad += px*py
                    assert x*2**(16*s) >= 2**(3*s+1)*y
        print(f"Type proof. Batch {n}, exceptional probability {bad:.9g}")
    print("Single-bit and count-class checks passed.")


def quantum():
    def basis(n):
        for i in range(n):
            for j in range(n):
                z=np.zeros((n,n),complex)
                z[i,j]=1
                yield z

    def comm(x,y):
        return x @ y-y @ x

    def sq(x):
        return np.vdot(x,x).real

    def gap_and_nullity(effects,read):
        matrix = np.stack([np.concatenate([comm(x,e).reshape(-1) for e in effects])
                           for x in read],axis=1)
        values = np.linalg.svd(matrix,compute_uv=False)**2
        return min(values[values>1e-10]), sum(values<1e-10)

    def distortion(effects,parts):
        loss=sum(sq(e-sum(p @ e @ p for p in parts)) for e in effects)
        twice=sum(sq(comm(p,e)) for e in effects for p in parts)
        assert abs(2*loss-twice)<1e-9
        return twice

    units=list(basis(4))
    read=[x for x in units if sum((x[:2,:2]+x[2:,2:]).reshape(-1))==1]
    diag=units[::5]
    sector=[diag[0]+diag[1],diag[2]+diag[3]]
    # Adjacent equal superposition projectors within each sector.
    plus = [np.outer(v,v)/2 for v in ([1,1,0,0],[0,0,1,1],[0,1,1,0])]
    for merge in (False,True):
        effects = diag+plus[:2+int(merge)]
        gap,n=gap_and_nullity(effects,read)
        assert n==2-int(merge)
        assert (distortion(effects,sector)==0)==(not merge)
        assert distortion(effects,[np.eye(4)])==0
        for _ in range(100):
            # Rotate the four diagonal labels within the readable algebra.
            U=np.zeros((4,4),complex)
            for i in [0,2]:
                U[i:i+2,i:i+2]=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
            parts=[U @ p @ U.conj().T for p in diag]
            assert distortion(effects,parts) >= gap-1e-9
        print(f"Quantum case. Coherent bridge {merge}, cells {n}, commutator gap {gap:.8f}")
    print("Disturbance checks passed.")


def projections():
    for _ in range(500):
        p,q = rng.dirichlet(np.ones(12)),rng.dirichlet(np.ones(12))
        z = np.arange(12)%4
        pz,qz = np.bincount(z,p),np.bincount(z,q)
        I = -np.log2(p)
        G = np.bincount(z,p*I)/pz
        assert np.allclose(np.bincount(z,p*(I-G[z])),0)
        w = qz/pz
        cov = (pz*(w-1)) @ (G-entropy(p))
        kl = qz @ np.log2(qz/pz)
        residual=fsum(qz[j]*(entropy(q[z==j]/qz[j])-entropy(p[z==j]/pz[j]))
                      for j in range(4))
        assert abs(entropy(q)-entropy(p)-cov+kl-residual)<1e-11
        coarse=z%2
        assert np.allclose(np.bincount(coarse,p*I),np.bincount(coarse,p*G[z]))
        def step(t):
            r=p*np.exp(t*w[z]); return entropy(r/r.sum())
        assert abs((step(1e-6)-step(-1e-6))/2e-6-cov) < 2e-6
    assert entropy([.8,.2])<entropy([.5,.5])
    assert entropy([.8/16]*16+[.2]) > entropy([.5/16]*16+[.5])
    assert isclose(entropy([.5/16]*16+[.5]),3.)
    print("500 selection, projection and derivative trials passed. Both persistence signs checked.")


if __name__=="__main__":
    ethical()
    quantum()
    projections()
