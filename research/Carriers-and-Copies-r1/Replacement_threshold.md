# How much must a survivor produce?

*Omega Cosmology · Research note 62 · 19 December 2026 · Book I §§8–10 · Book II §4*

**Replacement imposes a lower bound on the gain in whole-field breadth for the physical interaction of note 60. The bound is sharp in a family of larger installations. The dividing line is the amount of productive activity that continued transmission actually requires.**

In one finite example with 837 components per copy, uniform loading dies out. Two inherited rules can both sustain descent on this same hand. Even the best unassisted use is beaten by the faster rule. The slower rule loses even to uniform release on a board with the same fixed coupling. Both comparisons include every failed line.

[Physical apparatus](Carriers_and_copies.md) · [Optimisation](Future_builders.md) · [Bounds](checks.txt) · [Numerical example](lineage.txt)

## 1. The boundary

Use two carriers, four sites, two contacts per round and the last eight rounds of alternating couplings from [note 60](Proofs.md). Allow the number T of rounds to increase by lengthening the horizontal prefix. Let $k/T\to\rho$ where k components complete a copy. Let the cost of using a template in bits divided by T tend to $\chi$. Provide enough common child places for the maximum possible offspring on each finite board. In this note every living template attempts to transmit. The fixed contact has delivery probability $a=0.4014249667\ldots$ when a carrier can move. Its extra conditional entropy is $g=0.5190414119\ldots$ bits. Put $\beta=g/a$.

Compare two possible baselines separately. In each comparison every board without an active template runs that same baseline, including all unused child boards.

| Reference without a template | Its entropy per round above the two neutral bits in the limit, D | Critical $\rho$ at $\chi=1/48$ |
|---|---:|---:|
| Uniform loading, same fixed interaction | $4g/3$ | 0.55135 |
| Best loading with at most two thirds initially separated, followed by any permitted contact control | $(4/3)\log_2(3/2)$ | 0.61932 |

For the first row uniform occupancy is stationary. The exact entropy before the extra preparation stock is $\log_2 6+2T+4Tg/3$. For the second row the ceiling in §3 of the proofs gives the indicated upper rate. Uniform loading and choosing uniformly among the legal products during the horizontal prefix give the matching lower rate. Only a bounded number of tail rounds remain.

Write $C_n$ for the number of engaged jobs in n seasons. The score here is the difference of the joint history entropies on the full common tree, divided by $T\mathbb E C_n$. This denominator measures the return per active job-round. It preserves the sign against the reference. It would be inappropriate to compare two programmes by their normalised scores alone when they activate different numbers of jobs.

For $0<\rho<2a$ the sharp lower limit over growing lineages with this interaction is

$$
\boxed{\beta\rho-D-\chi.}
$$

First take the long-run limit on each supplied board design, then increase T. The bound applies whenever the expected number of engaged jobs diverges from fixed initial stock. The constructions approaching the bound have strictly positive probabilities of survival and expected populations growing geometrically at each fixed T. No common minimum growth factor above one is imposed. The equality boundary gives no strict sign at finite size.

At $\chi=1/48$, a demand between about 0.61933 and $2/3$ has three properties. Uniform loading under the fixed interaction dies out. Persistent use of this interaction eventually beats even the stronger rival. Repeating the fully controlled one-job breadth optimum can itself sustain descent, since its mean production per round tends to $2/3$ with vanishing failure probability. The finite choice $960/1536=0.625$ in note 60 lies inside this interval.

A lower component requirement makes survival easier. It can simultaneously weaken the conclusion about what survival guarantees for the rest of the field.

## 2. A finite case where the signs differ

Fix $T=1536$, $k=837$, $b=32$. Start with one template without spare parts. Keep the stock, the four possible child boards, route law, contacts and deadline common to all arms. In the following comparison use uniform loading and the fixed contact on every unoccupied board.

* **Uniform release even with a working template.** Mean delivery is $4Ta/3<k$. The total expected weight of parents and spares contracts. Eventual extinction has probability one.
* **Always separate.** Use a fixed initial placement in a common column. Its horizontal prefix adds $2(1528)g$ bits. Allowing the reference the full launch and all its production, and paying for engagement, leaves a gain greater than **488.60 bits per active job**. The initial prefix alone gives a positive probability of sustained descent.
* **Separate when work is in progress.** When a partial assembly has arrived, use the same separated launch. When no spares have arrived, separate with probability q and otherwise begin with both carriers in a fixed row. The two physical placements record this choice. Choose q by §3 so the expected population grows at asymptotic factor 1.001 per generation. The limiting upper bound on gain is **below −3.87 bits per active job**.

A [numerical evaluation](lineage.py) gives $q\simeq0.00464788$. About 68.09% of expected late jobs begin separated, including all jobs carrying spare parts. The estimated gains of the two growing rules are about +494.04 and −12.04 bits per active job. The proof of opposite signs uses the more conservative bounds and the exact definition of q. The weak rule was constructed to test necessity. Its frequency in a natural population is unknown.

The faster rule also beats the best rival from the second row when that programme runs on all unoccupied boards. Its prefix gain minus the loss of launch and preparation is already sufficient by [the ceiling](Proofs.md).

## 3. Build a growing rule close to replacement

An assembly with carried amount $r\in\{0,\ldots,k-1\}$ has weight $v_r=1+r/k$. Order the mean offspring matrix with zero carry first. Entry $B_{rs}$ counts the expected children in state s of a parent in state r. For the preceding rule,

