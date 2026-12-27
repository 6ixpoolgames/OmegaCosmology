# One sign and the cost of an exchange

*Omega Cosmology · Working note · 21 December 2026*

**Conditional abundance can be removed from the premises. One independent fair answer supplies the direction. To extend that direction to arbitrary finite records, assume that completing either side to the same record at a vanishing cost per copy cannot reverse a fixed positive advantage per copy. The resulting order agrees with every strict lushness comparison.**

The physical question is whether the two completions really supply the same thing. A record can describe an event it cannot cause. The moral question is when all relevant stakes travel with the conversion. Neither question can be settled by counting switches.

[Previous ordinal argument](../One-Field-r1/One_field.md) · [Delivery theorem](../Replacement-and-Reserve-r1/Replacement_and_reserve.md) · Peak requirements · [Checks](checks.txt) · [Code](verify.py)

## 1. What has to be assumed?

A and B are alternative finite record laws at a common end. $U^k$ is a supply of k fresh independent fair answers, with $U^0$ constant. Juxtaposition denotes independent composition. A completion adds new answers and retains the entire original. It uses known conditional probabilities, sufficient processing time, deterministic memory and fresh binary switches whose odds can be set. Each call counts one regardless of bias. All other costs must either be matched or included. There is one terminal service deadline. No interim deliveries are promised.

1. **Direction.** Given two otherwise identical supplies, one additional independently usable fair answer at no other cost is strictly preferable.
2. **Consistency.** Use a transitive strict comparison. Append or cancel an identical independent background without reversing or losing a strict comparison. A strict preference between like independent batches reflects back to the individual supplies. Lossless recoding of the very same service preserves its standing.
3. **Stability.** Suppose $R_n$ completes $X_n$ using $o(n)$ expected extra binary decisions. For every fixed $\epsilon>0$ and all sufficiently large n, both $X_nU^{\lceil\epsilon n\rceil}\succ R_n$ and $R_nU^{\lceil\epsilon n\rceil}\succ X_n$. This prices an incidental record in both directions. It assumes neither ethical indifference nor that an additional answer always improves the underlying arrangement.

The comparison covers only extensions of the stipulated kind. Stability can fail for a genuine intervention that changes other opportunities. The escape route of a prisoner may depend on one bit. Supplying it can alter the entire ensuing history. That entire change would have to pass the completion test. Likewise, a physical stock of equipment needed on rare branches can cost more than the average number of calls.

**Result.** Under these premises, $H(A)>H(B)$ implies $A\succ B$. Here H is the joint Shannon entropy in bits. No ethical score is assumed. No preference between equal entropies is required. Conversely the strict entropy order obeys the three rules. The entropy added by any retained binary decision tree is at most its expected number of calls by the chain rule.

As a consequence the [earlier doubling condition](../One-Field-r1/One_field.md) follows whenever its comparisons fall in this domain. In each matched class doubling the number of equally likely outcomes adds at least one bit. Averaging over a common class law gives a strict lead. Class-by-class abundance is a consequence of this route and an independently meaningful test of whether one accepts its premises.

## 2. A common record without dropping a single case

For any two finite laws X and Y, pair their positive atoms with masses $p_i,q_j$ by partitioning the unit interval twice. The length $w_{ij}$ of each intersection is the probability of the pair. Either original is recovered exactly by reading the corresponding coordinate.

Starting with i, produce j with probability $w_{ij}/p_i$. Starting with j, produce i with probability $w_{ij}/q_j$. The same joint law W results. The intervals are entries in a table, never an uncharged random real number. A binary tree can generate a row of probabilities r at depths $\lceil-\log_2 r\rceil$. Its lengths fit because $\sum 2^{-\lceil-\log_2 r\rceil}\le1$. Place the corresponding dyadic intervals largest first and use their binary addresses. Choose the branch odds by conditional mass and omit unused branches. The path is determined by its leaf. Read the two coordinates to recover all answers generated along that route.

