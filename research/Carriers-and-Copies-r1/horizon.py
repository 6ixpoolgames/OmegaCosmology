"""Explore the finite optimum, in log space. Requires NumPy.
The proof and the integer certificates in verify.py do not use these decimals.
Run with -I -B.
"""
from pathlib import Path
from math import log2
from runpy import run_path
import numpy as np

src = run_path(str(Path(__file__).with_name("verify.py")))
k, cost = src["K"], src["PRICE"]
total, f3 = src["ceiling"]()
f = log2(f3)/3
counts = src["all_paths"]()
ln = np.array([log2(w) if w else -np.inf for w in counts])
idx = np.arange(len(ln))
turns = np.arange(k)[:, None]+idx
n, r = divmod(turns, k)


def update(value, price):
    # V is the advantage over the optimal inactive tree.
    future = np.where(n == 0, 0., (n-1)*value[0]+value[r])
    logs = ln + future
    scale = logs.max(axis=1)
    centered = logs-scale[:, None]
    mass = np.exp2(centered).sum(axis=1)
    out = np.maximum(0., scale+np.log2(mass)-price-f)
    probs = np.exp2(centered[0])/mass[0]
    assert np.isclose(probs.sum(), 1)
    means = probs@idx
    h = np.log2(mass[0])-probs[np.isfinite(ln)]@(future[0, np.isfinite(ln)]-scale[0])
    p = np.bincount(idx//k, weights=probs)
    loss = centered[0][idx//k != np.argmax(p)]
    edge = loss.max()
    log_loss = edge+np.log2(np.exp2(loss-edge).sum()/mass[0])
    return out, (means, h, p, log_loss)


if __name__ == "__main__":
    for price in (cost, 595, 596):
        print(f"Preparation price {price} bits. Values from zero carry.")
        print("n   tree gain   current net   parts   P(0), P(1), P(2), P(3)   log2(other than mode)")
        v = np.zeros(k)
        for remaining in range(1, 9):
            v, (m, h, p, e) = update(v, price)
            if v[0] == 0:
                print("Inactive optimum on every horizon by backward induction.")
                break
            assert np.all(np.diff(v) >= -1e-7) and v[-1] < 2*v[0]
            print(f"{remaining} {v[0]:12.3f} {h-price-f:10.3f} {m:9.3f}   "
                  + " ".join(f"{x:.6g}" for x in p)+f"   {e:.3f}")
