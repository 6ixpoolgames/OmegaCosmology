# Exact common states from arbitrary pure pair sources

Research draft · 27 December 2026 · [Seven-site test](Seven.md) · [Earlier construction](../Shared-Access-r2/Proofs.md)

**For a single product filter with no residual systems, the optimum success exponent is the same as for classical local flags on every connected graph.** Independent pure pair sources may have arbitrary finite dimensions and unequal Schmidt coefficients. The graph is fixed. This gives an operational interpretation to a Hill order for a coherent target. It does not assume that a linear tensor restriction occurs with probability one.

## Statement

Let $G=(V,E)$ be finite, connected, loopless and have at least two vertices. Source e emits an independent unit vector on its two endpoints. At v the successful map is a contraction to the space spanned by the orthonormal labels $|i\rangle$. There is one row per passing label. The maps may mix incoming legs arbitrarily. No communication, joint source, summation over successful Kraus branches or entangled residual is available. In matched Schmidt bases, source e has coefficients $\sqrt{p_e(j)}$ with $p_e$ a probability distribution. Restrict each leg to the positive support.

Assume the unnormalized output is $\sum_i z_i |i\rangle^{\otimes |V|}$ exactly. Thus the scalar amplitude of every nonconstant tuple of output labels is zero. Let $a_i=|z_i|^2$. The same argument applies to a local measurement with rank-one passing effects at every vertex and pure input pairs. Only the norm bound of one on each passing row and the mixed-label zeros are used.

Write $\delta(S)$ for the edges crossing a cut. The all-cut cost and its linear programming dual are

$$
 C=\min_{x\ge0}\{\sum_e x_e:\ x(\delta S)\ge1\}
 =\max_{y\ge0}\{\sum_S y_S:\ \sum_{S:e\in\delta S}y_S\le1\}.
$$

Include every nonempty proper vertex subset up to complementation. Then

$$
 \boxed{\sum_i a_i^{1/C}\le 1.}
$$

Consequently an exact normalized target with squared amplitudes r has success probability at most $(\sum_i r_i^{1/C})^{-C}$. For the product distribution $r=p^{\otimes n}$ this bound has the optimal exponential rate $(C-1)H_{1/C}(p)$. For C equal to one the rate is zero. The achievability proof uses freely designed pure edge states and allows their dimensions to grow with n.

## 1. Make the dual cuts into a tree

Choose one physical vertex o as root and always use the cut side excluding o. Among optimal dual solutions minimize $\sum_S y_S |S|(|V|-|S|)$. An optimum exists by finiteness and connectedness. If two positive sets S,T overlap without containment, shift $\min(y_S,y_T)$ of both weights onto their intersection and union. Both are nonempty and avoid o. Edge loads cannot increase, by the pointwise cut inequality. The secondary objective decreases by $2\min(y_S,y_T)|S\setminus T||T\setminus S|$, a contradiction.

The positive sets are therefore disjoint or nested. Form the inclusion tree, adding the full set and all missing singleton leaves with zero length. The link above a proper set S has length $y_S$. Children partition their parent. Root at the full set. No positive set contains o. This last fact will keep one passing label unchanged in the orthogonalizations.

## 2. Distribute each source along its path

Route the index j of an original edge e from its two endpoint leaves up to their lowest common ancestor, where the two copies are summed with matching index. The links traversed are exactly the cuts splitting e. At every tree link S insert the diagonal map
$$
 W_S=\rho_S^{y_S/2},\qquad
 \rho_S=\bigotimes_{e\in\delta(S)}\operatorname{diag}p_e .
$$
It acts on the tuple of indices leaving S. Each original edge has load $b_e=\sum_{S:e\in\delta S}y_S\le1$. At its meeting node insert the remaining scalar factor $p_e(j)^{(1-b_e)/2}$. This factor has magnitude at most one. Along each index the weights multiply to exactly $\sqrt{p_e(j)}$. The modified contraction gives the original amplitude without renormalization.

For each physical leaf begin with its passing row, viewed as a vector of coefficients. The operation at an internal node before its upward diagonal map contracts pairs of matching indices from distinct children. It leaves indices exiting the node free. The Euclidean norm of the result is at most the product of child norms. To see this, merge two child tensors at a time, contracting all their mutual indices at once. After rearrangement this is matrix multiplication, with Frobenius norm bounded by the product of the two Frobenius norms. A merge with no common indices is a tensor product. The remaining edge weights are diagonal contractions on one of the legs about to be paired. No unpaired internal index becomes a trace over two legs of the same merged tensor.

## 3. Charge each cut once

