"""Finite independent checks for Generativity, PrivateRecords and Commissioning."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb


@cache
def stock(t, k, crew):
    # No formula for the option value is used. Count jobs and final salvage.
    if not t:
        return k
    best = -1
    for counts in product(*(range(n + 1) for n in crew[:-1])):
        built = sum(counts)
        if built > k:
            continue
        nxt = (crew[0],) + tuple(n+b for n, b in zip(crew[1:], counts))
        best = max(best, sum(crew)-built+stock(t-1, k-built, nxt))
    return best


@cache
def free(t, k, n):
    if not t:
        return k
    return max(n-b+free(t-1, k-b, n+b) for b in range(min(k, n)+1))


def workshops():
    cases = 0
    for t in range(4, 12):
        for k in range(33):
            for d in (1, None):
                def value(h):
                    return (free(h, k, 1) if d is None else stock(h, k, (1, 0)))-k
                w = value(t)
                c = w-value(t-1)
                assert w == t+sum(min(k, j if d == 1 else 2**j-1)
                                  for j in range(1, t-2))
                assert c == min(k+1, t-2 if d == 1 else 2**(t-3))
                assert w > 2*c
                cases += 1
    print(f"Compared optimal schedules and single-check costs for {cases} seasons and limits.")
    values = [stock(6, 7, (1,)+(0,)*d)-7 for d in range(4)]
    assert values == [6, 12, 16, 17]
    assert stock(7, 7, (1, 0))-7 == 17
    assert free(7, 7, 1)-7 == 25
    print("Six shifts, seven kits. Net starting values by depth:", *values)
    n = 0
    for t, k, d in product(range(4, 9), range(9), range(5)):
        crew = (1,)+(0,)*d
        w = stock(t, k, crew)-k
        c = w-(stock(t-1, k, crew)-k)
        assert c == min(k+1, sum(comb(t-3, i) for i in range(d+1)))
        assert w > 2*c
        n += 1
    print(f"Checked the binomial cost against constrained scheduling at {n} depth, time and stock settings.")


def dispatch(w, b, c, lo, hi):
    # lo, hi count equally weighted input cases producing this message.
    # Return total report-minus-truth bits over these cases. Check wins ties.
    if not lo+hi:
        return 0
    scores = [w*(lo+hi), w*lo+c*(lo+hi), w*hi+c*(lo+hi)]
    action = scores.index(max(scores))
    return [-c*(lo+hi), -(w+b)*hi, (b-w)*lo][action]


def tables():
    for w in (6, 12, 16, 17):
        assert dispatch(w, 16, 2, 1, 8) == 16-w
        assert dispatch(w, 16, 2, 7, 0) == 0
        if w > 9:
            assert dispatch(w, 16, 1, 1, 8) == -9
    for w in (17, 18, 25):
        vals = {}
        for a, b in product(range(256), repeat=2):
            lo, hi = a.bit_count(), b.bit_count()
            excess = (dispatch(w, 2*w, 2, lo, hi)
                      + dispatch(w, 2*w, 2, 8-lo, 8-hi))
            vals[excess] = vals.get(excess, 0)+1
            if w >= 18:
                ambiguous = sum(x+y for x, y in ((lo, hi), (8-lo, 8-hi)) if x*y)
                assert excess == -2*ambiguous
        assert sum(vals.values()) == 65536
        assert max(vals) == (17 if w == 17 else 0)
        assert vals[max(vals)] == (16 if w == 17 else 2)
        print(f"W={w}. All 65536 tables. Best report minus truth {F(max(vals),16)}."
              f" Attaining tables {vals[max(vals)]}.")
    assert dispatch(25, 50, 2, 1, 8) == -18


def wiring():
    for mode in ("founder", "recursive"):
        def w(t):
            return (stock(t, 31, (1, 0)) if mode == "founder" else free(t, 31, 1))-31
        value = w(8)
        lost = value-w(7)
        gaps = []
        for cost in (8, lost, min(8, lost)):
            assert 3*cost != value
            gap = -F(dispatch(value,2*value,cost,1,2)+dispatch(value,2*value,cost,1,0),4)
            gaps.append(gap)
        assert gaps == ([-F(23,4), F(9,2), F(9,2)] if mode == "founder"
                        else [6, -F(65,4), 6])
        print(f"Wiring, {mode}. W={value}, founder check={lost}. Truth minus report"
              " (device, founder, both):", *gaps)


def future(w, c, r, steps):
    # Backwards optimisation over both information states, both direct
    # choices and all four action plans contingent on a check. Carry the
    # resulting whole production alongside private production.
    b = 2*w
    prev = [(0, 0), (0, 0)]
    z = F(0)
    delta = F(0)
    for j in range(1, steps+1):
        now = []
        for s in (0, 1):
            u = h = 0
            for msg, probs in enumerate(((1-s*r, 0), (s*r, 1))):
                scores = []
                for check, i, l in [(0, 0, 0), (0, 1, 1)]+list(product([1], (0, 1), (0, 1))):
                    local = total = 0
                    for x, a in enumerate((i, l)):
                        y = w*(x == a)+c*(1-check)
                        local += probs[x]*(y+prev[a][0])
                        total += probs[x]*(y+b*a+prev[a][1])
                    scores.append((local, total))
                assert all(scores[msg][0] > v for k, (v, _) in enumerate(scores) if k != msg)
                u += F(scores[msg][0], 2)
                h += F(scores[msg][1], 2)
            now.append((u, h))
        delta += w*r*z/2
        z = (1+r*z)/2
        assert now[0][1]-j*(w+c+F(b, 2)) == delta
        assert delta <= j*c
        assert (delta > 0) == (j > 1)
        assert now[0][0]-now[1][0] == w*r/(2-r)*(1-(r/2)**j)
        prev = now
    return w*r/(2*(2-r))


def dynamic():
    example = future(25, 2, F(1, 16), 80)
    assert example == F(25, 62)
    n = 0
    for w in range(3, 33):
        for c in range(1, min(5, (w-1)//2)+1):
            m = 0
            while (2**m)*c < w:
                m += 1
            for r in (F(1, 2**m), F((2**w*c)//w, 2**w), F(c, w)):
                assert c/2 < r*w <= c
                assert future(w, c, r, 12) > c/8
                n += 12
    print(f"Two-state recipient. Checked all six actions through 80 horizons at W=25."
          f" Limiting excess {example}.")
    print(f"Verified optimal response and whole production at {n} additional parameter-horizon settings.")


def commissioning():
    # Count all prefixes via their surviving stock, using integer multiplicities.
    tests = 0
    for up, cap in product((1, 2, 3), (None, 1, 2, 3, 4, 5, 6, 7)):
        live = {1: 1}
        u = F(0)
        gaps = [-4]
        for t in range(100):
            if up == 2 and cap is None:
                assert F(sum(live.values()), 4**t) == F(comb(t, t//2), 2**t)
            u += F(sum(live.values()), 4**t)
            nxt = {}
            for j, paths in live.items():
                dest = j+1 if cap is None else min(j+1, cap)
                nxt[dest] = nxt.get(dest, 0)+up*paths
                if j > 1:
                    nxt[j-1] = nxt.get(j-1, 0)+(4-up)*paths
            live = nxt
            if up == 3 and cap:
                bound = min(t+1, 2*(3**cap-1))
                assert bound <= 3*u and u <= bound
            gaps.append(u-4)
            tests += 1
        first = next((i for i, v in enumerate(gaps) if v > 0), None)
        if cap is None:
            assert first == {1: None, 2: 10, 3: 6}[up]
            if up == 2:
                assert gaps[9:11] == [F(-5,64), F(43,256)]
            if up == 3:
                assert gaps[5:7] == [F(-3,32), F(303,512)]
        else:
            assert bool(first) == ((up == 2 and cap >= 3) or (up == 3 and cap >= 2))
    print(f"Commissioning. Checked {tests} cases. First wins with unrestricted storage:"
          " never, tick 10, tick 6.")


if __name__ == "__main__":
    workshops()
    tables()
    wiring()
    dynamic()
    commissioning()
