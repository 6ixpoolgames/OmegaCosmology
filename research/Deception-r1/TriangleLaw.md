# What can every smaller group miss?

*Proof and extension of [When can the three towns stay together?](Triangle.md)*

**There is exactly one way for two laws of binary station conditions to differ while agreeing on every proper subset. How much that hidden difference matters is determined by the response of the equipment to combinations of failures.** In a pool of identical spares the sign changes at every intermediate stock level.

## 1. The missing degree of freedom

Let $x_i=1$ mean that station $i$ **fails**. This reverses the readiness convention in the three-town table. Write $d(x)=\sum_i x_i$ for the number of failures. Let two laws $P,Q$ on $n\ge2$ bits agree on the joint distribution of every $n-1$ of them. For every setting of the other bits,

$$
(P-Q)(x_{-i},0)+(P-Q)(x_{-i},1)=0.
$$

Consequently the difference changes sign when any one bit changes. Starting at the all-working state gives

$$
\boxed{P(x)-Q(x)=c(-1)^{d(x)},\qquad c=P(0)-Q(0).}
$$

Conversely a difference of this form disappears under any proper projection. The only other restriction is that the two laws be valid probabilities. This is a statement about the fixed list of binary conditions. An observer given a collective reading, the controller setting or later production results can have different evidence.

Let $f(x)$ be the entropy of the rest of the complete history given the conditions, common to the two settings at each $x$. It can include optimal dispatch, adaptive policies, repair, further generations of construction and all remaining costs. When outcomes at unreachable $x$ need filling in, use the same specified continuation rule there. The entropy difference through the common end is

$$
\boxed{H_{\rm total}(P)-H_{\rm total}(Q)
=H(P)-H(Q)+c\sum_x(-1)^{d(x)}f(x).}
$$

This follows by conditioning on the retained station record. If two settings also change what can be done at fixed $x$, use their two different conditional entropies in the chain rule. The displayed simplification then need not hold.

Every term depending on a proper subset of stations cancels from the alternating sum by pairing states across a missing coordinate. Conversely write a function on the binary cube as a sum of products $\prod_{i\in S}x_i$ with real coefficients. Such an expansion always exists by writing each point indicator as a product of $x_i$ or $1-x_i$ and expanding. Only the full product survives the sum, with factor $(-1)^n$. Thus **the continuation contributes zero for every such pair of laws exactly when its entropy can be written as a sum of functions of proper subsets**.

The condition concerns the actual response. A physical mechanism can involve every station and still have zero alternating sum. Conversely, an additive objective can acquire a nonzero term through a shared limit on feasible actions.

## 2. Equal initial entropy, full support

Let a physical switch select even failure count with probability $p$ and odd with probability $1-p$. Generate $n-1$ fair bits and use the switch to set the last bit so the required parity holds. The switch state is recoverable from the complete record. It adds no second copy of its entropy. Use the same number of registers, contacts and available spares at all settings. All bits other than the stated draws are deterministic consequences. This is a specified causal source, with no claim of free preparation in a closed thermal system.

The resulting law $P_p$ is uniform within each parity class. Every proper subset has the uniform joint law, for every $p$. Any $0<p<1$ gives all $2^n$ conditions positive probability. Put

$$
H(P_p)=n-1+h_2(p),\qquad h_2(p)=-p\log_2 p-(1-p)\log_2(1-p).
$$

For the two settings $p$ and $1-p$ even the full input entropy is identical. The original A is $p=0$ and B is $p=1$ for three towns. This extends [the earlier parity comparison](../Local-to-Whole-r1/Readings.md) from the initial record to the following work.

## 3. Physical source of the reversal

Give $n$ stations a pool of $m$ interchangeable spare units. Each working station produces $W>0$ fresh bits. A failed station can work only if it receives a spare before the deadline. Use a common fixed operating charge $F$ if it can be met on every branch. With $1\le m<n$ take $0\le F\le W$. At zero spares take $F=0$ or subtract a charge from a separate common bank. Count no unused slot as a fresh result.

