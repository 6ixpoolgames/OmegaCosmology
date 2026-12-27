"""Exact arithmetic checks for the junction, the smaller grants and screening."""

from fractions import Fraction as F
from itertools import product


def bellman(flow, transitions):
    """Solve values with a half chance of another shift. Missing rows end the job."""
    size = len(flow)
    rows = [[F(i == j)-F(transitions[i][j])/2 for j in range(size)]
            + [F(flow[i])] for i in range(size)]
    for i in range(size):
        pivot = rows[i][i]
        rows[i] = [n/pivot for n in rows[i]]
        for j in range(size):
            if i != j:
                rows[j] = [a - rows[j][i]*b for a,b in zip(rows[j], rows[i])]
    return tuple(row[-1] for row in rows)


def check_policy(blocks, next_service, next_diversion, actions, damage=0):
    """Each pair of action flags denotes diversion on low and high opportunities."""
    transitions, private, whole, events = [], [], [], []
    for j,x in enumerate(blocks):
        prob = (3*F(actions[j][0]) + actions[j][1])/4
        assert x == 0 or 36*(1-prob) > 12
        private.append(x*(6+F(3,4)*6*actions[j][0]+12*actions[j][1]))
        whole.append(x*(36*(1-prob)-12-prob*damage))
        events.append(prob)
        transitions.append([(1-prob)*s+prob*d for s,d in
                            zip(next_service[j], next_diversion[j])])
    values = bellman(private, transitions)
    stakes = []
    for j,x in enumerate(blocks):
        stake = sum((s-d)*v for s,d,v in zip(next_service[j], next_diversion[j], values))/2
        stakes.append(stake)
        if x:
            for flag, temptation in zip(actions[j], (6*x,48*x)):
                assert (temptation >= stake if flag else temptation <= stake)
    return values, bellman(whole,transitions), stakes, bellman(events,transitions)


def probation(q=F(0), damage=0):
    return check_policy([1,F(1,3)], [[1,0],[1,0]], [[q,1-q],[0,0]],
                        [(0,1),(0,0)], damage)


def test_junction():
    a, b, stakes, times = probation()
    assert a == (F(292,9), F(164,9)) and b == (F(256,9), F(200,9))
    assert 6 < stakes[0] < 48 and stakes[1] > 16 and times[0] == F(4,9)
    assert (a[0]-a[1])/2 < 16  # returning to P after a probation breach fails
    print(f"Strict F/P: V {a[0]}, {a[1]}. H {b[0]}, {b[1]}. Stakes {stakes[0]}, {stakes[1]}.")
    print(f"Expected repeat offences from F: {times[0]}")
    assert check_policy([1], [[1]], [[0]], [(0,1)])[1][0] == 24
    for q, expected in [(F(0),F(80,3)), (F(3,11),F(55,2))]:
        result = check_policy([1,0], [[1,0],[1,0]], [[q,1-q],[0,0]], [(0,1),(0,0)])
        assert result[1][0] == expected
    upper = probation(F(5,29))
    assert upper[0] == (33,F(37,2)) and upper[1][0] == F(459,16)
    assert upper[2] == [6,F(33,2)]
    assert upper[1][0]-b[0] == F(35,144) and b[0]-F(55,2) == F(17,18)
    for z in [F(5,32),F(24,71)]+[F(i,1000) for i in range(1,1001)]:
        tr = [[F(3,4), F(1,4)], [1,0]]
        vf,vp = bellman([18,6*z],tr)
        hf,_ = bellman([15,24*z],tr)
        admissible = (vf/2 > 48*z and 6 < (vf-vp)/2 < 48 and hf > F(55,2))
        assert admissible == (F(5,32) < z < F(24,71))
    print("Final chance 24. Suspension 80/3. On/off ceiling 55/2. Three-section ceiling 459/16.")
    # Check the flow certificates at all breakpoints of the two temptation choices.
    cases = 0
    for x in [F(1,3), F(2,3), F(1)]:
        for stake in {F(0), 6*x, 48*x, F(33,2)}:
            if stake > F(33,2):
                continue
            for low, high in product((0,1), repeat=2):
                if any((g < stake if action else g > stake)
                       for g,action in zip((6*x,48*x),(low,high))):
                    continue
                p = F(3*low+high,4)
                if 36*(1-p) < 12:
                    continue
                v = x*(6+F(18,4)*low+12*high)
                w = x*(36*(1-p)-12)
                assert w-F(7,16)*v <= F(57,8)
                assert w-F(708,7)*x*p+F(8,7)*v <= F(72,7)
                cases += 1
    assert cases
    print("Flow inequalities verified at applicable action breakpoints.")
    # Refusal guarantee. First use mP>=0, then mP>=2+mF/2.
    preliminary = min(31,F(18)/F(5,8))
    assert preliminary/2 > 2
    m_full = min(31,F(73,4)/F(9,16))
    assert (m_full-F(37,2))/2 > 6 and F(292,9)/2 > 16
    print("Refusal guarantee: initial lower bound 144/5, then 31, minimum low stake 25/4.")


def test_damage():
    for d in [F(708,7)] + list(range(201)):
        v,h,_,_ = probation(damage=d)
        next_v = (31*v[0]+v[1])/32
        first = 8+(31*h[0]+h[1])/64
        assert next_v == 32 and first == (708-7*F(d))/32
        if d == 80:
            assert h == (F(-64,9),F(40,9))
    print("Collateral loss: D=80 gives F -64/9 and P 40/9. Exact zero at 708/7.")
    for d in (0,80,120,1000):
        (v,), (h,), _, _ = check_policy([1], [[1]], [[0]], [(0,1)], d)
        r = 15-F(d,4)
        for n in range(1,51):
            x = v/120
            assert 48*x < v/2
            v, h = 6*x+v/2, 24*x+h/2
            assert h == (F(576,5)*(F(11,10)**n-1)+F(8,5)*r)/2**n
            if d == 120 and n == 3:
                assert x == F(726,10000) and h == F(17664,10000)
                assert h-F(7,4) > 0 and h-F(7,4)*F(11,10) < 0
                print(f"Fine grants, D=120, n=3: first {float(x)}, H {float(h)}, opening fee ceiling {h*4/7}.")


def screen(eligible, cost=1, early=False, skip_closed=False):
    totals = [0,0,0]
    for high, opening, mimic, accept in product(range(2),range(3),range(2),range(4)):
        open_now = opening < eligible
        if early and not open_now and skip_closed:
            continue
        chance = 3*int(open_now) if early else eligible
        imitation = chance >= 2 and mimic == 0
        passed = not high or imitation
        limit = {0:0,1:4,2:3,3:2}[chance]
        if chance:
            assert (chance*limit < 6 if chance == 1 else chance*limit == 6)
        live = passed and open_now and accept < limit
        totals[0] += live
        totals[1] += live and high
        totals[2] += -1-cost*(not passed) + live*(-24 if high else 12)
    return tuple(F(n,48) for n in totals)


def test_screen():
    assert screen(0) == (0,0,F(-3,2))
    assert screen(1) == (F(1,6),0,F(1,2))
    assert screen(2) == screen(3) == (F(3,8),F(1,8),F(-5,4))
    assert screen(1,cost=4)[2] == -1
    assert screen(1,early=True)[2] == F(-17,12)
    assert screen(1,early=True,skip_closed=True)[2] == F(-5,12)
    print("Screening, 48 cases per setting. Late 1/3: +1/2. Early 1/3: -17/12. Full: -5/4.")


if __name__ == '__main__':
    test_junction()
    test_damage()
    test_screen()
    print("All checks passed.")
