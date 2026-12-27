"""Check every uniform input of the displayed joint plan with exact fractions."""
from fractions import Fraction as F
from itertools import product


def workshop():
    before = [[F(0), F(0)] for _ in range(3)]
    means = [F(0), F(0)]
    bases = [F(0), F(0)]
    checks = F(0)
    for mode, local, best, tape in product(range(4), range(2), range(2), range(4)):
        rate = F(1, 64)
        event = int(tape == 0)
        selected = local if mode < 3 else best
        audit = mode < 3 and local == 0 and event
        net = 12 + 2*(selected == best) - 4*(mode == 2) - 10*audit
        checks += rate*audit
        before[max(0, mode-1)][event] += rate*F(2)**(9-net)
        for i in (0, 1):
            other = i*7*event
            means[i] += rate*(net+other)
            bases[i] += rate*F(2)**(-other)
    assert checks == F(3, 32)
    assert means == [9+F(37, 16), 9+F(37, 16)+F(7, 4)]
    assert before == [[F(15, 512), 5+F(5, 1024)],
                      [F(15, 64), 40+F(5, 128)], [F(3, 512), F(1, 512)]]
    assert bases == [1, F(385, 512)]
    scores = [sum(off+on/F(2)**(7*i) for off, on in before) for i in (0, 1)]
    assert scores[0] >= 3 > bases[0]
    assert scores[1] < bases[1]
    print("64 tape states checked. Shannon lead of displayed plan:", F(37, 16))
    print("J before and after for that plan:", *(str(x) for x in scores))
    print("J before and after for separate work:", *(str(x) for x in bases))
    print("After, decimal:", float(scores[1]), float(bases[1]))


if __name__ == "__main__":
    workshop()
