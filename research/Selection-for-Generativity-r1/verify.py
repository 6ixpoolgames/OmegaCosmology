"""Checks for Omega research note 54. Standard library only. No file writes."""
from fractions import Fraction as F
from itertools import product
from math import comb, log2, isclose


def h(p):
    return -sum(float(x)*log2(float(x)) for x in (p, 1-p) if x)


T = 16
p, u, v = F(1, 16), F(1, 2), F(1, 64)
a, b = u-p, u+p-2*v
g, c = h(u)-h(p), h(u)+h(p)-2*h(v)


def close(x, y):
    assert isclose(x, y, rel_tol=1e-10, abs_tol=1e-9), (x, y)


def counts(t, d):
    """Extra ordinary workshop-rounds before conversion charges, and conversions."""
    A = K = F(0)
    for j in range(1, d+1):
        for k in range(j, t+1):
            z = F(comb(k-1, j-1), 2**k)
            A += (t-k)*z
            K += z
    return A, K


def totals(t, d):
    A, K = counts(t, d)
    positions = (t+1)*t
    H = t*t + positions*(1+h(p)) + (t+A)*g - c*K
    Q = positions*p + a*(t+A) - b*K
    return H, Q


def scores(t, d, reserve=F(1)):
    H, Q = totals(t, d)
    return H, F(1, 2)+(reserve-F(1, 2))*Q/(t*(t+1))


def pulse_check():
    # Enumerate the two paths, selected receiver, and initial reserve.
    for w, z in product((p, u, v), (F(0), F(1, 2), F(1), F(3, 4)**2, F(3, 4)**3)):
        prob = F(0)
        for x, y, picked, live in product(range(2), repeat=4):
            mass = (w if x != y else 1-w)*(z if live else 1-z)/4
            if (x == picked)+(y == picked)+live >= 2:
                prob += mass
        assert prob == F(1, 2)+(z-F(1, 2))*w
        # Same local law, but source retains an extra six-bit ticket.
        assert sum(F(i, 64) < w for i in range(64)) == w*64
    print("15 receiver laws and three ticket encodings checked.")


def paths():
    # No entropy formula for the sum over modes is used in the enumeration.
    # For all caps in one pass, count the successes of the boundary command.
    # The kth successful conversion can occur only on or after round k.
    sums = [[0, 0, 0] for _ in range(T+1)]
    for word in product(range(2), repeat=T):
        k = 0
        raw = [0]*(T+1)
        for j, bit in enumerate(word, 1):
            if bit:
                k += 1
                raw[k] = T-j
        extra = 0
        for d in range(T+1):
            extra += raw[d]
            built = min(k, d)
            # two conversion sites would otherwise be a workshop and an ordinary site
            sums[d][0] += T+extra-built
            sums[d][1] += T*T-extra-built
            sums[d][2] += 2*built
    for d, (nw, no, nc) in enumerate(sums):
        assert nw+no+nc == T*(T+1)*2**T
        H, Q = totals(T, d)
        close(T*T + (nw*(1+h(u))+no*(1+h(p))+nc*(1+h(v)))/2**T, H)
        assert (nw*u+no*p+nc*v)/2**T == Q
    print(f"{2**T:,} boundary paths across {T+1} caps agree with the waiting-time formula.")


def small_full_law():
    # All four command bits and all twelve emitted pulse directions for T=2.
    # Evaluate both caps and the complete selected receiver statistics.
    t = 2
    for d in (1, 2):
        power, mass, entropy = 0, 0, 0.
        for commands in product(range(2), repeat=4):
            modes, k = [], 0
            for j in range(t):
                build = k < d and commands[2*j+k] == 1
                modes += [u]*k + ([v, v]+[p]*(1-k) if build else [u]+[p]*(2-k))
                k += int(build)
            # Every pair probability is an integer divided by 128.
            for dirs in product(range(4), repeat=6):
                weight, lit = 1, 0
                for w, cell in zip(modes, dirs):
                    different = cell in (1, 2)
                    weight *= int(64*w) if different else 64-int(64*w)
                    lit += 1+different
                power += weight*lit
                mass += weight
                pi = weight/(16*128**6)
                entropy -= pi*log2(pi)
        assert mass == 16*128**6
        H, s = scores(t, d)
        close(entropy, H)
        assert F(power, mass*12) == s
    print("131,072 full two-round words checked with exact normalisation and receipt.")


