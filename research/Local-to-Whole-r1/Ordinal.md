# A proof using strict comparisons alone

*Companion to [Can the local relations determine the whole?](Local_to_whole.md)*

**We can drop the smooth ethical score and avoid any assumption about ethical ties if we strengthen the local test.** On a fixed positive support, finite chains of changes to four nearly equally likely histories suffice, after adjoining a common independent background. No uniform bound on the size of that background is claimed.

## 1. Assumptions and result

Use a transitive strict comparison of finite probability laws. Allow relabelling, omission of null labels and cancellation of a common independent factor from strict judgments. Use the same geometric domain as in the main note.

Take any four positive cells with largest divided by smallest less than $1+\eta$, for some fixed $\eta>0$. Write them as a two-by-two table. Consider a nonzero move toward independence at fixed row and column masses, stopping before or at independence. Everything else stays fixed. Require that **all such moves have a common strict direction**, either favourable throughout or unfavourable throughout. The test concerns an arbitrarily small but fixed neighbourhood of equal weights.

One possible justification for a common direction would be decisiveness and stability on this class of changes, with strict judgments carried into any unchanged outside context. To see connectedness for the conditional tables, permute labels so the diagonal product is larger. In log probabilities the log range bound and the strict product inequality are linear inequalities. Interpolate there and renormalise. The fraction of the distance to independence can range over $(0,1]$. The path stays within the range bound because only input tables need meet it. A locally stable strict direction cannot change along such a path. Decisiveness and extension to unchanged contexts are substantive here.

Each change weakens a reading in an operational sense. Within the four cells, replace the second answer with a fresh draw from its own marginal with some fixed probability. The new table is the corresponding mixture of the old table and the product. An observer with the old answer could simulate that degradation. This fact about prediction does not say which joint world to prefer.

For positive laws with the same number of cells the conclusion is a dichotomy. One orientation implies every strict Shannon comparison, the other its reverse. We prove the first and can reverse the strict order for the second. Two additional assumptions select the direction and handle changes of support in §5.

## 2. Which small changes can be built?

Work in natural logarithms and let $p$ be positive and nonuniform. Write $s_i=-\ln p_i$ and $L=\max s-\min s$. Suppose $\sum_i v_i=0$ and $\sum_i v_i s_i>0$. This is exactly the condition for entropy to increase to first order.

At any current law $P$, an elementary direction adds equal mass to cells $a,d$ and removes it from $b,c$. Use four distinct cells within the stated ratio, with $P_aP_d<P_bP_c$. Every sufficiently short positive step is an allowed move because the product gap shrinks linearly with step size. The entropy derivative is positive since $s_a+s_d>s_b+s_c$, now using the surprisals of $P$.

Choose a fixed even integer $K$ so large that $4L/K<\ln(1+\eta)$. For integer $N$ use an independent law $R$ with four labels of weight proportional to $\exp(-2Lt/(KN))$ at each $t=0,\ldots,KN/2$. At $P=p\otimes R$ the log span is $2L$. In units of $2L/(KN)$, subtracting the minimum, the two extreme rows alone give a full grid $0,\ldots,KN$. Other cells may lie between grid points.

**Claim.** For sufficiently large $N$, $v\otimes R$ is a nonnegative linear combination of the elementary directions at $P$. The same $N$ works for all zero-sum vectors in a small neighbourhood of $v$.

To prove the claim, take any array $y$ with nonnegative inner product with all elementary directions. If the desired vector were outside their cone, some such $y$ would have a strictly negative inner product with it. For completeness, a finitely generated cone is closed because each of its points is a nonnegative combination of a linearly independent subset of the generators. A linear dependence lets us reduce a positive coefficient to zero while retaining the same point and nonnegativity. Each independent subset gives a closed cone, and there are finitely many. For a point outside, subtract it from its nearest point in the cone to obtain a separating array, as follows by varying the nearest point toward any cone member and scaling it in both directions.

Average a putative separating array over permutations of the four copies at each $(i,t)$. This preserves strict negativity on $v\otimes R$ and all the tests, since the distribution and the target direction are invariant. Do not average over coincident probabilities from different original rows. The resulting array cannot be constant. Shift and scale it to have minimum zero and maximum one.

## 3. Why every separating array approaches the logarithm

In any interval of two adjacent blocks of $N$ grid steps, all cells meet the ratio bound. Write $x$ for the scaled log position of a cell. The elementary inequalities give

$$
x_a-x_b>x_c-x_d\quad\Longrightarrow\quad y_a-y_b\ge y_c-y_d.
$$

Four copies allow repeated positions and comparison with zero. Thus $y$ is weakly increasing between strictly different positions in each such interval, and hence over the full grid and all intermediate positions. Use grid representatives attaining zero and one at the extremes. At a shared boundary use the same representative for both blocks. Coincidences in different original rows will be covered by the bounds below.

