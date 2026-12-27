"""Note 51. Exact finite sums, including the hidden records. Standard library, Python 3.10+."""
from collections import defaultdict
from itertools import product
from math import isclose, log2
from statistics import mean

T, D, R, K, C = 12, 2, 0.9, 1, 1
BITS = (0, 1)
G = 2.5
L = (2*R-1)*G
N, MU = 20, 0.02


def exp2(x):
    return 2.0**x


def check(x, y, tol=2e-10):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x, y)


def entropy(p):
    return -sum(w*log2(w) for w in p if w > 0)


def lsum(logweights):
    top = max(logweights)
    return top + log2(sum(exp2(w-top) for w in logweights))


def f(x):
    return lsum([0, x])


def records(on, bank):
    # (instructions, full source history, receipts) and the audit of used sources
    joint, audit, receipts = (defaultdict(float) for _ in range(3))
    for w in product(BITS, repeat=3):
        for raw in product(BITS, repeat=3):
            active = (on, on, on and (w[0] ^ raw[0]))
            src = tuple(e if a or bank else None for a, e in zip(active, raw))
            use = tuple(e if a else None for a, e in zip(active, raw))
            y = tuple(v ^ (e or 0) for v, e in zip(w, use))
            # Integrate out dummy enumeration coordinates. Absent bits leave no record.
            joint[w, src, y] += 1/64
            audit[w, use, y] += 1/64
            receipts[y] += 1/64
    assert len(receipts) == 8 and set(receipts.values()) == {1/8}
    return entropy(joint.values()), audit


def fixed(d, lam=L, tmax=T):
    x = lam*(tmax-d)
    return (f(x-C)+f(-x-C))/2 - K*d - f(-C)


def zero(func, left, right):
    assert func(left) <= 1e-10 and func(right) >= -1e-10
    for _ in range(80):
        mid = (left+right)/2
        if func(mid) > 0:
            right = mid
        else:
            left = mid
    return (left+right)/2


def pay(action, z, g):
    t, a = action
    m = t*(z == 0)+(T-t)*(a == z)
    return m, g*(m-T/2) - K*t - C*a


def deterministic(d=D):
    for t in range(d):
        for a in BITS:
            yield ((t, a), (t, a))
    post = list(product(range(d, T), BITS))
    yield from product(post, repeat=2)


def evaluate(policy, g, alpha, d=D, r=R):
    score = tickets = matched = 0.
    for z, e in product(BITS, repeat=2):
        w = (1-r if e else r)/2
        t, a = policy[z ^ e]
        assert t >= d or policy[0] == policy[1]
        m, v = pay((t, a), z, g)
        matched += w*m
        score += w*v
        tickets += w*(T-K*t-C*a+alpha*m)
    return score, tickets, matched


def parts(T, d, lam, k, c):
    early = f(-c)+lsum([-k*t for t in range(d)])
    j = lsum([-k*t for t in range(d, T)])
    b = [lsum([-k*t-c+sign*lam*(T-t) for t in range(d, T)])
         for sign in (-1, 1)]
    return early, j, b


def optimum(T=T, d=D, lam=L, k=K, c=C, eta=0):
    # Solve max {V - eta*rho/2}. Order of entries is negative, positive report.
    early, j, b = parts(T, d, lam, k, c)
    bb = [b[0]+eta, b[1]-eta]
    post = [lsum([j, v]) for v in bb]
    late = mean(post)
    v = lsum([early, late])
    reached = exp2(late-v)
    x = [exp2(a-p) for a, p in zip(bb, post)]
    return v, reached*(x[1]-x[0]), reached, x


def capped(u, T=T, d=D, lam=L, k=K, c=C):
    v, rho, *_ = optimum(T, d, lam, k, c)
    if u >= rho:
        return v, 0.
    _, _, b = parts(T, d, lam, k, c)
    def dual(a):
        return optimum(T, d, lam, k, c, a)
    eta = zero(lambda a: u-dual(a)[1], 0, (b[1]-b[0])/2)
    w, response, *_ = dual(eta)
    check(response, u)
    return w+eta*u/2, eta


def direct(T, d, lam, k, c, eta):
    # Backward induction on the full decision tree, instead of grouping by final award.
    def node(t, s):
        sign = 0 if s is None else 2*s-1
        choices = [0, -c+sign*(lam*(T-t)-eta)]
        if t+1 < T:
            after = (mean(node(d, j) for j in BITS) if t+1 == d
                     else node(t+1, s))
            choices.append(after-k)
        return lsum(choices)
    return node(0, None)

