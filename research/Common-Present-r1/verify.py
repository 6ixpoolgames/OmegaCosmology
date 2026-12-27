"""Checks for the common-present argument. Python 3, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import fsum, log2, isclose
from random import Random

rng = Random(20261221)


def weights(raw):
    return tuple(F(x, sum(raw)) for x in raw)


def h(p):
    return -fsum(x*log2(x) for x in p if x)


def h2(p):
    return -log2(sum(x*x for x in p))


def joint(p, q):
    return tuple(tuple(x*y for y in q) for x in p)


def flat(m):
    return tuple(x for r in m for x in r)


def transpose(m):
    return tuple(zip(*m))


def rect(j, t):
    return tuple(tuple(x + (t*(-1)**(a+b) if max(a,b)<2 else 0)
                       for b,x in enumerate(row)) for a,row in enumerate(j))


def task(m, actions):
    return sum(max(sum(x*u for x,u in zip(col, act)) for act in actions)
               for col in transpose(m))


def check_task(m, actions):
    p = tuple(map(sum, m))
    q = tuple(map(sum, transpose(m)))
    base = [sum(x*u for x,u in zip(p, a)) for a in actions]
    active = [a for a,v in zip(actions,base) if v == max(base)]
    slips = [a[0]-a[1] for a in active]
    rate = max(slips) - min(slips)
    # Strictly small enough to keep non-optimal actions off the top.
    gap = min([max(base)-v for v in base if v < max(base)], default=1)
    bound = max(abs(a[0]-a[1]) for a in actions)
    t = min(min(flat(m))/2, min(q)*gap/(4*bound+1))
    for delta in (t, -t):
        assert task(rect(m,delta), actions) == max(base)+t*rate
    return int(rate>0)


tasks = nonzero = 0
for _ in range(70):
    p,q = [weights(tuple(rng.randint(1,8) for _ in range(d))) for d in (4,3)]
    for m in (joint(p,q), joint(q,p)):
        marg = tuple(map(sum,m))
        for trial in range(8):
            actions = [tuple(rng.randint(-9,9) for _ in marg) for _ in range(5)]
            if trial % 2:
                actions = [tuple(u-sum(v*y for v,y in zip(a,marg)) for u in a)
                           for a in actions]
            nonzero += check_task(m,actions)
            tasks += 1
print(f"Exact two-sided menu checks: {tasks} tasks in both orientations, {nonzero} nonzero gains.")

# The neighbourhood cannot be uniform over payoff functions tuned to the coupling.
p, q = weights((1,1)), weights((3,1))
t = F(1,100)
m = joint(p,q)
acts = [(0,0), (F(1,2)-2*t, -F(1,2)-2*t)]
plus, minus = (task(rect(m,s*t),acts) for s in (1,-1))
assert (plus,minus) == (0,t/2)
print(f"Tuned menu boundary: + gives {plus}, - gives {minus} at step {t}.")

cal = 0
for r,s in product([F(1,3),F(1,2),F(1),F(7,5),F(2),F(4),F(17)], repeat=2):
    p = weights((2*r*s, 2*s, 2, 1))
    for a,b in [(0,1),(1,2),(0,2)]:
        x = p[a]/p[b]
        q = weights((2*x,2,1))
        m = joint(p,q)
        assert m[a][1] == m[b][0] and m[2][2] == m[3][1]
        assert isclose(log2(p[a]/p[b]), log2(q[0]/q[1]),abs_tol=1e-13)
    assert isclose(log2(r)+log2(s), log2(r*s),abs_tol=1e-13)
    cal += 1
print(f"Exact crossed-cell calibrations: {cal} pairs of odds, three comparisons each.")

def mix(p,q,t):
    return tuple((1-t)*x+t*y for x,y in zip(p,q))


def route(p,t,goal,rising):
    # From either endpoint to the same canonical point of entropy goal.
    e = (1,)+(0,)*(len(p)-1)
    u = (1/len(p),)*len(p)
    z = mix(p,e,t)
    target = ((1-t)*h(p)+t*goal if rising else
              goal + (1-goal/h(p))*h(z))
    left,right = 0.,1.
    for _ in range(53):
        mid = (left+right)/2
        if h(mix(z,u,mid)) < target:
            left = mid
        else:
            right = mid
    result = mix(z,u,right)
    assert abs(h(result)-target)<1e-11
    return result


paths = 0
for n in range(2,10):
    for _ in range(14):
        p,q = sorted([tuple(sorted(weights([rng.randint(0,15) for _ in range(n-1)] +
                                [rng.randint(2,10)]),reverse=True)) for _ in range(2)], key=h)
        if h(q)-h(p) < 1e-5:
            continue
        m = (h(p)+h(q))/2
        up = [route(p,i/16,m,True) for i in range(17)]
        down = [route(q,i/16,m,False) for i in range(17)]
        assert all(abs(a-b)<1e-10 for a,b in zip(up[-1],down[-1]))
        levels = list(map(h,up+down[-2::-1]))
        assert all(b>a for a,b in zip(levels,levels[1:]))
        paths += 1
print(f"Strict ascent paths sampled: {paths}, dimensions 2 through 9.")

a,b = weights((7,1,1,1)),weights((49,49,1,1))
assert h(a)>h(b) and h2(a)<h2(b)
for k,w in [('A',a),('B',b)]:
    print(f"{k}: Shannon {h(w):.9f} bits, effective count {2**h(w):.9f}, collision log {h2(w):.9f}")
m = joint(weights((2,1)),weights((2,1)))
for f in (h,h2):
    t = F(1,10**6)
    slope = (f(flat(rect(m,t)))-f(flat(rect(m,-t))))/(2*float(t))
    print(f"{f.__name__} at independent 2:1 x 2:1, rectangle slope {slope:.9f}")
    assert abs(slope)<1e-8 if f == h else slope < -1
def divergence(p,q):
    return fsum(a*log2(a/b) for a,b in zip(p,q) if a)


def partition(p, sizes):
    rows = []
    start = 0
    for d in sizes:
        rows.append(p[start:start+d])
        start += d
    return rows


for _ in range(500):
    sizes = [rng.randint(1,9) for _ in range(rng.randint(2,7))]
    n = sum(sizes)
    x = weights([rng.randint(0,20) for _ in range(n-1)] + [1])
    blocks = partition(x,sizes)
    p = list(map(sum,blocks))
    counts = [2**h(weights(b)) if sum(b) else 0 for b in blocks]
    eff = [c/sum(counts) for c in counts]
    assert abs(h(x)-(log2(sum(counts))-divergence(p,eff))) < 1e-11
    raw = weights(sizes)
    deficit = divergence(p,raw)+fsum(a*(log2(d)-h(weights(b)))
                             for a,d,b in zip(p,sizes,blocks) if a)
    assert abs(h(x)-(log2(n)-deficit))<1e-11
print("500 two-level laws: both the effective and raw decompositions agree.")
print("All checks passed.")
