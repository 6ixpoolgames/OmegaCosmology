# When does saturation favour randomness?

*Omega Cosmology · Research note 70 · 20 December 2026 · Book I §§5, 8–11*

**When the available outcomes lead to equally productive futures, spreading probability evenly across them maximises lushness. When only a few of them lead to further production, a system can gain by concentrating probability instead. Criticality concerns how the consequences of a discovery propagate. A system can be fully random in its search and highly selective about what to do with a successful result.**

[The recurring cycle](A_recurring_cycle.md) · [Derivations for the cycle](Proofs.md) · [Checks](verify.py) · [Results](checks.txt)

## 1. Three things a saturated world might mean

1. **Every state is reachable.** Further activity can still change the probabilities of those states and the histories by which they are reached.
2. **The available outcomes offer equal continuation value.** Discovering which of these outcomes occurs carries no information about the quantity of further history entropy available after it. The futures themselves can be very different.
3. **No currently known productive job remains.** The equipment can still do ordinary work or try to discover another job. Such a discovery might allow the creation of further jobs.

The original long-horizon audit reported the first kind. The random control saturated by about five steps and the structured family by about seven. The detector withheld the saturated cases. That experiment did not measure how often a fresh fluctuation opened a new productive channel.

This note proves a result for the second kind. [Note 71](A_recurring_cycle.md) derives repeated departures from the third. All calculations compare joint entropy of complete retained histories through common deadlines. Effective breadth is two raised to this entropy. All logs are base two unless written as ln.

## 2. Saturation and the probability of exploration

Let a physical choice produce one of M distinguishable recorded outcomes. Let $V_i$ be the attainable extra history entropy after outcome i through the same deadline. Include what the operation displaces. Assume that each conditional continuation can be implemented once i occurs, that the present law p can be freely set, and that all other preparation costs are common. The whole score, omitting that common term, is
$$
J(p)=H(p)+\sum_i p_i V_i .
$$
Write $Z=\sum_i2^{V_i}$ and $p_i^*=2^{V_i}/Z$. Expansion of relative entropy gives
$$
J(p)=\log Z-D_{\rm KL}(p\Vert p^*).
$$

**Theorem 1.** The uniform law is optimal exactly when every $V_i$ is equal. More generally the odds ratio between two outcomes is $2^{V_i-V_j}$ at the optimum. If the largest continuation difference is $\delta$ bits and a policy earns within $\epsilon$ bits of optimal, then
$$
D_{\rm KL}(p\Vert U)=\log M-H(p)\le\delta+\epsilon
$$
for U uniform. This follows from $J(p)\ge J(U)-\epsilon$ by bounding the difference of the two continuation means by $\delta$.

There is a sharper bound for the exact optimum. Its largest likelihood ratio relative to U is at most $R=2^\delta$ times its smallest. If the smallest ratio is a, the largest is at most $Ra$. The ratios average to one under U. Bounding the convex function $(x-1)_+$ by its chord on $[a,Ra]$ gives
$$
\|p^*-U\|_{\rm TV}\le\frac{(Ra-1)(1-a)}{Ra-a}
\le\frac{\sqrt R-1}{\sqrt R+1}
$$
for $R>1$, with equality possible at the endpoints for suitable group sizes. For $R=1$ the distance is zero. The second inequality follows by maximising over a.

**What it costs to concentrate.** If k outcomes each offer G bits beyond the remaining $M-k$, the optimal total probability on those k is
$$
\frac{k2^G}{M-k+k2^G}.
$$
Capturing half the probability requires $G=\log((M-k)/k)$ when $k\le M/2$. This gives a price for concentrating on a small family of productive routes. Equal reachability puts no bound on G.

A recorder that already counted a random instruction cannot count the instruction's execution as a second independent draw. A restricted contact can have a different maximiser. With equal continuation values it maximises the entropy available within its physical menu.

## 3. When random search changes the chance of discovery

