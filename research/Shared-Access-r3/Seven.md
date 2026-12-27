# The seven-station bound with arbitrary inner pairs

Research draft · 27 December 2026 · [Graph and LP certificates](../Shared-Access-r2/Literature.md#a-specific-seven-site-test) · [Coherent case](Coherent.md)

**The classical exponent holds on the seven-site graph with arbitrary inner pairs, flat rim and hub pairs, arbitrary local measurements and unused local output systems.** Sections 1–4 give the flat argument. Section 5 removes the restriction on the inner pairs and quantifies the remaining gap for nonuniform spectra. Pair dimensions may differ.

## 1. Model and target

Three rim vertices $a_1,a_2,a_3$ form a triangle. Each has a path $a_j-b_j-h$ to the central station h. Every edge e independently distributes a normalized maximally entangled pair of dimension $d_e$ in suitable local bases. This assumption concerns the nonzero Schmidt coefficients. Passing with label w at any station is represented by a contraction from the incoming legs to a residual space. Multiple Kraus operators for w can be stacked vertically. At each station their effects summed over labels are bounded by identity. All-pass tuples of different labels have zero probability.

Let $a_w$ be the unconditional probability of passing everywhere with common w. We claim
$$
\boxed{\sum_w a_w^{4/15}\le 1.}
$$
In particular for a uniform M-label target, success is at most $M^{-11/4}$. The [local construction](../Shared-Access-r2/Proofs.md#4-local-projections-at-the-cut-rate) achieves this exponent with flat sources at growing M.

## 2. Rank budgets

For computations replace each normalized pair by $\sum_{i=1}^{d_e}|ii\rangle$. Put $D=\prod_e d_e$. The resulting all-w output vector $\Phi_w$ has squared norm $D a_w$.

Coherently stack each station's passing maps, keeping its label in a separate orthogonal register. As all mixed passing outputs vanish, this produces exactly the direct sum $\sum_w |w\rangle^{\otimes7}\Phi_w$. For any cut S let $r_{S,w}$ be the Schmidt rank of the residual vector across the cut, set to zero for a zero vector. Different labels are orthogonal on both sides. Local maps cannot raise the input Schmidt rank, hence
$$
 \sum_w r_{S,w}\le D_S=\prod_{e\in\delta(S)} d_e .
$$
For each label it is therefore enough to show
$$
 \|\Phi_w\|^2\le
 \prod_{j=1}^3
 r_{\{a_j\},w}^{1/4}
 r_{\{b_j\},w}^{3/4}
 r_{\{a_j,b_j\},w}^{1/4}.
$$
The corresponding product with D in place of r equals the full D. Each rim edge occurs in two singleton-a and two pair cuts. Each spoke segment occurs in one singleton-b and either one singleton-a or one pair cut. Divide through and apply Hölder with the exponents normalized to sum to one. This proves the claim.

## 3. Bounding one arm

Fix w of positive probability. Suppress its index and the arm number. Write X for the input at b from h, Y for the two matched legs of the internal a–b pair, and Z for the two rim legs together. Denote the singleton ranks by $r_a,r_b$ and the joint rank by $r_{ab}$.

Project each local output a and b onto the support of its reduced state in $\Phi_w$. This leaves the vector unchanged. The resulting maps $A:Z\otimes Y\to R_a$ and $B:Y\otimes X\to R_b$ have operator norm at most one and output dimensions $r_a,r_b$. Contract over the unnormalized internal pair to get
$$
 M_{uv,zx}=\sum_y A_{u,zy} B_{v,yx} .
$$
Then project the two residual systems together onto the support of their reduced state in $\Phi_w$, using Q of rank $r_{ab}$. This is an analytical insertion, not an allowed operation in the protocol. Its range lies inside the tensor product of the singleton supports. Define
$$
 E=M^\dagger Q M,\qquad F=\operatorname{Tr}_X E.
$$
Both are positive. Here $\|\cdot\|_2$ denotes Frobenius norm.

First, $E\le M^\dagger M$. On replacing $A^\dagger A$ by the identity, the latter is bounded by $I_Z\otimes \operatorname{Tr}_Y(B^\dagger B)$, up to the ordering of legs. This follows by keeping the Y index at site a in the norm instead of applying A. Consequently
$$
 \|F\|_{\rm op}\le\operatorname{tr} B^\dagger B\le r_b.
$$
Second, the entries of $M^\dagger M$ are contractions of $A^\dagger A$ and $B^\dagger B$ along both Y indices. After rearranging entries this is ordinary matrix multiplication. Thus
$$
 \|E\|_2\le\|M^\dagger M\|_2
 \le \|A^\dagger A\|_2\|B^\dagger B\|_2
 \le\sqrt{r_a r_b}.
$$
The first inequality uses monotonicity of the eigenvalues in the positive semidefinite order. Each of the last two matrices has eigenvalues in [0,1] and rank at most its output dimension.

Now $\operatorname{rank}E\le r_{ab}$ and $\operatorname{tr}F=\operatorname{tr}E$. It follows that
$$
 \|F\|_2^2\le\|F\|_{\rm op}\operatorname{tr}F
 \le r_b\sqrt{r_{ab}r_a r_b}.
$$

## 4. Closing the rim

The projections on the three disjoint arms preserve the full output. Upper bound its squared norm by omitting the contraction at h. The three exposed h legs then trace out exactly the X registers in the effects E. The remaining scalar is the triangle contraction of the three F matrices, with each rim wire doubled for ket and bra. Rearranging entries, this has absolute value at most the product of their Frobenius norms by two applications of Cauchy–Schwarz. The arm estimate gives precisely the bound in §2.

## 5. A weighted estimate and the inner-pair extension

Return to normalized sources. Each pure source has a diagonal reduced density matrix in matched Schmidt bases. Denote these matrices by $\rho_X,\rho_Y$, and write $\rho_Z$ for the tensor product on the two rim legs. A mixed source can first be purified at one endpoint. This changes which spectral parameters apply but does not change label probabilities if the endpoint retains the purification. Below the inner spectrum is completely unrestricted.

Use the same residual projections and let
$$
 \alpha_w=\operatorname{tr}[(\rho_Z\otimes\rho_Y)A^\dagger A],
\qquad
 \beta_w=\operatorname{tr}[(\rho_Y\otimes\rho_X)B^\dagger B].
$$
Each family sums to at most one because the output projections can only reduce the original effects. Contract the inner wire with its actual coefficients $\sqrt{p_Y(y)}$ in M. Define E as before and put $F=\operatorname{Tr}_X[(I_Z\otimes\rho_X)E]$. The same identity comparison on A as above gives $0\le F\le\beta_w I$. Write $R=\rho_Z\otimes\rho_X$.

For any effect $0\le J\le I$ and density L,
$$
 \|L^{1/4}J L^{1/4}\|_2^2\le\operatorname{tr}(LJ^2)\le\operatorname{tr}(LJ).
$$
For the first step apply $\sqrt{l_i l_j}\le(l_i+l_j)/2$ in the eigenbasis of L. With the usual scaling this gives
$$
 \|\rho_Z^{1/4}F\rho_Z^{1/4}\|_2^2\le
 \beta_w\operatorname{tr}(R E).
$$
For the second estimate use $E\le M^\dagger M$. The weighted matrix $R^{1/4} M^\dagger M R^{1/4}$ is a contraction of the two similarly weighted effects on A and B. Each side supplies a quarter power of the inner density on both ket and bra, giving the two square roots required on Y. Frobenius submultiplicativity and the preceding effect inequality give
$$
 \|R^{1/4}E R^{1/4}\|_2\le\sqrt{\alpha_w\beta_w}.
$$
Let $P_w$ support $R^{1/4}E R^{1/4}$ and set $\gamma_w=\operatorname{tr}(R P_w)$. Cauchy–Schwarz against $P_w R^{1/2} P_w$ gives
$$
 \operatorname{tr}(R E)\le\sqrt{\alpha_w\beta_w\gamma_w}.
$$
Indeed $\|P_w R^{1/2}P_w\|_2^2\le\operatorname{tr}(R P_w)$. The rank of $P_w$ is at most $r_{ab,w}$. Thus, with $d_X d_Z$ the product of Schmidt ranks across the pair cut,
$$
 \sum_w\gamma_w\le d_X d_Z\|R\|_{\rm op}.
$$
This uses only the residual rank budget, not orthogonality of the different supports.

Omitting the hub and splitting each rim edge's weights equally between its endpoints gives the triangle contraction with the weighted F matrices. The arm bound is $(\alpha_w\beta_w^3\gamma_w)^{1/4}$. Put $\kappa_e=d_e\,\max_j p_e(j)$ and
$$
 K=\prod_{\text{hub edges } e}\kappa_e^{1/4}
 \prod_{\text{rim edges }e}\kappa_e^{1/2}.
$$
Applying Hölder over labels yields
$$
 \boxed{\quad\sum_w a_w^{4/15}\le K^{4/15},
 \qquad s\le K\left(\sum_w r_w^{4/15}\right)^{-15/4}.\quad}
$$
Here r is the conditional output law, distinct from the ranks above. For classical flags in this note the resources may be quantum even though the output labels are classical. Retain the independent Finner bound and $s\le1$ whenever they are stronger.

Only hub and rim spectra enter K. Flat spectra there give $K=1$, with arbitrary inner pairs. More generally $\log_2 K=o(n)$ preserves the classical exponent. For a uniform n-bit target, an exponent improvement of $\delta>0$ would require $\log_2 K\ge(\delta-o(1))n$. Spectral imbalance is a necessary condition in this argument. It is not evidence that an improvement exists.

## Limits

Changing each flat pair into a general pure pair changes both the rank budget and its relationship with the norm. One cannot simply replace dimensions by entropies. Nor can a projection on the input side of a whole arm be treated like the output projection Q. The latter preserves an operator inequality, while the former can move weight between X and Z.

For instance let both spaces have basis $0,\ldots,d$ and put $C_0=|0\rangle\langle0|_X\otimes I_Z$. Project onto the span of $(|0,j\rangle+|j,0\rangle)/\sqrt2$ for $1\le j\le d$. The partial trace of $C_0$ has operator norm one. The partial trace of $P C_0 P$ has eigenvalue $d/4$ on Z's zero vector. This rules out a dimension-independent estimate from this substitution alone. It is not a protocol that beats the bound.
