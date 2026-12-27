"""Research note 65. Standard library. Use python -I -B price.py."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, comb, expm1, fsum, isclose, log, log2, sqrt


def enumerate_jobs():
    # A and B give neutral exits. C moves the unique carrier on the edge.
    counts = [0, 0, 0]
    for start in combinations(range(4), 2):
        allowed = [range(3) if len(set(start) & {i, i+1}) == 1 else range(2)
                   for i in (0, 2)]
        for word in product(*(allowed * 4)):
            counts[word.count(2)//3] += 1
    return counts


def binary(p):
    return -p*log2(p)-(1-p)*log2(1-p)


N = enumerate_jobs()
coeffs = [4*comb(8,m)*2**(8-m) + (2*4**4 if m == 0 else 0) for m in range(9)]
assert N == [sum(coeffs[j:j+3]) for j in (0,3,6)] == [12800,13440,516]
total = sum(N)
assert total == 2*4**4 + 4*9**4
F = log2(6)+(4*log2(4)+8*log2(9))/3
G = log2(total)-F
mean = (N[1]+2*N[2])/total
root = sqrt(N[0]/N[2])
threshold = log2(N[1]+2*sqrt(N[0]*N[2])) - F
tilt = [v*root**j for j,v in enumerate(N)]
assert isclose(tilt[0],tilt[2])
I = fsum((a/sum(tilt))*log2((a/sum(tilt))/(b/total)) for a,b in zip(tilt,N))
assert isclose(I,G-threshold)
# Independent strict checks on price signs. 2**(3F) is an integer.
base = 6**3 * 4**4 * 9**8
assert isclose(log2(base)/3,F)
assert 2569**2 < N[0]*N[2] < 2571**2
for d in (16,8):
    # 2**(d h_2(1/d)) = d**d/(d-1)**(d-1).
    cost = base**d * Q(d**d,(d-1)**(d-1))**3
    assert cost < total**(3*d)
    if d == 16:
        assert cost < (N[1]+2*2569)**(3*d)
    else:
        assert cost > (N[1]+2*2571)**(3*d)


def step(x, price):
    if x == -float("inf"):
        return log2(N[0])-price
    weights = [log2(v)+i*x for i,v in enumerate(N)]
    pivot = max(weights)
    return pivot+log2(fsum(2.**(w-pivot) for w in weights))-price


def table(d):
    b = binary(1/d)
    print(f"\nidle binary p=1/{d}, b={b:.10f}, A={G-b:.10f}, A-I={threshold-b:+.10f}")
    print("n    excess bits       P(continuity)     -log2 P(loss)     cost of certainty (bits)")
    z, y = 0., -float("inf")
    # Independent probability recurrence for Q(loss) given the local tilt.
    fail = 0.
    for n in range(1,49):
        logs = [log2(v)+j*z for j,v in enumerate(N)]
        t = [2.**(x-max(logs)) for x in logs]
        fail = fsum(v*fail**j for j,v in enumerate(t))/fsum(t)
        z,y = step(z,F+b), step(y,F+b)
        gap = z-y
        assert gap > 0 and isclose(2.**(-gap),fail,abs_tol=2e-13)
        success = -expm1(-log(2)*gap)
        if n in (1,4,10,16,20,24,28,32,40,48):
            s = f"{success:.10g}" if success < 1-1e-10 else "near 1"
            fee = f"{-log2(success):.10g}" if success < 1-1e-10 else f"< 2^({ceil(2-gap)})"
            print(f"{n:2d}   {z:>13.8g}       {s:>12s}        {gap:>12.8g}     {fee}")
    if d == 16:
        assert gap > 1000
    else:
        assert success < .001


print("N0, N1, N2:",N, " total:",total)
print(f"mean={mean:.10f}, F={F:.10f}, G={G:.10f}, I={I:.10f}, b*={threshold:.10f}")
table(16)
table(8)
print("\nCounts, exact price signs and numerical recurrence checks passed.")
print("Near 1 uses -log2 P(loss) to retain the small failure scale.")
