# Success exponents and geometric prices

[Summary](Sharing.md) · [Lemmas and construction](Proofs.md) · [Related work](Literature.md)

Use the notation of the [proofs](Proofs.md). All rates concern finite alphabets and independent repetitions of a prescribed target distribution. Source distributions may be designed for each block.

## 1. Classical flags with biased labels

For a uniform target of size M use a minimum all-cut cover in the local projection construction. Each target label has unconditional probability at least $M^{-C-o(1)}$. One all-pass condition is essential here. Restriction to a subset of the constructed labels is local because each passing station can identify its own label and the original joint pass already guarantees equality.

For exact conditional law $p^{\otimes n}$ partition words into T empirical types, with T polynomial in n. Type t has $M_t$ words, each with mass $u_t$. Let

$$
 Z_n=\left(\sum_w p^{\otimes n}(w)^{1/C}\right)^{-C}.
$$

The classical converse gives $s_n\le Z_n$. Every edge independently guesses the same kind of type flag uniformly from the T options and runs its local part for its guess. At every vertex require all incident types to agree, including flags on unused links. On global pass the flags coincide by connectedness. Then the selected type protocol forces every passing label to agree. Before additional thinning, each word has unconditional agreement probability at least $T^{-|E|}2^{-o(n)} M_t^{-C}$. The sublinear cost can be chosen uniformly for all $1\le M_t\le |\mathrm{supp}(p)|^n$ by absorbing the fixed-size cases into a constant for each accuracy level.

Since $Z_n u_t\le M_t^{-C}$, one vertex can thin its own passed output by a word-dependent acceptance probability until each word has unconditional probability $T^{-|E|}2^{-o(n)}Z_n u_t$. Local rejection cannot create a false pass. This proves exponent $L(C,p)$. A quantum network can implement classical sources. The quantum upper bound on probability follows from $\mathcal I(B)$, giving the claimed bracket for exponents. The exponent exists by concatenating successful protocols for independent blocks and applying subadditivity to negative log suprema.

## 2. Fixed positive error in the common law

Continue to forbid any disagreement on all-pass trials. Allow the conditional output law r to differ from the target by total variation at most a fixed $\varepsilon\in(0,1)$. For any bound $\mathcal I(t)$ with $t>1$, put $q=1/t$. In the usual $\delta$-typical set of p with entropy H, every mass is between $2^{-n(H+\delta)}$ and $2^{-n(H-\delta)}$. The sum of the smaller of r and the target masses there is at least $1-\varepsilon-o(1)$. Since $q<1$ this implies $\sum_w r_w^q\ge(1-\varepsilon-o(1))2^{n(1-q)(H-\delta)}$. The lower bound on the decay rate is $(t-1)H$.

Use the uniform heralded construction on the typical set of size at most $2^{n(H+\delta)}$. Thin to the target conditioned on that set by the same local test as before. The largest conditional mass is at most $2^{-n(H-\delta)}/P(\mathrm{typical})$. Thus success is at least $P(\mathrm{typical})2^{-n[(C-1)H+(C+1)\delta]-o(n)}$. Taking $\delta$ arbitrarily small proves the classical rate and the quantum upper bound on decay. For the two-site case both parties can use the same exact source. For a quantum gap the fixed-error assertions concern liminf and limsup. A requirement that the error decrease at a prescribed exponential rate is outside this statement.

## 3. Exact coherent output with one product filter

Use one normalized maximally entangled pair of dimension $d_e$ per edge. Let $D=\prod_e d_e$. On success, one product of local contractions must give the pure state $\sum_w\sqrt{r_w}|w,\ldots,w\rangle$ up to a scalar of modulus $\sqrt{s}$. No extra entangled output is retained. Failure is allowed. The stations use no feedforward and there is no sum over separately corrected successful branches.

Every cut has input Schmidt rank equal to the product of its crossing dimensions. Product maps cannot increase it. If r has M positive labels, $\sum_{e\in\delta(S)}\log d_e\ge\log M$ for all cuts, so $\log D\ge C\log M$.