def bounds():
    # Rational enclosure via log(x)=2 sum z^(2i+1)/(2i+1), z=(x-1)/(x+1), 1<=x<=2.
    def log_pair(x):
        z = (x-1)/(x+1)
        assert 0 <= z <= F(1, 3)
        n = 14
        lo = sum(2*z**(2*i+1)/(2*i+1) for i in range(n))
        return lo, lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))
    def hb(k):
        x = F(1, 2**k)
        lo, hi = log_pair(1/(1-x))
        ll, lh = log_pair(F(2))
        return k*x+(1-x)*lo/lh, k*x+(1-x)*hi/ll
    plo, phi = hb(4)
    vlo, vhi = hb(6)
    gl, gh = 1-phi, 1-plo
    cl, ch = 1+plo-2*vhi, 1+phi-2*vlo
    assert gl > 0 and ch < 2*gl and cl > gh and cl/gh > b/a
    assert ch-gl/2 < F(774, 1000)
    pairs = [counts(T, d) for d in range(1, T+1)]
    # Offsets against cap zero. Use intervals for H. Success is rational.
    lo = [A*gl-K*ch for A, K in pairs]
    hi = [A*gh-K*cl for A, K in pairs]
    s = [scores(T, d)[1] for d in range(1, T+1)]
    for j in range(1, T):
        assert (lo[j] > hi[j-1] if j < 9 else hi[j] < lo[j-1])
        assert (s[j] > s[j-1] if j < 10 else s[j] < s[j-1])
    C = []
    for i in range(T):
        C.append([min((lo[i]-hi[j])*(s[i]-s[j]), (hi[i]-lo[j])*(s[i]-s[j]))
                  for j in range(T)])
    worst = min(map(min, C))
    rows = [sum(row)/T for row in C]
    one, both = min(rows), sum(rows)/T
    assert worst > -F(133, 10**7) and one > F(589, 10000) and both > F(1175, 10000)
    mu = F(1, 100)
    lower = (1-mu)**2*worst+2*mu*(1-mu)*one+mu**2*both
    margin = lower*(1-mu)/mu
    assert margin > F(115, 1000)
    print("Rational bounds for C with reserve present, in bits per encounter")
    print("  Worst pair %.10f, minimum row %.10f, full mean %.10f" %
          (float(worst), float(one), float(both)))
    print("  1%% redraw. Pair lower bound %.10f. Stationary gain > 0.115 bits per season." %
          float(lower))
    # Source and physical returns against the best possible depth-two ceiling.
    assert (28*gl-8*ch) > F(9715, 1000)
    assert (28*a-8*b)/(2*T*(T+1)) == F(1, 68)
    print("Depth 2 ceiling beaten by %.7f bits and at least 1/68 in ignition probability." %
          (28*g-8*c))
    print("Loss versus optimal fair schedule <= %.9f bits for all T." % (c-g/2))
    print("Depth   history bits   ignition (reserve present)")
    for d in range(1, T+1):
        print("%5d %14.8f %18.11f" % (d, *scores(T, d)))