Let $a=-\log_2 p_i$ and $b=-\log_2 q_j$ be the surprises of the two records. Along an intersection of positive mass put $g=\log_2(\min(p_i,q_j)/w_{ij})$. The conditional surprises going from X and Y to W are
$$
(b-a)_++g,\qquad (a-b)_++g.
$$
Here $x_+=\max(0,x)$. Charge each intersection to the interval ending first, breaking shared endpoints consistently. Each interval is charged at most once. Hence $\mathbb E2^g=\sum_{w_{ij}>0}\min(p_i,q_j)\le2$ and $\mathbb E g\le1$. Allowing for integer depths, the expected calls from X and Y respectively are bounded by
$$
\mathbb E(b-a)_++2,\qquad \mathbb E(a-b)_++2.
$$
This is the one-date interval method of [note 52](../Replacement-and-Reserve-r1/Replacement_and_reserve.md), applied to both directions on the very same coupling. Nothing here identifies the two underlying physical histories. The service consists of the completed pair of answers. A visible tag naming the operation, different machine residues, or a correlated external observer may make the two services inequivalent in a larger application.

### How close can two completions be?

Order the input intervals on both sides by increasing surprise. With a common position on the interval these give the two increasing quantiles $a(u),b(u)$ of surprise. Define
$$
W_1=\int_0^1|a(u)-b(u)|\,du,\qquad
B=\frac{W_1+|H(X)-H(Y)|}{2}.
$$
The smallest possible larger of the two mean completion bills is between B and $B+2$.

For any coupling the intersection masses are bounded by both marginal masses. Its two conditional entropies are thus at least $\mathbb E(b-a)_+$ and $\mathbb E(a-b)_+$. Further retained information cannot reduce these requirements. The larger bound is half the mean absolute gap plus half the absolute difference in means. The increasing coupling minimises the mean absolute gap. At every threshold the probability that the two surprises are on opposite sides is at least the difference in upper-tail probabilities in absolute value. Matching their increasing quantiles attains this bound at all thresholds at once. Integrate over thresholds. The upper bound follows from the two interval estimates. The proof also gives the operational distinction between equality of means and comparability of whole distributions.

## 3. Converting a finite difference into a rate

Set $\Delta=H(A)-H(B)>0$ and $k_n=\lfloor n\Delta\rfloor$. Complete
$$
X_n=A^n,\qquad Y_n=B^n U^{k_n}
$$
to the same joint law as in §2. Their mean surprises differ by less than one bit. Each surprise fluctuates around its mean with standard deviation $\sqrt n$ times the standard deviation of the original surprise. The fair answers contribute exactly $k_n$, with no fluctuation. By the triangle inequality both expected completion bills are bounded by
$$
(\sigma_A+\sigma_B)\sqrt n+3 .
$$
No estimate relies on the absence of unlikely histories. The estimate is for the mean bill.

Take $s_n=\lceil\epsilon n\rceil$ with $0<2\epsilon<\Delta$. Stability and independent composition give
$$
A^n U^{2s_n}\succ R_n U^{s_n}\succ B^n U^{k_n}
\succ B^n U^{2s_n}.
$$
The last comparison uses only the direction of a fair answer, since $k_n>2s_n$ eventually. Cancel the common supply and reflect back to one copy. This proves the claim.

The sign of an independent bit fixes orientation. Its magnitude as an exchange rate is forced too. If $m_n$ supplementary fair answers allow common completion with $o(n)$ calls from both sides, the entropy of the joint record lies within $o(n)$ of both input entropies. Thus $m_n/n\to\Delta$. In this model no other exchange rate works.

**Ethical scope.** On complete abstract probability lists the stability rule is strong. It treats two implementations as interchangeable when their common content really is exchangeable and their residual cost is negligible at scale. It supplies no independent reason to identify a person with a file describing that person's life, a cause with its signal or an opportunity offered too late with one available now. If the material roles are required in the contract, prove the two routes meet that larger contract. If the thesis holds for all complete histories, it must defend the extension of these judgements to cases with no such physical exchange. A repeatability test for a rule is distinct from actually being given multiple universes.

## 4. One unfolding world

Let $X_T,Y_T$ be complete records through a common horizon T. Their internal dependence can be arbitrary. Suppose the difference $\Delta_T=H(X_T)-H(Y_T)$ is eventually positive. Add $\lfloor\Delta_T\rfloor$ fair answers to Y. By §2 the two records admit common completion with $o(T)$ mean calls each **if and only if** the mean absolute difference between the matched quantiles of their *centred* surprises is $o(T)$. Rounding shifts this difference by less than one bit. This compares terminal records separately at each T. The converters can vary with T. It does not prove a single causal converter serving every intervening request.