Consider M probe directions and k open addresses. A hit reveals a working connection. The direction must be chosen before the addresses are reported.

**Theorem 2.** If the controller must guard against every set of k addresses chosen before its fresh draw, the best guaranteed hit probability is $k/M$. For $0<k<M$ the uniform law is the unique maximiser.

The average of $\sum_{i\in S}p_i$ over the k-element subsets S is $k/M$. Its minimum cannot exceed that average. Uniform p attains the bound. Equality forces identical sums on all subsets. Exchange one address at a time to obtain identical probabilities. The same reasoning conditional on any past record gives probability at most $(1-k/M)^n$ of no discovery after n uniform probes against this uncertainty.

By contrast, if a fresh open set is drawn uniformly and independently every time, **every** fixed direction also has hit probability $k/M$. The uniform probe still supplies the greatest immediate entropy when its own record is fresh. If a hidden set is fixed through many trials, an observer can learn from failed probes and avoid tested directions. The information given to the controller matters. Randomness can earn bits, protect search against uncertainty, or do both.

## 4. Propagation of a new capability

A productive job can have different recorded outcomes h, leaving $j_h$ further jobs. At the current job choose a law p from the actual menu, with net immediate gain $d(p)$. For now assume additive, independently usable child sites and no crowding. Set
$$
T(V)=\max_p\left[d(p)+\mu(p)V\right],\qquad
\mu(p)=\sum_h p_h j_h .
$$
Include retirement as a possible setting of zero gain and zero children if admitted. Take a compact menu and continuous data.

**Theorem 3.** At a unique optimal setting the derivative $T'(V)$ is the expected number of successors at that setting. At a tie the left and right derivatives are the smallest and largest such means among the maximisers. For a fixed sequence of settings the expected number of descendants after n generations is the product of the successive means, provided each generation has that common conditional mean.

For the derivative, evaluate the old maximiser at $V+\epsilon$ and the new one at V. The two resulting inequalities enclose the difference quotient between the corresponding slopes. Limit points as $\epsilon$ tends to zero are optimisers at V by compactness. Choosing the largest old slope on the right and the smallest on the left proves both statements. Iterated conditional expectation proves the descendant formula. The chain rule for differentiable maps now identifies a descendant count with the first-order response to a change in terminal opportunity.

If the same additional gain is available at every job, its first-order effect at a stationary setting of mean m for n generations is
$$
1+m+\cdots+m^{n-1}.
$$
This stays bounded below replacement, grows linearly at replacement and grows exponentially above it. This calculation counts the effect on expected history bits. It gives neither the probability of indefinite survival nor the physical response of every system to an arbitrary microscopic perturbation. The additive assumption fails under a shared capacity. Note 71 handles that case explicitly.

## 5. An exact transition on the original carrier board

This is a sharpening of [note 68](../Universal-Surplus-r1/Proofs.md). Use kit reliability 72%. Full separation gives $m=167306/164025$ expected viable children. Uniform release separates the carriers with probability $q_0=2/3$, and the controller can choose $q\in[q_0,1]$. A working contact adds g bits. The return above ordinary production is
$$
d_g(q)=10g(q-q_0)-D_{\rm KL}(\operatorname{Bern}(q)\Vert\operatorname{Bern}(q_0)).
$$
Define $r=1/m$, the separation required for mean replacement. At the boundary
$$
g_c=\frac{D_{\rm KL}(\operatorname{Bern}(r)\Vert\operatorname{Bern}(q_0))}{10(r-q_0)}
=0.148323326997\ldots .
$$
In this section $g>0$. Let $v_0=0$ and $v_{n+1}=T_g(v_n)$, with $T_g(V)=\max_q[d_g(q)+mqV]$. A small increase above $q_0$ pays at zero continuation, so retirement never beats the optimum. Strict concavity gives
$$
Q_g(V)=\frac{2^{1+10g+mV}}{1+2^{1+10g+mV}},\qquad
T_g'(V)=m Q_g(V).
$$

