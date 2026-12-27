# How much time does a bit buy before a deadline?

*Omega Cosmology · research note 29 · 14 December 2026*

**One bit shared between two equally likely sites guarantees a year of extra operation under annually doubling pressure only if there are at least two years available beyond the usual failure date. With one year available the guarantee is six months.** The unrestricted result in Book I §13.3 is exact. A separate end to service changes how the pressure is best distributed.

## 1. An exact finite calculation

Keep the mechanism of [note 13](../Persistence-and-Caring-r1/Persistence_and_caring.md). One of $m$ independent installations will be used, with probabilities $p_i>0$. A unit burden is assigned in shares $q_i\ge 0$, summing to one, before the draw. Its intensity doubles once per unit time. No later transfer is possible. The criterion is the smallest *mean* extra service time over such assignments.

Measure time from failure under the full burden. First give all sites the same threshold. An independent deadline leaves $\ell\ge0$ doublings beyond that failure date. A site with no burden lasts to the deadline. All logs are base two.

$$
F_\ell(p)=\min_{q}\sum_i p_i\min\{\ell,-\log_2 q_i\}.
$$

Sort $p_1\ge\cdots\ge p_m$ and let $P_k=\sum_{i=1}^k p_i$. Then

$$
\boxed{ F_\ell(p)=\min_{0\le k\le m}
\left\{P_k H(p_1/P_k,\ldots,p_k/P_k)+(1-P_k)\ell\right\}. }
$$

For $k=0$ read the candidate as $\ell$. To implement a winning positive $k$, assign the first $k$ sites shares $p_i/P_k$ and the others zero.

**Proof.** For a fixed set of shares, matching the largest shares to the largest probabilities minimises the mean. Exchanging two out-of-order assignments proves this directly. In this order the sites charged their logarithmic time form a prefix. Equivalently one can minimise jointly over sorted shares and a cut $k$, charging the first $k$ logarithmic time and all others the deadline. For each fixed $k>0$, move the whole burden to that prefix. The cross-entropy inequality in Appendix A.6 gives the stated proportional allocation, which already respects the order. Minimisation over $k$ finishes the proof. Clipping again at the winning allocation cannot improve on the joint minimum.

The smallest common allowance yielding the entire unrestricted $H(p)$ is therefore

$$
\ell_*=\max_{0\le k<m}
\frac{H(p)-P_k H(p_1/P_k,\ldots,p_k/P_k)}{1-P_k},
$$

with a zero entropy term at $k=0$. Giving the proportional allocation enough time to realise its own mean may still leave a more effective assignment available.

For unequal thresholds $D_i\ge1$, a common deadline $T$ from initial loading and growth rate $r>0$ doublings per time, subtract the *deadline-limited* full-burden lifetime separately at each site. The allowance becomes $\ell_i=\max(0,rT-\log_2 D_i)$. Minimise over all subsets $S$, with $P_S=\sum_{i\in S}p_i$, using

$$
P_S H\big((p_i/P_S)_{i\in S}\big)+\sum_{i\notin S}p_i\ell_i .
$$

The same minimisation works before sorting. Divide by $r$ to recover elapsed time. An empty subset contributes only the second term.

## 2. The first doubling and the equality clause

With two equally likely routes the candidates reduce to $\ell$, $\ell/2$ and one. For $\ell=1$ an even allocation lets both sites last the full year. Putting everything on one site ends service immediately half the time and lets the other half run to the deadline. The second half can no longer compensate for the first by continuing for many years.

More generally, for $0\le\ell\le1$ only one share can exceed $2^{-\ell}$. All other sites last to the deadline. The best way to shorten service is to place the entire burden on a most probable site. Thus

$$
F_\ell(p)=\ell(1-\max_i p_i).
$$

Here is a finite comparison from one present. The apparatus has three equal-cost settings for the same single ternary transition. The denominators specify probabilities. There is no additional draw with eighteen recorded outcomes. The route is recorded and all subsequent consequences, including service or its loss, follow deterministically given the setting, route and fixed burden. Each comparison fixes a setting. No probability is assigned to the choice of setting.

| Setting | Route probabilities | History entropy after the draw, bits | Minimum mean service with one year left |
|---|---|---:|---:|
| A | (12, 3, 3) / 18 | 1.251629 | 4 months |
| B | (9, 8, 1) / 18 | 1.251629 | 6 months |
| C | (10, 4, 4) / 18 | 1.435521 | 5⅓ months |

The **same** burden, entirely on the first site, attains all three minima. Service throughout the open interval is also likelier under B than under either rival.

For integer weights $n_i$ summing to 18, the entropy is $\log_2 18-\frac1{18}\log_2\prod_i n_i^{n_i}$. The identity $12^{12}3^6=9^9 8^8$ proves exact equality for A and B. Their entropy is $\log_2 3-1/3$. Before the draw both have one history. From the draw onward the route identifies the whole history. Their **lushness profiles agree at every horizon** even though their probability laws differ. Moving a little weight away from A's largest entry to make C increases entropy strictly. C still gives less service than B.

