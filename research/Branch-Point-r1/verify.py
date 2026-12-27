"""Independent finite checks for the branch-point studies. Standard library only."""

from fractions import Fraction as Q
from itertools import product
from math import comb, log2, isclose


def p_success(n, m):
    return Q(2 + sum(min(m, 1 << j) for j in range(1, n+1)), 2 << n)


def check_rehearsals():
    # Visit every set of rehearsed leaves. At each new input count unknown decisions
    # from the first unknown prefix. Sum the corresponding conditional probabilities.
    for n in range(1, 5):
        size = 1 << n
        best = [-1] * (size+1)
        order = [int(format(i, '0%db' % n)[::-1], 2) for i in range(size)]
        witnesses = {sum(1 << i for i in order[:m]) for m in range(size+1)}
        for mask in range(1 << size):
            m = mask.bit_count()
            score = 0
            for x in range(size):
                known = 0
                for unknown in range(n):
                    count = 1 << unknown
                    prefix_mask = ((1 << count)-1) << (x//count*count)
                    if mask & prefix_mask:
                        known = n-unknown
                        break
                score += 1 << known
            best[m] = max(best[m], score)
            if mask in witnesses:
                assert Q(score, size*size) == p_success(n, m)
        assert all(Q(v, size*size) == p_success(n,m) for m,v in enumerate(best))
        for k in range(n+1):
            assert p_success(n,size >> k) == Q(2+k, 2 << k)
        print(f"Controller depth {n}: all {1 << size} rehearsal sets checked.")
    print("Depth four, rehearsals 0, 3, 4, 8, 16:",
          ", ".join(str(p_success(4, m)) for m in (0,3,4,8,16)))


def ball(s, t):
    return sum((2**j)*comb(s,j)*comb(t,j) for j in range(min(s,t)+1))


def advance(active, size=None):
    reached = active.copy()
    for pos in active:
        for axis in range(len(pos)):
            for sign in (-1, 1):
                z = pos[axis]+sign
                if size is None or abs(z) <= size:
                    reached.add(pos[:axis]+(z,)+pos[axis+1:])
    return reached


def check_lattice():
    for s in (1, 2, 3, 4):
        early = {(0,)*s, (1,)+(0,)*(s-1)}
        late = {(0,)*s}
        for t in range(11):
            assert len(late) == ball(s,t)
            assert len(early-late) == ball(s-1,t)
            if s == 3:
                assert len(late)*3 == 4*t**3+6*t*t+8*t+3
            late = advance(late)
            assert early <= late  # every physical site by the following step
            early = advance(early)
        print(f"Dimension {s}: frontier checked through tick 10, gain {ball(s-1,10)} at tick 10.")
    for side in (2, 4, 8):
        early,late = {(0,0),(1,0)}, {(0,0)}
        for t in range(2*side):
            if t < side:
                assert len(early-late) == 2*t+1
            early,late = advance(early, side),advance(late, side)
        assert early == late and len(late) == (2*side+1)**2
    print("Finite squares of widths 5, 9 and 17: advantage zero at saturation.")


def check_offer():
    # q fixed projects and x locally determined switches, prior to the new trials.
    accepted = [(q,x) for x in range(6) for q in range(21-4*x) if q+10*x > 28]
    loss = min(Q(7+x,2) for q,x in accepted)
    private = min(q+Q(7*x,4) for q,x in accepted)
    assert loss == Q(9,2) and private == Q(21,4)
    first = lambda price: next(t for t in range(10) if ball(1,t) > price)
    assert [first(c) for c in (loss,private,Q(25,6),Q(49,10))] == [2,3,2,2]
    print("Earliest winning tick (plane): whole 2, centre 3 deterministic, both 2 with lotteries.")


def entropy(p):
    return -p*log2(p)-(1-p)*log2(1-p)


def check_front():
    # Check joint record entropy directly for short paths, then count timely trials.
    for n in range(1, 11):
        for p in (0.25,0.5):
            probs = [p**sum(w)*(1-p)**(n-sum(w)) for w in product((0,1), repeat=n)]
            assert isclose(-sum(a*log2(a) for a in probs), n*entropy(p))
    gap = 1-entropy(.25)
    assert 23*gap < 4.5 < 24*gap
    for times in product((1,2),repeat=10):
        arrival = [0]
        for d in times:
            arrival.append(arrival[-1]+d)
        copy = [1]
        for d in times:
            copy.append(copy[-1]+d)
        for pulse,expected in [(arrival,11), ([2*i for i in range(11)],None)]:
            caught = sum(a <= t < b for a,t,b in zip(arrival,pulse,copy))
            if expected is not None:
                assert caught == expected
        assert arrival[-1] <= 20
    assert sum(j <= 2*j < j+1 for j in range(1000)) == 1
    print(f"Moving front: {gap:.10f} bits/record, first win 24. All 1024 shared delay series checked.")


if __name__ == "__main__":
    check_rehearsals()
    check_lattice()
    check_offer()
    check_front()
    print("All checks passed.")