$$
B(q)=
\begin{pmatrix}
q A&q b_0\\
c&D_0
\end{pmatrix}.
$$

Here $b_0$ is a row vector and c a column. The four blocks at $q=1$ are computed with a separated launch. A jammed zero-carry parent cannot reproduce, since it has at most 16 deliveries in the terminal rounds. This explains the factor q in precisely one row.

For large enough T in the scaling above, and in the finite example, $k>16$ and $2k-1\le2(T-8)$. For any initial and target spares r and s, a separated parent can deliver exactly $k-r+s$ components with positive probability in the prefix and none in the tail. This makes one child in state s. Thus $B(1)$ is strictly positive. At most one child can carry a positive remainder. There is a strictly positive probability of no delivery, so each row sum of $D_0$ is below one.

Under separation the delivery count in the prefix is binomial with $2(T-8)$ trials and probability a. Its mean exceeds k by a linear margin for $\rho<2a$. Its variance is at most $T/2$. The probability $f_T$ of fewer than k deliveries in this prefix tends to zero by the variance bound. Consequently $B(1)v\ge(1+\eta)v$ for some $\eta>0$ and all large T by [the test for carried work](Proofs.md). In the finite example the mean surplus in weight exceeds 0.46 and $v_r<2$, so $\eta=0.23$ suffices.

For any $1<\lambda<1+\eta$ put

$$
u=(\lambda I-D_0)^{-1}c,\qquad
q=\frac{\lambda}{A+b_0u},\qquad h=\begin{pmatrix}1\\ u\end{pmatrix} .
$$

The inverse is the convergent nonnegative series $\sum_{m\ge0}D_0^m/\lambda^{m+1}$. Since $c+D_0 v_{+}>\lambda v_{+}$, where $v_{+}$ omits the first entry, we have $u>v_{+}$. The first row of the same growth inequality then gives $0<q<1$. Direct multiplication gives $B(q)h=\lambda h$.

The h-weight has a positive uniform drift over the finite state set, and individual offspring weights are bounded. The exponential estimate in §4 of [the proofs](Proofs.md) therefore gives positive survival probability. For expected counts, the matrix

$$
P_{rs}=\frac{B(q)_{rs}h_s}{\lambda h_r}
$$

is strictly positive and row stochastic. Every row has a common positive uniform component. Acting repeatedly on any vector shrinks its range geometrically, while the lower and upper extrema move inwards. Thus $P^n$ applied to the vector with entries $1/h_s$ converges to a positive constant vector. It follows by the diagonal change of variables that expected population size is asymptotic to $c_*\lambda^n$ for $c_*>0$. In particular, with $V_n$ the total weight of living parents and spares,

$$
\limsup_n\frac{\mathbb E V_n}{\mathbb E C_n}\le 2(\lambda-1).
$$

No bound on the waiting time for convergence uniform in T or $\lambda$ is assumed.

## 4. Account for every lost part

Let $F_T$ be the entropy of the reference before releasing its preparation stock. Let $L_n$ now count all stranded components, including inherited parts lost with a failed parent. On every history from $V_0=1$ the material balance is

$$
\sum M=k(C_n+V_n-1)+L_n .
$$

Summing the conditional contact identity from [note 60](Proofs.md), including the launch entropy of each engaged job, gives the exact excess

$$
\Delta H_n=(2T+\beta k-F_T-b)\mathbb E C_n+
\beta k(\mathbb E V_n-1)+\beta\mathbb E L_n+
\mathbb E\sum_{\rm engaged} H_{\rm launch}.
$$

Stranded components have a positive sign here because the physical transfers that produced them occurred. Their reproductive failure is charged through the loss of descendants. Neither the components nor their histories vanish.

Dividing by $T\mathbb E C_n$ proves the proposed lower bound in the order of limits stated in §1. To show sharpness, engage the rule of §3. It uses at most one bit at launch. A jammed parent has no spare parts by construction and strands at most $16a$ units in expectation. A separated parent strands fewer than k on failure and fails with probability at most $f_T$. Thus

$$
\limsup_n\frac{\Delta H_n}{\mathbb E C_n}
\le 2T+\beta k-F_T-b+
1+\beta[2k(\lambda-1)+16a+k f_T].
$$

At 837 parts, $f_T<10^{-22}$ and $\lambda=1.001$ give the negative bound in §2. For the large-board result take $\lambda=1+1/T$ at sufficiently large T. Divide by T. The difference between this upper bound and the lower bound tends to zero. This proves sharpness without conditioning on eventual survival.

## 5. What one can infer

At a specified launch and contact law, the observable quantities are the required parts, actual deliveries, lost opportunities in preparation and the history entropy of the competing use. The reproduction threshold and the whole-field threshold can coincide, separate or leave a range in which selection for faster transmission changes the sign. The 837-part experiment shows why inability of the furnace to transmit a pattern cannot settle the comparison by itself.

The word *sharp* refers to the stated interaction, benchmark and order of limits. General contact control changes the cost per delivery. Requiring a fixed growth margin, excluding failed assemblies from the measurement, adding alternative uses of the charged deposits, replacing the scheduler or making the next board pay for fresh stock changes the problem. No universal threshold for the universe or inference about subjective wanting follows.

[Proof checks](verify.py) · [Results](checks.txt) · [Numerical policy](lineage.py) · [Output](lineage.txt). The numerical policy uses NumPy to propagate the occupation classes and solve the finite linear systems. The survival and sign proofs use analytic estimates and integer enclosures independently of that numerical solve.