For $d$ failures an optimal plan serves $n-(d-m)_+$ stations. No other plan can cover more failures than the stock, and assigning units to failed stations in a fixed order attains this bound. For the pure even and odd settings write $V_E,V_O$ for expected net trials. The constant terms cancel and

$$
V_E-V_O=-\frac{W}{2^{n-1}}\sum_{d=m+1}^n(-1)^d\binom nd(d-m)
=\boxed{\frac{W(-1)^m}{2^{n-1}}\binom{n-2}{m-1}}.
$$

For the last equality write $(d-m)_+=\sum_{j=m}^{n-1}1[d>j]$. Pascal's identity gives $\sum_{d>j}(-1)^d\binom nd=(-1)^{j+1}\binom{n-1}j$. Summing this identity over $j$ and using it once more gives the result. For $m=0$ or $m\ge n$ the gap is zero. For the two full-support settings $p,1-p$ multiply the boxed difference by $2p-1$. The difference in the probability of operating all stations is likewise $(2p-1)(-1)^m\binom{n-1}m/2^{n-1}$ when $m<n$.

For five stations with $W=16$, the pure even-minus-odd leads as $m$ runs from zero through five are $0,-1,+3,-3,+1,0$ bits. Having more spares never reduces the output of a given plan. It changes which of two improving plans leads.

## 4. A cooperation verdict with no impossible initial branch

Use the three towns and $W=36,F=12$. Keep the switch probabilities fixed before commitment. If any pair withdraws, the marginal law of its own conditions is unchanged.

| Spares | Grand production $V(p)$ | Required to meet all pair claims | Stable before the draw exactly when |
|---:|---:|---:|---|
| 1 | $78-9p$ | $76.5$ | $p\le1/6$ |
| 2 | $87+9p$ | $90$ | $p\ge1/3$ |

These exact inequalities use divisible expected rights. For rational settings they can be realised by a sufficiently fine common schedule. Equal thirds are feasible with integer trials on every outcome. At the two test settings below, half-trial increments in a departing pair's expected shares already suffice to demonstrate strict instability where it occurs.

Compare $p=1/16$ and $p=15/16$. With one spare the first produces 77.4375 and the second 69.5625. With two the first produces 87.5625 and the second 95.4375. The stable choice reverses and its lead is 7.875 bits either way. The two settings have identical support, identical initial entropy and identical proper projections. Thus the old hollow triangle of impossible simultaneous readiness is gone, while the hollow triangle of departure claims survives in the losing arrangement.

## 5. Optimising over the switch

There is also a small but exact difference between the three towns' combined production and the proposed Omega ordering. Let $q$ be the chance of the **less productive parity class** at a given stock. Its conditional production is nine bits lower. If the control can set the bias of a single fresh physical draw directly, then up to a common constant

$$
H_{\rm total}(q)=h_2(q)-9q.
$$

The derivative on the interior is $\log_2((1-q)/q)-9$ and decreases strictly. The optimum has

$$
q^*=1/513,\qquad H_{\rm total}(q^*)-H_{\rm total}(0)=\log_2(513/512).
$$

The optimum satisfies the early participation test with either stock. Under equal sharing each town prefers the pure, more productive setting, which supplies $9/513$ more expected trials in total. The joint history instead gains about $0.002815$ bit from the mixed setting. When comparing the towns' own choice of policy rather than divisions at a fixed policy, the towns can jointly decline the mixed setting. No incentive to adopt it has been inferred.

The implementation matters. If a common retained random ticket is drawn anyway and a deterministic controller merely reuses that ticket to set the parity, the setting contributes no new entropy given the ticket. The term $h_2(q)$ then disappears from the **difference** and pure productive operation wins. A fixed extra preparation cost above the stated gain would erase it as well. The limit concerns an ideal adjustable source, not a general recommendation to introduce noise.

The main reversals require only two complementary settings. They survive a common retained input of the same entropy on both sides. They do not require access to the continuously adjustable switch in this last calculation.
