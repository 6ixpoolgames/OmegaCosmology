"""Integer checks for the justice studies. Uses only the standard library."""

from fractions import Fraction as F
from itertools import product


def feasible(total, pair_claims, floor):
    """Order the three pair claims by the town missing from each pair."""
    # x_i is at most the total minus the opposite pair's claim.
    upper = [total - claim for claim in pair_claims]
    return 3 * floor <= total <= sum(upper) and min(upper) >= floor


def integer_policies(s, margin, modules):
    """Every combination of three bridge caps and a full-roster module count."""
    rows = [[] for _ in range(modules + 1)]
    for cuts in product(range(4 * s + 1), repeat=3):
        claims = [6 * s - d + margin for d in cuts]
        for k, row in enumerate(rows):
            # Operate on the least impaired bridge. Added slots can always be assigned.
            total = 8 * s - min(cuts) + 2 * k
            if feasible(total, claims, s + margin):
                row.append((cuts, total - 3 * k))
    for k, row in enumerate(rows):
        least = min(sum(ds) for ds, net in row)
        assert least == 4 * (modules - k)
        for e in range(3):
            caps = tuple(least if j == e else 0 for j in range(3))
            assert (caps, 8 * s - k) in row
        x = (8 + 2*k, 16 - 2*k, 8 + 2*k) if s == 4 else (
            12 + 2*k, 40 - 2*k, 12 + 2*k)
        assert sum(x) == 8*s + 2*k and min(x) >= s + margin
        assert [sum(x) - t for t in x] == [6*s + margin, 6*s + margin - least, 6*s + margin]
    print(f"Scale {s}, margin {margin}, {len(rows)*(4*s+1)**3} settings checked")
    print("  Minimum total bridge loss by k:", [min(sum(ds) for ds, _ in r) for r in rows])
    return rows


def best(row, q, rates):
    """Net expected work on triples minus pair loss. Integer probability masses."""
    a, b, c = rates
    return max(q*net - a*i - b*j - c*l for (i, j, l), net in row)


def test_rosters():
    base = integer_policies(4, 0, 2)
    strict = integer_policies(8, 4, 7)
    for rows, s, m in ((base, 4, 2), (strict, 8, 7)):
        for q, rates in [(1,(1,1,1)), (4,(1,1,1)), (9,(1,1,1)),
                         (6,(4,1,9)), (3,(0,2,1)), (1,(6,7,3))]:
            scores = [best(row, q, rates) for row in rows]
            assert scores[-1] > 7*s*q  # generous upper bound for accepting a breakup
            for k, score in enumerate(scores):
                assert scores[-1] - score == (m-k)*(4*min(rates)-q)
    print("  All k match the ranking for six symmetric and asymmetric roster laws")
    # Fair independent activity, all eight rosters equiprobable. Include the input bits.
    common = 3 + 6 + F(3*4 + 3*24, 8)
    scores = [common + F(best(row, 1, (1,1,1)), 8) for row in base]
    assert scores == [F(45,2), F(183,8), F(93,4)] and common + F(28,8) == 23
    print("  H at u=1/2, k=0,1,2:", [float(v) for v in scores], "bits. Breakup ceiling 23")
    for n in range(11):
        q, r = n**3, n*n*(10-n)
        gain = F(best(base[2], q, (r,)*3) - best(base[0], q, (r,)*3), 1000)
        u = F(n,10)
        assert gain == 2*u*u*(4-5*u)
        if n in (5, 8, 9):
            print(f"  u={u}, expansion minus best pure restriction: {gain} bits")
    # Readiness is fair. Sum the joint masses of rosters and each noisy B reading.
    for errors in range(11):
        advantage = 0
        for y in (0,1):
            masses = [0,0,0]
            q = 0
            for roster in product((0,1), repeat=3):
                mass = 20-errors if y == roster[1] else errors
                if sum(roster) == 3:
                    q += mass
                if sum(roster) == 2:
                    masses[roster.index(0)] += mass
            advantage += max(best(row, q, masses) for row in base) - 30*q
        eps = F(errors,20)
        assert F(advantage,160) == max(0, 1-5*eps)/4
    print("  Noisy early B reading: 11 exact error rates from 0 to 1/2, cutoff 1/5")


def game(extra, bank=False, other=0, keyed=False, maintenance=0):
    """Induct back through B's tray decisions, A's calibration, then entry."""
    options = []
    for calibrated in (False, True):
        capacity = 10 + calibrated * (8 + 4*bank)
        floor = 1 + extra*calibrated
        reserved = (2 + 4*calibrated) if keyed else 0
        payoffs = set()
        for offer in range(reserved, capacity + 1, 2):
            assert offer != floor
            payoffs.add((offer, capacity-offer) if offer > floor else (floor, 3))
        a, b = max(payoffs, key=lambda pair: pair[1])
        assert b > 3
        options.append((a + 3*(not calibrated), b - bank - maintenance))
    assert options[0][0] != options[1][0]
    a, b = max(options)
    if a < 4 or b < 7:
        return 4, 7, 11
    # At indifference this returns the booking payoff. Refusal yields 11.
    return a, b, a + b - other*bank


def test_investment():
    assert game(0) == (5,8,13)
    assert game(4) == game(0, keyed=True) == (6,12,18)
    assert game(4, maintenance=4) == (6,8,14)
    assert game(10) == (4,7,11)
    assert game(10, bank=True) == (12,9,21)
    assert game(0, bank=True, other=4) == (5,7,8)
    for m in range(13):
        assert game(10, bank=True, other=m)[2] - game(0)[2] == 8-m
    assert game(10, bank=True, other=4) == (12,9,17)
    print("Investment: full exit without bank, disconnect, full exit with costly bank")
    print(" ", game(10), game(0), game(10, bank=True, other=4))
    partial = [game(lim)[2] for lim in range(0,11,2)]
    assert partial == [13,13,18,18,18,11]
    print("  Whole output at even outside limits 0 to 10 without bank:", partial)


def test_overlapping_claims():
    grid = [F(i,10) for i in range(21)]
    for p in [F(2,5), F(1,2), F(3,5)]:
        costs = {(a,b): p*(a+b) + max(0, 1-min(a,b)) for a,b in product(grid, repeat=2)}
        assert min(costs.values()) == min(2*p,1)
        assert min(v for (a,b),v in costs.items() if min(a,b)==0 and a+b>0) > 1
        assert (min(v for (a,b),v in costs.items() if a+b>0) > 1) == (p > F(1,2))
        assert (costs[(1,1)] == 1) == (p == F(1,2))
    print("Overlapping departures: joint cuts win, tie, lose at prices 0.4, 0.5, 0.6")


if __name__ == "__main__":
    test_rosters()
    test_investment()
    test_overlapping_claims()
    print("All checks passed.")
