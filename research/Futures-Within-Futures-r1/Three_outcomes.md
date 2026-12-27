# How small can the ethical comparison be?

*Omega Cosmology · Working theorem · 21 December 2026 · Developed with Sol*

[Profiles and pairing](Futures_within_futures.md) · [Checks](checks.txt) · [Code](verify.py)

**Every strict finite Shannon comparison is a finite chain of strict improvements involving at most three histories at a time, when all intermediate laws and overlapping comparisons are available.** Two histories at a time do not suffice.

### The test

At one present and one end, consider complete histories in a finite alphabet. Take a transitive strict order. Suppose a change affects at most three histories while keeping their total probability $m>0$ fixed and every other consequence unchanged. If the conditional distribution inside those histories has strictly greater Shannon lushness, prefer the change. This includes a change on two histories. By the chain rule the whole entropy change is $m$ times the conditional entropy change.

This is an ethical premise for a restricted class of comparisons. It asks for no numerical moral scale, smoothness, preference on ties, or rule about correlation. It assumes that the relevant groups can be treated as continuations. A selectable conditional branch gives a direct interpretation. An arbitrary union of histories need not be a reachable decision point. Applying the test to all overlapping groups is extra structure.

### Why two fail

Rank complete distributions by $-\sum_i p_i^2$. At fixed mass every move on two histories that strictly increases entropy moves toward equality and strictly improves this score. Yet changing $(.64,.16,.16,.04)$ to $(.63,.17,.17,.03)$ raises this score while lowering Shannon entropy. The first distribution is independent with both margins $(.8,.2)$. The second has the same margins and strictly positive mutual information.

The following chain reverses that change. Each step alters only three entries.

| Law | 1 | 2 | 3 | 4 | Bits |
|---|---:|---:|---:|---:|---:|
| Start | .63 | .17 | .17 | .03 | 1.440884 |
| Intermediate | .635130352 | .16 | .17 | .034869648 | 1.442370 |
| End | .64 | .16 | .16 | .04 | 1.443856 |

The intermediate law need not satisfy a physical restriction fixing both margins. This is exactly where the domain matters.

### Local construction

Near an interior nonuniform law choose two unequal coordinates $a,b$. In place of those coordinates use total mass and entropy. With the sum fixed the derivative of entropy with respect to $p_a$ is $\log_2(p_b/p_a)\ne0$. Thus the other coordinates and the entropy give local coordinates on the simplex. Take a small open box in these coordinates.

Given two laws in the box with a strict entropy increase, change each differing non-anchor coordinate to its final value in turn, raising entropy by equal positive fractions of the required increase at each step. The two chosen coordinates adjust uniquely within the box. Each step affects at most three histories and raises conditional entropy there. If only the anchor pair differs, use a single step. Transitivity establishes the comparison.

### From local to global

First let $p,q$ be positive, $H(p)<H(q)$, and $q$ nonuniform. Choose a largest coordinate $i$ of $p$. If $q_i$ is not largest, swap it with a largest $q_j$, then shift a sufficiently small extra amount from $j$ to $i$. Call the result $q'$. It has $H(p)<H(q')<H(q)$ and returning to $q$ is one strict two-coordinate improvement. This uses no preference about a pure permutation. Otherwise set $q'=q$.

Take $m$ strictly between $H(p)$ and $H(q')$. For each endpoint $x=p,q'$ move toward the point mass at $i$ along $z_x(t)=(1-t)x+t e_i$. Entropy falls strictly as $t$ increases, because $i$ is a largest coordinate. Now mix $z_x(t)$ toward uniform just enough to reach respectively

$$
(1-t)H(p)+tm,\qquad
m+(1-m/H(q'))H(z_{q'}(t)).
$$

Both targets lie between the current entropy and the uniform entropy. The mixing amount is unique and continuous by strict increase toward uniform. The paths meet at $t=1$ at the same mixture of the point mass and uniform of entropy $m$. Follow the first path forward and the second backward. Entropy strictly increases throughout. All points are positive and nonuniform. Compactness gives a finite subdivision with each piece inside one local coordinate box. Apply the local construction to each piece.

If $q$ is uniform, precede it with an arbitrarily small imbalance on one pair. If $p$ has zeros, introduce tiny positive masses one at a time by splitting a positive mass, with total entropy gain below the gap. If $q$ has zeros, work backward. It has at least two positive entries. Move a little probability from the smaller of two to the larger, with either choice allowed at equality. This lowers entropy. Take a sufficiently smaller positive mass from the donor for one zero entry. By continuity the net change still lowers entropy. Repeat finitely, keeping the total decrease below the remaining gap. Reversing these steps adds strict three-coordinate improvements at the end. This proves the claim including the boundary.

### What remains

For each concrete pair of policies a single feasible chain suffices. A physical system need not allow one. On a tree with only its original branches available, even accepting Shannon at every proper descendant is compatible with reweighting the branches at the root. For example $H(p)+\sum_i p_i^2 H_i/\sum_jp_j^2$ honours each strict conditional improvement at fixed root weights. It privileges the original first fork. Overlapping substitutions prevent that escape on the full domain.

The theorem locates the difficult ethical judgment in a three-way trade. For ordered probabilities $x>y>z$, move $a$ units of probability from the middle to the largest and $b$ from the middle to the smallest. The first-order balance is $b\log_2(y/z)-a\log_2(x/y)$. One move concentrates access while the other spreads it. The theorem reduces the scope of the premise. It does not establish that premise from caring alone.
