# How much margin does the last word require?

*Omega Cosmology · research note 37 · 14 December 2026 · Book I §14.4 · Book II §§13–14*

**Suppose ten carriers must convey six priorities. Two carriers may arrive late. The centre can still match local authorship if at most two timely carriers leave a separate record on the way. A third such record costs one symbol of whole-field breadth. This can happen on a run in which nothing arrives late.**

The result prices one form of authority. The centre can freshly select any combination of the priorities, and the resulting priorities must be the ones it selected despite the disturbances. All subsequent means can be delegated. A centre satisfied with a permanent charter can face a different price. [Note 36](../Revision-of-Ends-r1/Revision_of_ends.md) distinguishes these cases.

## 1. The common hand

A priority is an operative standard that survives changes of means. For example a regulator can be given a ranking of projects, observe which supplier can now realise each project and change suppliers while protecting its first priority. A change in the standard reverses a choice between incompatible projects even with the routes and evidence fixed.

Fix a prime alphabet size $q\ge n$. A symbol is a choice from $q$ perfectly distinguishable values and carries at most $\log_2q$ bits. Both arms are provided with the following.

- There are $n$ travelling systems of dimension $q$ each. The criterion must be installed before a deadline. Only $d=n-e$ arrivals are guaranteed. Long routes eventually deliver the remaining carriers too.
- There are $k\le d$ priority registers of the same dimension. They are prepared blank. Both sides have the apparatus to write them, to read them and to act on them afterwards.
- An external interaction copies the rail labels of a subset $J$ of the timely carriers into protected blank registers. Write $m=|J|\le d$ and $W$ for the values copied. This is an ordinary controlled addition of the occupation label. An observer need never read the copy. Its presence in the field matters.
- The late routes and copy locations are initially unknown to the sender. They are selected independently of the prepared command by a common physical process. Its record $F$ is kept. It may have correlations among locations. Condition on $F$ and reinsert its common entropy once.
- The priority word $G$ is fixed and recorded at the deadline. After the late arrivals there is time for a common reversible processing and readout stage, giving a final $n$-symbol record $R$ of all the carriers. The locations of the copies can be used at that stage. Neither $G$ nor $W$ can be overwritten.

Count $F,W,G,R$ jointly, with any common recorded context. Other operations are deterministic given these records or restored coherently. Delay is physical. A missing carrier does not disappear from the accounting. There is no uncharged classical draw of the original command or pre-shared receiver entanglement. An existing register which already specifies the command would have to be counted, as would fresh spare uses of the equipment.

**Local revision.** The priority registers can be set locally even over the centre's objection. The $k$ local writes, $m$ values copied on the way and $n$ final readings can all be fair and jointly independent conditional on $F$. Section 3 supplies a realisation. This attains the alphabet bound $(n+k+m)\log_2q$.

**Central revision.** After all shared preparation the centre can impose any of the $q^k$ combinations. The same commitment must determine the same word when any $d$ carriers arrive on time. Give the receiver arbitrary decoding, knowledge of the arrival pattern, the ability to react to the marks, and every local method for executing the selected priorities. Allow every coherent encoding on the carriers satisfying this requirement. In the ordinary run the command itself can be quantum mechanically variable. Each alternative in the encoding must still be delivered correctly. Replacing a missing order by a newly sampled local priority would be a different mechanism.

## 2. The bound

Define the spare capacity in symbols by $s=d-k=n-e-k$. For each pattern with $m$ copies, the exact shortfall of the best central scheme against the best local scheme in this apparatus is

$$
\boxed{\Delta H(m)=(m-s)_+\log_2 q.}
$$

One scheme attains the bound simultaneously for all placements. Thus for the actual law of the copy count $M$,

$$
\boxed{\Delta H=\mathbb E\big[(M-s)_+\big]\log_2q.}
$$

The derivation does not select the best scheme separately for each realised disturbance.

