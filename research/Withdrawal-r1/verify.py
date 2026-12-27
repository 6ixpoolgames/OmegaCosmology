"""Finite checks of Withdrawal and Fallback. Standard library only."""
from fractions import Fraction as F
from math import fsum, log2, isclose
from itertools import product
from collections import defaultdict

L, H, TH, R = F(1,16), F(3,4), F(1,4), F(1,32)
Q = F(2,3)
types = ((L,TH),(H,1-TH))
G=log2(3)-1
bits=lambda x: -x*log2(x) if x else 0.
def entropy(x):
    return bits(x)+bits(1-x)

def gain(p):
    return float(p) if p==0 or p==1 else float(p)+entropy(p)-1

def close(x,y):
    assert isclose(x,y,abs_tol=3e-12,rel_tol=3e-12), (x,y)

def binary(p):
    return ((0,1-p),(1,p))

def histories(t,u,v,public=False,tie_entry=False):
    # Enumerate individual complete histories for small t. For larger t
    # aggregate by the number of equiprobable labelled output strings.
    probs=defaultdict(int)
    priv=defaultdict(F)
    for s,ps in types:
        for w,pw in binary(R):
            act=u if w else v
            p=act if public else R*u+(1-R)*v
            sign=(s>p or (tie_entry and s==p))
            for d,pd in binary(F(1,2)):
                withdrawal=sign and d
                rate=act if withdrawal and act not in (0,1) else F(1,2)
                for z,pz in binary(rate):
                    override=withdrawal and (act==1 or (act>0 and z))
                    for k,pk in binary(s):
                        wt=ps*pw*pd*pz*pk
                        private=int((d and not override) or (not d and sign and k))
                        public_bits=2 if override else t if sign and not d else 0
                        n=public_bits+private
                        key=(s,w,sign,d,withdrawal,z,override,k)
                        if t<=2:
                            for output in range(1<<n):
                                probs[key+(output,)]=wt/(1<<n)
                        else:
                            probs[(wt/(1<<n),n)] += 1<<n
                        priv[s]+=wt*private/ps
    if t<=2:
        assert sum(probs.values())==1
        total=fsum(bits(x) for x in probs.values())
    else:
        assert sum(x*mult for (x,_),mult in probs.items())==1
        total=fsum(bits(x)*mult for (x,_),mult in probs.items())
    for s,ps in types:
        adv=R*max(0,s-u)+(1-R)*max(0,s-v) if public else max(0,s-(R*u+(1-R)*v))
        assert priv[s]==(1+adv)/2
    return total

def baseline(t):
    c=entropy(TH)+entropy(R)+1+sum(p*entropy(s) for s,p in types)
    return c+1+float(t+sum(s*p for s,p in types)+1)/2

def formula(t,u,v,public=False,tie_entry=False):
    def case(p,g):
        return sum(float(ps)*(g if s>p or (s==p and tie_entry) else -float(t+s))
                   for s,ps in types)/2
    if public:
        return float(R)*case(u,gain(u))+float(1-R)*case(v,gain(v))
    return case(R*u+(1-R)*v,float(R)*gain(u)+float(1-R)*gain(v))

def experiments():
    close(gain(Q),G)
    assert R+(1-R)*Q==F(65,96)
    assert gain(L)<0 and gain(F(2,31))<0
    n=0
    for t in (1,2,10):
        for u,v in product((0,L,Q,H,1),repeat=2):
            for public,tie in product((False,True),repeat=2):
                close(histories(t,u,v,public,tie),baseline(t)+formula(t,u,v,public,tie))
                n+=1
    print(f"{n} whole-history and private-response checks, including both entry tie choices.")
    print("End   honour H    fixed 2/3 gap   hidden rare-only gap   hidden (1,2/3) gap")
    for t in (1,2,10):
        b=baseline(t)
        print(f"{t:3} {b:11.7f} {histories(t,Q,Q)-b:+15.9f} {histories(t,1,0)-b:+22.9f} {histories(t,1,Q)-b:+19.9f}")
        close(histories(t,Q,Q)-b,(.75*G-.25*(t+L))/2)
        close(histories(t,1,0)-b,1/64)
    print(f"First gate crossover T = {3*G-float(L):.9f}.")
    print("Round and access        rare u   ordinary v   best gap")
    settings=[F(i,96) for i in range(97)]
    for t in (1,2,10):
        for label in ("inaccessible","gate only","public"):
            options=product(settings,repeat=2) if label!="inaccessible" else ((x,x) for x in settings)
            best=max((formula(t,u,v,label=="public",tie),u,v)
                     for u,v in options for tie in (False,True))
            pair=(1,Q if t==1 else 0) if label=="gate only" else ((Q,Q) if t==1 else (0,0))
            assert best[1:]==pair,(label,best)
            close(best[0],histories(t,pair[0],pair[1],label=="public")-baseline(t))
            print(f"{t:2} {label:19} {str(best[1]):>6} {str(best[2]):>12}   {best[0]:+.9f}")
    print("Exact histories and grid on 97 biases agree with the continuous optima.")

def fallbacks():
    # Two equally likely conditions. Label 2 means execution. The two
    # non-execution outcomes 0 and 1 are alternative tools.
    # One strategy gives a pair of outputs per opponent (2 strategies).
    from random import Random
    rng=Random(437)
    actions=list(product(range(2),repeat=2))
    outputs=list(product(range(3),repeat=2))
    tests=list(product(range(2),repeat=6))
    strict=0
    distinct=0
    trials=600
    for i in range(trials):
        old=rng.sample(actions,1+i%4)
        choices=actions if i%2==0 else outputs
        plays=[[rng.choice(choices) for _ in range(2)] for r in range(1+i%3)]
        score=lambda f,z:sum(a!=c for a,c in zip(f,z))
        veto=min(max(sum(k==2 for k in z) for z in row) for row in plays)
        loss=max(min(max(score(f,z) for z in row) for row in plays) for f in old)
        assert 0<=veto<=loss<=2
        distinct+=(veto==0 and loss>0)
        vals=[]
        for u in tests:
            def value(z):
                return u[z[0]]+u[3+z[1]]
            before=max(map(value,old))
            after=max(min(map(value,row)) for row in plays)
            vals.append(before-after)
        assert max(vals)==loss
        strict+=bool(loss)
    print(f"{trials} finite refusal games, all {len(tests)} binary tests per game. "
          f"{strict} have positive loss and {distinct} are positive despite a secure veto.")
    # A fair diagnostic. The offer is unchanged.
    best=lambda fs:max(F(sum(v==x for x,v in enumerate(f)),2) for f in fs)
    assert best(actions)==1>F(3,4)>best([(0,0),(1,1)])==F(1,2)
    print("Workshop: retained fallback 1, offer 3/4, truncated fallback 1/2.")

if __name__=="__main__":
    experiments()
    fallbacks()
