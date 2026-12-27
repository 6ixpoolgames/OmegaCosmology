# Which ethical comparisons survive every Hill order?

*Study 25 · [Programme](../Withdrawal-r1/Programme.md) · [Trust over time](Trust.md) · [Commitment, audits and voluntary cooperation](Workshop.md) · [Checks](checks.txt) · [Code](verify.js)*

**One institution can outperform another for every positive finite Hill order. In one important class we can give an exact test. For each plan the second institution can secure, the first must be able to secure at least as much further production in every circumstance with one feasible plan.** This condition is necessary as well as sufficient if the comparison must also survive every common addition to production contingent on the circumstance. For the actual world alone, there are more ways to win. A [reporting game](Trust.md) proves this even when a false report sometimes opens more futures.

The result concerns the consequences of a relationship after incentives, access and costs have been worked out. Its ethical use assumes the Omega thesis that a strict whole-field gain in lushness counts in favour of the change. Agreement across the family removes one uncertainty about that claim. It cannot establish ethical sufficiency.

## 1. What stays fixed

Start at one present with a common physical budget, endpoint and resolution. Let $x$ be a **retained** finite record of circumstances with the same positive probabilities $p_x$ under either institution. It can include physical random tapes. Omitting a real lottery to improve a score changes the comparison. An unrealised catalogue of possible plans supplies no probability mass.

A plan includes what participants will do in response to the arrangement. They may decline, verify, withhold contributions or exploit a fault. Use only admissible plans under the stipulated responses. A policy can condition on $x$ only to the extent allowed by its information and timing. A menu gives the choices available at the common present. Different equilibrium selections, costs, hidden side effects or reactions to a test require recalculating the menus. All sets in this note are finite.

First suppose that under a plan $a$, conditional on $x$, the whole remaining record has $m_a(x)\ge1$ equally likely distinct outcomes. Write $w_a(x)=\log_2 m_a(x)$ in bits. Fresh fair trials, including any reserve work left after charges, are one implementation. A copy of a recorded result adds no new outcome. Counts quoted relative to a reserve must restore the same reserve before exponentiation.

An independent additional device can read $x$ and produce a common conditional record $K_x$ with no effect on incentives, earlier actions, or the resources available to the plans. It can use its own stock. Its conditional law is identical in the two arrangements. Its output is retained. Allowing every such finite device is a test of independence from surrounding activity. A single actual experiment may allow far fewer devices.

For a finite law $P$ let $H_q(P)=\log_2 D_q(P)=(1-q)^{-1}\log_2\sum_i P_i^q$ for $q>0$ other than one. At one use Shannon entropy. Write $V_A(q,K)$ for the highest whole-record $H_q$ among actual plans in menu $A$. The scalar order is common to both alternatives in any one comparison. An order selected by a particular bottleneck in [Study 24](../Network-Orders-r1/Cuts.md) need not govern the entire field.

## 2. The exact worst shortfall

For any two menus define the directed difference in bits

$$
d(B,A)=\max_{b\in B}\min_{a\in A}\max_x [w_b(x)-w_a(x)].
$$

This is signed. Negative values guarantee a positive margin for A. The order of the operations matters. A may answer a rival plan with a different feasible plan. It cannot wait to learn which circumstance actually occurs before deciding which plan to have installed.

**Theorem.** Under §1,

$$
\boxed{\sup_{0<q<\infty,\ K}\big[V_B(q,K)-V_A(q,K)\big]=d(B,A).}
$$

In particular, A weakly wins across all orders and all common additions exactly when every B plan has **one** A answer matching or exceeding it at every $x$. A shortfall of $d>0$ is the smallest uniform increase in log production that would close the gap if divisible gains could be implemented. With whole fair trials one rounds the required positive supplement up. A large value of $d$ on a rare branch need not describe the ranking in the actual experiment.

### Upper bound

For each $b$ take the corresponding minimising $a$. The identity

$$
2^{(1-q)H_q(a,K)}
=\sum_x p_x^q\,2^{(1-q)w_a(x)}\sum_y K_x(y)^q
$$

is increasing in each $w_a$ after converting the whole expression back to bits, even when $q>1$. Adding the same number to all $w_a$ raises the score by that number. At one the expression in bits is $H(p)+\sum_x p_x[w_a(x)+H(K_x)]$. Thus $H_q(b,K)\le H_q(a,K)+d$ in every case. Optimising proves the bound.

### Lower bound

Fix a $b$ attaining the outer maximum. Give the additional device

$$
k_x=\left\lceil Lp_x/m_b(x)\right\rceil
$$

equiprobable answers on circumstance $x$, for a common positive scale $L$. This is one device fixed against **all** of A's plans. Its answers almost equalise the individual terminal weights of $b$. If $\ell_x=\log_2[m_b(x)k_x/p_x]$, then $\ell_x=\log_2 L+o(1)$ uniformly in $x$ as $L$ grows.

The limit of $H_q$ at high order is minus the log of the largest atom. It is $\min_x\ell_x$ for $b$ and $\min_x(\ell_x+w_a(x)-w_b(x))$ for $a$. The latter, even maximised over $a$, is $\log_2 L-d+o(1)$. Wait first for the finite device to be chosen, then take a sufficiently large **finite** order. The gap approaches at least $d$. No infinite device or infinite order is required to demonstrate a strict reversal. This proves equality.