**Proof of the upper bound on central production.** First suppose exactly $d$ carriers arrive in time. Fix the $m$ copied values $w$. The copied carriers are now in definite rail states relative to that record. At most $q^{d-m}$ mutually distinguishable alternatives remain available in the other timely carriers. The decoder must be able to distinguish all the intended priority words compatible with $w$.

This last step also applies to quantum encodings. If a measurement delivers different answers with certainty for two states, its effect for the first answer is identity on the support of the first and zero on the support of the second. These supports are orthogonal. Conditional on $w$, even an entangled preparation gives the receiver states supported in a space of dimension at most $q^{d-m}$, since the late carriers are unavailable. A common blank or an uncorrelated local ancilla cannot improve discrimination. In a coherent sum of encoded alternatives the decoder cannot introduce an answer absent from every component, by linearity.

Consequently the pair $(W,G)$ occupies at most

$$
q^m\min(q^k,q^{d-m})=q^{\min(d,m+k)}
$$

distinguishable words. The final carrier reading has at most $q^n$ outcomes, even when it uses the entire earlier record. Subtract the resulting upper bound from the local alphabet ceiling.

**Why the deadline can matter even when every carrier arrives.** Require the same sender state and the same settled priority under any admissible late pattern, including for each marked set a pattern with just $d$ timely carriers containing that set. Whether a given command alternative can deposit $w$ is fixed by its preparation and the copy operation before the delays. That same pair must decode correctly on the smaller timely set. The support bound already applies. This reasoning would fail if the sender learnt the eventual delays before committing, if a second transmission could replace the first, or if some combinations of copies and delays were physically impossible.

## 3. An encoding that spends the minimum

Use arithmetic modulo $q$. Take $n$ distinct field points. Form the polynomial

$$
P(x)=\sum_{i=0}^{d-1} a_i x^i .
$$

The high $k$ coefficients specify the priority word. Use the low $s$ coefficients for variation compatible with that word. Send the $n$ evaluations. Any $d$ evaluations determine all the coefficients, since two different polynomials of degree below $d$ cannot agree at $d$ distinct points.

For the maximum-breadth run prepare a uniform coherent superposition of all $d$ coefficients, together with $e$ blanks. On a commanded run the high coefficients can instead be set to any prescribed values. The evaluation map is reversible on the prepared subspace. Complete its $d$ independent columns to an invertible $n$-dimensional linear transformation. This uses the same $n$ carriers. There is no additional record of the initial coefficients. Interpolation into the blank priority registers can be done reversibly while keeping the carriers.

With the high coefficients fixed, the $m$ copied values depend on the low coefficients by a matrix of rank $\min(m,s)$. This is the Vandermonde determinant on any square submatrix using consecutive initial powers and distinct points. Hence the joint entropy of the recorded pair $(G,W)$ is exactly

$$
\big(k+\min(m,s)\big)\log_2 q.
$$

