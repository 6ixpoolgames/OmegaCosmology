# Two curves determine the worst disagreement across all orders

*Study 26 · [Accumulation law and examples](Accumulation.md) · [Long-run rates](Rates.md) · [Checks](checks.txt)*

**At a fixed horizon, the least lead across the entire positive Hill family equals the lesser of two geometric clearances.** One curve measures how broad a collection of histories can be at each rarity budget. The other asks how much probability can remain concentrated in the heaviest histories at that budget. Both are derived from the complete probability law. They require no externally selected order.

## 1. How many, and how heavy?

Let $P=(p_i)$ be a finite law of complete records. Work on its positive support. For an auxiliary frequency vector $v$ on that support use bits and define

$$
h(v)=-\sum_i v_i\log_2 v_i,\qquad
\ell_P(v)=-\sum_i v_i\log_2 p_i,\qquad
D(v\Vert P)=\ell_P(v)-h(v).
$$

A way to read these three quantities is to group strings of $m$ independent draws by empirical frequencies $v$. A type has $2^{mh(v)+O(\log m)}$ words, each of probability $2^{-m\ell_P(v)}$. Its total mass is $2^{-mD(v\Vert P)+O(\log m)}$. These auxiliary draws explain the geometry of one distribution. The theorem itself does not require physical replicas or independence between successive dates.

For each $d\ge0$ put

$$
U_P(d)=\max_{D(v\Vert P)\le d}h(v),\qquad
L_P(d)=\min_{D(v\Vert P)\le d}\ell_P(v).
$$

Thus $U$ asks for the largest log count at the given bound on rarity, and $L$ for the smallest surprise of an individual word within those groups. Higher $L$ means that even the most likely such words are less dominant. The two extrema may occur at different frequencies.

At zero both curves equal Shannon entropy. As $d$ grows, $U$ rises to the log support and $L$ falls to minus the log of the largest probability. Both eventually stop moving. $U$ is concave and $L$ convex by taking mixtures of feasible frequencies and using convexity of relative entropy in $v$. The curves are continuous, including at zero where only $P$ is feasible. These are properties of the attainable set of pairs $(\ell_P(v),h(v))$.

## 2. Exact equality of margins

For two finite laws at the same horizon use $\Delta U=U_A-U_B$, and likewise for $L$ and $H_q$. Their supports need not match. Then

$$
\boxed{
\inf_{0<q<\infty}\Delta H_q
=\min\left\{\inf_{d\ge0}\Delta U(d),\ 
             \inf_{d\ge0}\Delta L(d)\right\}.
}
$$

**Proof.** For $0<q<1$ put $c=q/(1-q)>0$. For $q>1$ put $c=1/(q-1)>0$. Respectively,

$$
\begin{aligned}
H_q(P)&=\max_v\{h(v)-cD(v\Vert P)\}
        =\max_{d\ge0}\{U_P(d)-cd\},\\
H_q(P)&=\min_v\{\ell_P(v)+cD(v\Vert P)\}
        =\min_{d\ge0}\{L_P(d)+cd\}.
\end{aligned}
$$

For the first identity subtract the expression at $v$ from $H_q$ to get $D(v\Vert w_q)/(1-q)$, where $w_q(i)=p_i^q/\sum p_j^q$. For the second subtract $H_q$ from the expression at $v$ to obtain $D(v\Vert w_q)/(q-1)$. Nonnegativity and equality at $w_q$ prove both. For the last equality in each line one can take $d=D(v\Vert P)$, and an optimiser at a given budget can only improve the expression by paying its actual divergence.

The inverse formulas are

$$
U_P(d)=\inf_{0<q<1}\left[H_q(P)+\frac{q}{1-q}d\right],
\quad
L_P(d)=\sup_{q>1}\left[H_q(P)-\frac{1}{q-1}d\right].
$$

To verify them directly, track $D(w_q\Vert P)$. Its derivative is $(q-1)\operatorname{Var}_{w_q}(\ln p)/\ln2$. As $q$ moves away from one on either side, the budgets therefore run from zero to that of the uniform distribution on the support, or to that of the uniform distribution on the maximisers of $p$, respectively. At those budgets the earlier equations are tight. At higher budgets let $c$ tend to zero. At zero budget take $q$ to one. A uniform $P$ makes both curves constant.

Each forward or inverse operation preserves a uniform additive inequality between two inputs. Hence a lower bound $b$ on the pair of curve differences is equivalent to the same bound on every $\Delta H_q$ off one. Shannon follows by continuity. Taking the greatest such $b$ proves the formula.

The lower curve uses cross entropy $\ell_P$, **not** minimum Shannon entropy within the budget. Indeed for $q>1$ the usual penalty on $D$ added to $h$ is $q/(q-1)>1$. Writing $\ell_P=h+D$ makes the remaining penalty range over all positive slopes. This is what lets the lower curve be recovered exactly.

## 3. Strict agreement when the margin vanishes

The infima over $d$ are minima because both curves eventually become constant. A negative margin implies a losing finite positive order, and a positive margin implies strict agreement. When the margin is zero the following is exact.

1. Check $H_1(A)>H_1(B)$.
2. For a lower order to tie, the upper curves must touch at a point where they have the same supporting line of finite strictly positive slope. This means one line through the point lies above both curves.
3. For a higher order to tie, the lower curves must touch at a point with a common supporting line of finite strictly negative slope, lying below both curves.

The second statement follows by taking a maximising budget for B in §2. Since $U_A\ge U_B$, equality of the two maxima requires equality there and the same maximiser for A. Conversely such a supporting line makes the maxima equal. For the third use a minimiser for A. Horizontal and limiting vertical supports by themselves cannot witness ties away from Shannon. This gives a decision criterion even for a strict win at every finite order with no uniform margin.

For example the independent per-round laws $(1/2,1/4,1/4)$ and $(1/2,1/2)$ give a strict win to the first at every finite positive order by the genuine split of one atom. After any number of independent rounds the largest atoms are still equal. The common margin stays zero. Even one extra independent fair bit for the second law defeats simultaneous victory at every finite date, though each fixed order eventually overcomes it.

## 4. Accumulation in general

Apply the theorem separately at each physical horizon, without changing the programmes generating the records. No stationarity, common input tape, asymptotic rates or independence across ticks is needed. The following are equivalent.

- For each fixed finite bank of extra bits on B's side, A eventually wins for every positive finite order at every later horizon.
- Both curve differences tend to $+\infty$ **uniformly in the budget** $d$.

For simple strict unanimity use §3 at each sufficiently late horizon. This criterion reformulates the full comparison and does not predict its sign from a short prefix. [The contingent-gain bound](Accumulation.md) and [the finite-state test](Rates.md) supply dynamical premises that do.

The construction is related to the [capacity curves of Study 23](../Causal-Records-r1/Order.md) and the [network calculation of Study 24](../Network-Orders-r1/Cuts.md). Here the entire record is a single source for the mathematical test. A physical receiver can have much less access to its spectrum. For a specified quantum carrier the calculation applies to its eigenvalues. A closed pure state's spectrum is not the law of its consequential records.
