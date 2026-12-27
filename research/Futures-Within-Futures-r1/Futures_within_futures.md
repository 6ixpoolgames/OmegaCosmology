# Futures within futures

*Omega Cosmology · Research note · 21 December 2026*

**An entire curve of lushness at the present can conceal which early differences govern later growth. Keep the curve at every reachable history. This gives the mean rate, the dispersion of rates and the depth at which each difference first becomes predictable.**

The proofs use finite, nested records through each finite horizon. That includes a compatible quantum record when a physical model supplies one. The argument does not choose a preferred family of quantum histories.

[Prior gradient argument](../Common-Present-r1/Universal_law.md) · [Conditional projection](../One-Field-r1/One_field.md) · [Strict comparisons on three outcomes](Three_outcomes.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. Which future?

Fix one physical present, the actual controls, one feasible policy including its responses to events, and a common clock. Keep complete histories, with costs, selectors and consequences for others included. Write $h$ for a reachable history through date $t$. At $h$ some uncertainty has been resolved. What can still follow has its own lushness profile

$$
H_h(T)=H(X_{t+1:T}\mid X_{1:t}=h),\qquad L_h(T)=2^{H_h(T)},\qquad T\ge t.
$$

A complete path at the end has no unresolved continuation within that horizon. Its remaining count is one. A future assessed this way is a possible *later present*, together with the law of everything that can follow it. Its early consequences remain in the larger history.

Let $p_i$ be the actual conditional probability of child $hi$. At every common end $T\ge t+1$ the chain rule gives

$$
H_h(T)=H(p)+\sum_i p_i H_{hi}(T),\qquad
L_h(T)=2^{H(p)}\prod_i L_{hi}(T)^{p_i}.
$$

Expansion of the logarithm of each complete probability $p_i P(x\mid hi)$ proves both. The same equation holds across any later cut of the tree that every history reaches exactly once before $T$, using the chances of its prefixes. Every early distinction enters once. Adding separate scores for every subtree would count it repeatedly.

## 2. How a branch expands or contracts

Define the growth in bits during interval $[u,u+1]$ by $r_h(u)=H_h(u+1)-H_h(u)$. Then $r_h(t)=H(p)$ and for $u\ge t+1$,

$$
\boxed{r_h(u)=\sum_i p_i r_{hi}(u).}
$$

The first fork supplies its own increment once. At every later date, each child contributes its reach probability times the rate it sustains. If there are many populations living together within one outcome, take their joint record first. Probability weighting applies to mutually exclusive histories.

Complete accumulated history entropy cannot fall along the horizon of a fixed projection. Its increment is a conditional entropy. Three signed quantities have different uses.

- A branch falls behind the parent average at rate $r_{hi}(u)-r_h(u)$. It can still be growing.
- Its share $w_i(T)=L_{hi}(T)/\sum_jL_{hj}(T)$ falls if its growth factor is smaller than the growth factor of the sum. This compares to a different average. In particular, the change in $\log_2(w_i/w_j)$ is exactly $r_{hi}-r_{hj}$.
- A feasible action A in an actual later present $h$ can destroy access compared with B. Its signed effect in bits is $\Delta_h(T)=\log_2[L_h^A(T)/L_h^B(T)]$. If reaching $h$ has the same probability $m>0$ and every other history is unchanged, its exact effect at the root is $m\Delta_h(T)$. A loss of three bits on a branch reached one quarter of the time costs three quarters of a bit at the root. A benchmark for calling the effect bad must be specified. A worse draw says nothing by itself about the quality of the decision.

For two policies with a genuinely common partition and unchanged reach probabilities, the differences of continuation rates add with precisely the same weights. When reach probabilities change as well, compare the two full recursions. A policy can lose access to a branch completely. No counterfactual continuation on that branch is needed to evaluate the policy that never reaches it.

There is a useful connection to the previous gradient. At fixed conditionals, the marginal effect of increasing the chance of child $i$ by taking probability proportionally from the original distribution is

$$
b_i(T)=\log_2\frac{L_{hi}(T)}{p_i L_h(T)}.
$$

Indeed the tangent is $e_i-p$. Differentiating the first equation in §1 gives this expression. Its probability-weighted mean is zero. Hence

$$
\boxed{b_i(T+1)-b_i(T)=r_{hi}(T)-r_h(T).}
$$

A branch growing faster than its parent average gains marginal standing with every such interval. The accumulated difference must first pay any initial deficit. These marginal effects telescope down a path to $v$ as $\log_2[L_v(T)/(P(v)L_{\rm root}(T))]$. They are comparisons of changes in a law, with the specified controls held fixed.

## 3. Where is the growth determined?

Fix a future interval $u$ and a depth $d\le u$. Let $V_d$ be the random prefix reached at $d$. Distinct prefixes can have different rates for that same interval. Define

$$
F_h(u)=P(h)\sum_i p_i\big(r_{hi}(u)-r_h(u)\big)^2.
$$

Then

$$
\boxed{
\operatorname{Var}\big[r_{V_d}(u)\big]
=\sum_{t=0}^{d-1}\sum_{|h|=t} F_h(u).
}
$$

To prove it, expand the square at each fork. The contribution is $\sum_i P(hi)r_{hi}^2-P(h)r_h^2$. Every interior square cancels. Only the mean square at depth $d$ and the square of the root mean remain.

This measures the separation in expected later growth revealed by resolving a fork. A fork can generate a great deal of breadth immediately and distinguish no later rates. It can also determine radically different later prospects. The law assigns each increment of predictive dispersion to the cut at which it appears. Which cuts are physically meaningful depends on the record and clock. An observation can reveal a difference it did not cause. Establishing control requires an intervention.

For the geometry of an entire profile, use two later intervals $u,v\ge d$. The same expansion gives

$$
\operatorname{Cov}(r_{V_d}(u),r_{V_d}(v))
=\sum_{|h|<d}P(h)\sum_i p_i
[r_{hi}(u)-r_h(u)][r_{hi}(v)-r_h(v)].
$$

Positive terms identify forks whose relatively productive branches tend to retain their lead at the second interval. Negative terms register reversals. Taking the two dates equal recovers the variance. No weights across dates are required. The variance and covariance describe the structure of growth. They carry no extra reward in the lushness calculation.

### An example invisible even to the entire sequence of counts

One apparatus produces two successive independent fair bits. A setting picks which of the two recorded bits controls a later gate. The gate supplies two fresh fair bits every following round when the selected bit is one and none when it is zero. Assume matched resources and no further differences. Both bits remain recorded.

In either setting the whole field gains exactly one bit per round, including the first two. For any $T\ge 2$ there are two histories of mass $1/4$ and $2\cdot4^{T-2}$ histories of mass $1/(4\cdot4^{T-2})$. Thus even the unordered list of probabilities agrees at every end.

| Gate uses | Later rates after observing bit one | Variance first revealed at bit one | Variance first revealed at bit two |
|---|---|---:|---:|
| First bit | 0 and 2 | 1 | 0 |
| Second bit | 1 and 1 | 0 | 1 |

In one setting the first bit already determines whether future production continues. In the other the answer is still open. The difference can matter to a policy that acts between the readings. If that intervention is available, compute its actual consequences. This example supplies no ethical tiebreaker. Moving the gate to any of $n$ independent recorded bits moves the entire unit of variance to any chosen depth without changing the root count profile.

### A bound across depths

Suppose all rates for the chosen interval are between 0 and $B$ and the root rate is $\mu$. Then $r^2\le Br$ gives

$$
\sum_{|h|<d}F_h(u)\le\mu(B-\mu)\le B^2/4.
$$

For any $\epsilon>0$ the expected number of steps before $d$ where resolving the next outcome changes the rate forecast by at least $\epsilon$ is at most $\mu(B-\mu)/\epsilon^2$. Each such step contributes at least $\epsilon^2$ in squared change. The gate example saturates the variance bound with $B=2$.

There is a version for permanent separation. Suppose for each reachable finite prefix the average rate $R_h=\lim_{T\to\infty}H_h(T)/(T-|h|)$ exists in $[0,B]$. For finite forks, divide the recursion by the remaining duration and take the limit. The first fork costs only a finite offset and $R_h=\sum_i p_i R_{hi}$. Apply the bound with $R$ at every depth and let the depth grow. The expected total number of changes of any fixed size $\epsilon$ or greater is finite. Consequently almost every history has only finitely many such changes to the conditional long-run rate.

This permits indefinitely many new forks, small changes, rare drastic changes and renewed separation in a moving time window. It puts a limit on repeatedly revising the forecast of the *same* bounded asymptotic rate. It presupposes neither equilibration nor a uniform physical ceiling across all universes.

## 4. What pairing can buy

Let $X,Y$ be two early records with fixed marginals. Start with independent law $P_0$. Let $L_{ij}$ be the conditional continuation count of the whole field after each pair through the same end. A feasible change alters the joint law to $P$ while leaving those conditional laws unchanged. Subtracting the two recursions gives

$$
H_{\rm whole}(P)-H_{\rm whole}(P_0)
=\sum_{ij}(P_{ij}-P_{0,ij})\log_2 L_{ij}
-D_{\rm KL}(P\Vert P_0).
$$

The difference of the two marginal entropy sums vanishes. The remaining immediate cost is the mutual information of the new pairing. For a two-by-two rectangle adding $t$ to both diagonals and taking $t$ from both other cells,

$$
\boxed{\Delta H=t\log_2\frac{L_{11}L_{22}}{L_{12}L_{21}}-I_P(X;Y).}
$$

At positive independence the cost has zero derivative. A strict difference between the two products therefore determines which sufficiently small change improves lushness. For finite changes the entire cost must be paid. Starting with four equally likely outcomes and $t=.05$, the cost is 0.029049 bits. With no further differences the net change is negative. If only cell 11 supports four equal continuations, the gain is 0.1 bits and the net change is positive 0.070951 bits.

For any positive starting coupling the marginal effect is the log of the continuation cross ratio divided by the current probability cross ratio. For a freely adjustable positive two-by-two coupling at fixed positive margins, the unique optimum equates the two cross ratios. This follows because the second derivative is $-\sum_{ij}1/(P_{ij}\ln 2)<0$ on the four cells and the first derivative goes from positive to negative infinity. Physical constraints can restrict the available segment.

If every rectangle has equal continuation products, $L_{ij}=a_i b_j$ on a positive rectangular domain. Fixing row 1 and column 1 gives $L_{ij}=L_{i1}L_{1j}/L_{11}$. Then the weighted continuation term is determined entirely by the marginals, and any departure from independence lowers whole-field lushness by exactly the mutual information. If the intervention changes the continuation laws, use the full recursion with each policy's own laws.

**Scope.** This resolves how the lushness account prices effects of a pairing. Ethical priority remains a separate claim. [A strict local test](Three_outcomes.md) identifies how small a comparison can be sufficient to extend that priority across a rich finite field.
