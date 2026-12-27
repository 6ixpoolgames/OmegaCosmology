"""Finite numerical checks for Futures within futures. Standard library only."""
from math import log2, fsum, isclose
from random import Random

rng = Random(20261221)


def h(p):
    return -fsum(t*log2(t) for t in p if t > 0)


def norm(p):
    return [a/fsum(p) for a in p]


def mix(a,b,t):
    return [(1-t)*x+t*y for x,y in zip(a,b)]


def kl(p,q):
    return fsum(x*log2(x/y) for x,y in zip(p,q) if x)


def change(p,t):
    return [p[0]+t,p[1]-t,p[2]-t,p[3]+t]


def full(p, counts):
    return h([x/n for x,n in zip(p,counts) for _ in range(n)])


def verify_edge(p,q):
    assert abs(fsum(p)-1)<1e-11 and abs(fsum(q)-1)<1e-11
    assert min(p+q) >= 0
    inside = [i for i,(x,y) in enumerate(zip(p,q)) if x!=y]
    assert 2 <= len(inside) <= 3
    x,y = ([r[i] for i in inside] for r in (p,q))
    gain = h(q)-h(p)
    assert gain>1e-13
    assert abs(gain-fsum(x)*(h(norm(y))-h(norm(x))))<1e-11


def bridge(p,q,a,b):
    """Return chain or None when chosen step is too long for these anchors."""
    assert h(p)<h(q)
    indices = [i for i in range(len(p)) if i not in (a,b) and p[i]!=q[i]]
    if len(indices)<=1:
        return [p,q]
    chain = [p]
    for k,i in enumerate(indices[:-1],1):
        r = chain[-1].copy()
        r[i] = q[i]
        m = 1-fsum(x for j,x in enumerate(r) if j not in (a,b))
        if m<=0:
            return None
        target = h(p)+k/len(indices)*(h(q)-h(p))
        def trial(x):
            r[a],r[b] = x,m-x
            return h(r)
        lo,hi = m/2,m
        if not trial(hi)<target<trial(lo):
            return None
        for _ in range(55):
            mid = (lo+hi)/2
            if trial(mid)>target:
                lo = mid
            else:
                hi = mid
        trial((lo+hi)/2)
        chain.append(r)
    return chain+[q]


ind = [.64,.16,.16,.04]
tilt = change(ind,-.01)
assert h(tilt)<h(ind) and fsum(x*x for x in tilt)<fsum(x*x for x in ind)
chain = bridge(tilt,ind,0,3)
assert chain
print("From the tilted law to independence, via two strict triple changes")
for p in chain:
    print(" ".join(f"{x:.9f}" for x in p),f"H={h(p):.10f}")
for p,q in zip(chain,chain[1:]):
    verify_edge(p,q)

for _ in range(500):
    a,b = [rng.uniform(.1,.9) for _ in range(2)]
    p = [a*b,a*(1-b),(1-a)*b,(1-a)*(1-b)]
    t = rng.uniform(-.85,.85)*min(p)
    q = change(p,t)
    counts = [rng.randint(1,16) for _ in range(4)]
    ratio = counts[0]*counts[3]/(counts[1]*counts[2])
    assert abs(full(q,counts)-full(p,counts)-(t*log2(ratio)-kl(q,p)))<1e-11
print("500 pairing comparisons checked by expanding all descendant histories.")

p = [.25]*4
q = change(p,.05)
for counts in ([1,1,1,1],[4,1,1,1]):
    print(f"Counts {counts}, t=.05, difference {full(q,counts)-full(p,counts):+.9f} bits")
assert full(q,[4,1,1,1])>full(p,[4,1,1,1]) and h(q)<h(p)

def path_point(p,t,goal,rising):
    n = len(p)
    u = [1/n]*n
    z = mix(p,[1]+[0]*(n-1),t)
    target = (1-t)*h(p)+t*goal if rising else goal+(1-goal/h(p))*h(z)
    left,right = 0.,1.
    for _ in range(55):
        s = (left+right)/2
        if h(mix(z,u,s)) < target:
            left = s
        else:
            right = s
    return mix(z,u,(left+right)/2)