Two consequences follow. No function of the scalar lushness profile alone recovers this deadline response for every law. Nor does greater breadth guarantee more of this response. Three is the smallest route count for this phenomenon under the stated equal-site, first-doubling test. With two routes the smaller probability determines both quantities, and binary entropy increases strictly with that probability up to one half. The example supplies no independent premise making duration the measure of ethical value. The distinction matters to the equality claim in §13.1.

### What can the surviving installation do?

Keep the burden on the first site. Halfway through the year an operating site runs one experiment with $n$ equally probable, distinct recorded results. A failed site adds no further uncertainty. Give each setting the same equipment and the same opportunity. Include the route in the history even if the experiment fails. For this new comparison the chain rule gives

$$
H_{\rm final}(p)=H(p)+(1-p_1)\log_2 n.
$$

At this time no fixed division of the load can disable two sites. Concentrating it on the first is therefore still a minimiser for each setting. Every $n>1$ breaks the A–B tie in favour of B. C starts $0.1838913$ bits ahead of B, which runs the experiment more often by $1/18$. B overtakes C exactly when

$$
n>2^{18(H(C)-H(B))}=\frac{9^9\,8^8}{10^{10}\,4^8}=9.9179645184.
$$

**With nine possible answers C wins. With ten B wins.** These are two versions of the apparatus. Within a single apparatus, let each surviving site produce four independent fair readings in succession before the year ends. C is ahead after the third. B pulls ahead on the fourth. Their entropy totals then stand at 3.213298 and 3.251629 bits respectively. The accounting gives continued service its consequences once. Adding a second reward for time served would change the criterion.

## 3. How much can the deadline cost?

For $m$ sites a sharp bound is

$$
0\le H(p)-F_\ell(p)\le\log_2(1+(m-1)2^{-\ell}).
$$

The unrestricted proportional assignment gives the first inequality. For the second set $e=2^{-\ell}$, $w_i=\max(q_i,e)$ and $Z=\sum_i w_i$. Since $w_i\le q_i+e(1-q_i)$, $Z\le1+(m-1)e$. The clipped mean under $q$ equals $H(p)+D_{\rm KL}(p\Vert w/Z)-\log_2 Z$. Relative entropy is nonnegative. Equality is attained with $q=(1,0,\ldots,0)$ and $p$ proportional to $(1,e,\ldots,e)$.

A lead of $\Delta=H(A)-H(B)>0$ therefore survives this particular test whenever $\log_2(1+(m_A-1)2^{-\ell})<\Delta$, given common allowances. The exact cut calculation can certify a shorter deadline.

## 4. Quantum pressure and advance warning

Use the particular survival test of [note 14 §2](../Quantum-Omega-r1/Quantum_Omega.md). Pressure can select any orthonormal basis $u_i$ of modes and shares $q_i$ before learning which state was prepared. The projector onto survivors at time $t$ is $Q_t=\sum_{2^t q_i<1}|u_i\rangle\langle u_i|$. Integrating $\operatorname{tr}(\rho Q_t)$ to $\ell$ gives the clipped mean with weights $\langle u_i|\rho|u_i\rangle$.

For fixed shares order the costs from low to high. In any basis, mass on the first $k$ modes is at most the sum of the $k$ largest eigenvalues. Indeed it is a weighted sum of all eigenvalues with coefficients in $[0,1]$ summing to $k$. The ordered eigenbasis attains every prefix maximum at once. Summing the successive cost increments times the remaining tail masses proves optimality. Thus the minimum equals $F_\ell(\lambda(\rho))$. Zero eigenvalues can be dropped.

For two modes with smaller eigenvalue $z$ this becomes $\min\{h_2(z),\ell z\}$, where $h_2$ is binary entropy. At an unlimited horizon the general value is von Neumann entropy $S(\rho)$.

For a preparation label $x$ of probability $a_x$ with state $\rho_x$, write $\bar\rho=\sum_x a_x\rho_x$. Allowing the challenge to learn the label before choosing an allocation reduces the guaranteed mean by

$$
F_\ell(\lambda(\bar\rho))-\sum_x a_x F_\ell(\lambda(\rho_x)).
$$

With no deadline this equals the [Holevo information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=48) of the ensemble. It quantifies the advantage of **being told** the label in this experiment. A measurement on the marks alone may yield less information. For a finite deadline use the displayed difference. With pure conditional states the informed challenge can end service immediately. Restricting the choice of modes, charging for control, or making loads transferable changes the problem.

[Note 30](../Local-Generativity-r1/Local_line.md) gives a local growth process that wins on both breadth and a finite service test with imperfect marks. The three-route comparison explains why each claim deserves its own proof.

## Checks

[verify.py](verify.py) uses Python 3.10+ and NumPy. It checks the prefix formula against enumeration of all subsets, the integer identity, deadline rankings, examples attaining the loss bound, and rotated quantum bases. [Results](checks.txt) also include a separate four-route example whose order changes with the deadline. The inequalities above supply the general proofs.
