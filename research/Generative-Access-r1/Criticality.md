# Where the critical point comes from

[Experiment and production](Access.md) · [Network model and proof](Rates.md) · [Numerical checks](checks.txt)

A branching specification can have finite mean size and finite Shannon entropy while its exact agreement probability tends to zero. At the transition the **proposals** in an optimal implementation become critical. The required completed work can still be far below criticality.

## 1. One graph, binary jobs

At each of $h$ possible decision levels the work order stops with probability $1-p$ or calls two ordered children with probability $p$, where $0<p<1/2$. A depth-zero job is an automatic leaf. The mean number of decisions on a completed tree is at most $1/(1-2p)$. Its Shannon entropy is $H_{\rm bin}(p)\sum_{d=0}^{h-1}(2p)^d$, by the chain rule.

Use one network with coefficient $C>1$. Write $Z_h=K_h^{1/C}$, $a=(1-p)^{1/C}$ and $b=p^{1/C}$. The [exact law](Rates.md) gives

$$
Z_0=1,\qquad Z_{h+1}=a+bZ_h^2.
$$

The sequence increases from one. A finite limit exists precisely when $4ab\le1$. In that case the smaller fixed point is $Z_*=2a/(1+\sqrt{1-4ab})$. It is above one because $a+b>1$ and $b<1/2$ in this regime. Otherwise the sequence diverges. Once $bZ_h>1$, the bound $bZ_{h+1}\ge(bZ_h)^2$ gives a lower bound of order $2^h$ on $\log K_h$. The upper bound follows from $Z_{h+1}\le(a+b)Z_h^2$.

Thus the exact price stays bounded in depth precisely for

$$
\boxed{p\le p_*(C)=\frac{1-\sqrt{1-4^{1-C}}}{2}.}
$$

For a path with three stations $C=2$ and $p_*=0.066987298\ldots$. At $p=0.1$ the expected number of decisions stays below 1.25. Nevertheless the best exact success probability ultimately decays like $2^{-\Theta(2^h)}$. On a tree network this statement applies to a **single attempt**. On general graphs the statements concern the price per root after taking the block limit at each fixed depth.

On a $C$-edge tree in the explicit optimal protocol, each independent edge proposes a split with probability

$$
t_{h+1}=\frac{bZ_h^2}{Z_{h+1}}.
$$

When the price is bounded this tends to $t_*=bZ_*=(1-\sqrt{1-4ab})/2$. At the boundary, $2t_*=1$. One edge generating its candidate work order alone would then replace each decision with one further decision in expectation in the limiting proposal process. The required split frequency among completed orders is still $p_*$. For example, it is only about 6.7% on the two-edge path. In a physical run the edges must agree to proceed. A single source's candidate tree, the accepted tree, and the genealogy of newly commissioned machines are three different random objects.

For $p>p_*$ the first proposal tends to split with probability one, even while the required split frequency among completed orders stays $p$. This describes optimization with full foresight of the finite depth and exact calibration of completions. It gives no evidence for a universal drive toward criticality.

## 2. Physical damage and a general criterion

Let each called job have an unavoidable independent probability $\eta$ of remaining functional through its decision, including jobs that stop. A failure destroys the whole attempt. This loss applies once per call on top of the network pass condition. It multiplies the required price by $1/\eta$ per call, inside the recursion. For binary jobs,

$$
Z_{h+1}=\eta^{-1/C}(a+bZ_h^2),\qquad
\boxed{\eta\ge 2^C\sqrt{p(1-p)}}
$$

is the condition for a bounded exact price. The same quadratic test proves it. If the right side exceeds one no physical survival probability can achieve bounded price. At the undamaged boundary, any fixed positive loss per job destroys boundedness. At $C=2$ and $p=0.01$, each job must survive with probability at least $0.397995\ldots$ even though almost every completed order stops immediately.

The mechanism generalizes to different types without a quadratic formula. Write $\ell_x=\log_2 K_x$ and $\beta=-\log_2\eta$. For a fixed point the recursion becomes

$$
\ell_x=F_{\beta,x}(\ell)=\beta+
C_x\log_2\sum_i
\left(p_x(i)2^{\sum_y m_{xiy}\ell_y}\right)^{1/C_x}.
$$

Iterating from zero yields the least nonnegative fixed point whenever the iterates are bounded, by continuity and monotonicity. A finite nonnegative vector $u$ with $F_\beta(u)\le u$ suffices for boundedness by induction. Conversely the limiting vector itself provides one.

Normalize the summands in $F$ to probabilities $v_x(i)$. At a finite fixed point its Jacobian is

$$
M_{xy}=\frac{\partial F_{\beta,x}}{\partial \ell_y}
=\sum_i v_x(i)m_{xiy}.
$$

