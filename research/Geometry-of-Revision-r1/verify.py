"""Omega research note 43. Standard Python, no project dependencies."""
from collections import defaultdict
from itertools import product
from math import acos, cos, degrees, fsum, isclose, log2, pi, sin, sqrt

def equal(x, y):
    assert isclose(x, y, rel_tol=1e-11, abs_tol=1e-11), (x, y)

def H(q):
    equal(fsum(q),1)
    return -fsum(p*log2(p) for p in q if p)

def D(q,p):
    return fsum(a*log2(a/b) for a,b in zip(q,p) if a)

def best(h):
    s = fsum(2**x for x in h)
    return log2(s), [2**x/s for x in h]

def average(x,y):
    return [(a+b)/2 for a,b in zip(x,y)]

def evaluate(q,h):
    return H(q)+fsum(a*b for a,b in zip(q,h))

def quantum(table, f):
    # Equal input superposition. Project into each operative priority and
    # environmental mark. Apply the quarter phase, then H tensor H.
    amplitudes = defaultdict(complex)
    for c,l in product(range(2),repeat=2):
        goal = table[2*c+l]
        w = (c,l,c^l)[f]
        phase = 1j**(l if f==0 else c)
        for r,s in product(range(2),repeat=2):
            amplitudes[goal,w,r,s] += phase*(-1)**(r*c+s*l)/4
    probs = [abs(a)**2 for a in amplitudes.values()]
    return H(probs)

def classify(table):
    if sum(table) in (0,4):
        return "constant"
    if sum(table) in (1,3):
        return "unbalanced"
    if table[0]==table[1]:
        return "C"
    if table[0]==table[2]:
        return "L"
    return "D"

def angle(q,r):
    overlap = fsum(sqrt(a*b) for a,b in zip(q,r))
    return acos(min(1.,overlap)), -log2(overlap)

def signal(q,r):
    # Start at the midpoint of the two amplitude vectors. Rotate by +/- theta/2.
    theta,delta = angle(q,r)
    x,y = [sqrt(a) for a in q], [sqrt(b) for b in r]
    mid = [(a+b)/(2*cos(theta/2)) for a,b in zip(x,y)]
    ortho = [(a-b)/(2*sin(theta/2)) for a,b in zip(x,y)]
    equal(fsum(u*u for u in mid),1)
    equal(fsum(u*u for u in ortho),1)
    equal(fsum(u*v for u,v in zip(mid,ortho)),0)
    for sign,target in [(1,q),(-1,r)]:
        for u,v,p in zip(mid,ortho,target):
            equal((cos(theta/2)*u + sign*sin(theta/2)*v)**2,p)
    equal(2*theta,2*acos(2**(-delta)))
    print(f"{len(q)} settings: minimum integrated spectral diameter / hbar = {2*theta:.12f}")

def binary():
    q = [.8,.2]
    signal(q,q[::-1])
    theta,delta=angle(q,q[::-1])
    equal(delta,log2(5/4))
    print("Signal angle, optimal probability of match, loss in bits")
    for alpha in (0,theta/2,theta,pi/2):
        p=min(.8,(1+sin(alpha))/2)
        loss=max(0.,D([p,1-p],q))
        equal(loss, log2(5)-H([p,1-p])-2*p)
        assert loss>=-2*log2(cos(max(0,theta-alpha)/2))-1e-11
        # Check the analytic result against every pair of binary laws
        # on a 1/200 grid satisfying the necessary TV constraint.
        for i,j in product(range(201),repeat=2):
            if abs(i-j)/200<=sin(alpha)+1e-12:
                a,b=i/200,j/200
                candidate=(D([a,1-a],q)+D([b,1-b],q[::-1]))/2
                assert candidate>=loss-1e-11
        print(f"{degrees(alpha):.8f} degrees   {p:.10f}   {loss:.10f}")
    # Classical diagonal mixed states (1/2,1/2) vs (1,0). Desired first
    # probability .3 exceeds twice .1, although the angle test passes.
    assert angle([.1,.9],[.3,.7])[0]<pi/4 and .3>2*.1
    print("Mixed-state counterexample passes the angle condition but fails the effect bound.")

