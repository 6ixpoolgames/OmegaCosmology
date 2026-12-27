"""Check the two foundation comparisons by summing the 33 condition classes."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isclose, log2

eps = F(1, 2**14)
triple = {(u,v,u^v^e): (eps if e else 1-eps)/4
          for u,v,e in product(range(2), repeat=3)}
for i,j in combinations(range(3), 2):
    pairs = defaultdict(F)
    for outcome, mass in triple.items():
        pairs[outcome[i],outcome[j]] += mass
    assert len(pairs) == 4 and set(pairs.values()) == {F(1,4)}
deficit = 3 + sum(float(p)*log2(p) for p in triple.values())

rows = []
for high in range(33):
    p = F(comb(32,high), 2**32)
    high_matches = min(high,16)
    low_matches = min(32-high,16)
    matches = high_matches + low_matches
    missed = 32-matches
    recipient = 63*matches-8
    sender = 16*16+2*matches+missed
    affected = 18*high_matches+2*low_matches
    assert recipient+sender == 2328-64*abs(high-16)
    rows.append((p,recipient,sender,affected,64*missed))

change_r = sum(p*r for p,r,_,_,_ in rows)-58*32
change_s = sum(p*s for p,_,s,_,_ in rows)-32
changed = sum(p*k for p,_,_,k,_ in rows)
new = float(change_r+change_s)-float(changed)*deficit
assert isclose(new, -0.636234226534043, abs_tol=1e-10)
print("Local gains and joint change under correlated triples:",
      *(round(float(x),6) for x in (change_r,change_s,new)))

def scores(joint, extra):
    mean = coincidence = F(0)
    for p,r,s,_,z in rows:
        f = (r+s if joint else 1888) + (z if extra else 0)
        mean += p*f
        coincidence += p/(1 << f)
    # Subtract the logs before converting. The probability can underflow a float.
    h2 = log2(coincidence.denominator)-log2(coincidence.numerator)
    return float(mean), h2, (float(mean)+h2)/2

for extra in (False, True):
    h,h2,j = (a-b for a,b in zip(scores(True,extra),scores(False,extra)))
    assert isclose(h, float(change_r+change_s))
    assert (j >= h-1e-10 if extra else (j < -128.15 and h2 <= -553+1e-10))
    print("Common device:", extra, "differences H, H2, J:", *(round(v,6) for v in (h,h2,j)))