The use of spare coefficients is established mathematics related to [Ozarow and Wyner's observation model](https://doi.org/10.1002/j.1538-7305.1984.tb00072.x) and the [threshold gap in ramp sharing](https://arxiv.org/abs/1808.02974). For Ω, every environmental copy counts. A repeated value carries less additional information when it is already determined by the priority word.

**Recover the full carrier contribution.** Conditional on the two records, the amplitudes are uniform with equal phase on the solutions of linear equations in the coefficients. Once the late carriers arrive, reverse the evaluation transform. Choose independent constraint rows and complete them to a basis. In those coordinates some carriers have definite values, including the original $e$ blanks. The others are uniform superpositions on free coordinates. Apply a discrete Fourier transform to the definite ones. Read every carrier in the coordinate basis. The conditional law of $R$ is uniform on all $q^n$ words. The choice of basis uses the locations and the known code, without reading the protected values.

For the local arm use the same transmitted state and external copying, with fresh independent priority writes at the projects. Any $m\le d$ evaluations are jointly uniform. The same readout construction now uses the constraints from $W$ alone. It attains the full local ceiling. This finishes the proof.

All operations are finite unitary permutations, preparations or controlled copies with terminal records. Prewire the finite decoding alternatives, use the delay and copy flags as controls, reverse unused work and pad both arms to the same schedule. For a finite block the carriers can meet at a common receiver before installation and reach the projects over fixed lines. Charge this routing time on both sides. The clock construction in [note 34](../Singleton-and-Renewal-r1/Singleton_and_renewal.md) is one implementation. Increasing the size of a block can increase the required time, alphabet and hardware. The formula is per block. No unbounded transmission speed is assumed.

## 4. A margin against the mean can fail

Take $n=10$, $q=11$, $e=2$, $d=8$, $k=6$. The two spare coefficients absorb any two marks. All six standards may still be freshly selected by the centre. A third mark reduces its best joint breadth by a factor of eleven. With a guarantee against only one late arrival the third mark would be covered. That difference can be measured on runs with no late arrivals.

Three laws give each of eight timely locations a one-quarter chance of leaving a record. They have the same expected number of copies.

| Physical pattern | Expected shortfall, symbols | Expected shortfall, bits |
|---|---:|---:|
| Exactly two uniformly chosen locations | 0 | 0 |
| Each location independently | 0.467194 | 1.616224 |
| A shared disturbance marks all eight with probability $1/4$, otherwise none | 1.5 | 5.189147 |

If only the mean $\mathbb E M=pd$ is known, the sharp bounds in symbols are

$$
(pd-s)_+\le \mathbb E[(M-s)_+]\le p(d-s)=pk.
$$

The first follows by convexity and is attained by mixing the nearest integers to the mean. The second follows from $(m-s)_+\le m(d-s)/d$ and is attained by the shared disturbance. Uniform choice of positions given the count preserves equal marginal probabilities. Under that last law the expected loss per priority stays $p$ symbols even with arbitrarily many spares, provided the *same event* still marks the entire enlarged set. Diversifying the physical routes could change the law.

### Repetition and pooling

For independent marks with probability $p$, put $M\sim\mathrm{Binomial}(d,p)$. The exact answer is a finite sum. At the mean, when $s=dp$ is an integer,

$$
\mathbb E[(M-s)_+]=dp(1-p)\Pr\{\mathrm{Binomial}(d-1,p)=s\}.
$$

Expand the positive part on $M>s$, use $m\binom{d}{m}=d\binom{d-1}{m-1}$ and condition the tail probability on the last draw. For fixed $0<p<1$ Stirling's formula gives leading size $\sqrt{dp(1-p)/(2\pi)}$. Below the mean by a fixed fraction the loss is at least linear in $d$. Above it by a fixed fraction the loss goes to zero exponentially. For $s/d>p$ bound it by $d\Pr(M>s)$ and minimise $d(1-p+p\exp(t))^d\exp(-ts)$ over $t>0$.

A finite block repeated with a positive expected loss has a positive expected loss per block, however small. If the common duration is $\tau$, divide by $\tau$ for the physical rate. Independent repeated preparations attain the sum. The upper bound applies after conditioning on the recorded past if the same constraints on fresh commands, side information and deadlines hold again.

Two separated regions each have two spare symbols. Four marks in the first region and none in the second cost two symbols. If the same physical stock can be pooled before the deadline, the four spares suffice. More generally

$$
\sum_i (m_i-s_i)_+\ge\left(\sum_i m_i-\sum_i s_i\right)_+ .
$$

A central organisation may be particularly good at pooling. A distributed one may be particularly good at allowing a local change of standard. Neither follows from the names of the organisations.

## 5. How much of the decision must be released?

Suppose exactly $d$ carriers are timely, and the receiver has a physical indication of the number of marks before the priority registers close. The sender still has no warning. Leave $\ell$ of the $k$ priority slots open to a fresh local settlement, with the count and the selected positions specified by the recorded pattern. The other $k-\ell$ must remain faithful to the central selection. The same receiver and writing gates are available to both arms. The choice of positions cannot carry an uncharged further message.

For the retained orders and the marks, the bound in §2 becomes $\min(d,m+k-\ell)$ symbols. Even crediting the other registers their full $\ell$ symbols, the deficit is at least

$$
\boxed{\Delta H(m,\ell)=(m-s-\ell)_+\log_2 q.}
$$

Equality is possible with the **same transmitted state as before**. Keep the highest $k-\ell$ coefficients as the orders still binding. The next $\ell$ coefficients now act as extra spare coefficients in the joint record of the retained orders and the marks. Do not copy them into a second archive. Write $\ell$ fresh fair local priorities in the released slots. Use the final carrier readout with the retained constraints. The Vandermonde argument applies with $s+\ell$ spare coefficients.

Thus the smallest number of fresh central selections to forgo to recover the ceiling is $(m-s)_+$. An ordered list of which decisions to release first can be set in advance. Hiding the nominally released decisions in an earlier binding instruction would leave them in the central count. The number of times a local writer happens to agree with the original proposal is irrelevant to who could settle it.

For the independent ten-carrier example the receiver sees more than two marks on about 32.15% of blocks. To reach full breadth on every block it releases an average of 0.467194 of the six decisions. If only one position can ever be released, the residual shortfall is 0.145737 symbols per block. Under the shared disturbance the receiver can achieve the ceiling by releasing all six on one block in four.

There are two readings of this construction. A receiver with a protected local right to revise the released standards can attain the bound. A preinstalled local generator which the centre has instructed to sample them can also attain it. Both give up the ability to impose that many **freshly selected** values from afar. The entropy proof cannot decide whether the local process wants anything of its own. A test of its ability to resist a later intervention is still required.

## 6. What the result buys, and what it cannot buy

**The price of margin.** For a hard guarantee against $e$ late carriers and $m_{\max}$ copies, this construction requires and suffices with $n\ge k+e+m_{\max}$, subject to its timing and alphabet conditions. At fixed $n,e$, raising the reserve by lowering $k$ relinquishes separately selectable priorities. It changes the target being matched. Buying a spare out of other production costs whatever that production would have contributed. With the disturbance law fixed, raising $s$ by one would save exactly $\Pr(M>s)\log_2q$ bits of the deficit. Extra carriers may themselves change that law.

**Whose decisions must be delivered?** The upper bound requires that each realised standard be deliverable as a fresh central selection. A single permanent end, one global veto, a set of correlated orders or orders already predictable from shared history can have much smaller requirements. An organisation can also commission a local process whose own physically generated priorities settle matters without a new instruction. If this is accepted as delegation of means, the controller need not pay the displayed price. If the process can uphold its own revision against every later objection, it passes the independence test of note 36.

**What if precision is optional?** A controller can allow failures, abandon some sites or accept a probability of disobedience. Its output records may even gain entropy on failure. Exact delivery over the specified disturbances is a class of feasible controllers being compared. It is not an extra ethical obligation. The proof makes no adverse judgement about a deliberate relaxation. Extra pre-positioned information, uncounted entanglement, a different recording basis or another route before the deadline likewise require a new calculation.

The result gives a physical reason why the capacity to replace many genuinely independent revisions can be fragile under uncertainty. It also exhibits a controller that knows nothing of the actual disturbance locations and matches the distributed optimum throughout a bounded region. The omnigenerative singleton in Book I must face both findings.

[Checks](checks.txt) · [Source](verify.py) · Run `python -I -B verify.py` with NumPy. The script checks finite encodings, all 11,520 timely-set and mark-set combinations in the ten-carrier example, conditional quantum readouts in a smaller case and the numerical comparisons.
