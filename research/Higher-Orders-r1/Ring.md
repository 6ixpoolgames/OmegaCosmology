# The last line under higher orders

*Study 19 · [Which order should measure lushness?](Orders.md) · Book I, chapter 11 · Appendix E.3*

**Every fixed finite Rényi order above one selects survival for indefinite play on this ring. For a known finite end every optimum still risks extinction. At order two the first gamble is exactly two rounds before the end.**

## 1. Keep the original experiment

One active line starts on a ring of even size $K\ge 2$. Pair neighbours on alternating bonds. Empty pairs stay empty. Two occupied positions continue and produce two independent fair records. At a mixed pair the controller has three choices.

| Setting | Next occupants | New bits |
|---|---|---:|
| Safe | One, on a fair choice of side | 1 |
| All or none | Both or neither with equal chances | 1 |
| Independent | Each occupied on an independent fair draw | 2 |

Decisions are deterministic given the available history. No extra physical lottery selects among settings. Keep all records. Once the last line disappears, the complete history has only a single extension to every later horizon. In particular, the model does not quietly replace a dead line with a source of fresh background draws.

For $\alpha>1$ maximise $H_\alpha$ by minimising $Z_\alpha=\sum_i p_i^\alpha$ over terminal history probabilities. At a prefix with children of conditional probabilities $q_i$ and remaining power sums $Z_i$, the current sum is $\sum_i q_i^\alpha Z_i$. A strictly worse continuation on a reached prefix strictly raises the total if the replacement can be made there alone. That freedom is available for the unconstrained history-dependent policies on the ring. This recursion respects adaptation without summing over alternative programmes.

## 2. One policy for all horizons

Always choosing Safe gives $H_\alpha(T)=T$ at every order. Suppose another fixed policy chooses a different setting at a first reachable round $t$ on some history. Its prefix has probability $2^{-(t-1)}$. There is still only one line. The chance of killing the last line on that prefix is at least $1/4$. The complete law thus contains a terminal atom of probability at least $2^{-(t+1)}$ at every $T\ge t$.

Consequently

$$
H_\alpha(T)\le\frac{\alpha}{\alpha-1}(t+1).
$$

Always Safe eventually wins strictly. The only policies achieving its long-run rate are Safe on every reached history. Decisions elsewhere are immaterial. The comparison is stronger than a rate tie. Chapter 11's additive advantage from Independent at order one reverses into a growing deficit at **every fixed order above one**, however close to one.

The reason generalises. If some event of fixed positive probability $p$ has conditional $H_\alpha$ bounded by $A(T)$, then

$$
H_\alpha(T)\le A(T)+\frac{\alpha}{\alpha-1}\log_2(1/p).
$$

Keep only that event in the sum of powers. The event must be identifiable in the scored histories. A surviving historical background may have a positive rate of its own. A physical death has no automatic implication for this bound.

## 3. A plan chosen for a known last round

At a reached one-line prefix with $j$ rounds remaining, making a risky choice **now** creates an atom of conditional probability at least $1/4$. There are other outcomes of positive probability. The conditional score is therefore strictly below $2\alpha/(\alpha-1)$. Waiting safely until the last round and then using Independent gives $j+1$ bits with certainty in the sense that all terminal records are equiprobable. Thus the first risky action in a finite-horizon optimum can occur only when

$$
\boxed{j<\frac{\alpha+1}{\alpha-1}.}
$$

This is an upper bound on the window, not necessarily its exact length. At the last round Independent strictly beats either alternative on a mixed pair. On every path the first risk must therefore occur by the end. At that first risk at least a quarter of the conditional probability goes to permanent closure. The disjoint first-risk prefixes have total mass one, so **every finite-horizon optimum has extinction probability at least $1/4$ by its horizon**.

This explains the quantifier change. Let $V_\alpha(T)$ be the highest score for a known horizon from one line. Symmetry of the alternating pairings makes the one-line value the same at every site and either phase. Above the terminal window Safe is forced and $V_\alpha(T)=1+V_\alpha(T-1)$. Thus $V_\alpha(T)=T+c_\alpha(K)$ for all sufficiently long horizons with $c_\alpha(K)\ge1$. No fixed infinite policy earns this finite advantage at every sufficiently long horizon. A rolling calculation always looking farther than the window stays Safe while its horizon keeps moving.

## 4. Exact order-two calculation

With three or more rounds left, the window bound forces Safe. With one left, a mixed pair has optimal power sum $1/4$. With two left, let $z$ be the last-round sum from the state with both positions occupied after a first gamble. If $K=2$ the two still meet and $z=1/4$. For $K\ge4$ the new pairing gives two mixed pairs, so $z=1/16$. The last-round sum from zero lines is one.

| First setting, two rounds left | Conditional collision probability |
|---|---:|
| Safe | $1/8$ |
| All or none | $(1+z)/4$ |
| Independent | $(1+2/4+z)/16$ |

Independent is strictly best in both cases. For $K\ge4$ its sum is $25/256$. Across the last two rounds the probability of extinction is

$$
\tfrac14+\tfrac12\cdot\tfrac14+\tfrac14\cdot\tfrac1{16}
=\boxed{25/64}.
$$

