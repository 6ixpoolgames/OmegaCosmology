"""Exact small calculations and independent numerical checks for Study 18."""
from fractions import Fraction as F
from itertools import product
from math import exp, log2


def tables():
    # Send indicators in (ready,idle), (idle,ready) and the two at (ready,ready).
    p = F(1, 3)
    best = {}
    for a, b, c, d in product(range(2), repeat=4):
        give_way = (a > c or b > d)
        gross = p*(1-p)*36*(a+b)+p*p*(72*(c+d == 1)-36*(c+d))
        best[give_way] = max(best.get(give_way, -1000), gross)
    assert best == {False: 12, True: 20}
    # All deterministic binary encoders and one-way responses. The first
    # station can send a load when ready. The second sees the mark before acting.
    paid = {}
    for idle_msg, ready_msg, first, quiet, marked in product(range(2), repeat=5):
        send = [quiet, marked]
        give_way = send[idle_msg] > send[ready_msg]
        gross = F(0)
        for x, y in product(range(2), repeat=2):
            msg = [idle_msg, ready_msg][x]
            n = x*first + y*send[msg]
            gross += p**(x+y)*(1-p)**(2-x-y)*(72*(n == 1)-36*n-msg)
        paid[give_way] = max(paid.get(give_way, -1000), gross-14)
    assert paid == {False: -2, True: F(17, 3)}
    assert 2/(paid[True]-paid[False]) == F(6, 23)
    assert 7/(paid[True]-paid[False]) == F(21, 23)
    print("16 load tables, 32 one-way mechanisms: best net -2 and 17/3.")


def incentives():
    p = F(1, 3)
    # A complete first rule maps idle to a message and readiness to message/load.
    # The second rule chooses a load on silence/mark if ready.
    def pay(first, second):
        out = [F(0), F(0)]
        for x, y in product(range(2), repeat=2):
            msg = first[x]
            a, b = x*first[2], y*second[msg]
            w = p**(x+y)*(1-p)**(2-x-y)
            out[0] += w*(72*a*(1-b)-36*a-msg-7)
            out[1] += w*(72*b*(1-a)-36*b-7)
        return out
    first, second = (0, 1, 1), (1, 0)
    a, b = pay(first, second)
    assert (a, b) == (F(14, 3), 1)
    assert all(pay(rule, second)[0] < a for rule in product(range(2), repeat=3) if rule != first)
    assert all(pay(first, rule)[1] < b for rule in product(range(2), repeat=2) if rule != second)
    assert a+F(2, 3) == F(16, 3) and b-F(2, 3) == F(1, 3)
    assert all(pay(rule, (1, 1))[0] <= pay((0, 0, 1), (1, 1))[0]
               for rule in product(range(2), repeat=3))
    assert all(pay((0, 0, 1), r)[1] <= pay((0, 0, 1), (1, 1))[1]
               for r in product(range(2), repeat=2))
    for n in range(550, 831):
        capacity = F(n, 10)
        solo = p*(capacity-36)-7
        pair = (1-(1-p)**2)*(capacity-36)-p-14
        assert (solo > 0) == (capacity > 57)
        assert (pair > 0) == (capacity > F(309, 5))
        assert (pair > solo) == (capacity > 69)
        assert (solo-7 > 0) == (capacity > 78)
    print("Strict signalling replies and silent equilibrium verified. 281 batch sizes checked.")
    rules_a = list(product(range(2), repeat=3))
    rules_b = list(product(range(2), repeat=2))
    def replies(rules, score):
        best = max(map(score, rules))
        return [rule for rule in rules if score(rule) == best]
    def revise(b):
        aa = replies(rules_a, lambda r: pay(r, b)[0])
        assert len(aa) == 1
        bb = replies(rules_b, lambda r: pay(aa[0], r)[1])
        return [(aa[0], b2) for b2 in bb]
    transition = {b: revise(b) for b in rules_b}
    for start in product(rules_a, rules_b):
        law = {start: F(1)}
        for n in range(1, 12):
            nxt = {}
            for (_, b), mass in law.items():
                for pair in transition[b]:
                    nxt[pair] = nxt.get(pair, 0)+mass/len(transition[b])
            law = nxt
            assert 1-law.get((first, second), 0) == (0 if start[1] == second else F(1, 2**(n-1)))
            if n == 6 and start[1] != second:
                left = sum(m*pay(a, b)[0] for (a, b), m in law.items())+F(2, 3)-5
                right = sum(m*pay(a, b)[1] for (a, b), m in law.items())-F(2, 3)
                assert (left, right) == (F(3, 32), F(5, 24))
    print("Selection: all 32 starting pairs and eleven exact best-response updates verified.")


def stock():
    law = {-14: F(4, 9), 21: F(1, 3), 22: F(2, 9)}
    assert sum(z*v for z, v in law.items()) == F(17, 3)
    # Rigorous rational upper bound: expand through fifth order and bound
    # all remaining absolute terms by |x|^6/(720*(1-|x|)) for |x|<1.
    def upper(x):
        assert abs(x) < 1
        term, s = F(1), F(1)
        for k in range(1, 6):
            term *= x/k
            s += term
        return s+abs(x)**6/(720*(1-abs(x)))
    m = sum(pa*pb*upper(F(11-a-b, 2000)) for a, pa in law.items() for b, pb in law.items())
    assert m < F(999911, 1000000)
    assert 5.5*(1-exp(-3)) > 5.22
    print(f"Stock: rational exponential bound {float(m):.10f} < 1; rate floor {5.5*(1-exp(-3)):.8f}.")


def renyi():
    def h(probs, a):
        if a == 1:
            return -sum(p*log2(p) for p in probs)
        return log2(sum(p**a for p in probs))/(1-a)
    p = [.9, .1]
    print("Effective counts (orders 0, 1/2, 1, 2, infinity):",
          [round(2**h(p, a), 4) for a in (0, .5, 1, 2)] + [round(1/max(p), 4)])
    # Direct enumeration of prefixes. A first 1 opens two trials per 1.
    # A first 0 closes the line without production.
    cases = 0
    for t in range(1, 10):
        words = list(product((0, 1), repeat=t))
        weights = [(1/3)**sum(x)*(2/3)**(t-sum(x)) for x in words]
        sizes = [2*sum(x) if x[0] else 0 for x in words]
        for a in (.5, 1, 1.5, 2, 5):
            if a == 1:
                delta = sum(p*w for p, w in zip(weights, sizes))
            else:
                full = sum(2**w*(p/2**w)**a for p, w in zip(weights, sizes))
                delta = log2(full)/(1-a)-h(weights, a)
                u = (1/3)**a / ((1/3)**a+(2/3)**a)
                formula = log2(1-u+u*2**(2*(1-a))*(1-u+u*2**(2*(1-a)))**(t-1))/(1-a)
                assert abs(formula-delta) < 1e-10
                if a > 1:
                    assert delta < -log2(1-u)/(a-1)+1e-10
            if t <= 5:
                actual = [p/2**w for p, w in zip(weights, sizes) for _ in range(2**w)]
                assert abs(h(actual, a)-h(weights, a)-delta) < 1e-10
            cases += 1
    print(f"Conditional entropy: {cases} small-law cases, including direct whole-record checks.")


if __name__ == "__main__":
    tables()
    incentives()
    stock()
    renyi()
