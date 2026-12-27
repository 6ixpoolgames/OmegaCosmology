"""Finite checks for the local-to-whole proofs. Python 3, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import fsum, log2, isclose

def H(p):
    return -fsum(x * log2(x) for x in p if x > 0)

def W2(p):
    return -log2(fsum(x*x for x in p))

def close(x, y, tol=2e-12):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x,y)

def bisect(f, left, right, goal):
    assert f(left) <= goal <= f(right)
    for _ in range(70):
        u = (left + right) / 2
        if f(u) < goal:
            left = u
        else:
            right = u
    return (left + right) / 2

def signs():
    a, b = .55, .45
    def P(t):
        return a*a+t, a*b-t, a*b-t, b*b+t
    base = P(0)
    def shared(t):
        return H(base) - H(P(t))
    low = -.0025
    high = bisect(shared, 0, .02, shared(low))
    close(shared(low), shared(high), 2e-15)
    print("Same binary marginals (0.55, 0.45) and matched information")
    print("     t               I bits           delta H          delta W2")
    for t in (low, 0, high):
        table = P(t)
        close(table[0]+table[1], a)
        close(table[0]+table[2], a)
        delta = W2(table)-W2(base)
        print(f"{t:+.12f}   {shared(t):.12f}   {H(table)-H(base):+.12f}   {delta:+.12f}")
        if t:
            assert shared(t)>0 and delta*t<0
    # Worst and best posterior chances of the first column, given a row.
    def extremes(t):
        p = P(t)
        prob = (p[0]/a,p[2]/b)
        return min(prob), max(prob)
    lneg,hneg = extremes(low)
    lpos,hpos = extremes(high)
    assert hneg>.555>hpos and 1-lpos>.455>1-lneg
    print(f"First-column posteriors, negative ({lneg:.8f}, {hneg:.8f}), positive ({lpos:.8f}, {hpos:.8f}).")
    for k in range(2, 26):
        a = F(1,2)+F(1,2**k)
        b = 1-a
        for t in (-(a-b)**2/4, (a-b)**2/4):
            change = sum(x*x for x in P(t)) - sum(x*x for x in P(0))
            assert change == 2*t*(a-b)**2+4*t*t and change*t>0
    print("Exact collision sign split for 24 shrinking biases on both sides.")

def ladder():
    cases = 0
    for indices in ((0,1), (0,4,7), (0,0,9,12), (0,1,5,17,24)):
        K = max(indices)
        for extra in (0,1,6):
            levels = Counter(i+t+j for i in indices for t in range(K+extra+3)
                             for c in range(2) for j in ([0, extra] if extra else [0]))
            assert min(levels.values()) >= 2
            assert sorted(levels)==list(range(2*K+2*extra+3))
            r = F(99,100)
            for k in range(max(levels)-1):
                assert r**k * r**(k+2) == (r**(k+1))**2
                assert levels[k+1] >= 2
            g = [F(7), F(10)]
            while len(g)<len(levels):
                g.append(2*g[-1]-g[-2])
            assert all(v == 7+3*k for k,v in enumerate(g))
            background = [r**(t+j) for t in range(K+extra+3) for _ in range(2)
                          for j in ([0, extra] if extra else [0])]
            shifts = [t+j for t in range(K+extra+3) for _ in range(2)
                      for j in ([0,extra] if extra else [0])]
            for i in indices:
                assert sum(w*(g[i+t]-g[t]) for w,t in zip(background,shifts)) == 3*i*sum(background)
            cases += 1
    print(f"Exact arithmetic on {cases} product ladders. Multiplicities, ratios, slopes and pullbacks agree.")

def path():
    tested = 0
    for p, q in [((.7,.15,.15),(.49,.49,.02)),
                 ((.99,.005,.005),(.8,.15,.05)),
                 ((.8,.1,.06,.04),(.56,.22,.17,.05))]:
        p,q = sorted((p,q), key=H)
        for i in range(1,100):
            t = i/100
            z = [(1-t)*x+t*y for x,y in zip(p,q)]
            def X(u):
                return [(1-u)*x+u*(j==0) for j,x in enumerate(z)]
            m=(1-t)*H(p)+t*H(q)
            u=bisect(lambda b:-H(X(b)),0,1,-m)
            close(H(X(u)),m)
            assert min(X(u)) > 0
            tested+=1
    print(f"Entropy interpolation checked at {tested} positive interior points.")

def cyclic():
    tested=0
    for M in range(2,21,2):
        for twice_x in range(1,2*M):
            x=F(twice_x,2)
            for k in range(M+1):
                if k==x:
                    continue
                counts=Counter()
                for j in range(M):
                    counts.update((j+s)%M for s in range(k))
                    if j+k>M:
                        assert ((M-k)>(M-x)) == (k<x)
                assert all(counts[i]==k for i in range(M))
                tested+=1
    print(f"Cyclic averaging and complement direction checked on {tested} position-length pairs.")

def support():
    p,q = (.98,.01,.01),(.5,.5,0)
    def score(p):
        return log2(sum(x>0 for x in p))+.1*H(p)
    assert H(p)<H(q) and score(p)>score(q)
    print(f"Support example H {H(p):.8f} < {H(q):.8f}, rival {score(p):.8f} > {score(q):.8f}.")

def readers():
    # Three binary node bits in a depth-two tree, followed by one dummy.
    # Enumerate all joint laws directly. Compute I via the marginals.
    tests=0
    for probs in ((.3,.2,.9,.5),(.91,.7,.6,.5),(.3,1,0,.5),(0,0,.1,.5)):
        n=len(probs)
        for size in range(n+1):
            for group in combinations(range(n),size):
                joint, px, py = defaultdict(float),defaultdict(float),defaultdict(float)
                for bits in product((0,1), repeat=n):
                    p = 1.0
                    for bit, q in zip(bits,probs):
                        p *= q if bit else 1-q
                    if not p:
                        continue
                    x = (bits[0],bits[1+bits[0]])
                    for phase in range(n):
                        report = (phase,tuple(bits[(j+phase)%n] for j in group))
                        joint[x,report] += p/n
                        px[x] += p/n
                        py[report] += p/n
                info = H(px.values())+H(py.values())-H(joint.values())
                close(info, H(px.values())*size/n)
                tests+=1
    print(f"Direct enumeration of {tests} coalition comparisons, including dormant nodes and a certain record.")

if __name__ == "__main__":
    signs()
    ladder()
    path()
    cyclic()
    support()
    readers()