def main():
    tables = list(product(range(2),repeat=4))
    rows = [[quantum(table,f) for f in range(3)] for table in tables]
    groups = [classify(table) for table in tables]
    ps = ((.1,.6,.3),(.6,.1,.3))
    h0,h1 = [[fsum(p[i]*row[i] for i in range(3)) for row in rows] for p in ps]
    print("All 16 response tables, 3 mark settings, 2 fresh contexts")
    print("table    type         h0       h1")
    expected = {"constant":(3,3),"unbalanced":(3.5,3.5),
                "C":(3.9,3.4),"L":(3.4,3.9),"D":(3.7,3.7)}
    for t,g,x,y in zip(tables,groups,h0,h1):
        u,v = expected[g]
        equal(x,u)
        equal(y,v)
        print("".join(map(str,t)),f"    {g:10}  {x:.5f}  {y:.5f}")
    mean = average(h0,h1)
    fresh = (max(h0)+max(h1))/2
    blind = max(mean)
    equal(fresh-blind,.2)
    print(f"Deterministic: fresh {fresh:.9f}, blind {blind:.9f}, gain {fresh-blind:.9f}")
    v0,q0=best(h0)
    v1,q1=best(h1)
    vb,qb=best(mean)
    vf=(v0+v1)/2
    theta,delta = angle(q0,q1)
    equal(vf-vb,delta)
    equal((D(qb,q0)+D(qb,q1))/2,delta)
    equal(evaluate(q0,h0),v0)
    equal(evaluate(q1,h1),v1)
    equal(evaluate(qb,mean),vb)
    for q in (q0,q1,qb,[1/16]*16)+tuple([int(i==j) for j in range(16)] for i in range(16)):
        equal(vf-evaluate(q,mean),delta+D(q,qb))
    print(f"Recorded selector: fresh {vf:.12f}, blind {vb:.12f}, gain {delta:.12f}")
    print(f"Angle: {theta:.12f} radians, {degrees(theta):.8f} degrees")
    for g in ("C","L","D","unbalanced","constant"):
        weights = [sum(p for t,p in zip(groups,q) if t==g) for q in (q0,q1,qb)]
        print(f"{g:10} mass in z=0, z=1, blind: "+" ".join(f"{p:.10f}" for p in weights))
    # Can the selector use rational dyadic weights with no extra seed record?
    # Round rotation probabilities, then compare against the *optimal* blind law.
    for n in (6,7,8,9,10):
        def quantize(q):
            a = [int((1<<n)*p) for p in q]
            for i in sorted(range(16), key=lambda i:a[i]-(1<<n)*q[i])[:(1<<n)-sum(a)]:
                a[i]+=1
            return [x/(1<<n) for x in a]
        gain=(evaluate(quantize(q0),h0)+evaluate(quantize(q1),h1))/2-vb
        print(f"Selector probabilities in units of 1/{1<<n}: realised gain {gain:.10f}")
        if n>=8:
            assert gain>.005
    # Nontrivial distinction without a reversal of the leading alternative.
    for h,k in [([5,2],[6,3]),([5,2],[6,2]),([2,0],[0,2])]:
        x,a=best(h)
        y,b=best(k)
        v,r=best(average(h,k))
        eps=(x+y)/2-v
        equal(eps,angle(a,b)[1])
        print(f"{h} vs {k}: gain {eps:.10f}")
    # Independent repetitions: arbitrary joint blind distribution allowed.
    for n in (2,3):
        vb_n,q_n = best([sum(mean[i] for i in js) for js in product(range(16), repeat=n)])
        equal(vb_n,n*vb)
        equal(n*vf-vb_n,n*delta)
    print("Joint blind envelope checked directly for 2 and 3 sites.")
    signal(q0,q1)
    binary()

if __name__=="__main__":
    main()