Here is the estimate on one double block. Shift its coordinates to $0,\ldots,M$ with $M=2N$, let $D=y_M-y_0$ and take any cell of coordinate $x$ in that interval. Then

$$
\left|y_x-y_0-\frac{xD}{M}\right|\le \frac{D}{M}.
$$

For an interior point compare its increment from zero with every cyclic interval of $k$ grid steps. If $k<x$, each increment is at most $y_x-y_0$. For an interval wrapping past the end, subtract its complementary increment of length $M-k$ from $D$ and compare that complement to the gap from $x$ to $M$. For $k>x$ the inequalities reverse. The average cyclic increment is $kD/M$ since every grid step appears $k$ times. Use the closest strictly smaller and larger integers. At either endpoint, the difference between any two cells at that coordinate, in either order, is bounded by every positive-length single grid increment. Average these increments to obtain the same bound.

Let $D_j$ be the nonnegative increments over the $K$ single blocks. At each double-block midpoint the estimate gives

$$
|D_j-D_{j+1}|\le (D_j+D_{j+1})/N.
$$

They sum to one. Summing adjacent discrepancies gives a range at most $2/N$, so each differs from $1/K$ by at most $2/N$. The estimated increments within the double blocks and the accumulated discrepancies at their ends imply, uniformly in all cells,

$$
y_{itc}=\frac{s_i-\min s+2Lt/(KN)}{2L}+O(K/N).
$$

For example an absolute error bound $(2K+5)/N$ suffices. Consequently

$$
y\cdot(v\otimes R)=\frac{1}{2L}\sum_i v_i s_i+O(K\|v\|_1/N)>0
$$

for all sufficiently large $N$. The error bound is uniform for nearby zero-sum directions with a fixed positive derivative margin. This contradicts strict separation and proves the claim.

## 4. Finite chains

Take finitely many zero-sum directions forming the vertices of a small simplex around $v$ inside the neighbourhood in §2. Express each lifted vertex as a finite nonnegative combination of permitted moves. Convex combination now gives bounded coefficients for every direction in the smaller simplex. The finitely many initial product and ratio inequalities are strict. For nearby starting laws and sufficiently small step sizes they hold throughout execution of the finitely many scaled moves in any fixed order. This gives an exact comparison after cancellation of $R$. No limit of ethical verdicts is used.

For sorted positive laws with $H(p)<H(q)$ and $q$ nonuniform, take the smooth path in [the main proof, Step 4](Local_to_whole.md). Its entropy derivative is a positive constant. Near each point the starting laws and short forward secant directions satisfy the preceding construction. A finite subdivision suffices by compactness of the parameter interval. The background can vary from one piece to another because it is cancelled on each piece. Transitivity gives the result.

If the destination is uniform, first reach a sufficiently close nonuniform law differing from it in two coordinates of masses $a,b$, with entropy still above the starting entropy. Pair the law with a fair bit. Arrange the two copies as $(a,b,b,a)/2$. The four cells are close enough to equal and a single move to independence equalises the pair. Cancel the bit.

This proves the positive-support dichotomy. The argument needs neither an ethical scale nor a verdict for equal entropies.

## 5. Direction and zeros

Use these two additional requirements.

* A fair bit strictly beats certainty.
* A strict verdict survives giving **either one** of its laws a sufficiently small positive chance of any fixed finite set of new outcomes, scaling the old probabilities proportionally. No conclusion about a pre-existing tie is needed.

The fair bit then beats a sufficiently biased positive bit. This excludes the reverse orientation. The same requirement supplies a bridge across different support sizes.

For $H(q)>H(p)$ first adjoin the same positive, biased binary background to both, making both laws nonuniform with at least two cells. Find a slightly higher-entropy law $p^+$ on the first support and a slightly lower-entropy law $q^-$ on the second, keeping a strict gap between them. The positive-support result gives $q\succ q^-$ and $p^+\succ p$ in these enlarged descriptions. Pad the smaller of $p^+,q^-$ with tiny positive probabilities to match the larger support, preserving its strict outer judgment by the second requirement. Entropy continuity retains the central gap. The equal-support proof now supplies the central strict comparison. Apply transitivity, then cancel the original common background.

This condition is doing real work. The anonymous score

$$
W(p)=\log_2|\operatorname{supp}p|+0.1H(p)
$$

is additive on independent products and agrees with all the local positive moves. It prefers $(0.98,0.01,0.01)$ to $(0.5,0.5,0)$ despite a large entropy deficit. A history of arbitrarily small probability receives a discrete premium merely for appearing.

## 6. Difference between the results

The main proof uses a regular scalar and only rules out opposite gains and losses on two sides of independence for a narrowly specified table. This proof permits partial orders and supplies finite strict chains. Its local premise is stronger. Any small reduction of dependence in the specified neighbourhood must have a common strict direction. Neither argument follows from the fact that a reading can guide an optional response.
