"""Note 53. Finite exact checks of control, delivery and information bounds."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, log2, sqrt, isclose


def entropy(law):
    return -sum(float(p)*log2(p) for p in law if p)


def overlap(rows, targets):
    # Construct row-conditional switches using only the current command.
    n = sum(rows.values())
    assert n > 0 and sum(targets) == 1
    output = defaultdict(F)
    delivered = [F(0)]*len(targets)
    price = F(0)
    left = F(0)
    for x,u in rows.items():
        assert u > 0
        right = left + u
        c = F(0)
        used = F(0)
        parts = []
        for y,p in enumerate(targets):
            w = max(0, min(right,c+n*p)-max(left,c))
            if w:
                output[x,y] = w
                delivered[y] += w
                parts.append(w/u)
                used += w
            c += n*p
        assert used == u
        assert len(parts) <= 2
        price += u*(len(parts)==2)
        left = right
    assert delivered == [n*p for p in targets]
    return output, price


def law(x):
    return (1-x, x)


def test_tree(first,second):
    # Each command gives a pair of target and private probabilities of one.
    # Cache once per public history. No term depends on a future request.
    table = {}
    for u,(p,q) in enumerate(first):
        initial = {(x,):r for x,r in enumerate(law(q)) if r}
        first_joint,cost = overlap(initial,law(p))
        for y in range(2):
            for v,(p2,q2) in enumerate(second[y]):
                rows = {x+(s,):w*r for (x,b),w in first_joint.items() if b==y
                        for s,r in enumerate(law(q2)) if r}
                if rows:
                    nxt,delta = overlap(rows,law(p2))
                    table[u,y,v] = (sum(nxt.values()),delta)
                else:
                    table[u,y,v] = (F(0),F(0))
        table[u] = cost
    def margin(cmd):
        return entropy(law(cmd[0]))-entropy(law(cmd[1]))
    v1 = max(map(margin,first))
    v2 = max(margin(z)+sum(float(p)*max(map(margin,second[y]))
                            for y,p in enumerate(law(z[0]))) for z in first)
    observations = []
    for u,l,r in product(range(2),repeat=3):
        price = table[u]
        value = margin(first[u])
        for y,v in enumerate((l,r)):
            mass,calls = table[u,y,v]
            assert mass == law(first[u][0])[y]
            price += calls
            value += float(mass)*margin(second[y][v])
        assert price+1e-10 >= max(0.,margin(first[u]),value)
        observations.append(value)
    assert isclose(v2,max(observations),abs_tol=1e-10)
    return max(0.,v1,v2)


def controlled_tests():
    choices = [F(0),F(1,4),F(1,3),F(1,2),F(2,3),F(1)]
    pairs = list(product(choices,repeat=2))
    import random
    gen = random.Random(53)
    for _ in range(256):
        a,b,c,d,e,f = gen.choices(pairs,k=6)
        test_tree((a,b),((c,d),(e,f)))
    print("256 controlled tables x 8 deterministic policies = 2048 policies.")
    print("Exact row and output laws verified. Both deadlines tested.")


def breeder():
    print("n   fixed outside calls/copy   adaptive worst/copy")
    for n in (1,2,4,10,100,1000):
        x = sum(F(comb(n,k)*max(0,2*k-n),2**n*n) for k in range(n+1))
        assert float(x) <= 1/(2*sqrt(n))+1e-10
        if n<=4:
            words = list(product((0,1),repeat=n))
            def cost(classes,order):
                return max(0,2*sum(a==b for a,b in zip(classes,order))-n)
            for order in words:
                assert F(sum(cost(c,order) for c in words),n*len(words)) == x
            for c in words:
                assert cost(c,c) == max(cost(c,req) for req in words) == n
        print(f"{n:4}      {float(x):.8f}                 1")
    # Exact output words under all request mappings across two specimens.
    n=2
    words=list(product(range(2),repeat=n))
    for rule in product(words,repeat=len(words)):
        total=F(0)
        for c,req in zip(words,rule):
            k=sum(a==b for a,b in zip(c,req))
            outcomes=defaultdict(F)
            m=max(n,2*k)
            for draws in product(range(2),repeat=m):
                outcomes[draws[:2*k]] += F(1,2**m)
            assert len(outcomes)==2**(2*k) and set(outcomes.values())=={F(1,2**(2*k))}
            total += sum(outcomes.values())/len(words)
        assert total == 1
    print("All 256 joint adaptive request rules on two specimens verified.")


if __name__=="__main__":
    controlled_tests()
    breeder()
    print("All checks passed.")