def reconstruct(eta):
    # Evaluate explicit chronological gate probabilities against the hidden flag.
    v, rho, reached, _ = optimum(eta=eta)
    laws, costs, accuracy = [], 0., 0.
    for s in BITS:
        law = {}
        scores = {(t, a): -K*t+a*(-C+(2*s-1)*(L*(T-t)-eta))
                  for t, a in product(range(D, T), BITS)}
        norm = lsum(scores.values())
        for t, a in product(range(T), BITS):
            if t < D:
                law[t, a] = exp2(-K*t-C*a-v)
            else:
                law[t, a] = reached*exp2(scores[t, a]-norm)
            for z in BITS:
                w = law[t, a]*(R if z == s else 1-R)/2
                costs += w*pay((t, a), z, G)[1]
                accuracy += w*(z == a)
        laws.append(law)
        check(sum(law.values()), 1)
    for pair in laws[0]:
        if pair[0] < D:
            check(laws[0][pair], laws[1][pair])
    check(sum(a*(laws[1][t, a]-laws[0][t, a]) for t, a in laws[0]), rho)
    check(accuracy, .5+(R-.5)*rho)
    check(mean(entropy(law.values()) for law in laws)+costs, v+eta*rho/2)


def audit_tests():
    print("One workshop: H(W, source history, Y) in bits")
    h = {}
    for on in BITS:
        h[on, 0], a = records(on, False)
        h[on, 1], b = records(on, True)
        assert a == b
        print(f"matched={on}   draw on use={h[on,0]:.1f}   always drawn={h[on,1]:.1f}")
    check(h[1, 0]-h[0, 0], G)
    check(h[1, 1]-h[0, 1], 0)
    print("All receipt laws equal. All audits confined to used draws match across sources.")
    ps = list(deterministic())
    assert len(ps) == 404
    keep, respond = ((0, 0), (0, 0)), ((D, 0), (D, 1))
    print(f"Deterministic schedules {len(ps)}. Entries are V, teaching tickets at alpha=1, M.")
    for g in (G, 0.):
        winner = respond if g else keep
        rows = [evaluate(p, g, 1) for p in ps]
        assert ps[max(range(len(ps)), key=lambda i: rows[i][0])] == winner
        print(f"g={g:.1f} K={tuple(round(v,5) for v in evaluate(keep,g,1))} "
              f"R={tuple(round(v,5) for v in evaluate(respond,g,1))}")
    for d in range(1, T):
        for g, r in product((0, .5, G), (.5, .62, .9, 1.)):
            v = max(evaluate(p, g, 1, d, r)[0] for p in deterministic(d))
            check(v, max(0, (2*r-1)*g*(T-d)/2-K*d-C/2))
    print("Fixed-date hearing premium over blind random award now")
    root = zero(lambda r: fixed(D, (2*r-1)*G), .5, 1)
    print(f"r threshold at d=2: {root:.9f}")
    print(" ".join(f"d{d}={fixed(d):+.5f}" for d in range(1, T)))
    assert max(d for d in range(1, T) if fixed(d) > 0) == 5
    # If the two installations occur equally often, the trial sign and the source
    # switch flag are separate. Compare a free audit first, then charge its price.
    print("Half/half installations, fixed date, price of reading the source latch")
    print(f"No read={fixed(D,L/2):.8f} free read={(fixed(D)+fixed(D,0))/2:.8f} "
          f"read value={(fixed(D)+fixed(D,0))/2-fixed(D,L/2):.8f}")
    print("Same calculation for 1/4 production on use, needed for sign test")
    print(f"No read={fixed(D,L/4):.8f} free read={(fixed(D)+3*fixed(D,0))/4:.8f}")
    print("d=2 wait if and only if advance latch is on, max read price (1/4)")
    print(f"{fixed(D)/4-max(0,fixed(D,L/4)):.8f}")
    print("Full physical decision menu")
    print("Blind", round(f(-C)+lsum([-K*t for t in range(T)]), 9))
    v, rho, reached, x = optimum()
    print(f"V*={v:.9f} P(test)={reached:.9f} P(A=1|late,s)={x} "
          f"rho={rho:.9f} accuracy={.5+(R-.5)*rho:.9f}")
    for u in (0., .5, .875, .9, .99, 1.):
        val, eta = capped(u)
        reconstruct(eta)
        print(f"rho <= {u:.3f} V={val:.9f} loss={v-val:.9f} eta={eta:.6f}")
    u, j, b = parts(T, D, L, K, C)
    check(capped(0)[0], lsum([u, j, mean(b)]))
    for t in range(2, 13):
        for d in range(1, t):
            for lam, k, c in product((0, .35, 2), (0, 1, 3), (0, 1)):
                u, j, b = parts(t, d, lam, k, c)
                for eta in (0., (b[1]-b[0])/2):
                    check(optimum(t,d,lam,k,c,eta)[0], direct(t,d,lam,k,c,eta))
    print("Loss/T for rho=0 as horizon grows, fixed d=2, lambda=2")
    for k in (0, .5, 1, 2, 3):
        vals = []
        for t in (12, 60, 300, 1500):
            u, j, b = parts(t, D, L, k, C)
            vals.append((optimum(t,k=k)[0]-lsum([u,j,mean(b)]))/t)
        check(vals[-1], min(k,L)/2, .01)
        print(f"k={k:3.1f} " + " ".join(f"{v:.6f}" for v in vals))

