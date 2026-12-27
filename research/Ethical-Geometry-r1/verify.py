"""Finite checks for Study 17. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import log2
from random import Random


def entropy(ps):
    return -sum(p*log2(p) for p in ps if p)


def trees():
    """Binary two-stage decisions. Include menus that cannot condition freely."""
    rates = (0, .25, .5, 1)
    plans = list(product(rates, repeat=3))
    rng = Random(17)
    checks = positive = 0
    for _ in range(400):
        menu = rng.sample(plans, rng.randint(1, 10))
        choices = [set(row[0] for row in menu),
                   set(a for p, a, b in menu if p < 1),
                   set(b for p, a, b in menu if p > 0)]
        def node(q, u, v):
            return entropy([q, 1-q])+(1-q)*u+q*v

        u, v = [max((node(a, 0, 0) for a in c), default=0) for c in choices[1:]]
        root = max(node(p, u, v) for p in choices[0])
        losses = []
        for p, a, b in menu:
            law = [(1-p)*(1-a), (1-p)*a, p*(1-b), p*b]
            terms = [root-node(p, u, v), (1-p)*(u-node(a, 0, 0)), p*(v-node(b, 0, 0))]
            assert min(terms) >= -1e-10
            assert abs(root-entropy(law)-sum(terms)) < 1e-10
            r = 2**v/(2**u+2**v)
            def div(q):
                return sum(x*log2(x/t) for x, t in ((q, r), (1-q, 1-r)) if x)
            assert abs(div(p)-min(map(div, choices[0]))-terms[0]) < 1e-10
            losses.append(sum(terms))
            checks += 1
        positive += min(losses) > 1e-10
    assert positive > 0
    print(f"Trees: {checks} joint laws in 400 menus, {positive} unattainable local ceilings.")


def conflicts():
    """Every nonempty downward-closed family on four demands."""
    ground = range(16)
    families = []
    for mask in range(1, 1 << 16, 2):
        feasible = {i for i in ground if mask >> i & 1}
        if any(i & (i-1) not in feasible or any((i & ~(1 << j)) not in feasible
               for j in range(4)) for i in feasible):
            continue
        edges = {i for i in ground if i not in feasible and
                 all(i & ~(1 << j) in feasible for j in range(4) if i >> j & 1)}
        losses = [s for s in ground if all(s & e for e in edges)]
        for weights in product(range(3), repeat=4):
            def worth(i):
                return sum(w for j, w in enumerate(weights) if (i >> j) & 1)
            assert min(map(worth, losses)) == sum(weights)-max(map(worth, feasible))
        test = [max((i & t).bit_count() for i in feasible) for t in ground]
        families.append((feasible, edges, test))
    assert len(families) == 167
    for (a, edges, sa), (b, _, sb) in product(families, repeat=2):
        witness = min((t.bit_count() for t in ground if sa[t] < sb[t]), default=5)
        size = min((t.bit_count() for t in edges & b), default=5)
        assert witness == size and (witness == 5) == (b <= a)
    print(f"Conflicts: {len(families)*81} prices, {len(families)**2} ordered comparisons."
          " All smallest separating bundles agree.")


def workshop():
    """Compare optional fixed controls, including arbitrary assignments of the
    four equiprobable runs. Costs in whole trials per audit or protected run."""
    def enumerate_run(c, r, bind, check, spare, survives):
        # tuple of probability of serving L and whole production
        outcomes = {(F(1, 2), F(14))}
        if not bind:
            return outcomes
        audits = [F(i, 4) for i in range(5)] if check else [F(0)]
        for protect in range(1+spare):
            for v0, v1 in product(audits, repeat=2):
                correct = audit = 0
                for local in (0, 1):
                    if survives or protect:
                        # Optimise the relay's private payoff. Break ties for truth.
                        message = max((0, 1), key=lambda m:
                            ((m == 0)-4*(m != local)*(v0, v1)[m], m == local))
                    else:
                        # Without the input, v0,v1 affect the preferred constant.
                        message = max((0, 1), key=lambda m: (m == 0)-2*(v0, v1)[m])
                    correct += message == local
                    audit += (v0, v1)[message]
                outcomes.add((F(correct, 2), 13-c*audit/2-r*protect))
        # For the same chance of serving L, only the highest output can improve it.
        return {(p, max(h for z, h in outcomes if z == p)) for p, _ in outcomes}

    tests = 0
    for c, r in product((0, 4, 8, 16, 24, 32), (0, 2, 4, 8, 14, 18)):
        for flags in product(range(2), repeat=3):
            rows = [enumerate_run(c, r, *flags, live) for live in (1, 1, 0, 0)]
            best = max([F(9)]+[sum(v for _, v in law)/4 for law in product(*rows)
                              if 8*sum(p for p, _ in law) >= 7*4])
            formula = max(F(9), F(53, 4)-F(3*c, 32)-F(r, 4)) if all(flags) else 9
            assert best == formula
            if (c, r) == (8, 4):
                assert best == (F(23, 2) if all(flags) else 9)
            tests += 1
    print(f"Joint workshop: {tests} price/package cases, best 9 for every proper subset"
          " and 11.5 for all three at c=8, r=4.")


def binary():
    # For binary readings subtract the common k0, leaving x=k1-k0 in [-b,b].
    points = [(F(i, 2), F(h)) for i in range(3) for h in (1, 2)]
    def value(row, x):
        return min(h+p*x for p, h in row)

    def opt(rows, x):
        return max(value(row, x) for row in rows)

    def direct(a, b, lim):
        grid = {-lim, lim}
        for (p, h), (q, g) in combinations(points, 2):
            if p != q and abs(t := (g-h)/(p-q)) <= lim:
                grid.add(t)
        return max(opt(a, x)-opt(b, x) for x in grid)

    def interpolate(menu, x):
        for (p, h), (q, g) in combinations(menu, 2):
            if min(p, q) < x < max(p, q):
                yield h+(x-p)*(g-h)/(q-p)

    def cost(r, t, lim):
        # Vertices in the product of two simplices cut by one equality.
        c = [h-g+lim*abs(p-q) for (p, h), (q, g) in product(r, t)]
        c.extend(h-g for p, h in r for g in interpolate(t, p))
        c.extend(h-g for q, g in t for h in interpolate(r, q))
        return min(c)

    rng = Random(16)
    for i in range(300):
        def rows():
            return [rng.sample(points, rng.randint(1, 3)) for _ in range(rng.randint(1, 3))]
        a, b, lim = rows(), rows(), F(i % 8, 2)
        bound = max(cost(row, t, lim) for row in a for t in product(*b))
        assert bound == direct(a, b, lim)
    for lim in range(5):
        grid = [F(i, 4) for i in range(4*lim+1)]
        leads = [1+(x+y)/2-max(x, y) for x, y in product(grid, repeat=2)]
        assert max(leads) == 1 and -min(leads) == F(lim, 2)-1
    print("Continuations: 300 binary guarantee games versus independent breakpoint search,"
          " plus five ceiling tests including the two-bit tie.")


if __name__ == "__main__":
    trees()
    conflicts()
    workshop()
    binary()