**Theorem 4.** With n generations left, let $m_n=m Q_g(v_{n-1})$ be the optimal mean number of children on the first job. Then

| Contact gain | Limit of $m_n$ | Probability of reaching the deadline |
|---|---:|---|
| $0<g<g_c$ | Strictly below 1 | Falls at least exponentially |
| $g=g_c$ | $1-2/n+O(\ln n/n^2)$ as an expansion for $m_n$ | $\Theta(n^{-2})$ |
| $g>g_c$ | m | Tends to the full-sorting survival probability |

At the boundary the **fixed** programme that achieves mean replacement on every job earns zero excess. No fixed programme maximises the indefinite volume order at this precise point. A sequence of optima for receding deadlines must be distinguished from an optimal fixed policy.

**Proof.** At $g=g_c$, $d_g$ vanishes at both $q_0$ and r. It is strictly concave, so $d_g'(r)<0$. For $g\le g_c$ put $v_c(g)=-d_g'(r)/m>0$. Then $Q_g(v_c(g))=r$ and $T_g(v_c(g))-v_c(g)=d_g(r)\le0$. Iteration from zero increases towards the first fixed point. For $g<g_c$ it lies strictly below $v_c(g)$, ensuring a uniform bound on the means below one. For $g>g_c$ a setting just above r earns positive excess while growing. Hence $v_n$ diverges and $Q_g(v_n)\to1$. Iterating the increasing child survival maps, bounded below at late steps by any fixed q strictly between r and one, gives the last entry as in [note 66, §4](../Access-and-Descent-r1/Proofs.md).

At equality the unique fixed point is $v_c=3.09842510\ldots$. The function $T_g(v)-v$ has zero minimum and is strictly convex. Since $T_g''(v_c)=(\ln 2)(m-1)>0$, with $a=T_g''(v_c)/2$ the error $e_n=v_c-v_n$ satisfies
$$
e_{n+1}=e_n-ae_n^2+O(e_n^3).
$$
The increments of $1/e_n$ are $a+O(e_n)$. This first gives $e_n=O(1/n)$ and then $e_n=1/(an)+O(\ln n/n^2)$. Expanding $T_g'$ gives the stated coefficient 2. The expected final population of the n-deadline optimum is $\prod_{i=1}^n m_i=\Theta(n^{-2})$, by summing logarithms.

For the survival assertion let s be the survival probability from a single job with one fewer generation left. Conditional on separation, the probability of at least one surviving family is $G(s)=ms+O(s^2)$, with $0<G(s)\le ms$ for $s>0$ by the bounded child law. Thus the ratio of survival to expected population at successive deadlines is multiplied by $G(s)/(ms)$. The deficits from one are summable since s is bounded by the previous expected population. The product therefore has a positive limit. This proves the survival order.

For the fixed-policy assertion, the tangent at r gives $d_g(q)\le v_c(1-mq)$, with equality only at r. A fixed policy ever deviating with positive probability from r, including retirement, leaves a strictly positive expected gap below the resulting telescoping upper bound $v_c$ at all later dates. Constant $q<r$ approaching r has limiting excess $d_g(q)/(1-mq)\to v_c$. It can therefore beat any such policy under the indefinite order. Always taking r earns zero. This proves nonattainment.

In particular the critical separation probability is about **98.04%**, far from the uniform placement probability of two thirds. Critical propagation and maximum immediate randomness are different properties of this very example.

## 6. The remaining problem

Equal downstream gains favour even probabilities. Critical propagation transmits a marginal change with unit expected gain per generation. Neither statement says that an optimiser will make itself critical. The next experiment allows a discovery to fill a finite workspace, displace exploration and eventually run out. [Note 71](A_recurring_cycle.md) obtains a critical regime over an open interval of parameters and identifies a regime where the same optimisation avoids it.
