# Which order should measure lushness?

*Study 19 · [The geometry of ethical relations](../Withdrawal-r1/Programme.md) · [The family of effective counts](../Generativity-and-Restraint-r1/Renyi.md)*

**Orders above one make a substantive proposal about value. A gain of a given size can matter more on the part of the field where probability is already most concentrated. That proposal changes the extinction verdict on the original ring. It can also make a very improbable history decisive for an investment that affects everyone.**

Use the same present, records, probabilities, physical budget and horizon throughout each comparison. Write $p_i$ for the probabilities of complete histories. For finite $\alpha>1$,

$$
H_\alpha(p)=-\frac{1}{\alpha-1}\log_2\sum_i p_i^\alpha,\quad
L_\alpha=2^{H_\alpha},\quad
u_i=\frac{p_i^\alpha}{\sum_jp_j^\alpha}.
$$

Shannon is the limit at one. The highest order, min-entropy, measures $-\log_2\max_i p_i$. A larger order changes the question the measure answers. It does not improve the precision of an estimate of the same quantity.

## 1. The strongest positive case

The [pressure proof](Pressure.md) derives an entire family of orders by changing a physical clock in Chapter 10. It continues to use ordinary expected service time. Order two is exact for an independent deadline with a half-life of two burden doublings. Different relative hazard rates can change the verdict.

For an interpretation on complete laws use relative entropy $D(q\Vert p)=\sum_i q_i\log_2(q_i/p_i)$ on the support of $p$. Direct expansion gives

$$
\boxed{H_\alpha(p)=\min_q
\left[H_1(q)+\frac{\alpha}{\alpha-1}D(q\Vert p)\right].}
$$

Indeed the expression exceeds $H_\alpha(p)$ by $D(q\Vert u)/(\alpha-1)$. Its unique minimiser is $u$. This gives a genuine conservative interpretation. Among alternative probability laws consider how little Shannon breadth could remain, charging for the departure from the stated law. Increasing the order reduces that charge. At order two its coefficient is two. Natural probabilities have not changed. A choice to discount breadth this way would require a reason to use this penalty, its direction and its scale.

There is also an exact local meaning. If a single history $i$ is physically refined into outcomes with conditional order-$\alpha$ breadth of $b$ bits, leaving everything else unchanged, the gain is

$$
G_\alpha(i,b)=
-\frac{\log_2[1-u_i+u_i2^{-(\alpha-1)b}]}{\alpha-1}.
$$

The slope at $b=0$ is $u_i$. For all $u_i<1$ increasing the supply on that one history has a **finite ceiling** $-\log_2(1-u_i)/(\alpha-1)$. At order one the gain is $p_i b$ without a ceiling. On one side of a fair fork, order two gives strictly less than one extra bit for every finite bank, however large. Giving one fresh bit on *both* sides gives exactly one. This is a forceful argument for higher orders if further abundance on a favoured part of the field should become unable to compensate a fixed loss elsewhere.

The ordinary rate-versus-offset argument still holds for a positive rate in the **chosen whole-field score**. A positive conditional production rate alone need no longer supply one.

## 2. Two forms of recursion

Given a prefix $x$ with probability $p_x$ and a continuation with score $h_x$, the whole score at order above one is

$$
-\frac{1}{\alpha-1}\log_2\sum_x p_x^\alpha 2^{-(\alpha-1)h_x}.
$$

For a choice confined to one positive-probability prefix, improving that conditional score improves the whole. If two controllers can revise independently on separate prefixes, their separate maxima can be combined. There is no general failure of consistency on reaching a known history.

If the selector can actually choose any $p$ at equal cost and retain the selection record, minimising the sum inside the logarithm gives $p_x\propto 2^{h_x}$. The best whole count is $\sum_x 2^{h_x}$. This familiar formula survives, with each child evaluated at the chosen order. A constrained physical policy still has to be implementable. The additive loss account in [Study 17](../Ethical-Geometry-r1/Geometry.md) must change. One can telescope the sums of powers with weights $P(h)^\alpha$, but those weights do not generally sum to one at a layer.

The harder case is a decision that has to serve several situations together. With further production $b$ on all prefixes in an event $E$, the gain formula in §1 uses $u(E)=\sum_{i\in E}u_i$. A whole group of histories with high ordinary probability can have very little of this weight.

