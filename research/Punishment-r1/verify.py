"""Reproduce the punishment, discretionary repair and private evidence examples."""

from fractions import Fraction as Q
from itertools import product


def line(cost, fine, tickets, divert_on_tie=False, enter_on_tie=True, transfer=0):
    """Work back from each of 2 opportunities and 12 possible reset tickets."""
    assert 0 <= tickets <= 12 and (tickets == 0 or fine >= cost)
    successes = resets = diversions = 0
    for gain, ticket in product((10, 60), range(12)):
        took = gain > fine or (gain == fine and divert_on_tie)
        reset = took and ticket < tickets
        successes += (not took) or reset
        resets += reset
        diversions += took
    # A diversion relabels work. Both unused and reassigned forfeiture positions run.
    # For this schedule the junction's reliability is the same for each prefix.
    if successes * 4 < 24 or (successes * 4 == 24 and not enter_on_tie):
        return 0, Q(7), Q(0)
    c_willing = successes * (14 - transfer) > 48 or (
        successes * (14 - transfer) == 48 and enter_on_tie)
    b_return = successes * (6 + transfer * c_willing)
    b_willing = b_return > 96 or (b_return == 96 and enter_on_tie)
    count = 1 + int(b_willing) + int(b_willing and c_willing)
    gross = (4, 10, 24)[count-1] * successes
    outside = (6, 2, 0)[count-1] * 24
    return count, Q(gross + outside - cost * resets, 24), Q(diversions, 24)


def test_line():
    assert line(26, 0, 0)[:2] == (0, 7)
    for n, expected in [(0, 8), (3, Q(21, 4)), (6, Q(23, 2)), (9, Q(45, 4)), (12, 11)]:
        assert line(26, 50, n) == (1 if n < 4 else 3, expected, Q(1, 2))
    assert line(26, 50, 4, enter_on_tie=False)[:2] == (1, Q(13, 3))
    assert line(26, 50, 0, transfer=3)[:2] == (3, 12)
    tests = 0
    for cost in range(25, 51):
        best = best_no_reset = Q(0)
        for fine in range(51):
            for n in range(13 if fine >= cost else 1):
                for takes, joins in product((False, True), repeat=2):
                    score = line(cost, fine, n, takes, joins)[1]
                    tests += 1
                    best = max(best, score)
                    if n == 0:
                        best_no_reset = max(best_no_reset, score)
        assert best_no_reset == 8
        assert best == max(8, 12-Q(cost-24, 6))
        if cost in (26, 36, 48, 50):
            print(f"  Reset costs {cost}: no reset {best_no_reset}, half {line(cost,50,6)[1]}, "
                  f"all {line(cost,50,12)[1]}, best on grid {best}")
    print("  Uniform sanction and repair schedules with tie cases checked:", tests)
    print("  Three trial positions pledged by C to B, no reset: 12")


def test_authority():
    # Compare the authority's choice at a due reset *after* a full line has failed.
    # Continuing with the old public record is worth H_good/(1-delta) going forward.
    for n, threshold in [(4, Q(6, 17)), (6, Q(4, 11)), (12, Q(2, 5))]:
        assert line(26, 50, n)[0] == 3
        g = line(26, 50, n)[1] - 8
        assert Q(2)/(2+g) == threshold
        for eta in (Q(0), Q(1,2), Q(6,11), Q(1)):
            for delta in [Q(i, 100) for i in range(100)] + [threshold, Q(3,8)]:
                good = (8+g)/(1-delta)
                bad = Q(8)/(1-delta)
                keep = 24-26 + delta*good
                break_promise = delta*((1-eta)*good + eta*bad)
                assert (keep >= break_promise) == (delta >= 2/(2+eta*g))
        print(f"  Repair {Q(n,12)}, advantage {g}, minimum continuation at full visibility {threshold}")
    assert 2/(line(26,50,4)[1]-8) == Q(6,11)
    print("  At continuation 1/2, minimum visibility for some improvement: 6/11")


def evidence(high, setting, openings=3):
    """Enumerate all private tickets, alarm causes and responses. High is out of 8."""
    mixed = high == 0 and setting == 'restore'
    assert not mixed or openings == 3
    total = divs = alarms = files = restored = 0
    # The four equal fault weights encode a single Bernoulli draw with chance 1/4.
    for job, op, fault, schedule, claimant in product(
            range(8), range(9), range(4), range(3), range(7)):
        gain = 8 if job < high else 2
        if setting == 'private':
            took = True  # No private incentive to file.
        elif mixed:
            took = op == 0
        else:
            took = gain*3 > 7*openings
        alarm = took or fault == 0
        read = (alarm and schedule < openings and setting != 'private'
                and (not mixed or claimant < 2))
        forfeit = read and took
        repair = forfeit and setting == 'restore'
        owner = 4 - 2*read - 2*repair + 8*(not alarm or repair)
        operator = 7*(not forfeit) + gain*took
        elsewhere = 7*(forfeit and setting == 'reuse')
        total += owner + operator + elsewhere
        divs += took
        alarms += alarm
        files += read
        restored += repair
    count = 8*9*4*3*7
    if mixed:
        assert Q(divs, count) == Q(1,9) and Q(files, alarms) == Q(2,7)
        assert 6*Q(divs, alarms) == 2 and 7*Q(files, alarms) == 2
    if high and setting == 'restore' and openings:
        assert 6*Q(divs, alarms) > 2 and 7*Q(openings, 3) > 2
        assert Q(divs, count) == Q(high, 8) and restored*3 == divs*openings
    return Q(total, count)


def test_evidence():
    assert evidence(0, 'restore') - evidence(0, 'private') == Q(10, 3)
    print("  All ordinary: diversion 1/9, investigation 2/7, gain 10/3")
    for h in range(1, 9):
        x = Q(h,8)
        base = evidence(h, 'private')
        for k in (1,2,3):
            gain = evidence(h, 'restore', k) - base
            assert gain == 4*(1-x) - Q(k,3)*(1+5*x)/2
        rare = evidence(h, 'restore', 1) - base
        destroy = evidence(h, 'destroy', 1) - base
        reuse = evidence(h, 'reuse', 1) - base
        assert gain == (7-13*x)/2
        assert rare == (23-29*x)/6 and destroy == (23-41*x)/6
        assert reuse == (23-27*x)/6 and reuse > rare
        if h in (2,6,7):
            print(f"  High {x}: full {gain}, one in three {rare}, automatic reuse {reuse}")


if __name__ == '__main__':
    print("Junction, net whole bits per shift")
    test_line()
    print("Authority and access to records")
    test_authority()
    print("Private evidence, 6048 weighted ticket combinations per setting")
    test_evidence()
    print("All checks passed.")
