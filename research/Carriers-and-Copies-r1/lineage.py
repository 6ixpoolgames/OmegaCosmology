"""Numerical construction for 837 components in note 62. Requires NumPy.
Run with -I -B. The exact policy uses the resolvent in the note.
"""
from math import log2, sin, sqrt, pi
import numpy as np

k, L, T, target = 837, 1528, 1536, 1.001
a = sin(pi/(2*sqrt(2)))**2/2
g = -2*a*log2(a)-(1-2*a)*log2(1-2*a)-1
# A separated start in a common column. Count deliveries and their parity.
p = np.array([1.])
for _ in range(2*L):
    p = np.convolve(p, [1-a, a])
v = np.zeros((3, 2*T+1))
v[1, :2*L+1:2], v[2, 1:2*L+1:2] = p[::2], p[1::2]
for blocked in (1, 0)*4:
    x = np.zeros_like(v)
    for i in range(3):
        if i == blocked:
            x[i] += v[i]
        else:
            x[i] += v[i]*(1-a)**2
            x[3-blocked-i, 1:] += v[i, :-1]*(2*a*(1-a))
            x[i, 2:] += v[i, :-2]*a*a
    v = x
mass = v.sum(axis=0)
assert abs(mass.sum()-1) < 1e-12
mass /= mass.sum()
# First child inherits the residue. Every other child has zero spare units.
B = np.zeros((k, k))
for r in range(k):
    totals = r+np.arange(len(mass))
    counts = totals//k
    B[r] = np.bincount(totals % k, weights=mass*(counts > 0), minlength=k)
    B[r, 0] += mass@np.maximum(counts-1, 0)
R = target*np.eye(k-1)-B[1:, 1:]
h = np.r_[1., np.linalg.solve(R, B[1:, 0])]
q = target/(B[0]@h)
assert 0 < q < 1 and h.min() > 0
B[0] *= q
assert abs(B@h-target*h).max() < 1e-9
p = np.r_[1., np.linalg.solve(R.T, B[0, 1:])]
p /= p.sum()
assert abs(p@B-target*p).max() < 1e-10
sep = 1-p[0]*(1-q)
# The jammed prefix gives no deliveries. The tail begins in the row class.
z = np.array([1., 0., 0.])
jam_mean = 0.
for blocked in (1, 0)*4:
    jam_mean += 2*a*(1-z[blocked])
    active = [j for j in range(3) if j != blocked]
    flip = 2*a*(1-a)
    z[active] = (1-flip)*z[active]+flip*z[active[::-1]]
split_mean = mass@np.arange(len(mass))
mixed = sep*split_mean+(1-sep)*jam_mean
entropy = -q*log2(q)-(1-q)*log2(1-q)
gain = p[0]*entropy+g/a*mixed-log2(6)-4*T*g/3-32
print(f"Separation at zero carry {q:.12f}, at positive carry 1")
print(f"Expected population multiplier {target:.3f}")
print(f"Limiting fraction of expected population with zero carry {p[0]:.9f}")
print(f"Separation on all jobs {sep:.9f}")
print(f"Mean deliveries from separated or blocked launch {split_mean:.8f}, {jam_mean:.8f}")
print(f"Slow gain against uniform rival per active job {gain:.8f} bits")
print(f"Always separated gain {(g/a)*split_mean-log2(6)-4*T*g/3-32:.8f} bits")
assert gain < -3.87