def check_histories():
    # Each match is computed from independent receipts. For all populations of three
    # on a three-depth ring, enumerate every reset and receipt, then check the drift.
    n, m = 3, 3
    mu = F(1, 5)
    state_list = list(product(range(m), repeat=n))
    for q in (F(1), F(1, 2), F(0)):
        # Use depth 1, 2, 3 in T=8 so all three are on the rising part.
        B, S = zip(*(scores(8, i+1, q) for i in range(m)))
        for state in state_list:
            for blind in (False, True):
                old = sum(B[i] for i in state)
                C, mass, mean = 0., F(0), 0.
                for i in range(n):
                    j = (i+1) % n
                    x, y = state[i], state[j]
                    C += (B[x]-B[y])*float(S[x]-S[y])/n
                    for lr, rr, swap in product(range(2), repeat=3):
                        chance = (S[x] if lr else 1-S[x])*(S[y] if rr else 1-S[y])/(2*n)
                        out = list(state)
                        if blind and swap:
                            lr, rr = rr, lr
                        if lr > rr:
                            out[j] = x
                        if rr > lr:
                            out[i] = y
                        for new in state_list:
                            w = chance
                            for k in range(n):
                                w *= (1-mu)*(out[k] == new[k])+mu/m
                            mass += w
                            mean += float(w)*sum(B[k] for k in new)
                assert mass == 1
                close(mean, (1-float(mu))*(old+(0 if blind else C))+float(mu)*n*sum(B)/m)
    print("162 three-site transitions checked including both assignment rules and redraws.")


def stationary_two(t, m, q, redraw=None, step=None, blind=False):
    # Independent calculation for N=2. Start from type 1 only. Solve the stationary
    # distribution by iterating the full two-parent update and independent edits.
    assert (redraw is None) != (step is None)
    B, S = zip(*(scores(t, d, q) for d in range(1, m+1)))
    S = list(map(float, S))
    A = [[0.]*m for _ in range(m)]
    A[0][0] = 1.
    for it in range(1, 10001):
        W = [[0.]*m for _ in range(m)]
        for i in range(m):
            for j in range(m):
                s, r = S[i], S[j]
                win, lose = s*(1-r), r*(1-s)
                if blind:
                    win = lose = (win+lose)/2
                w = A[i][j]
                W[i][j] += w*(1-win-lose)
                W[i][i] += w*win
                W[j][j] += w*lose
        # Apply the same probability kernel to each coordinate, by transposing twice.
        for _ in range(2):
            result = [[0.]*m for _ in range(m)]
            for i in range(m):
                if redraw is not None:
                    base = redraw*sum(W[i])/m
                    for j in range(m):
                        result[j][i] = base+(1-redraw)*W[i][j]
                else:
                    for j in range(m):
                        result[j][i] = ((1-2*step)*W[i][j]
                                         + step*(W[i][max(j-1, 0)]+W[i][min(j+1, m-1)]))
            W = result
        z = sum(map(sum, W))
        Anew = [[x/z for x in row] for row in W]
        diff = sum(abs(Anew[i][j]-A[i][j]) for i in range(m) for j in range(m))
        A = Anew
        if diff < 1e-13:
            break
    assert diff < 1e-13
    rows = list(map(sum, A))
    close(sum(rows), 1)
    gain = 2*sum((row-1/m)*v0 for row, v0 in zip(rows, B))
    if blind or q == F(1, 2):
        close(gain, 0)
    elif step is not None:
        assert all((a1-a0)*(q-F(1, 2)) > 0 for a0, a1 in zip(rows, rows[1:]))
    else:
        assert gain/(2*float(q)-1) > .115
    return rows, gain


def sample_checks():
    for z in (F(1), F(3, 4)**2, F(1, 2), F(3, 4)**3, F(0)):
        local, gain = stationary_two(16, 7, z, step=.1)
        full, gain2 = stationary_two(16, 16, z, redraw=.01)
        print("Reserve %.6f. N=2 late-season differences from blind transmission" % float(z))
        print("  one-step edits: %+.8f bits, type 1 / type 7 fractions %.7f / %.7f" %
              (gain, local[0], local[-1]))
        print("  all 16 depths: %+.8f bits" % gain2)
    stationary_two(16, 16, F(1), redraw=.01, blind=True)
    stationary_two(16, 7, F(1), step=.1, blind=True)


if __name__ == "__main__":
    pulse_check()
    paths()
    small_full_law()
    bounds()
    check_histories()
    sample_checks()
    print("Checks passed. The general results use the proofs in the note.")