A finite estimate makes the test constructive. Put $\eta=\log_2(1+\max_x m_b(x)/(Lp_x))$. Each $\ell_x$ is within $[0,\eta]$ above $\log_2 L$. For $q>1$, $H_\infty\le H_q\le qH_\infty/(q-1)$ by bounding the sum of powers with the largest atom. Therefore the test gives a gap of at least

$$
d-\eta-\frac{\log_2 L+\eta-d}{q-1}.
$$

If arbitrary conditional devices cannot be built, the upper bound survives. The converse only applies over the stated test family. Compare [Study 17](../Ethical-Geometry-r1/Assessment.md), which let a downstream device read the entire earlier history. Here it reads just $x$. The theorem determines the size of a possible shortfall even though the remaining production can be hidden from that device.

### A conflict no average can repair

With two fair calls, A chooses beforehand between producing $(2,0)$ and $(0,2)$ fresh bits. B supplies $(1,1)$. Each call is individually better served by some A plan. A fair mixture of the two output vectors even matches B's mean in each circumstance. The shortfall $d(B,A)$ is one bit. At Shannon the two arrangements tie. At higher orders B wins, and its lead tends to one bit. At lower orders A wins. Giving A a timely switch that actually selects the right action changes the feasible set and the answer.

## 3. What still works with unequal probabilities and quantum records

Suppose the record inside each $x$ has arbitrary conditional spectrum $P_{a,x}$. It can be a classical history law or the spectrum of a normalised density matrix for the prescribed record. The full record must retain orthogonal sectors $x$. A common device appends a conditionally independent factor on these sectors. An interference experiment that invalidates the sector decomposition must be handled by [the joint history law](../Causal-Records-r1/Histories.md).

A strong sufficient condition is that an A plan makes the conditional spectra at least as spread as the corresponding B plan in every circumstance. Concretely, at every rank $k$ the sum of A's largest $k$ conditional weights is at most B's. This is majorization with zeros padded. It implies $H_q(A_x)\ge H_q(B_x)$ at every positive order, strictly at every finite one if the sorted spectra differ. See [the elementary proof](../Causal-Records-r1/Order.md) and [Watrous on spectral majorization](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf). The direct sum formula then proves the whole comparison for all common additions. A genuine splitting of recorded alternatives suffices. Majorization is stronger than just agreement across Hill orders.

For two **fixed** plans, agreement on every common addition and every order is equivalent to conditional agreement at every order in every $x$. Sufficiency follows by summing. For necessity at $q<1$, give the chosen circumstance ever more common equiprobable descendants. At $q>1$, give them to every *other* circumstance. The chosen term then determines the sign of the difference of the power sums. Continuity supplies the conditional Shannon inequalities at one.

For menus and arbitrary spectra a sharper test is available. For fixed $q\ne1$ define

$$
f_{q,a}(x)=\operatorname{sgn}(1-q)\sum_i P_{a,x}(i)^q .
$$

A weakly wins every common addition at this order exactly when **for each** $b$ there are nonnegative weights $\lambda_a$ summing to one such that

$$
\sum_{a\in A}\lambda_a f_{q,a}(x)\ \ge\ f_{q,b}(x)\quad\text{for every }x.
$$

Indeed the common device supplies coordinate weights $p_x^q k_x^{1-q}$. Their normalised directions are dense in the positive simplex. To approximate a target direction $s$ take integer counts close to $(C s_x/p_x^q)^{1/(1-q)}$, sending $C$ to infinity below one and to zero above it. Zero directions follow by closure. If the displayed criterion holds, at least one actual A plan meets the weighted comparison. Otherwise a separating hyperplane between $f_{q,b}$ and the downward closure of the convex hull of the A vectors has a nonnegative normal, and some finite device strictly favours $b$. The convex weights prove an inequality. No unpriced physical randomiser has been added. Taking this test at all $q\ne1$ covers one by continuity for each finite device.

## 4. Varying orders, time and ethics

There is a sufficient condition even if orders vary within a record tree. For a node with common outgoing probabilities $p_i$ combine child log breadths $v_i$ by the displayed direct sum rule in §2 without $K$. Choose any finite positive order at each node, common to the two alternatives at corresponding nodes. The rule is increasing in every positive-weight child and commutes with a uniform translation in bits. Thus a leaf-by-leaf gain of at least $g$ passes up to the root by induction. A flat bank of fair bits has the same value at every order. The institutional guarantee in §2 survives such local reweighting on a common tree. This does not assert that arbitrary local choices define a unique grouping-independent measure. If policies change the tree, probabilities or the rule used at corresponding nodes, prove the comparison anew.

A strict gain at a finite horizon may leave the asymptotic rate unchanged. A fixed programme that obtains the same uniform gain on successive blocks of a retained common input stream earns at least the sum of those gains when the conditional output counts multiply. A fresh best plan chosen retrospectively for each horizon would not prove this.

The theorem puts a boundary around an order-invariant part of Gradient Ethics. In the examples, truth, credible refusal, restraint and memory change the production that one feasible arrangement can secure together. None receives a separate premium. A verdict can survive every positive Hill order and still depend on the admissible responses, which physical records count and what follows them. The framework's [ethical sufficiency question](../Common-Surface-r1/Common_surface.md) remains distinct.
