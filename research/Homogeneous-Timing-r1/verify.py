"""Finite checks for note 25. Python 3.10+ with NumPy. No downloads.
Models the register interface, not a compiler to a microscopic gate table.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import fsum, sqrt, log2, pi
import numpy as np


def H(ps):
    return -fsum(p*log2(p) for p in ps if p)


c = 1 - H([.25,.75])
A = 2*c*sqrt(2/pi)*(2*sqrt(2)-1-sqrt(3))


@lru_cache(None)
def gate(i,live,release):
    def R(p):
        return np.array([[sqrt(1-p),-sqrt(p)],[sqrt(p),sqrt(1-p)]])
    U = np.kron(R(.5 if live else 0),np.kron(R(.5),R(.5 if release else .25)))
    return U[[j^((j>>1)&1) for j in range(8)]][:,[k^i for k in range(8)]]


def mass(j,live,release):
    if not live and j>=4:
        return 0.
    pair = .25 if release else (.375 if j%4 in (0,3) else .125)
    return pair*(.5 if live else 1.)


def fly(t,m,j):
    d = t+16*m+16+2*j
    a = 9*d//2
    t1 = 8*d
    assert 7*a==9*(a-d)==9*(t1-a)
    assert t1%16==0 and t1%128//16==j
    return t1


def flags(q,build):
    h,s,a = q
    if h:
        return False
    u=a+1
    if not build:
        return u<=s
    if u<=2*s:
        return s<u
    z=1
    while z<u-2*s:
        z*=2
    return z==u-2*s


def update(q,b):
    h,s,a=q
    if h:
        assert a==0
        return h+2*b-1,s+1,0
    assert b==0
    return 0,s,a+1


def undo(q,b):
    h,s,a=q
    if a:
        assert h==b==0
        return 0,s,a-1
    return h-2*b+1,s-1,0


def delta(k,n):
    # Build minus Early in released pairs, through k rounds.
    return min(n,max(0,k-2*n))+max(0,k-3*n).bit_length()-min(n,max(0,k-n))


def arithmetic():
    for i,live,rel in product(range(8),range(2),range(2)):
        U=gate(i,live,rel)
        assert np.max(abs(U.T @ U-np.eye(8)))<1e-14
        assert np.max(abs(U[:,i]**2-[mass(j,live,rel) for j in range(8)]))<1e-14
    for t,m,j in product(range(0,128,16),[0,1,2,13,65537,2**90+19],range(8)):
        fly(t,m,j)
    for s in range(1,100,2):
        for a in range(300):
            q=0,s,a
            e,b=flags(q,False),flags(q,True)
            assert int(b)-int(e)==delta(s+a+1,s)-delta(s+a,s)
            assert undo(update(q,0),0)==q
        for b,h in product(range(2),range(1,103)):
            q=h,s,0
            assert undo(update(q,b),b)==q
    print('32 orthogonal gates, return residues, counter inverses and release boundaries passed.')


def distribution(depth,build,deadline=None):
    # Example variable macrostep counts for testing timing independent of
    # any particular counter compiler. A word is a tuple of output digits.
    # All branch masses at these depths are exactly representable dyadics.
    layer=[(0,0,(1,0,0),(),1.)]
    final={}
    for r in range(depth):
        new=[]
        seen=set()
        for t,i,q,word,p in layer:
            h,s,a=q
            assert s+a==r and (t%128)//16==i
            pre=3+(r+1)**3+2*h
            split=t+16*pre+1  # state just after the gate
            if deadline is not None and split>deadline:
                final[word]=p
                continue
            rel=flags(q,build)
            for j in range(8 if h else 4):
                b=j//4
                assert abs(gate(i,h>0,rel)[j,i]**2-mass(j,h>0,rel))<1e-14
                q1=update(q,b)
                post=2+(r+2)**3+2*q1[0]+b
                t1=fly(t,pre+post,j)
                assert split<t1
                key=t1,q1
                assert key not in seen, (r,key)
                seen.add(key)
                new.append((t1,j,q1,word+(j,),p*mass(j,h>0,rel)))
        layer=new
    for t,i,q,word,p in layer:
        if deadline is not None:
            assert t>deadline
        final[word]=p
    assert sum(final.values())==1.
    return final


def enumeration():
    for r in range(1,7):
        a,b=(distribution(r,z) for z in (False,True))
        assert a.keys()==b.keys()
        hit,p=0.,.5
        for j in range((r+1)//2):
            hit+=p*delta(r,2*j+1)
            p*=(2*j+1)/(2*j+4)
        assert abs(H(b.values())-H(a.values())-c*hit)<1e-12
    print('Complete enumeration through 6 rounds per arm:',len(a),'positive records.')
    for T in (2600,26000,230000,1900000):
        cuts=[]
        for arm,full in enumerate([a,b]):
            partial=distribution(6,arm,T)
            grouped=defaultdict(float)
            for word,p in full.items():
                k=next(k for k in range(7) if word[:k] in partial)
                grouped[word[:k]]+=p
            assert partial==grouped
            cuts.append(H(partial.values()))
        lengths=sorted(set(map(len,partial)))
        assert len(lengths)>1
        print('Common tick %8d   lengths %-8s   bits E %.7f   B %.7f'%(T,str(lengths),*cuts))


def asymptotics():
    print('Round   E-B initially   B-E if N=1   E-B / sqrt(round)   [bits]')
    top=2**22
    j=np.arange(top//2,dtype=float)
    p=np.empty(len(j))
    p[0]=.5
    p[1:]=.5*np.cumprod((2*j[:-1]+1)/(2*j[:-1]+4))
    for k in (256,4096,16384,65536,2**18,top):
        n=(2*j[:k//2]+1).astype(np.int64)
        gap=np.minimum(n,np.maximum(0,k-n))-np.minimum(n,np.maximum(0,k-2*n))
        gap-=np.floor(np.log2(np.maximum(1,k-3*n))).astype(np.int64)+(k>3*n)
        val=c*float(np.sum(gap*p[:len(n)]))
        print('%7d    %11.7f  %11.7f       %.9f'%(k,val,c*delta(k,1),val/sqrt(k)))
    assert val>0 and abs(val/sqrt(top)-A)<.0025
    print('Leading coefficient %.10f, gain per release %.10f'%(A,c))


def sparse():
    print('Test on rounds 1,2,4,...     E-B in bits')
    print('         k       p=.45       p=.50       p=.55       p=.75')
    def lead(k,p):
        return -c*fsum((1-p)*p**j*delta(k,1<<j) for j in range(k.bit_length()))
    for k in (256,4096,16384,2**22,2**40,2**80,2**120):
        print('%10s'%('2^'+str(k.bit_length()-1)),*(f'{lead(k,p):11.5g}' for p in (.45,.5,.55,.75)))
    for k in range(2,100000):
        n=1<<((3*k//4).bit_length()-1)
        assert 3*k < 8*n <= 6*k and -delta(k,n)*8>=k
    assert min(lead(2**120,p) for p in (.55,.75))>0
    assert max(lead(2**120,p) for p in (.45,.5))<0


def loss():
    K=16
    for t,m,j in product(range(0,2*K*K,2*K),[0,1,79,2**77+7],range(K)):
        d=t+2*K*m+2*K+2*j
        a=(K+1)*d//2
        assert (K-1)*a==(K+1)*(a-d)==(K+1)*(K*d-a)
        assert (K*d)%(2*K*K)//(2*K)==j
    for live in [0,1]:
        for bit in range(live+1):
            assert ((live^bit)^bit)==live
    # At p=3/4 use the exact factorisation of the live first-hit mass.
    p=.75
    k=2**80
    print('Sparse trigger p=.75, k=2^80. Live response only.  E-B in bits.')
    for q in (.5,2/3,.75,1.):
        gap=-c*fsum((1-p)*p**j*q**(1+j)*delta(k,1<<j) for j in range(k.bit_length()))
        assert (gap>0)==(p*q>.5)
        print('Switch survival %.8f   %12.6g'%(q,gap))
    print('Walk burst cost in releases at q=1/sqrt(2), bounded at the threshold.')
    j=np.arange(2**19,dtype=float)
    n=(2*j+1).astype(np.int64)
    hit=np.empty(len(j))
    hit[0]=.5
    hit[1:]=.5*np.cumprod((2*j[:-1]+1)/(2*j[:-1]+4))
    live=hit*(1/sqrt(2))**(1+np.floor(np.log2(n)))
    for k in (2**10,2**15,2**20):
        burst=np.minimum(n,np.maximum(0,k-n))-np.minimum(n,np.maximum(0,k-2*n))
        cost=np.sum(live*burst)
        assert 0<cost<1
        print('%7d    %.9f'%(k,cost))


def clock():
    # Finite Dirichlet half-line approximation by a sine transform via odd FFT.
    # The second endpoint is far beyond the wavefront. Double length as a check.
    def run(s,L,l=0):
        i=np.arange(1,L)
        x=i*(pi/L)
        y=np.sin((l+1)*x)*np.exp(2j*s*np.cos(x))
        amp=1j*np.fft.fft(np.r_[0,y,0,-y[::-1]])[1:L]/L
        p=abs(amp)**2
        assert abs(np.sum(p)-1)<1e-12
        assert np.max(np.cumsum(p)-((l+1)*(i+l)/s)**2)<1e-12
        assert np.sum(p*(i-1))<=l+2*s+1e-8
        return p
    print('Clock s   Pr(m+1 <= s/4)   E absolute log2 displacement')
    for s in [16,128,1024,8192,32768]:
        p=run(s,8*s)
        longer=run(s,16*s)
        assert np.sum(abs(p-longer[:len(p)]))+np.sum(longer[len(p):])<1e-9
        error=np.sum(p*abs(np.log2(np.arange(1,len(p)+1)/(s+1))))
        print('%7d      %.8f                %.7f'%(s,np.sum(p[:s//4]),error))
    for l in (1,5,17,128):
        for s in (512,4096,16384):
            p=run(s,8*s,l)
            # Compare the sine transform with the telescoping image formula.
            L=8*s
            v=np.fft.fft(np.exp(2j*s*np.cos(np.arange(2*L)*pi/L)))/(2*L)
            i=np.arange(1000)
            amp=np.zeros(len(i),dtype=complex)
            for j in range(l+1):
                d=i-l+2*j
                amp+=(-1j)*(d+1)/s*v[d+1]
            assert np.max(abs(abs(amp)**2-p[:len(i)]))<1e-11
    print('Nonzero clock starts 1, 5, 17 and 128 passed the tail and amplitude checks.')


if __name__=='__main__':
    arithmetic()
    enumeration()
    asymptotics()
    sparse()
    loss()
    clock()