For $K=2$ the last term vanishes, giving $3/8$. For $K\ge4$ and $T\ge2$ the optimal order-two score is $T-2+\log_2(256/25)$, about $T+1.35614$. This is a strict advantage over always Safe at that horizon. The same gamble scheduled at a fixed date loses to Safe if time continues sufficiently far beyond it.

## 5. Can the higher order also eliminate the final gamble?

For any finite order, no. Even an arbitrarily large order ranks a uniform draw among four histories above a uniform draw among two. For $K\ge4$ and $\alpha\ge2$ only the last two rounds need consideration. Write $u=\alpha-1$. At two rounds left Independent has power sum relative to Safe of

$$
2^{u-2}(1+2^{-2u})^2.
$$

The ratio for All or none is $2^{2u-1}(1+2^{-4u})>1$. The first ratio is increasing for $u\ge1$, since its log derivative in units of $\ln 2$ is $1-4/(2^{2u}+1)>0$. It starts below one and exceeds one at $u=2$. Above the unique crossing only a last-round gamble remains. Equality permits a tie at two rounds left.

The crossing is $\alpha\simeq2.758292843$. At any larger finite order the extinction probability is exactly $1/4$ at a known end. The singular limit $\alpha=\infty$ ranks the largest atom alone. A first gamble with $j\ge2$ left caps the conditional min-entropy at two, below $j+1$. Waiting until the last round achieves $T+1$. Any earlier first gamble on a reachable Safe prefix yields a terminal atom larger than $2^{-(T+1)}$, so is suboptimal from the root too.

## 6. Approaching Shannon while moving the deadline

For the three settings put $\Delta_\alpha(T)=V_\alpha(T)-T$. Prepending Safe makes this bonus nondecreasing in $T$. At order one it tends to $2(K-1)$ by the manuscript's proof. For every finite law $H_\alpha\le H_1$ at $\alpha>1$ by Jensen's inequality applied to $2^{-(\alpha-1)(-\log_2 p)}$ under $p$. Hence the same upper bound holds at higher orders.

Take **any** sequence of orders decreasing to one and deadlines tending to infinity, at fixed ring size. For any fixed $m$, the bonus is eventually at least the bonus at $m$. The latter tends to the Shannon optimum at $m$ by continuity on the finite policy list. Now let $m$ grow. It follows that $\Delta_\alpha(T)\to 2(K-1)$ jointly in these limits.

Write $X_T$ for the terminal population and $N$ for the number of uses of All or none at a mixed pair. For any policy, conditional mean population is conserved. At each mixed pair the mean increase in squared population is the chance of a population change. Independent adds one bonus bit for a change probability of one half. All or none adds no bonus for a change probability of one. Safe adds neither. Summing gives

$$
2(K-1)-[H_1(T)-T]
=2\mathbb E[X_T(K-X_T)]+2\mathbb E N .
$$

For an order-$\alpha$ deadline optimiser, $H_1(T)\ge V_\alpha(T)$. Also $X_T(K-X_T)\ge K\,1[X_T>0]-X_T$ and $\mathbb E X_T=1$. Therefore

$$
0\le\Pr(X_T>0)-1/K
\le\frac{2(K-1)-\Delta_\alpha(T)}{2K}.
$$

Thus deadline optimisers approach the original $1/K$ survival result in that joint limit, even though **every fixed** order above one selects certain survival when comparing fixed ongoing policies. A small change in order cannot be evaluated separately from the kind of policy comparison.

## 7. When the risk can be chosen continuously

The [earlier adjustable version](../When-Play-Ends-r1/When_play_ends.md) lets a mixed pair change population with any probability $q$, splitting that chance evenly between zero and two. The other two outcomes each have probability $(1-q)/2$. This is a physical four-outcome draw with no separate policy lottery. The fixed-policy argument still applies with any positive atom in place of the quarter bound. The finite window does not.

Write $t=\alpha-1>0$, let $Z$ and $W$ be the optimal remaining power sums for one line and the neighbouring pair after this decision. With $j$ rounds left the expression to minimise is

$$
2^{-\alpha}\left[q^\alpha(1+W)+2(1-q)^\alpha Z\right].
$$

It is strictly convex. Its unique minimum has $q/(1-q)=[2Z/(1+W)]^{1/t}$. Let $L_j$ be optimal effective breadth from one line, $L_0=1$. Substitution gives

$$
L_j=2L_{j-1}+b_j,\qquad b_j=2^{\alpha/t}(1+W)^{-1/t},\qquad
q_j^*=b_j/L_j.
$$

Since $0<W\le1$, $2\le b_j\le2^{\alpha/t}$. Consequently $L_j/2^j$ increases to a finite limit between $3$ and $1+2^{\alpha/t}$. The optimal change probability is positive at every finite distance from the end and of order $2^{-j}$ at fixed $\alpha$. It grows as a practical concern near the end without an exact initial period of safety.

The probability of no population change through $T$ is $\prod_{j=1}^T(1-q_j^*)=2^T/L_T$. Half the first changes leave zero lines. Thus the limiting lower bound on the chance of extinction by the deadline is at least $1/3$. The exact three-setting figures above depend on the physical menu.