def source_extension():
    print("Source audit before the trial. Installation probability p=1/4")
    p = .25
    v, _, reach, _ = optimum(lam=p*L)
    reveal = p*optimum()[0]+(1-p)*optimum(lam=0)[0]
    print(f"Flexible timing: hidden {v:.9f} reach {reach:.9f} "
          f"known {reveal:.9f} price {reveal-v:.9f}")
    # Fixed timing runs a separate blind test now vs a mandatory hearing at d.
    opt_wait = max(0, fixed(D, p*L))
    opt_read = p*max(0, fixed(D))+(1-p)*max(0, fixed(D, 0))
    check(opt_wait, 0)
    assert opt_read > 1 and reveal-v > 1
    for h in (1, 2):
        delta = reveal-v-h
        print(f"h={h} net if committed to audit {delta:+.8f}, "
              f"optimal recorded P(audit)={exp2(delta-f(delta)):.8f}")


def motives():
    # Predictions fixed before comparisons. First three scores concern one consequence each.
    picks = []
    for crop, office, veto, better in product(BITS, repeat=4):
        for flip in BITS:
            scores = []
            for key in BITS:
                a = key ^ flip
                employed = [head or a == office for head in BITS]
                controls = [head and a == veto for head in BITS]
                assert all(not u or e for u,e in zip(controls, employed))
                scores.append([int(a == crop), mean(employed), mean(controls),
                               G*T*(a == better)-C*a])
            assert all(x != y for x,y in zip(*scores))
            pick = [int(y > x) ^ flip for x,y in zip(*scores)]
            assert pick == [crop, office, veto, better]
            picks.append(pick)
    print("Predicted physical winners after decoding swapped actuator keys")
    for i in range(4):
        diff = [sum(p[i] != p[j] for p in picks) for j in range(4)]
        assert diff == [16*(i != j) for j in range(4)]
        print(diff)


def stationary(alpha, n=N, mu=MU):
    w0, w1 = T+6*alpha, T+10*alpha-2.5
    for p in deterministic():
        assert evaluate(p, G, alpha)[1] <= max(w0,w1)+1e-10
    up, down = [], []
    for i in range(n+1):
        x = i/n
        up.append((1-x)*((1-mu)*x*w1/(2*T)+mu/2))
        down.append(x*((1-mu)*(1-x)*w0/(2*T)+mu/2))
    assert all(a+b <= 1 for a,b in zip(up,down))
    assert all(a+b < 1 for a,b in zip(up,down[1:]))
    w = [1.]
    for a,b in zip(up,down[1:]):
        w.append(w[-1]*a/b)
    w = [x/sum(w) for x in w]
    step = [0.]*(n+1)
    for i, x in enumerate(w):
        step[i] += x*(1-up[i]-down[i])
        if i < n:
            step[i+1] += up[i]*x
        if i:
            step[i-1] += down[i]*x
    for a,b in zip(step,w):
        check(a, b)
    return sum(i*x/n for i,x in enumerate(w)), w


def filter_test():
    print(f"Learning by tickets: N={N}, innovation={MU}")
    print("alpha     mean R     mean hearings    extra bits per bank (on use, always drawn)")
    prior = -1
    for alpha in (0., .25, .50, .625, .75, 1.):
        share, w = stationary(alpha)
        assert share > prior
        prior = share
        if alpha == .625:
            check(share, .5)
        print(f"{alpha:.3f}     {share:.7f}     {share*N:9.6f}      "
              f"{7.5*share:+.7f}  {-2.5*share:+.7f}")
    print("Per-bank stationary gains exclude only within-installation common terms.")