Order the labels. At each positive link S, consider the original messages just **after** $W_S$, before any projections, for all assignments of passing labels to its leaves. Define $U_{S,<i}$ to be the span of messages for assignments containing at least one label strictly earlier than i. Define $U_{S,\le i}$ analogously with at least one label at most i. Let $P_{S,i}$ project orthogonally onto $U_{S,\le i}\ominus U_{S,<i}$. For fixed S these projections are mutually orthogonal.

In computing the all-i amplitude insert $P_{S,i}$ after $W_S$ simultaneously at every positive link. The scalar is unchanged. Indeed, by induction the incoming modified message just after $W_S$ equals the original all-i message plus a linear combination of messages with some earlier label. This follows by multilinearity at child merges. The current vector lies in $U_{S,\le i}$, so the projection subtracts a vector in $U_{S,<i}$. This preserves the induction assertion. At the root, every correction contains an earlier label, while o still carries i. Every correction is a forbidden mixed tuple and has zero amplitude. This argument does not require the projections on nested links to commute.

Set $m_{S,i}=\operatorname{tr}(\rho_S P_{S,i})$. Then $\sum_i m_{S,i}\le1$. For $0<y_S\le1$,

$$
 \|P_{S,i}W_S\|_{\rm op}^2
 =\|P_{S,i}\rho_S^{y_S}P_{S,i}\|_{\rm op}
 \le m_{S,i}^{y_S}.
$$

For a unit vector in the projected space apply scalar concavity of $t^{y_S}$ to its spectral weights, then bound its expectation of $\rho_S$ by the trace on that space. A zero projection gives zero immediately.

The row norms are at most one. The node norm estimate and the last inequality yield
$$
 |z_i|^2\le\prod_{S:y_S>0}m_{S,i}^{y_S}.
$$
Raise to power $1/C$, sum in i and use Hölder with weights $y_S/C$. This proves the claim.

## 4. Attaining the exponent coherently

The [local projection construction](../Shared-Access-r2/Proofs.md#4-local-projections-at-the-cut-rate) gives M selected assignments of uniform independent edge indices, one per common label, at total logarithmic dimension $(C+o(1))\log_2 M$. A vertex can distinguish the M local tuples. Its successful map is a partial permutation onto these labels. All successful tuples have consistent labels. This step uses the representation in [Vrana and Christandl, Theorems 2–3](https://arxiv.org/pdf/1603.03964#page=5) plus selection of a joint class of local totals.

For a nonuniform product law, let T be the polynomial number of types and $M_t$ the number of words in type t, each of probability $u_t$. For each type use that construction with edge dimensions $d_{e,t}$. On each edge independently prepare the pure state

$$
 \sum_{t=1}^T\sum_{j=1}^{d_{e,t}}
 \frac{|t,j\rangle |t,j\rangle}{\sqrt{T d_{e,t}}}.
$$

Include the type index even on unused edges. At each site pass only on matching incident types and on an allowed local tuple for that type. Map it coherently to the corresponding word. This is a partial permutation since type classes are disjoint and each word has only one selected local tuple per site. Connectedness forces a single global type. No record of the type is retained separately. The unnormalized squared coefficient of each word in t is $T^{-|E|}/\prod_e d_{e,t}$.

Let $B_n=(\sum_w r_w^{1/C})^{-C}$. Since $B_n u_t\le M_t^{-C}$, every squared coefficient is at least $2^{-o(n)}B_n u_t$, with a common slack factor. The sublinear overhead can be made uniform for $M_t$ up to an exponential in n by first fixing the allowable fractional overhead and treating finitely many small sizes separately. At one vertex attenuate the basis coefficients down to the exact target proportion and supply any desired phases. This achieves success at least $2^{-o(n)}B_n$ with one product filter. For a deterministic target use trivial sources.

## What changes relative to flat edges

For a triangle and p = (0.8, 0.2), the earlier [flat-pair single-filter rate](../Shared-Access-r2/Rates.md) is $1.5H_0(p)-H_\infty(p)=1.178072$. Allowing nonuniform pairs changes it to $0.5H_{2/3}(p)=0.401338$. These are optimized decay exponents in bits per target letter. The exponent difference is substantial even though both models have the same graph and both can produce the target with nonzero probability. No claim about the least Euclidean wire cost for this biased construction follows.

## Boundary of the proof

A general quantum device may produce a different vector of unused outputs for each label. If those systems survive, the mixed-label zeros still hold as vector equations. The argument with Euclidean norms now starts from local Hilbert–Schmidt norms, which can exceed one even for a valid measurement. Operator norm alone does not justify that step. Arbitrary mixed sources can be purified at an endpoint only at the cost of retaining an extra output there. The statement above is restricted to the specified pure model.
