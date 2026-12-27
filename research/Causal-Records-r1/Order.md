# A variable order on a network of receivers

*Study 23 · [Catalogue of records](Records.md) · [Joint history test](Histories.md) · [The one-cut bound](../Block-Orders-r1/Capacity.md) · [Checks](checks.txt)*

**Two receivers of the same recorded source can have different physically selected orders without either being wrong.** Their equipment, deadline and causal connections specify different capacities. With independent record production, a single curve relates that capacity to the exponential rate of exact recovery or its failure.

## 1. What the receiver gets

Fix a physical source of compatible orthogonal records with Born law $p$, a common root and a deadline. First take a single recorded word. It reaches a receiver through a finite directed acyclic network of noiseless channels carrying ordinary bits. Edge $e$ has capacity $c_e$ whole bits by the deadline. Waiting, reuse and spatial restrictions must already be represented in the time-ordered network. Allow routing and arbitrary encoding and decoding on classical labels. There is no side information, prior entanglement assistance or hidden signalling channel. The source and receiver may use reversible implementations that keep their discarded records elsewhere.

The smallest capacity of a cut separating source and receiver $r$ is $C_r=\min_{\text{cuts}}\sum_{e\ \mathrm{crossing}}c_e$, counting edges directed out of the source side. Every possible answer depends on at most $2^{C_r}$ distinct crossing messages for a deterministic protocol. Random choices independent of the word cannot improve the optimum, since a fixed random seed can attain at least the mean. By the [integral max-flow/min-cut theorem](https://courses.csail.mit.edu/6.854/21/Scribe/s6-maxflow/s6-maxflow.html) the network can route $C_r$ bits to one sink, allowing $2^{C_r}$ messages.

Sort the word weights $p_{(j)}$ in descending order. Then the maximum Born weight of correctly decoded records is

$$
\boxed{F_r=\sum_{j=1}^{\min(2^{C_r},|\operatorname{supp}p|)}p_{(j)}.}
$$

At most one label per message can be decoded correctly. Send a distinct index for each of the heaviest labels and reuse indices for the rest. No failure flag is required for guessing. The receiver need not know when a guess failed. A heralded-success task would require its own flag accounting.

This statement assumes an optimisable routing network. In a fixed block an apparatus may use a worse code. For a fixed encoding the actually available effects determine recoverability. The cut capacity alone is then an upper bound.

### One physical block can achieve several optima together

In a rooted broadcast tree with capacities on edges and free copying of *classical orthogonal* bits at branch points, order all word labels by probability once. Transmit the low-order binary digits of their zero-based ranks. Pass down each edge as many of the lowest digits as its capacity and incoming digits allow. Every receiver obtains exactly the number of bits of its path bottleneck, up to the full word length. Guess the least rank compatible with those digits. The top $2^{C_r}$ words are correct at each receiver simultaneously.

The same code and the same actual recorded block attain all these values. No receiver chooses a different world or changes its Born measure. This is a construction for a tree. It makes no claim of simultaneous optimality in a general network. The full source record can remain separately stored. Neither a failed decode nor a low-dimensional projection deletes the source history.

## 2. The geometry selects a response order

Now let the source produce $n$ independent records with the same nonuniform law $p$ on $d$ positive symbols. Suppose $C_r(n)/n\to R_r$ bits per record. This is a family of finite experiments. The physical network supplies the rate, which can change with position and deadline.

Define $w_i(q)=p_i^q/\sum_j p_j^q$ and let $H$ be Shannon entropy in bits. If $g$ symbols share the maximum probability, then for $\log_2 g<R_r<\log_2 d$ there is exactly one positive $q_r$ satisfying

$$
\boxed{H(w(q_r))=R_r .}
$$

Indeed the derivative of the left side is $-q\,\mathrm{Var}_{w(q)}(\ln p)/\ln 2<0$. Thus inside the interval

$$
\frac{dq_r}{dR_r}=-\frac{\ln 2}{q_r\,\mathrm{Var}_{w(q_r)}(\ln p)} .
$$

Here is what the order actually predicts. Write $D(v\Vert p)=\sum_i v_i\log_2(v_i/p_i)$ for relative entropy. Away from the threshold,

$$
\begin{aligned}
R_r<H(p)&:\quad q_r>1,\quad
-\lim_{n\to\infty}\frac1n\log_2 F_{r,n}=D(w(q_r)\Vert p),\\
R_r>H(p)&:\quad q_r<1,\quad
-\lim_{n\to\infty}\frac1n\log_2(1-F_{r,n})=D(w(q_r)\Vert p).
\end{aligned}
$$

Below the threshold most source weight is lost to this decoder. The high-probability records determine how rapidly the surviving fraction shrinks. Above the threshold nearly all the weight gets through. The remaining error comes from the less probable records. At $R_r=H(p)$ the two orders meet at Shannon. First-order exponents alone do not give the success probability there.

This applies the standard [source coding exponents, Theorem 2](https://arxiv.org/pdf/quant-ph/0202002#page=3) to a network of receivers. [Study 22](../Block-Orders-r1/Capacity.md) established the scarce-capacity side for a single rank constraint.

### Proof for the classical record

For a frequency vector $v$, a type contains $2^{nH(v)+o(n)}$ equiprobable words with combined weight $2^{-nD(v\Vert p)+o(n)}$. Both estimates follow by grouping the multinomial terms. There are at most $(n+1)^d$ types.

Below threshold a decoder with $2^{nR+o(n)}$ messages can cover at most the lesser of that number and a whole type. Fitting as much as possible of the best type attains the exponential bound. Thus the success exponent is the minimum over $v$ of

$$
D(v\Vert p)+[H(v)-R]_+.
$$

Above threshold, every type with $H(v)>R$ loses nearly all its weight. Conversely, for any $\eta>0$ the decoder can retain every type with entropy below $R-\eta$ at large enough $n$. Letting $\eta$ decrease to zero gives the failure exponent $\min_{H(v)\ge R}D(v\Vert p)$ in the interior, using continuity and approximation by types.

For either problem use

$$
D(v\Vert p)=D(w(q)\Vert p)+
\frac{1}{q}D(v\Vert w(q))+\frac{1-q}{q}(H(v)-R)
$$

at $H(w(q))=R$. In the first problem the positive part compensates any negative last term. In the second the last term is nonnegative on the permitted set. Equality occurs at $v=w(q)$, proving both claims.

For $R$ below $\log_2 g$, the maximum-weight words already fill the available space. The exponent is $-\log_2 p_{\max}-R$, the infinite-order limit. The same exponent holds at the boundary at the exponential scale. At or above the full support rate, a carrier that actually fits every label has zero error. The limiting rate alone is insufficient at exact equality. Uniform sources do not identify a unique order. A source with persistent correlations need not have this threshold curve.

## 3. One example

Take identical 80/20 binary records throughout the broadcast tree. The table uses the asymptotic bottleneck rates corresponding to the listed orders, rounded.

| Bits reaching the receiver per record | Order | Event with exponentially small weight | Exponent in bits |
|---:|---:|---|---:|
| 0.114676 | 3 | Correct decode | 0.238022 |
| 0.322757 | 2 | Correct decode | 0.116818 |
| 0.721928 | 1 | Threshold | 0 |
| 0.918296 | 0.5 | Incorrect decode | 0.070299 |

The selected order is a function of both the causal capacity and the source law. A bare edge count cannot determine it. A receiver whose capacity grows through the threshold passes from higher orders to lower ones for this task. This does not replace the full source weights with the tilted law, or make success in compression an ethical objective.

## 4. Recover the order and the Hill number from the shape of the curve

![Two receivers of the same source give orders two and one half. The tangent meets the horizontal axis at log breadth.](Recovery.svg)

Put the bits available per record $R$ on the horizontal axis. On the vertical axis plot $E(R)$, the exponential decay rate of the smaller of success and failure. Take the limiting curve over one fixed source and task. In the interior above the maximum-weight degeneracy floor, $E(R)=D(w(q)\Vert p)$. At the Shannon threshold this is zero. Indeed types on either side arbitrarily close to $p$ give subexponential lower bounds on the two weights in the limit.

For $q\ne1$ define $H_q(p)=\log_2 D_q(p)=\log_2(\sum_i p_i^q)/(1-q)$, where $D_q$ is Hill breadth. Substitution gives

$$
E(R)=\frac{q-1}{q}\big[H_q(p)-R\big].
$$

Although the order varies, its derivative drops out of the tangent formula. With $V=\mathrm{Var}_{w(q)}(\ln p)$, differentiation in $q$ gives $dE/dq=(q-1)V/\ln 2$ and $dR/dq=-qV/\ln 2$. Consequently

$$
\boxed{\quad E'(R)=\frac{1}{q}-1,\qquad
q=\frac{1}{1+E'(R)},\qquad
\log_2 D_q(p)=R-\frac{E(R)}{E'(R)}.\quad}
$$

**The slope gives the order. The horizontal intercept of the tangent gives the log breadth at that order.** At the minimum the tangent lies on the axis. The location of the minimum gives $H_1$ directly. For the 80/20 source at $R=0.322757$, the slope is $-1/2$. The tangent meets the axis at about $0.556393$ bits, giving $D_2=1/(0.8^2+0.2^2)=1.470588\ldots$. At $R=0.918296$ the slope is $+1$. The intercept is about $0.847997$ bits and $D_{1/2}=1.8$.

There is a useful inverse result. For a finite positive nonuniform law, **an exact open arc of the curved part determines the entire unordered probability spectrum**. Since $E''(R)=\ln 2/(q^3 V)>0$, such an arc gives an open interval of orders. Away from one the intercepts determine $\sum_i p_i^q$ there. If two finite spectra agree on that interval, subtract their sums and combine equal probabilities. The difference is a finite sum $\sum_j a_j e^{q x_j}$ with distinct $x_j=\ln p_j$. Its first $m$ derivatives starting at order zero vanish at an interior point, where $m$ is the number of distinct exponents. The Vandermonde matrix on those exponents is invertible. All multiplicity differences $a_j$ vanish.

This is an identifiability statement given exact asymptotic data. Inferring tiny weights from a noisy arc can be very unstable. A single receiver at one rate does not supply the curve. Even exact recovery of the spectrum leaves open the physical meanings of the labels, where their copies reside, their relative phases and how they affect future interactions. The same mathematics applies to optimal subspace weight for independent copies of a fixed density matrix in [Study 22](../Block-Orders-r1/Capacity.md). The spectrum there belongs to the specified subsystem.

## 5. When easier prediction means lower breadth

Compare two policies from the same present at the same physical resolution and endpoint. Fix the task of guessing the complete recorded outcome. Let $F_A(K)$ and $F_B(K)$ be the optimal success weights if the receiver can get any one of $K$ messages. Here allow every integer $K$, including nonpowers of two. This comparison holds for arbitrary finite correlated records. It does not require repeated independent trials.

If $F_A(K)\ge F_B(K)$ at every budget, the spectrum for $A$ majorizes that for $B$ by definition. Then

$$
D_q(A)\le D_q(B)\qquad\text{for all }0<q<\infty.
$$

The inequality is strict at every such order if the sorted positive spectra differ. To see it, pad both with zeros to the same size. For either law $p$,

$$
\sum_i(p_i-t)_+=\max_{K\ge0}\big[F(K)-Kt\big],\qquad F(0)=0 .
$$

The left side for $A$ is therefore at least that for $B$ for every $t$. Every convex function evaluated on these finitely many probabilities can be matched by a linear function plus a nonnegative combination of these hinges, by joining its values with straight lines. The linear part cancels after summation. If sorted spectra differ, the hinge sums differ at some interior knot since their slopes count probabilities above $t$. A strictly convex function assigns positive slope changes at every interior knot. Apply this to $x^q$ above one, $-x^q$ below one, and $x\ln x$ at one, with the usual limits at zero. Passing to log breadth gives the claimed direction.

For example, a source fixed to one outcome is perfectly predictable at every budget and has breadth one. Increasing a receiver's capacity at a *fixed* source can also make prediction easier while leaving that source's breadth unchanged. A decision that changes the receiver, the source and the later uses of the records requires all three effects to be tracked. Ordering the probability spectra alone cannot measure the later uses.

## 6. What is invariant across observers?

The function sending each receiver to its recoverable questions and response curve is a property of the given network. A receiver can be part of that network without knowing the function. Two receivers with identical laws and capacities have identical *optimal exact-recovery curves* in this model. They need not have identical records, costs for other tasks, or personal valuations.

For a fixed, exactly recorded source law, its complete Hill profile and every capacity curve above are specified without selecting one privileged receiver. Reducing a family of receiver-relative consequences to a scalar for the entire block requires another argument. Neither the record selection theorem nor the source coding theorem supplies that reduction.