For a fixed output word the local map rows have Euclidean norm at most one. The modulus of the output coefficient is bounded by $D^{-1/2}$ times the sum over edge assignments of the products of the absolute local row entries. This sum is at most the product of the row norms by the classical Finner inequality with all weights 1/2 on independent edge indices. Converting uniform expectations to sums cancels the dimension factors because each edge belongs to two vertices. Thus

$$
 s\,\max_w r_w\le D^{-1}.
$$

The projection construction gives a matching diagonal of M equal amplitudes $1/\sqrt D$ with $\log D\le (C+o(1))\log M$. At one site attenuate each basis vector by $\sqrt{r_w/\max_j r_j}$. The output is exact with $s=1/(D\max r)$. For $r=p^{\otimes n}$ the exponent follows immediately:

$$
 C\log|\mathrm{supp}(p)|+\log\max_j p_j
 =C H_0(p)-H_\infty(p).
$$

A deterministic target uses no wires. Unrestricted protocols with classical communication are outside the bound. Extra wire dimensions in the input are not implicitly free to discard under this specified single-map conversion.

## 4. Wire cost and probability together

For a uniform target of M labels, each edge has a rate cap $c_e$ if $\log d_e\le(c_e+o(1))\log M$. In the classical model this is a bound on the size of the source alphabet. An edge supplies the same random variable to both ends. Independent variable distributions and local private randomness are allowed. For the coherent model it bounds the dimensions of flat pairs.

Define
$$
 C(c)=\min\{\sum_e x_e:0\le x_e\le c_e,\ \sum_{e\in\delta(S)}x_e\ge1\ \forall S\}.
$$

For either of these models the optimal uniform success exponent per bit, with sublinear dimension slack, equals $C(c)-1$ whenever the constraints are feasible. A strictly deficient cut rules out any positive probability of exact uniform success for sufficiently large M. For the coherent task use the rank and amplitude argument. For the classical task condition on success and use the z from [the splicing proof](Proofs.md#2-classical-converse-for-any-graph) with uniform W. Then $x_e=z_e/\log M$ covers all cuts, $x_e\le\log d_e/\log M$, and $\sum_e x_e\le1-\log s/\log M$. Limits follow by compactness. For both tasks the local projection construction realizes any rational feasible allocation to sublinear overhead, with real allocations obtained by approximation. No exact finite-size claim at a hard cap is made.

Equivalently, for lengths $\ell_e$ and a budget b of length-weighted dimension per bit, minimize $\sum x_e-1$ over all-cut covers with $\sum\ell_e x_e\le b$. The resulting tradeoff uses fixed sites and the specified links. No relay stations or superposed circuit branches are implicit.

**Planar boundary.** For a uniform shared bit in the two models above, place the sites on the boundary of their convex polygon, including every corner. A line with normal angle $\theta$ and offset u through the interior separates some sites. The total rate on crossing wires is at least one. Integrate over u. The left side sums rates times projected edge lengths, and the right side is the projected width. Integrate over $0\le\theta<\pi$. Each segment integrates to twice its length. The projected width integrates to the perimeter because the sum of absolute projected boundary increments of a convex polygon equals twice the width. Hence $\sum_e\ell_e x_e\ge P/2$. Half a unit on each consecutive boundary link attains this and has $\sum x_e=k/2$, which is minimal by summing singleton cuts. This proves the headline separation for the cycle and for a complete graph allowing that cycle. The Finner probability bound for arbitrary quantum pair sources also uses $k/2$, so the probability conclusion extends to them without a dimension assumption.

**Example away from the boundary.** Put a fourth required station at the center of a unit equilateral triangle. Permit all six direct links. By symmetry put weight a on each outer edge and b on each spoke. Singleton cuts give $2a+b\ge1$ and $3b\ge1$. Pair cuts require $2a+2b\ge1$. The minimum of $3a+\sqrt3\,b$ is $1+1/\sqrt3$, attained by $a=b=1/3$. The shared-index price remains 1.5 because the convex hull is unchanged. Even in these simple models a spectral price lower bound and the least cost of a particular physical construction are different quantities. This center example excludes additional relay sites.
