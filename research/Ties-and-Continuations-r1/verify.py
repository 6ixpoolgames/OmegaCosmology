"""Finite checks for Ties and Continuations. Requires only the standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import log2
from random import Random

def H(xs):
    n=len(xs)
    return -sum(t/n*log2(t/n) for t in Counter(xs).values())

def two_modes():
    src=list(product(range(2),repeat=3))
    # Response policies choose a mode using the first report and a setting
    # using both that report and the late reading (blank=2).
    for side in ("A","B"):
        observations=[]
        for x,g,r in src:
            e=g if side=="A" else r
            late=x if g else 2
            observations.append((x,g,r,e,late))
        assert H([o[:3] for o in observations])==3
        assert H(observations)==3
        best=-1
        for rule in product(range(2),repeat=8):
            count=0
            for x,g,r,e,late in observations:
                mode=rule[e]
                response=rule[2+3*e+late]
                count+=3 if mode==0 else 4*(response==x)
            best=max(best,F(count,8))
        assert best == (F(7,2) if side=="A" else 3)
        static=[]
        for t in (1,2):
            joint=defaultdict(Counter)
            for x,g,r,e,late in observations:
                joint[(e,late)[:t]][x]+=1
            static.append(F(sum(max(d.values()) for d in joint.values()),8))
        assert static==[F(1,2),F(3,4)]
        print(f"{side}: 256 deterministic plans, guessing {static[0]} then {static[1]}, best added {best}, total {3+best} bits")
    actual=Counter()
    simulated=Counter()
    for x,g,r,coin in product(range(2),repeat=4):
        actual[x,g,x if g else 2]+=1
        simulated[x,r,(x if g else coin) if r else 2]+=1
    keys=set(actual)|set(simulated)
    d=F(sum(abs(actual[z]-simulated[z]) for z in keys),32)
    assert d==F(1,8) and 4*d==F(1,2)
    print(f"Causal simulation TV {d}, attained gap at capacity 4 = {4*d}")

def forecast():
    # Each list gives the probabilities of a perfect reading conditional on
    # four equally likely early signals. Both lists in a pair have mean 1/2.
    rng=Random(23)
    forecasts=[[F(a,6),F(6-a,6),F(c,6),F(6-c,6)] for a,c in product(range(4),repeat=2)]
    priors=[[F(1,2)]*2, [F(1,6),F(2,6),F(3,6)], [F(1,5),F(4,5)], [F(1,3)]*3]
    def avg(xs):
        return sum(xs,F())/len(xs)
    def excess(q,s):
        return avg([max(0,x-s) for x in q])
    def evaluate(q,lines):
        return avg([max(a+(b-a)*x for a,b in lines) for x in q])
    tests=0
    sharp=0
    for p in priors:
        m=max(p)
        for qa,qb in product(forecasts,repeat=2):
            assert avg(qa)==avg(qb)
            grid=set(qa+qb+[F(0),F(1)])
            bound,s=max(((1-m)*(excess(qa,t)-excess(qb,t)),t) for t in grid)
            safe=m+(1-m)*s
            lines=[(safe,safe),(m,F(1))]
            assert evaluate(qa,lines)-evaluate(qb,lines)==bound
            if all(x==F(1,2) for x in qb):
                assert bound==(1-m)*avg([abs(x-F(1,2)) for x in qa])/2
            sharp+=1
            for _ in range(3):
                lines=[]
                for a in range(3):
                    table=[[F(rng.randrange(10),9) for j in p] for y in range(4)]
                    u=max(sum(t*w for t,w in zip(row,p)) for row in table)
                    v=sum(w*max(row[j] for row in table) for j,w in enumerate(p))
                    assert 0<=v-u<=1-m
                    lines.append((u,v))
                assert evaluate(qa,lines)-evaluate(qb,lines)<=bound
                tests+=1
    print(f"{sharp} ordered forecast and prior combinations attain the bound, {tests} other tables within it.")

def deterministic():
    states=range(3)
    weights=(1,2,3)
    policies=list(product((0,1),repeat=3))
    menus=[list(v) for n in (1,2) for v in combinations(policies,n)]+[policies]
    gates=list(product((0,1),repeat=6))
    def capacity(menu,gate):
        return max(sum(weights[x]*gate[x*2+f[x]] for x in states) for f in menu)
    capacities=[[capacity(menu,gate) for gate in gates] for menu in menus]
    for i,a in enumerate(menus):
        for j,b in enumerate(menus):
            directed=max(min(sum(weights[x] for x in states if f[x]!=g[x]) for g in b) for f in a)
            measured=max(left-right for left,right in zip(capacities[i],capacities[j]))
            assert directed==measured
    print(f"{len(menus)**2} ordered deterministic menu pairs checked against all {len(gates)} binary gates.")

if __name__=="__main__":
    two_modes()
    forecast()
    deterministic()