A sufficient physical condition is that the variance of each accumulated surprise is $o(T^2)$. To see when this holds, write the surprise as a sum of local surprises $Z_t=-\log_2 P(x_t\mid x_{<t})$. If their variances are uniformly bounded by v and $|\operatorname{Cov}(Z_s,Z_{s+k})|\le c_k$ with $\sum_{k\ge1}c_k<\infty$, then
$$
\operatorname{Var}\!\left(\sum_{t=1}^T Z_t\right)
\le T\left(v+2\sum_{k\ge1}c_k\right).
$$
Cauchy–Schwarz gives $O(\sqrt T)$ mean absolute deviations. Correlations in the physical outcomes need not vanish for this conclusion. What matters here is cumulative surprise. Long memory also works if its accumulated variance stays subquadratic. More generally the two distributions may both fluctuate widely and still match each other.

If $\Delta_T/T$ tends to a positive constant, the same stability comparison as in §3 yields a strict direction for sufficiently late terminal comparisons. Accepting their eventual direction for indefinite policies is a separate temporal judgement.

### Why extinction matters

One common device can be set to A or B. A makes one fair choice. On one outcome it produces no further answers, on the other it produces four fresh fair answers per tick. B produces one fair answer per tick. A has entropy $1+2T$ against T for B. Match the means by adding $T+1$ fair answers to B. Then the first surprise is either 1 or $1+4T$ with equal chances. The second is always $1+2T$. The matched absolute gap is $2T$.

Hence the larger mean completion bill is at least T even after matching the entropies. In fact it is exactly T. From A keep the first bit and issue $2T$ answers by using the first $2T$ live bits or buying them when dormant. From the supplemented B use one bit as the flag, keep the other $2T$ as the common supply and buy $2T$ additional answers when live. Both routes retain the identical pair with all inputs recoverable. No rare case was removed.

A still leads in lushness. Its surplus cannot simply be moved from the active half to the inactive half of this single world. Pooling many independent copies of the entire experiment would be a different physical allowance.

### A rate, a finite difference and the time available

If $\Delta_T=rT+b+o(1)$, a nonzero r decides. At equal rates a nonzero b decides. A process releasing one extra fair bit at every power of two has zero excess limiting rate and an unbounded advantage. Some differences oscillate. Use the full profile. Even when asymptotic recoding is valid, an $o(T)$ uncertainty cannot settle a fixed offset. Independent repetition converts a finite offset into a rate in §3. Absent that consistency premise, a finite offset needs its own defence.

## 5. What physics contributes

There is precedent for deriving an entropy scale from the structure of physical transformations. [Lieb and Yngvason](https://arxiv.org/abs/math-ph/0204007) study which equilibrium states can be reached from one another by adiabatic processes. [Sparaciari, Oppenheim and Fritz, theorem 1](https://arxiv.org/pdf/1607.01302#page=2) characterise asymptotic state conversion on a fixed finite quantum system with energy-preserving unitaries and a sublinear auxiliary system. Their equivalence requires equality of entropy **and mean energy**. Their conversion permits a vanishing state error and tracing out the auxiliary system.

For an ideal orthogonal record with diagonal state $\rho=\sum_x p_x|x\rangle\langle x|$, its eigenvalue entropy agrees numerically with the Shannon entropy of the labels. A degenerate Hamiltonian keeps the energy constraint trivial. A different spectrum, a retained environment, nonlocal controls or a deadline can remove a conversion. An abstract reversible encoding cannot erase a causal past. These physics results motivate a method. They confer no ethical direction on the entropy of a state.

## 6. What can be studied through consequence?

Given a differentiable policy family on fixed finite positive support, write $u=\partial_\theta\ln p_\theta(X)$. For a measured property $F_\theta$,
$$
\partial_\theta\mathbb E_\theta F_\theta
=\mathbb E_\theta[\partial_\theta F_\theta]
+\operatorname{Cov}_\theta(F_\theta,u).
$$
This follows by differentiating the sum, since $\mathbb E u=0$. For $F_\theta=-\log_2 p_\theta$ the first term vanishes. The same intervention can thus be tested against survival, recovery, selection, a particular pursuit and whole-field entropy. Where new outcomes enter support, compare the laws directly. A usable causal inference needs an actual intervention and a sufficient physical account.

Being in Omega gives a phenomenon a place in the investigation. It does not imply that it can be inferred from the scalar count, measured by an available observer, or settled by the assumptions supplied. This is the distinction behind the [projection result](../One-Field-r1/One_field.md).
