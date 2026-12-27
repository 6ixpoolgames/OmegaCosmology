"""Exact checks for the asymmetry studies. Standard library only."""

from fractions import Fraction as Q
from itertools import combinations, product


def check_records():
    low = Q(4, 11)
    high = Q(32, 33)
    samples = sorted({Q(i, 100) for i in range(101)} | {low, high, Q(97, 100)})
    for eta in samples:
        # Work until proof. The operator works on low and diverts on high.
        v = 18 / (1 - (1 - eta/4)/2)
        assert (6 <= eta*v/2 < 48) == (eta >= low)
        if eta < low:
            assert eta*33/2 < 6
            continue
        # All-or-nothing policy with a lottery on proof.
        refusal = low / eta
        survive = 1 - eta*refusal/4
        private = 18/(1-survive/2)
        whole = 15/(1-survive/2)
        assert private == 33 and whole == Q(55,2)
        assert private*eta*refusal/2 == 6 and 0 < refusal <= 1
        if eta < high:
            assert private*eta/2 < 16
            continue
        # A proved diversion on full access can trigger one section next shift.
        issue_one = Q(24,29)/eta
        trigger = eta*issue_one
        assert 0 < issue_one < 1
        ff = (1 - trigger/4)/2
        fp = trigger/8
        # Solve F=r_F+ff F+fp P, P=r_P+F/2. The two states mean full and probation.
        def values(r_f, r_p):
            full = (r_f+fp*r_p)/(1-ff-fp/2)
            return full, r_p+full/2

        f,p = values(18,2)
        assert f == 33 and p == Q(37,2)
        assert (f-p)*trigger/2 == 6 and f*eta/2 >= 16
        assert values(15,8)[0] == Q(459,16)
        assert values(Q(1,4),0)[0] == Q(29,64)
        alpha = 8*eta/(8-eta)
        cutoff = 28 + 64*alpha
        assert 15-cutoff/4+18*alpha == 8+2*alpha
        assert alpha*(2+16/eta) == 16+4*alpha
        q = (64/eta-37)/29
        assert 0 <= q <= 1 and eta*(q*f+(1-q)*p)/2 == 16
        for d in [cutoff-1, cutoff, cutoff+1]:
            hf,hp = values(15-d/4,8)
            lead = 8 + (q*hf+(1-q)*hp)/2
            assert lead == (cutoff-d)/(4*alpha)
        if eta in (high,1):
            print(f"  Evidence {eta}, collateral cutoff {cutoff}.")
    print(f"  {len(samples)} evidence levels, entry at {low}, safe third at {high}.")


def check_alternative():
    # On an independent line the operator keeps a per full shift outside the junction.
    for alt,eta in product([Q(k,2) for k in range(35)], [Q(j,100) for j in range(101)]):
        increment = Q(33,2)-alt
        feasible = increment*eta >= 6
        if feasible:
            exclusion = 6/(eta*increment)
            assert 0 < exclusion <= 1
            # Bellman equation in the original, unsubtracted private units.
            fallback = 2*alt
            loss = eta*exclusion/4
            active = (18+loss*fallback/2)/(1-(1-loss)/2)
            assert active-fallback == 2*increment
            assert eta*exclusion*(active-fallback)/2 == 6
        if eta == 1:
            assert feasible == (alt <= Q(21,2))
        if eta == Q(1,2):
            assert feasible == (alt <= Q(9,2))
    print("  3535 outside-option cases. Maximum alternative 21/2 with full evidence, 9/2 at half.")
    assert 2*(6 + Q(3,4)*6 + Q(1,4)*48) == 45
    assert 2*(0-12) == -24


def check_stewardship():
    minimum = Q(7,2)
    plans = {}
    for x in range(6):
        for q in range(21-4*x):
            # Enumerate private project and fault. Distribute fixed positions cyclically.
            trial_counts = []
            for target, signal in product(range(8),range(4)):
                fault = int(signal == 0)
                assigned = sum((i % 8) == target for i in range(q))
                worker = assigned + x*(1+fault)
                centre = 20-q-x*(1+3*fault)
                total = centre+q+x*(1+fault)
                trial_counts.append((worker,centre,total))
            scores = tuple(Q(sum(column),32) for column in zip(*trial_counts))
            assert scores == (Q(q+10*x,8),20-q-Q(7*x,4),20-Q(x,2))
            plans[(q,x)] = scores
    admitted = {k:v for k,v in plans.items() if v[0] >= minimum}
    assert min(x for q,x in admitted) == 2
    assert max(admitted, key=lambda k: admitted[k][1]) == (0,3)
    assert max(v[2] for v in admitted.values()) == 19
    assert admitted[(9,2)] == (Q(29,8),Q(15,2),19)
    assert admitted[(0,3)] == (Q(15,4),Q(59,4),Q(37,2))
    # Intersect every chord with the worker's participation plane.
    # At one expectation constraint, an optimal mixture needs at most two pure plans.
    candidates = list(admitted.values())
    for a,b in combinations(plans.values(),2):
        if (a[0]-minimum)*(b[0]-minimum) < 0:
            mass = (minimum-b[0])/(a[0]-b[0])
            candidates.append(tuple(mass*i+(1-mass)*j for i,j in zip(a,b)))
    max_c = max(s[1] for s in candidates)
    max_h = max(s[2] for s in candidates)
    assert max_c == Q(151,10) and max_h == Q(58,3)
    assert 20-max_c == Q(49,10) and 20+minimum-max_h == Q(25,6)
    assert max_c < 20-Q(9,2) and max_h > 20-Q(9,2)+minimum
    for q1,x1,q2,x2,tickets,opt in [(0,2,0,3,3,1),(16,1,12,2,10,2)]:
        law = [plans[(q1,x1)]]*tickets + [plans[(q2,x2)]]*(15-tickets)
        totals = [sum(column)/15 for column in zip(*law)]
        assert totals[0] == minimum and totals[opt] == (max_c if opt == 1 else max_h)
    print(f"  {len(plans)} deterministic allocations, 32 elementary cases per allocation.")
    print(f"  {len(candidates)} admitted endpoints and chord intersections checked.")
    print(f"  Lottery maxima: private {max_c}, whole {max_h}. Replacement cutoffs 49/10 and 25/6.")


if __name__ == "__main__":
    check_records()
    check_alternative()
    check_stewardship()
    print("All checks passed.")