## 3. A choice between nearly everybody and a rare history

[Interactive comparison](Compare.html) · [Can an adapter determine the order?](Adapter.md)

One physical setting must be fixed before a common event. With probability $p>1/2$ the call is of type A. Otherwise it is of type B. The setting can supply the same $b>0$ additional fresh bits on exactly one type of call. The apparatus can be configured for one or the other. It cannot switch after the call arrives.

An isolated device also runs on type A, supplying $m$ additional fresh fair bits. It takes nothing from the responding device and creates no additional route that it can use. All records count. The joint prefix consists of $2^m$ histories of probability $p/2^m$ and one history of probability $1-p$. No extra retained source distinguishes further cases.

Shannon prefers serving A by $(2p-1)b$. The higher order favours B exactly when

$$
(1-p)^\alpha>p^\alpha 2^{-(\alpha-1)m}
\quad\Longleftrightarrow\quad
\boxed{m>\frac{\alpha}{\alpha-1}\log_2\frac{p}{1-p}.}
$$

At $p=0.99$, order two first switches to the one per cent call at **fourteen** background bits. At order $1.1$ the first integer is 73. For any fixed finite order above one, an arbitrarily small minority of calls can win by enough physical refinement elsewhere. This is a comparison of probabilities of situations, not a comparison of the moral standing of groups of people.

There are two coherent readings. If the whole record is what matters, the relatively barren part of the distribution has a stronger claim precisely because of the abundance elsewhere. If the added distinctions are causally insulated from the service and should cancel, this switch identifies the problem with the higher order. The extra device shares a cause with the call. An independent addition with the **same law on every history** would cancel at all orders. The [common fair bit result](../Common-Surface-r1/One_bit.md) spells out the additional assumptions that convert this difference into a uniqueness argument. [Study 17](../Ethical-Geometry-r1/Assessment.md) gives a version where both competing institutions can change their policies.

## 4. An observer cannot keep every earlier assumption

Let two binary records each have probabilities $a,1-a$ with $1/2<a<1$. Start at independence. Subtract a small $\epsilon$ from both diagonal entries of the joint table and add it to both off-diagonal entries. The marginals stay fixed. At zero the derivative of the joint sum of powers is

$$
-\alpha\left(a^{\alpha-1}-(1-a)^{\alpha-1}\right)^2<0.
$$

Hence for all sufficiently small positive $\epsilon$, $H_\alpha(X,Y)>H_\alpha(X)+H_\alpha(Y)$. For example, at $a=3/4$ and $\epsilon=1/32$ the table has weights $(17,7,7,1)/32$. Its collision probability is $388/1024$, below the independent $400/1024$. If unresolved breadth is defined by subtracting the score already recorded, observing $X$ now leaves **more** about $Y$ than the whole score of $Y$ alone.

An alternative definition of conditional uncertainty can avoid this conclusion. Then that conditional quantity cannot also be the difference of the two complete scores in this case. The bridge between [observer relativity and grouping](../Observer-Relativity-r1/Observer_relativity.md) is a substantive choice.

## 5. Where this leaves the ring and the manuscript

On [the last-line ring](Ring.md) every fixed ongoing gamble that can permanently close the entire field loses eventually to Safe at every fixed order above one. The survival result changes for known deadlines. In a world where the rest of the field keeps producing after the last line goes, the bound tracks the surviving distinctions there. No higher order identifies a living valuer by its label.

For policy comparisons from a common present it is useful to calculate the range of orders on which the sign is stable. This produces a sensitivity test without choosing an arbitrary average over orders. Disagreement identifies a distributive commitment requiring an argument. Equal signs on a particular example cannot identify the measure. In fact the [unrestricted ordering across every continuation](../Ethical-Geometry-r1/Assessment.md) coincides across all finite positive orders under its strong readout assumptions.

My provisional recommendation is to retain Shannon for the current whole-history argument while treating order two as a serious rival. A change of order would require revisiting the observer argument, the price of conditional generativity and the scope of the extinction result. A physical route problem can warrant order two even if the whole-field ranking uses order one.

[Reproduce the checks](verify.py) · [Results](checks.txt)
