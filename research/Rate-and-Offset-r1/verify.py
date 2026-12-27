"""Check the finite-horizon formulas in research note 2 with standard Python."""
from math import fsum, isclose, log2


def entropy(probabilities):
    return -fsum(p * log2(p) for p in probabilities if p)


def kernel(r):
    p = [[0.0] * 8 for _ in range(8)]
    for i, row in enumerate(p):
        x = 0.5 if i & 1 else 0.01
        row[i] = 0.5
        row[i ^ 1] = r / 2
        row[i ^ 2] = (1 - r) * x / 2
        row[i ^ 4] = (1 - r) * (1 - x) / 2
    for i, row in enumerate(p):
        assert isclose(fsum(row), 1.0, abs_tol=1e-15, rel_tol=0)
        assert sum(v > 0 for v in row) == 4
        assert all(v == p[j][i] for j, v in enumerate(row))
    return p


def dot(a, b):
    return fsum(x * y for x, y in zip(a, b))


def check(label, schedule, bias):
    # Gate is the low bit. States in order are 000, 100, 010, 110, ...
    arms = [[0.125] * 8, [0.0, 1.0] + [0.0] * 6, [0.0, 0.25] * 4]
    initial = [entropy(p) for p in arms]
    lead = [h - initial[0] for h in initial[1:]]
    assert lead == [-3.0, -1.0]
    gross = 0.0
    ahead = [None, None]
    max_error = 0.0
    for t in range(1, 4097):
        p = kernel(schedule(t))
        h = [entropy(row) for row in p]
        increments = [dot(q, h) for q in arms]
        gross += C * bias(t)
        for i, cost in enumerate((3, 1)):
            lead[i] += increments[i + 1] - increments[0]
            err = abs(lead[i] - (gross - cost))
            max_error = max(max_error, err)
            assert err < 1e-8, (label, t, cost, err)
            if lead[i] > 0 and ahead[i] is None:
                ahead[i] = t
        arms = [[dot(q, col) for col in zip(*p)] for q in arms]
        assert all(abs(fsum(q) - 1.0) < 1e-11 for q in arms)
    print(f"{label:12} first ahead (3, 1 bits): {ahead}, "
          f"gross at 4096: {gross:.8f}, max error: {max_error:.2g}")
    return ahead


if __name__ == "__main__":
    C = (1 - entropy([0.01, 0.99])) / 4
    print(f"Fixed net limit: {49*C - 3:.12f}, persistent rate gap: {C/2:.12f}")
    fixed = check("fixed", lambda t: 1 / 50, lambda t: (49 / 50) ** t)
    assert fixed == [16, 5]
    check("harmonic", lambda t: 1 / (t + 49), lambda t: 49 / (t + 49))
    check("persistent", lambda t: 24 / ((t + 24) * (t + 47)),
          lambda t: (t + 48) / (2 * (t + 24)))
    print("All checks passed.")
