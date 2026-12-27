"""Whole-field and restricted comparisons for Workshop.md. Python 3.10+, standard library."""
from collections import Counter
from math import fsum, isclose, log2
from itertools import product

def same(a,b):
    assert isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def H(weights):
    return -fsum(p*log2(p) for p in weights if p>0)

def active(y,sites,opened):
    # Binary heap. An active station always enables its left child.
    todo=[0] if opened else []
    mask=0
    while todo:
        j=todo.pop()
        if j>=sites: continue
        mask|=1<<j
        todo.append(2*j+1)
        if y & (1<<j): todo.append(2*j+2)
    return mask

def enum_joint(depth,a,theta,bank):
    # Enumerate W,Y for fresh draws, W,E for the always-running bank.
    n=2**depth-1
    N=2**n
    out=Counter()
    marginal=Counter()
    joint_H=0.
    for y in range(N):
        mask=active(y,n,a)*theta
        k=mask.bit_count()
        if bank:
            # Each compatible W,Y has 2**(n-k) distinct E preimages.
            for e in range(N):
                w=y^(mask&e)
                out[w,y]+=1/(N*N)
                marginal[y]+=1/(N*N)
            joint_H+=2*n/N
        else:
            for w in range(N):
                if (w^y)&~mask: continue
                p=1/(N*2**k)
                out[w,y]+=p
                marginal[y]+=p
                joint_H-=p*log2(p)
    same(sum(out.values()),1)
    for y in range(N): same(marginal[y],1/N)
    same(H(marginal.values()),n)
    return out,joint_H

def g(d): return 2*((3/2)**d-1)

def test():
    for d in (1,2,3):
        n=2**d-1
        for a,z in product((0,1),repeat=2):
            xy,h=enum_joint(d,a,z,False)
            other,h2=enum_joint(d,a,z,True)
            assert xy==other
            same(h,n+a*z*g(d))
            same(h2,2*n)
        print(f"Depth {d}: identical joint W,Y laws checked in both implementations at all four settings.")
    print("d    sites    active mean   visible gap   full fresh gap   full bank gap")
    for d in range(1,9):
        n=2**d-1
        if d<=4:
            # Each Y word is equiprobable. At d=4 check all 32,768 directly.
            k=fsum(active(y,n,1).bit_count() for y in range(2**n))/2**n
            same(k,g(d))
        print(f"{d}    {n:5}    {g(d):10.5f}       -3      {g(d)/2-3:10.5f}       -3")
    print()
    for label,b in (("fresh",g(4)),("bank",0.)):
        print(label)
        # Scores relative to deterministic close with no reading.
        def score(q0,q1,read,random):
            if not read: assert q0==q1
            coeffs=(-3,b-3)
            return -int(read)+fsum((H([q,1-q]) if random else 0)+q*x for q,x in zip((q0,q1),coeffs))/2
        for random in (False,True):
            opt=(lambda x:1/(1+2**(-x))) if random else (lambda x:float(x>0))
            q=opt(b/2-3)
            lo,hi=opt(-3),opt(b-3)
            blind=score(q,q,False,random)
            informed=score(lo,hi,True,random)
            print(f"Random selector {random}: q={q:.8f}, q0={lo:.8f}, q1={hi:.8f}, best blind={blind:.9f}, best read={informed:.9f}, reading gain={informed-blind:+.9f}")
            # Direct comparison with the full grid of feedback settings.
            grid=[j/100 for j in range(101)] if random else [0.,1.]
            assert max(score(x,x,False,random) for x in grid)<=blind+1e-12
            assert max(score(x,y,True,random) for x,y in product(grid,repeat=2))<=informed+1e-12
        # Check the full chain rule, including the source flag and the register.
        for read in [False,True]:
            for q0,q1 in product([0,.11,.5,.75,1],repeat=2):
                weights=[]
                future=0.
                for z in (0,1):
                    for s in (0,1):
                        for a in (0,1):
                            q=(q0,q1)[s]
                            p=.5*(float(s==z) if read else .5)*(q if a else 1-q)
                            weights.append(p)
                            future+=p*(3*(1-a)+b*z*a)
                # Remove common H(Theta)=1, idle register 1, closed local production 3.
                ref=score(q0,q1,True,True) if read else (score(q0,q0,False,True)+score(q1,q1,False,True))/2
                same(H(weights)+future-5,ref)
    soft=lambda d:log2(1+2**d)
    fresh=-1+(soft(-3)+soft(g(4)-3))/2
    bank=soft(-3)
    q=(fresh-bank)/(g(4)/2)
    reg=bank-H([q,1-q])+3*q
    same(reg,fresh-H([q,1-q])-q*(g(4)/2-3))
    wt=(log2(q/(1-q))+3)/(g(4)/2)
    best_blind=soft(wt*g(4)/2-3)
    best_read=-1+(soft(-3)+soft(wt*g(4)-3))/2
    assert 0<wt<1 and best_blind>best_read
    same(reg,wt*fresh+(1-wt)*bank-best_blind)
    print(f"Minimax q={q:.10f}, loss={reg:.10f}, dual weight={wt:.10f}")
    print(f"Weighted best blind={best_blind:.10f}, weighted best read={best_read:.10f}")
    print("All checks passed.")
if __name__=="__main__":
    test()
