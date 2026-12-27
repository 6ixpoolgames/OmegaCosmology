"""Independent finite checks of the signed law on nested complete records."""
from math import fsum, log2, isclose, sqrt
from random import Random
rng = Random(211221)


def h(xs):
    return -fsum(x*log2(x) for x in xs if x)


def same(x,y):
    assert isclose(x,y,rel_tol=1e-10,abs_tol=1e-10),(x,y)


def draw():
    a = [rng.randint(0,5) for _ in range(3)]
    if not sum(a):
        a[0] = 1
    return tuple(x/sum(a) for x in a)


def make(T):
    layers = [[()]]
    A,B = {():1.}, {():1.}
    for t in range(T):
        new = []
        for v in layers[-1]:
            p,q = draw(),draw()
            if rng.random() < .3:
                q=p
            for i,(x,y) in enumerate(zip(p,q)):
                a,b = A[v]*x,B[v]*y
                if a+b:
                    w = v+(i,)
                    A[w],B[w] = a,b
                    new.append(w)
        layers.append(new)
    return layers,A,B


def scan(layers,A,B):
    T = len(layers)-1
    M = {v:(A[v]+B[v])/2 for v in A}
    S = {v:(A[v]-B[v])/(2*M[v]) for v in A}
    O = {v:A[v]*B[v]/M[v] for v in A}
    # Entropies computed independently from prefix lists.
    def H(k,P):
        return h(P[v] for v in layers[k])
    accumulating = 0.
    cuts = 0
    for t in range(T):
        difference = H(t+1,A)-H(t,A)-H(t+1,B)+H(t,B)
        # Unnormalised contribution P(v)*r_v(t). No off-support conditionals.
        def flows(P):
            f = {v:0. for v in P if len(v)<=t}
            for w in layers[t+1]:
                if P[w]:
                    f[w[:-1]] -= P[w]*log2(P[w]/P[w[:-1]])
            for depth in range(t,0,-1):
                for v in layers[depth]:
                    f[v[:-1]] += f[v]
            return f
        ar,br = flows(A), flows(B)
        g = {v:(ar[v]+br[v])/(2*M[v]) for v in ar}
        steering = spread = separation = 0.
        for d in range(t+1):
            reach = local = paired = var = 0.
            for v in layers[d]:
                if d:
                    ds,dg = S[v]-S[v[:-1]],g[v]-g[v[:-1]]
                    steering += 2*M[v]*ds*dg
                    spread += M[v]*dg*dg
                    separation += M[v]*ds*ds
                reach += O[v]
                local += (B[v]*ar[v]-A[v]*br[v])/M[v]
                paired += (A[v]-B[v])*g[v]
                var += M[v]*(g[v]-g[()])**2
            same(steering,paired)
            same(1-reach,separation)
            same(spread,var)
            same(local+steering,difference)
            assert abs(steering) <= 2*sqrt(max(0.,(1-reach)*var))+1e-10
            cuts += 1
        accumulating += local+steering
    same(accumulating,H(T,A)-H(T,B))
    return cuts, sum(A[v]*B[v]==0 for v in A)

def ethical_flow(n):
    # An arbitrary connected tree, with strict positive gains in z on every edge.
    parent = [None]+[rng.randrange(k) for k in range(1,n)]
    dp = [rng.uniform(-1,1) for _ in range(n-1)]
    dp.append(-fsum(dp))
    dz = [rng.uniform(-1,1) for _ in range(n-1)]
    dz.append(rng.uniform(.1,2)-fsum(dz))
    delta = fsum(dz)/(2*(n-1))
    left_p,left_z = dp.copy(),dz.copy()
    for i in range(1,n):
        left_z[i] -= delta
        left_z[parent[i]] -= delta
    answer_p,answer_z = [0.]*n,[0.]*n
    for i in range(n-1,0,-1):
        j=parent[i]
        x,y=left_p[i],left_z[i]
        left_p[j]+=x
        left_z[j]+=y
        answer_p[i]+=x
        answer_p[j]-=x
        answer_z[i]+=delta+y
        answer_z[j]+=delta-y
        assert (delta+y)+(delta-y)>0
    for x,y in zip(dp+dz,answer_p+answer_z):
        same(x,y)


total = exclusive = 0
for _ in range(250):
    c,e = scan(*make(5))
    total+=c
    exclusive+=e
print(f"250 pairs, depth 5, {total} rate/cut comparisons. Exclusive prefixes: {exclusive}.")
# Same gate cost, then two versus zero fair bits. The bound is attained.
p,q = .75,.25
same(h([p,1-p]),h([q,1-q]))
for left,right in [(2,0),(0,2),(1,1)]:
    diff = (p-q)*(left-right)
    O = 4*p*q
    F = ((left-right)/2)**2
    bound = 2*sqrt((1-O)*F)
    same(abs(diff),bound)
    print(f"Rates {left}, {right}. Difference {diff:+.3f}, bound {bound:.3f}.")
for _ in range(400):
    ethical_flow(rng.randint(2,19))
print("400 tree-flow decompositions of probability and signed entropy changes passed.")
print("All checks passed.")