This is the mean child matrix under the optimizing distributions. For tree networks they are also the individual edge proposal laws in the constructive protocol. General graphs have the variational interpretation even when the construction uses a different proposal scheme.

**Boundary criterion.** Assume the type dependency graph is irreducible and the least fixed point has strictly positive finite entries. Its Perron root $\rho(M)$ is at most one. If increasing $\beta$ by any positive amount makes the iterates unbounded, then $\rho(M)=1$.

To see the first claim, if $\rho>1$, take a strictly positive right Perron vector $v$. For sufficiently small $e>0$ the vector $\ell-e v$ stays nonnegative and

$$
F_\beta(\ell-e v)=\ell-e\rho v+O(e^2)\le \ell-e v.
$$

This produces an upper bound strictly below the least fixed point, a contradiction. If $\rho<1$, the same expansion with $\ell+e v$ creates positive slack in every component. A small increase in $\beta$ preserves that upper bound, proving the second claim. Under the same strict inequality the local fixed-point response to common damage is $(I-M)^{-1}\mathbf 1=\sum_{k\ge0}M^k\mathbf 1$. Each entry sums the expected number of calls across all subsequent levels including the present call under the optimizing laws. Local changes on the increasing side stay on this branch by monotonicity, the upper bound and local uniqueness.

The theorem concerns a finite positive boundary solution. It does not assume that every type system has such a boundary. A divergent limiting price, reducible dependencies, a persistent common fault or a chance to repair after failure requires a separate analysis.

## 3. Exact price versus a controlled approximation

Any fixed positive total variation allowance changes the deep binary result. For a single tree network attempt and a fixed $\varepsilon>0$, truncate the distribution of fully stopped trees to sufficiently few splits that the omitted mass is at most $\varepsilon$. Normalize and project the resulting finite law onto depth $h$. This is within $\varepsilon$ of the required law for every $h$, by contraction of total variation. Its price is uniformly bounded because the number of retained records is bounded. The construction in the [common graph case](Rates.md) realizes the projected law with fresh conditional proposals.

For the next calculation take **many roots first, then increasing depth**, with no damage. Let $L_h(R)$ be the limiting negative log success per root at fixed depth and total variation allowance $2^{-nR}$ for $R>0$. Write $L_h(0)$ for any fixed positive allowance below one. The fixed-allowance limit in depth is

$$
L_\infty(0)=(C-1)\frac{H_{\rm bin}(p)}{1-2p}.
$$

Here is the whole reliability curve. Put $C_*=-\tfrac12\log_2[p(1-p)]$. For $R>0$ let $t_R\in(p,1/2)$ solve

$$
\frac{D_{\rm bin}(t_R\Vert p)}{1-2t_R}=R.
$$

The numerator increases from zero and the denominator decreases to zero, giving a unique solution. If $C\le C_*$ cap $t_R$ at $(1-\sqrt{1-4[p(1-p)]^{1/C}})/2$. Call the resulting value $t$. Then

$$
\boxed{L_\infty(R)=\lim_{h\to\infty}L_h(R)
=\frac{(C-1)H_{\rm bin}(t)-D_{\rm bin}(t\Vert p)}{1-2t}.}
$$

**Lower bound.** Use the independent branching law with split probability $t$ in the constrained maximum. Its divergence and weighted entropy are their per-decision values times $\sum_{d<h}(2t)^d$. It is feasible at every depth and tends to the stated value.

**Upper bound.** Set $c=\log_2[p(1-p)]/\log_2[t(1-t)]$ and $\lambda=(C-1)/(c-1)-1$. Then $1<c\le C$ and $c<C_*$. The smaller fixed point at coefficient $c$ has proposal probability $t$. The one-step variational identity at that fixed point gives

$$
(1-2t)\log_2 K_\infty(c)
=(c-1)H_{\rm bin}(t)-D_{\rm bin}(t\Vert p).
$$

Use this multiplier in the dual upper bound at every finite depth and take the limit. Either the constraint binds or the cap has set $\lambda=0$. In both cases the upper bound equals the lower bound.

For $C=2$ and $p=0.1$ the following entries are prices in bits per root. The order in the last column is $1/c$ for the dual calculation.

| Accuracy requirement | Price | Optimizing split probability | Effective order |
|---|---:|---:|---:|
| Fixed allowance | 0.5862 | 0.1000 | 1.0000 |
| $R=0.1$ | 1.0814 | 0.1970 | 0.7658 |
| $R=1$ | 1.9666 | 0.3436 | 0.6185 |
| $R=10$ | 5.6112 | 0.4681 | 0.5774 |
| Exact at each depth | Unbounded in depth | Tends to 1 at the root | 0.5000 |

