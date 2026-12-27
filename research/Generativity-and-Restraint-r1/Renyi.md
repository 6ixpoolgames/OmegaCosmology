# Which histories determine the rate?

*Study 18 · [Production and restraint](Restraint.md) · [Stock and survival](Renewal.md) · [A change of institution under a different measure](../Ethical-Geometry-r1/Assessment.md)*

**A finite risk of losing the last builder can change which orders of entropy register any sustained surplus.** In this experiment Shannon gives a strict long-run advantage to a responsive policy. Every fixed Rényi order above one assigns every policy zero asymptotic rate of additional log breadth over the common process. This includes the most productive ones.

## 1. A family of effective counts

For a finite law $p$ and positive $\alpha\ne1$,

$$
H_\alpha(p)=\frac{\log_2\sum_i p_i^\alpha}{1-\alpha},
\qquad L_\alpha(p)=2^{H_\alpha(p)}.
$$

The first is measured in bits, the second in equivalent equally probable outcomes. In diversity measurement these counts are called Hill numbers. See [Gress and Rosenberg, Mathematical constraints on a family of biodiversity measures via connections with Rényi entropy](https://web.stanford.edu/group/rosenberglab/papers/GressRosenberg2024-BioSystems.pdf). Take limits for the missing orders. Differentiating numerator and denominator at one gives Shannon entropy.

| Order | Effective count | Value for probabilities $(0.9,0.1)$ |
|---|---|---:|
| $0$ | Number of outcomes with positive probability | 2 |
| $1/2$ | $(\sum_i\sqrt{p_i})^2$ | 1.6 |
| $1$ | $2^{-\sum_i p_i\log_2 p_i}$, Book I lushness | 1.3841 |
| $2$ | $1/\sum_i p_i^2$, reciprocal chance of a match in two independent draws | 1.2195 |
| $\infty$ | $1/\max_i p_i$ | 1.1111 |

Every order gives $n$ for $n$ equally likely outcomes and one for a determined outcome. Lower orders give rare alternatives more influence. Higher orders give greater influence to concentrated probability. These are descriptions of one law. Choosing which comparisons govern a decision is a further step.

## 2. What a conditional branch contributes

Let the full input record be $X$ with probabilities $p_x$. Given $x$ the rest of the history has law $Q_x$. Define

$$
u_\alpha(x)=\frac{p_x^\alpha}{\sum_zp_z^\alpha}.
$$

For $\alpha\ne1$ the increment over the input record is

$$
\boxed{H_\alpha(X,Y)-H_\alpha(X)=
\frac{\log_2\sum_x u_\alpha(x)
\,2^{(1-\alpha)H_\alpha(Q_x)}}{1-\alpha}.}
$$

This follows by expanding the joint powers and factoring out the input sum. At one the exact increment is $\sum_x p_x H(Q_x)$. If a given input releases $W(x)$ fair trials then $H_\alpha(Q_x)=W(x)$ for every order. At order two, with equally likely inputs, the increment is $-\log_2\mathbb E\,2^{-W}$. Low-output branches have greater influence. With unequal inputs their probabilities also get reweighted. For two independent systems each order adds in bits. The difference appears when production depends on which history occurred.

## 3. A finite early failure bounds the entire surplus above order one

In [the stock model](Renewal.md), take $X$ to include all the independent readiness draws and common tapes through time $T$, even if production has ceased. Fix the same finite integer founding stock $S_0$ for all horizons. Let $k=\lfloor S_0/7\rfloor+1$. For $T\ge k$ consider the event $E$ that neither potential site has usable material on any of the first $k$ rounds.

No station earns a batch on $E$. Funding even a single installation each round would take more stock than exists. Without a surviving builder the work cannot restart. Even converting the entire founding stock to fair trials could supply at most $S_0$ bits. Conditional on each such $x$, adaptive decisions cannot produce more than $2^{S_0}$ terminal records because the decisions use only $x$ and at most $S_0$ binary draws. Therefore $H_\alpha(Q_x)\le S_0$.

For every fixed finite $\alpha>1$ the reweighted mass of this event is

$$
u_\alpha(E)=
\left(\frac{(1-p)^\alpha}{(1-p)^\alpha+p^\alpha}\right)^{2k}>0.
$$

It is constant in $T$ because all later input summations cancel. Keep only this event in the sum in §2. Division by $1-\alpha$ reverses the inequality. For every policy,

$$
\boxed{0\le H_\alpha(X,Y)-H_\alpha(X)
\le S_0+\frac{\log_2[1/u_\alpha(E)]}{\alpha-1}.}
$$

The extra rate after division by $T$ tends to zero uniformly over policies. For order infinity the most probable input can itself be taken in $E$ since $p=1/3$. One continuation has conditional mass at least $2^{-S_0}$, giving the same rate conclusion.

The **total** entropy can still grow and finite differences can still favour one policy. It is the extra rate over the background that vanishes. At order one [the lower bound](Renewal.md) exceeds 5.22 bits per round for one policy, while the best policy never yielding has an upper bound of five. Thus the limit in horizon and the limit in order at one cannot simply be interchanged for that funded policy.

## 4. A control and the other side of one

For the funded five-then-six policy of [the stock proof](Renewal.md), every completed pair releases eleven trials. The policy uses only the common inputs to decide whether to stop. At $0<\alpha<1$ the reweighted readiness probability is $p^\alpha/[p^\alpha+(1-p)^\alpha]\ge p$. Under a coupling that adds ready sites, going from second-only to both-ready would reduce the batch margin by one. Instead couple the **round receipts** directly. The probabilities of a margin at least 21 and at least 22 are $1-(1-p)^2$ and $p(1-p)$ respectively. Both increase as the readiness probability rises from $1/3$ towards $1/2$. Thus the reweighted receipt distribution dominates the original one. Survival under the reweighted law has probability bounded below by the same positive constant. In the sum in §2 this gives a contribution at least that constant times $2^{(1-\alpha)(11T/2-O(1))}$. No path produces more than $11T/2+O(1)$ scheduled trials. The additional rate is exactly $11/2$.

At order one the same policy earns $11/2$ times its ordinary probability of never stopping. This follows by bounded convergence of the realised trial rate. At higher orders it earns zero additional rate. These results concern the same policy, physical resources and retained histories.

An independent recovery route changes the comparison. If every input history instead guarantees at least $aT-O(1)$ conditional bits of the order in question, the formula in §2 gives at least $a$ additional bits per tick in the limit inferior. A reset with an arbitrarily long possible wait needs its own calculation. An early failure with a permanent bound on all later output is the key condition here.

The ranking of institutions across **every** readable continuation can still agree for the whole family, as [Study 17](../Ethical-Geometry-r1/Assessment.md) shows. The [common fair bit principle](../Common-Surface-r1/One_bit.md) addresses why the probability-weighted increment at order one might be the appropriate comparison. The present separation does not by itself select the ethical order.