def advance(p,q,point,x,y,depth=0):
    path = bridge(p,q,0,len(p)-1)
    if path is not None:
        for a,b in zip(path,path[1:]):
            verify_edge(a,b)
        return len(path)-1
    assert depth<35
    mid = (x+y)/2
    r = point(mid)
    return advance(p,r,point,x,mid,depth+1)+advance(r,q,point,mid,y,depth+1)


edges = runs = 0
for n in range(4,10):
    for _ in range(8):
        p,q = sorted([sorted(norm([rng.uniform(.1,1) for i in range(n)]),reverse=True)
                      for k in range(2)],key=h)
        if h(q)-h(p)<1e-6:
            continue
        goal = (h(p)+h(q))/2
        def up(t):
            return path_point(p,t,goal,True)
        def down(t):
            return path_point(q,t,goal,False)
        r = up(1)
        assert all(isclose(a,b,abs_tol=1e-12) for a,b in zip(r,down(1)))
        edges += advance(p,r,up,0.,1.)+advance(r,q,down,1.,0.)
        runs += 1
print(f"{runs} strict comparisons across dimensions 4-9, {edges} local steps.")
verify_edge([.7,.3,0],[.695,.3,.005])
verify_edge([.75,.249,.001],[.7,.3,0])
verify_edge([.4,.3,.3],[1/3]*3)
verify_edge([.502,.298,.2],[.3,.5,.2])
print("Support entry, support exit, uniform endpoint and strict near-swap checked.")
def delayed(which, end):
    # The prolific half follows bit 0 or bit 1. Two fair bits precede production.
    return sorted(x for i in range(2) for j in range(2)
                  for n in [4**((end-2)*(i,j)[which])]
                  for x in [.25/n]*n)


def levels(tree, law):
    prev = law
    pieces = []
    total = sum(x*r*r for x,r in prev.values())
    while len(prev)>1:
        curr = {}
        gain = 0.
        for k in {i[:-1] for i in prev}:
            probs = tree[k]
            values = [prev[k+(i,)][1] for i in range(len(probs))]
            mass = sum(prev[k+(i,)][0] for i in range(len(probs)))
            r = fsum(a*b for a,b in zip(probs,values))
            gain += mass*sum(a*(b-r)**2 for a,b in zip(probs,values))
            curr[k]=(mass,r)
        pieces.append(gain)
        prev = curr
    root = prev[()][1]
    assert abs(total-root**2-sum(pieces)) < 1e-10
    return root,pieces[::-1]


for which in (0,1):
    tree = {k:[.5,.5] for k in [(),(0,),(1,)]}
    law = {(i,j):(.25,2*(i,j)[which]) for i in range(2) for j in range(2)}
    r,pieces = levels(tree,law)
    assert r==1 and pieces[which]==1 and pieces[1-which]==0
    print("Prolific branch fixed by bit",which+1,"mean",r,"variance by depth",pieces)
for end in range(2,10):
    assert delayed(0,end)==delayed(1,end)
    assert abs(h(delayed(0,end))-end)<1e-12

for _ in range(100):
    prefixes = {():1.}
    tree = {}
    for d in range(5):
        new = {}
        for k,v in prefixes.items():
            tree[k] = norm([rng.uniform(.1,1) for i in range(rng.randint(2,3))])
            for i,prob in enumerate(tree[k]):
                new[k+(i,)]=v*prob
        prefixes = new
    law = {k:(v,h(norm([rng.uniform(.1,1) for i in range(rng.randint(1,4))])))
           for k,v in prefixes.items()}
    root,pieces = levels(tree,law)
    assert sum(pieces)<=root*(2-root)+1e-12
    assert abs(root-fsum(x*r for x,r in law.values()))<1e-10
print("100 random depth-five decompositions, including the bound, passed.")
print("All checks passed.")