def allocation_tests():
    print("Work response and reversible annual assignment")
    def capped_work(t,k,cap):
        # A multiplier on the work response changes lambda, not the transfer fee.
        def response(lam):
            v, _, reach, p = optimum(t,lam=lam,k=k)
            _,_,b = parts(t,D,lam,k,C)
            work = []
            for i, sign in enumerate((-1,1)):
                frac = sum((1-j/t)*exp2(-k*j-C+sign*lam*(t-j)-b[i])
                           for j in range(D,t))
                work.append(reach*p[i]*frac)
            return v, work[1]-work[0]
        v, b = response(L)
        if b <= cap:
            return v
        l = zero(lambda x: response(x)[1]-cap,0.,L)
        value, achieved = response(l)
        check(achieved,cap)
        return value+(L-l)*cap*t/2
    schedules = list(deterministic())
    for policy in schedules:
        (t0, a0), (t1, a1) = policy
        b = (a1*(T-t1)-a0*(T-t0))/T
        rho = a1-a0
        v = evaluate(policy,G,1)[0]
        check(v, (L*T*b - K*(t0+t1) - C*(a0+a1))/2)
        assert v <= T*(L-min(K,L)*(1-rho))/2 + 1e-9
        check(sum((R if e == 0 else 1-R)/2*(policy[z^e][1] == z)
                  for z,e in product(BITS,repeat=2)), .5+(R-.5)*rho)
    for k in (0., 1., 3.):
        for cap in (0., .5, 1.):
            # Check the true finite constrained optimum between bounds.
            # Only the limiting loss/T is specified by the rate theorem.
            for t in (12, 200, 1200):
                v = optimum(t,k=k)[0]
                witness = cap*(L*(t-D)-C)/2-k*D
                upper = L*t*cap/2+log2(2*t)
                actual = capped_work(t,k,cap)
                assert witness-1e-8 <= actual <= min(v,upper)+1e-8
                if t == T and k == K:
                    print(f"b<={cap:.1f} optimum={actual:.9f} loss={v-actual:.9f}")
                if t == 1200:
                    check((v-actual)/t,L*(1-cap)/2,.02)
                    check((v-upper)/t,L*(1-cap)/2,.02)
                    check((v-witness)/t,L*(1-cap)/2,.02)
    pick = 2**L/(1+2**L)
    best = entropy([pick,1-pick])+L*(pick-.5)
    check(best, (f(L)+f(-L))/2)
    for p,q in product(range(101), repeat=2):
        p,q = p/100,q/100
        rate = (entropy([p,1-p])+entropy([q,1-q])+L*(p-q))/2
        assert rate <= best+1e-10
    print(f"b*={2*pick-1:.7f} best={best:.9f} blind=1 obedient={L/2}")


def boundary_tests():
    def evaluate_law(p0,p1):
        check(sum(p0),1)
        check(sum(p1),1)
        delta = [b-a for a,b in zip(p0,p1)]
        tv = sum(abs(v) for v in delta)/2
        best = max(sum(a*y for a,y in zip(rule,delta))
                   for rule in product(BITS,repeat=len(p0)))
        check(best,tv)
        return tv
    print("Outside check, one erased report in four")
    q = .25
    p = [[(1-q)*a,(1-q)*(1-a),q*a,q*(1-a)] for a in (R,1-R)]
    base = evaluate_law(*[[a,b,c+d] for a,b,c,d in p])
    both = evaluate_law(*p)
    check(G*(both-base)/2,.25)
    print(f"D_X={base:.6f} D_XY={both:.6f} premium={G*(both-base)/2:.6f}")
    # All pairs of laws on 4 cells with probabilities in multiples of 1/4.
    laws = [[j/4 for j in row] for row in product(range(5),repeat=4) if sum(row)==4]
    for a,b in product(laws, repeat=2):
        both = evaluate_law(a,b)
        coarse = evaluate_law(*[[sum(v[:2]),sum(v[2:])] for v in (a,b)])
        split = any((a[j]-b[j])*(a[j+1]-b[j+1]) < 0 for j in (0,2))
        assert (both > coarse) == split and both >= coarse
    print(f"Checked all {len(laws)**2} ordered evidence-law pairs on the grid.")


if __name__ == "__main__":
    audit_tests()
    source_extension()
    allocation_tests()
    motives()
    filter_test()
    boundary_tests()
    print("All checks passed.")
