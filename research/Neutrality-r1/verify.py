"""Equal-chance placement checks. Standard Python 3.10 or later."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import fsum, isclose, log2, prod, sqrt


def close(x, y):
    if not isclose(x, y, rel_tol=1e-11, abs_tol=1e-11):
        raise ArithmeticError((x, y))


def entropy(dist):
    return fsum(-p*log2(p) for p in dist if p)


def refine(p, event, m):
    return [w/k for i, w in enumerate(p)
            for k in [m if i in event else 1] for _ in range(k)]


def examples():
    p = [F(1, 2), F(1, 4), F(1, 4)]
    for event, collision, root_count in [({0}, 4, 4), ({1, 2}, 3.2, 4.5)]:
        q = refine(p, event, 2)
        close(entropy(q), 2)
        close(1/sum(x*x for x in q), collision)
        close(fsum(map(sqrt, q))**2, root_count)
        print("placement", sorted(event), "L=4, collision count", collision,
              "square-root count", root_count)
    # Both conditional allocations give the exact same multiset of complete paths.
    a = [[F(1, 2), F(1, 4), F(1, 4)]]*2
    b = [[F(1, 2)]*2, [F(1, 4)]*4]
    def leaves(groups):
        return sorted(v/2 for group in groups for v in group)
    assert leaves(a) == leaves(b)
    close(entropy(leaves(a)), 2.5)
    print("Dependability example, minimum conditional bits:",
          min(map(entropy, a)), min(map(entropy, b)), "joint bits", entropy(leaves(a)))


def placements(nums):
    """Compress equal descendants of each base history by their multiplicity."""
    n = sum(nums)
    m = prod(a**a for a in nums)
    # Each row is a tuple of copies, retained index, exact mass before fresh draws.
    rows = [(xs, j, F(prod(nums[i] for i in xs), n**(n+1)))
            for xs in product(range(len(nums)), repeat=n) for j in range(n)]
    assert sum(w for _, _, w in rows) == 1
    slots = [(t, i) for t in range(n) for i, a in enumerate(nums) if a > 1]
    initial = [prod(nums[i] for i in xs) for xs, _, _ in rows]
    sizes = initial[:]
    target_h = (n+1)*log2(n)

    def verify_step():
        # Each base mass w is now spread over k equal elementary histories.
        close(fsum(w * (log2(k) - log2(w)) for k, (_, _, w) in zip(sizes, rows)), target_h)

    assert all(w/k == F(1, n**(n+1)) for k, (_, _, w) in zip(sizes, rows))
    verify_step()
    for t, i in slots:
        a = nums[i]
        old_mass, new_mass = F(0), F(0)
        for idx, (xs, j, w) in enumerate(rows):
            if xs[t] == i:
                old_mass += w
                assert sizes[idx] % a == 0
                sizes[idx] //= a
            if (j-t) % n < a:
                new_mass += w
                sizes[idx] *= a
        assert old_mass == new_mass == F(a, n)
        verify_step()
    assert set(sizes) == {m}
    close(n*entropy([F(a, n) for a in nums])+log2(n*m), target_h)
    print(f"{nums}  base records {len(rows)}, moves {len(slots)}, "
          f"uniform outcomes {n**(n+1)}, independent background {n*m}")
    if nums == (2, 1):
        print("  initial multiplicities:", sorted(Counter(initial).items()))
        print("  final multiplicities:", sorted(Counter(sizes).items()))


def partitions(n, ceiling):
    if n == 0:
        yield ()
    for a in range(min(ceiling, n), 0, -1):
        for tail in partitions(n-a, a):
            yield (a,) + tail


def compare():
    cases = 0
    for n in range(2, 23):
        vals = [(prod(a**a for a in nums), entropy([F(a, n) for a in nums]))
                for nums in partitions(n, n)]
        vals.sort()
        for (u, h), (v, k) in zip(vals, vals[1:]):
            if u == v:
                close(h, k)
            else:
                assert h > k
        cases += len(vals)
    print(f"Integer-product ordering checked on {cases} probability partitions (N=2..22)")


if __name__ == "__main__":
    examples()
    for case in ((2, 1), (3, 1), (2, 1, 1), (3, 2), (3, 2, 1), (2, 2, 2), (4, 3)):
        placements(case)
    compare()
    print("All checks passed")
