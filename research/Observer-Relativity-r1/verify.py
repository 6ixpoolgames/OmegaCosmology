"""Research note 12. Exact finite examples. Requires Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm, log2, prod


def compositions(n, d):
    for cut in combinations(range(1, n), d-1):
        ends = (0,) + cut + (n,)
        yield tuple(y-x for x,y in zip(ends,ends[1:]))


def power(counts):
    # 2^(N H) for the probabilities c_i/N. All comparisons stay rational.
    n = sum(counts)
    return F(n**n, prod(k**k for k in counts if k))


def collision(counts):
    return F(sum(counts)**2, sum(c*c for c in counts))


def split(counts, live, m):
    # Total denominator mN. When dormant, retain a single null outcome.
    return tuple(u for c,on in zip(counts,live)
                 for u in ((c,)*m if on else (c*m,)))


def check_refinement(counts, live):
    n = sum(counts)
    groups = [tuple(c for c,on in zip(counts,live) if on==g) for g in (0,1)]
    totals = tuple(map(sum, groups))
    # A common uniform ticket suffices for the two conditional laws.
    length = lcm(*(x for x in totals if x))
    assert power(counts) == power(totals)*prod(power(row) for row in groups)
    for flag, row in enumerate(groups):
        if not row:
            continue
        labels = [j for j,on in enumerate(live) if on==flag]
        tickets = [j for j in labels for _ in range(counts[j]*length//sum(row))]
        assert len(tickets)==length
        for j in labels:
            assert F(tickets.count(j),length) * F(sum(row),n) == F(counts[j],n)
    for m in (2,3,5):
        # Calibration and residual on the middle record.
        replicated = counts*m
        assert power(replicated) == power(counts)**m * m**(n*m)
        joint = split(counts,live,m)
        assert power(joint)/power(counts)**m == m**(totals[1]*m)
        # Residual at the gate alone has the same exact exponent.
        gate = split(totals, (0,1),m)
        assert power(gate)/power(totals)**m == m**(totals[1]*m)
    return length


def comparison():
    # The second observer learns the value of U only when the machine is off.
    # The third sees U regardless. The target is live exactly when G=1.
    for label,counts,live,expected in [
        ("gate alone", (2,2), (1,0), F(4,3)),
        ("ticket visible only when off", (2,1,1), (1,0,0), F(3,2)),
        ("ticket always visible", (1,1,1,1), (1,1,0,0), F(4,3)),
    ]:
        joint = split(counts,live,2)
        ratio = collision(joint)/collision(counts)
        assert ratio==expected
        assert power(joint)/power(counts)**2 == 2**4
        print(f"{label}: Shannon 0.5 bits, collision ratio {ratio}, log gain {log2(ratio):.9f}")


if __name__=='__main__':
    comparison()
    records = cases = largest = 0
    for n in range(1,10):
        for d in range(1,min(n,4)+1):
            for counts in compositions(n,d):
                records += 1
                for mask in range(1<<d):
                    live = tuple((mask>>j)&1 for j in range(d))
                    largest = max(largest,check_refinement(counts,live))
                    cases += 1
    print("Rational records, counting repeated representations:",records)
    print("Gate partitions checked, including empty and full:",cases)
    print("Largest common uniform ticket alphabet:",largest)
    print("Exact gated split checks with arities 2, 3 and 5:",3*cases)
    print("All checks passed. The general argument is in the note.")