For $C>C_*$ the limiting price grows without bound as $R$ increases, with slope

$$
\lim_{R\to\infty}\frac{L_\infty(R)}{R}
=\frac{C-1}{C_*-1}-1.
$$

Divide the curve by $R$ and use $t_R\to1/2$ and $D_{\rm bin}(1/2\Vert p)=C_*-1$. For $C\le C_*$ the slope is zero. For $C<C_*$ a finite accuracy exponent already reaches the exact limiting price. The two limiting orders in the table differ because exactness was imposed at finite depth in the last row. The finite-$R$ calculation first lets the depth grow at a fixed accuracy exponent.

## 4. The same slope in a single attempt

A separate calculation recovers the coefficient without pooling independent roots. Let $K_h^\varepsilon$ be the best inverse success probability for one depth-$h$ target on a fixed $C$-edge tree, with total variation allowance $\varepsilon$ on the completed law. Permit pooling the active vector within each depth and arbitrary history-dependent proposals. Put $K^\varepsilon=\sup_h K_h^\varepsilon$. Then

$$
\boxed{\lim_{\varepsilon\downarrow0}
\frac{\log_2 K^\varepsilon}{\log_2(1/\varepsilon)}
=\max\left(0,\frac{C-1}{C_*-1}-1\right).}
$$

Thus above the exact threshold the worst-depth single-attempt price grows as a power of inverse error, up to subpower factors. For $C=2$ and $p=0.1$ the exponent is about 0.356915. Finite errors can give quite different ratios. The [finite bounds](checks.txt) illustrate how slowly the slope can converge.

**Proof.** Below or at the boundary $C\le C_*$, the bounded exact construction suffices. Otherwise set $q=1/C$, $\gamma=-\log_2[4p(1-p)]=2(C_*-1)>0$ and $\alpha=2+q\log_2[p(1-p)]>0$. The fully stopped tree is finite almost surely since the expected active population at depth $h$ is $(2p)^h$. Every complete ordered binary tree with $k$ splits has mass $w_k=(1-p)[p(1-p)]^k$. There are $\mathrm{Cat}_k=\binom{2k}{k}/(k+1)$ of them, from the generating function $T=1+zT^2$ for the two ordered subtrees. Stirling's formula gives

$$
\mathrm{Cat}_k w_k=\Theta(k^{-3/2}2^{-\gamma k}),\qquad
\mathrm{Cat}_k w_k^q=\Theta(k^{-3/2}2^{\alpha k}).
$$

Fix $0<\delta<1$, and set $u=\log_2(1/\varepsilon)/\gamma$. Truncate at $k\le\lceil(1+\delta)u\rceil$. The omitted mass is less than $\varepsilon$ for sufficiently small $\varepsilon$. Normalize and project onto any finite depth. Merging masses cannot increase a $q$-power sum when $0<q<1$. The resulting price is at most $2^{C\alpha(1+\delta)u+o(u)}$ uniformly in depth.

For the lower bound take $k=\lfloor(1-\delta)u\rfloor$ and depth $h\ge k+1$. The full shell of $k$-split trees is present as distinct records with their exact masses, since the deepest stop is at depth at most $k$. The shell mass exceeds $\varepsilon$ by a factor tending to infinity. For any allowed law $r$ the overlaps $v_i=\min(r_i,w_k)$ on that shell sum to at least $\mathrm{Cat}_k w_k-\varepsilon$. Hence

$$
\sum_i r_i^q\ge\sum_{i\ \mathrm{in\ shell}}v_i\,w_k^{q-1}
\ge(1-o(1))\mathrm{Cat}_k w_k^q.
$$

The agreement bound then forces a price at least $2^{C\alpha(1-\delta)u+o(u)}$. Send $\delta$ to zero and simplify $C\alpha/\gamma=(C-1)/(C_*-1)-1$.

The proof uses ordered-tree counting and the probability tilt familiar from the theory of [simply generated trees](https://arxiv.org/abs/1112.0510). The coincidence of the two slopes concerns an operational price in this particular experiment. It does not identify the physical probabilities of the world with any of the tilted laws.

## Reproduction of the numerical checks

From this directory run

~~~text
node verify.mjs
~~~

The [script](verify.mjs) tests both policies on every assignment of the same finite tapes, verifies three damage boundaries, bounds the single-attempt slope at three tolerances, and enumerates ordered trees to depth four for five split probabilities and two tree graph sizes. It checks every record under both calibration policies, evaluates the commissioning process and compares the closed reliability curve with its dual at selected parameters. [Recorded output](checks.txt) is included. These are finite numerical checks of analytic derivations. The large-depth exponents are proved above.


