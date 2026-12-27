# The price of a branching specification

[Experiment and production](Access.md) · [Criticality](Criticality.md) · [Numerical checks](checks.txt)

The laws here refer to agreement in a classical network. Each trial either produces a valid common record or fails. The resource being priced is the chance of producing that record in a fixed number of rounds. No efficiency claim is made for the required alphabet, random tapes, local computation, memory or free energy. All logarithms are base two.

## 1. The allowed experiment

A type $x$ specifies a finite connected graph $G_x$ with at least two vertices and one independent source per edge. Each source is available to its two endpoints. A station uses its own data and private randomness to pass with a label or fail. Every joint pass must already have equal labels. Only pass flags are checked. There is no communication of proposals before commitment and no comparison of labels by an external judge.

A common label $i$ calls for $m_{xiy}$ ordered new jobs of type $y$. The finite type list, arities, graph sizes and depth $h$ are fixed. The prescribed law is $p_x$ at each visit with independent child trees given their types. Zero-probability choices are omitted. The records retain every agreed label and position. The target on one whole tree is $P$. A depth-zero job terminates deterministically.

Run $n$ target roots with the same type. At depth $d$, pool all active calls of each type into one common vector on its graph. A pool can correlate proposals across calls. Distinct pools use independent randomness conditional on the previously agreed history. Every round has fresh sources. Only agreed records and pass flags cross rounds. No unused randomness or source state survives as a control resource. In particular, hardware cannot keep a hidden shared seed for future decisions. Source laws may be designed for the block and the agreed history, with arbitrary finite alphabets and exact probabilities.

A public history is available after a round passes. Later rejection can use an independent coin with probability computed from the agreed counts. This can only discard a correct record. It cannot repair a disagreement or transmit a proposal. Allow a gate on empty continuations too. There is a fixed upper bound on the required slots at every finite $h,n$. The target on all completed roots conditional on success is $P^{\otimes n}$. Requiring completion of every root together differs from scoring each separately.

For each graph let $C_x$ be the minimum total nonnegative edge weight giving weight at least one to every nontrivial cut. A tree with $k$ edges has $C_x=k$ since every edge is a cut. The two inputs from the [classical agreement proof](../Shared-Access-r2/Proofs.md) and [construction](../Shared-Access-r2/Rates.md) are

1. If $a_i$ is the unconditional weight of all passing with word $i$, then $\sum_i a_i^{1/C_x}\le1$. Equivalently $\sum_i u_i[-\log a_i]\ge C_x H(u)$ for every law $u$ on the positive entries. This follows by normalizing the powers and using nonnegativity of relative entropy.
2. For an alphabet of size $M$ one can give each agreed word weight at least $M^{-C_x-o(1)}$ as $M$ grows. For $k$-edge trees each edge can independently propose word $i$ with probability proportional to $r_i^{1/k}$. Agreement then achieves $a_i=r_i/(\sum_j r_j^{1/k})^k$ exactly. Connectedness enforces agreement by local checks alone.

The general graph statements below depend on those inputs. The tree cases follow just from the tree inequality and the explicit independent proposals. The motivating graph extraction literature includes [Vrana and Christandl](https://arxiv.org/abs/1603.03964). The physical probability normalization and stage rules are essential here. We do not extend the result to arbitrary quantum memories.

## 2. Exact final distribution

Let $s_n$ be the supremal success probability. Define $K_x(0)=1$ and

$$
\boxed{K_x(h+1)=
\left(\sum_i\left[p_x(i)\prod_y K_y(h)^{m_{xiy}}\right]^{1/C_x}\right)^{C_x}.}
$$

Then $s_n\le K_x(h)^{-n}$ at every block length, and $-\log s_n/n\to\log K_x(h)$ at fixed depth. For tree networks equality holds at every block length, including one. In particular the recursion is exact for the apparatus in the [experiment](Access.md).

**Upper bound.** Prove the product bound for any frontier with $n_x$ calls of type $x$. Write $w_x(i)=p_x(i)\prod_y K_y(h)^{m_{xiy}}$. The first agreed vector $I$ creates $N_y(I)$ jobs of type $y$. Conditional on that vector and final success, the descendants must have precisely their prescribed product law. Inductively their success probability cannot exceed $\prod_y K_y(h)^{-N_y(I)}$. If overall success is $s$, the first pass weights must therefore satisfy

$$
\prod_x a_x(I_x)\ \ge\ s\prod_x\prod_{j=1}^{n_x} w_x(I_{xj}).
$$

The minimum ratio on the left to the product of weights on the right factors into separate minima over $I_x$. The agreement inequality bounds each minimum by $K_x(h+1)^{-n_x}$. This proves the induction. Any additional rejection only weakens the left side available for completion.

**Construction.** For every type propose the current word with law proportional to the product of $w_x(i)$ conditional on current pass. On a tree each individual edge instead draws from the normalized $w_x(i)^{1/C_x}$. The resulting unconditional pass weights are $w_x(i)/K_x(h+1)$ per call. The continuation succeeds with probability $\prod_y K_y(h)^{-N_y(I)}$. These factors cancel the inflated weights exactly. The resulting completed tree has the target law. For general graphs conditional product laws incur at most a subexponential loss from the earlier construction. At fixed depth all counts are $O_h(n)$ and there are finitely many pools. The worst loss over these counts is still $2^{-o(n)}$, with small counts covered by a constant for each target accuracy in the exponent. A gate depending on the agreed counts reduces any excess to the same overall factor for every record. Section 4 gives a second construction.

**Composition.** The price of independent required outputs multiplies when they use separate pools or a common graph with the same coefficient. With a single $C$ throughout, powers telescope to

$$
K=\left(\sum_t P(t)^{1/C}\right)^C,\qquad \log K=(C-1)H_{1/C}(P).
$$

For any common $C$ tree rig used throughout, even an arbitrary joint law on complete records can be realized at this price by drawing the next vector at each edge from the conditional law of the normalized $P^{1/C}$ given the agreed prefix. Joint pass multiplies those conditional draws to the $C$th power. The conditional agreement inequality iterated over rounds gives the converse. This extension assumes one pooled vector per round.

With different coefficients, the hierarchy itself matters. Take a two-edge path then a three-edge path. The terminal masses in the following arrays are identical up to permutation. Rows are first decisions, columns second decisions. A row-specific second type can use the same three-edge design.

$$
A=\begin{pmatrix}.4&.4\\.1&.1\end{pmatrix},\qquad
B=\begin{pmatrix}.4&.1\\.4&.1\end{pmatrix}.
$$

Writing $N_c(a)=(\sum_i a_i^{1/c})^c$, the price is $N_2((N_3(\text{row}_i))_i)$. The results are 7.2 and about 6.929. An observer given every Hill number of the four terminal masses still lacks the stage assignment that determines access. This comparison changes which work order is required. It is distinct from the fixed-target policy comparison in the experiment.

**Intermediate calibration.** Suppose the entire vector of agreed records up to each depth, conditional on still passing, must have the target prefix law. For a homogeneous binary process with split probability $p$ and constant coefficient $C$, let $k=N_C(1-p,p)$. Then the price per root is $k^{2^h-1}$ for $0<p<1$. The bound is exact for tree rigs and holds in the exponent in general. Indeed the law of the previous prefix is unchanged after requiring the next round to pass. Hence every supported prefix must have the same probability of advancing. A prefix with every previous job split has $n2^d$ calls in round $d$, so that probability is at most $k^{-n2^d}$. Multiply over $d=0,\ldots,h-1$. Throttle smaller rounds to the same success probability. This argument needs joint prefix calibration. Merely matching each single marginal is weaker.

## 3. The reliability law

At fixed depth let $S_n$ be the best success probability subject to zero disagreements and a total variation bound on the **conditional completed law**. The error concerns the output distribution. Failure to complete is priced separately. Define $L=\lim_n -(\log S_n)/n$.

Order all potential slots by depth and pad absent positions deterministically. For any law $Q$ on the finite support of $P$, define

$$
A(Q)=\sum_j\mathbb E_Q\left[(C_j-1)H\big(Q(I_j\mid I_{<j})\big)\right].
$$

Here $C_j$ is fixed by the preceding decisions and the entropy is evaluated at that particular prefix. Use zero for absent slots. Write $D$ for relative entropy in bits.

| Required accuracy | Optimal price in bits per target root |
|---|---|
| Exact | $\max_Q [A(Q)-D(Q\Vert P)]=\log K$ |
| Total variation at most $2^{-nR}$, $R>0$ | $L(R)=\max_{D(Q\Vert P)\le R}[A(Q)-D(Q\Vert P)]$ |
| Any fixed total variation allowance $0<\varepsilon<1$ | $A(P)=\sum_{d,x}(C_x-1)\mathbb E_P N_{dx}\, H(p_x)$ |

$N_{dx}$ counts calls at depth $d$ of type $x$ per root. A fixed allowance is the limit as $R$ decreases to zero. Substituting $R=0$ into $2^{-nR}$ would allow arbitrary error.

There is a useful dual expression. Write $K(\mathbf c)$ for the same recursion with coefficients $c_x$ in place of $C_x$. For $R>0$,

$$
\boxed{L(R)=\inf_{\lambda\ge0}
\left\{\lambda R+(1+\lambda)\log K(\mathbf c(\lambda))\right\},
\qquad c_x(\lambda)=1+\frac{C_x-1}{1+\lambda}.}
$$

Each local effective order is $1/c_x(\lambda)$. A single precision requirement couples all the stages. The optimizing multiplier depends on the target, horizon and requirement. It can be zero if the constraint is slack. This identifies an order in a particular access calculation. There is no inference that the whole consequence record should be valued at that order.

### Derivation of the dual

At one node with remaining costs $\ell_i=\sum_y m_{xiy}\log K_y$ the entropy variational identity gives

$$
\log K_x=\max_u\left\{(C_x-1)H(u)-D(u\Vert p_x)+\sum_i u_i\ell_i\right\}.
$$

The maximizing $u_i$ is proportional to $(p_x(i)2^{\ell_i})^{1/C_x}$. This follows by subtracting $C_x$ times relative entropy to that normalized law from the maximum. Applying the identity backwards over ordered slots gives $\max_Q(A-D)$. Correlating siblings cannot improve it, since given the history the remaining additive optimum is the sum of the individual continuation prices. The chain rule decomposes $D(Q\Vert P)$ into the conditional divergences. The same algebra works for all real $c_x\ge1$.

The objective is concave in $Q$ because conditional entropy at each prefix is a concave perspective and $D$ is convex. The feasible simplex is finite and $P$ is strictly feasible for $R>0$. Lagrange duality for the divergence constraint therefore gives the displayed infimum after factoring out $1+\lambda$. No graph with fractional new hardware cost needs to be built.

## 4. Proof of the reliability law

**Converse.** For the $n$-root forest, order by depth, then by type and call position in each vector. Equivalently use any fixed slot order within a depth and condition on earlier slots. Independence of the pools permits this equivalence for their unconditional pass weights. Use a fixed padded order respecting the same within-root ordering as in $A$. Let $A_n$ be the analogous conditional entropy sum. Let a candidate protocol have success $s$ and accepted law $r$. For any reference law $U$ supported on its successful records,

$$
-\log s\ \ge\ A_n(U)-D(U\Vert r).
$$

Indeed $sr(f)$ for forest $f$ is at most the product of the conditional pass weights of all pool words along it. Average their negative logs under $U$. The agreement inequality gives at least $C_x$ times the corresponding conditional word entropy at each pool. Splitting words into slots and conditioning also on any earlier same-depth slots from other pools can only reduce those entropies. The left side before rearrangement is $-\log s+H(U)+D(U\Vert r)$. Cancel $H(U)$ by the chain rule.

For any $Q$ with $D(Q\Vert P)<R$, take a sequence of complete-tree empirical distributions $Q_n\to Q$ and their classes $T_n$. Under $P^n$ the class mass is $2^{-nD(Q_n\Vert P)+O(\log n)}$. On $T_n$ let $U$ be the pointwise minimum of $r$ and $P^n$, normalized by its mass $b$. Because the removed mass is at most $2^{-nR}$, $b/P^n(T_n)\to1$. Therefore

$$
D(U\Vert r)\le-\log b=nD(Q\Vert P)+o(n),\qquad
D(U\Vert Q_n^n)=O(\log n).
$$

For the second inequality both product laws are uniform within the class and $Q_n^n(T_n)$ is at least inverse polynomial. All forests in the class have identical aggregate counts of each within-root prefix and next decision. Thus their weighted conditional cross-entropy against $Q_n^n$ is exactly $nA(Q_n)$. Replacing cross-entropy by the entropy under $U$ costs at most $(\max_x C_x-1)D(U\Vert Q_n^n)$ by the chain rule. It follows that $A_n(U)=nA(Q)+o(n)$. Mix any boundary point with a vanishing amount of $P$ to reach the closed constraint by continuity. For exact targets take arbitrary $Q$ without the constraint.

With a fixed allowance $\varepsilon<1$, take the normalized overlap on the whole space. Its mass is at least $1-\varepsilon$, so both divergences to $P^n$ and $r$ are bounded. The weighted per-root cross-entropy against $P^n$ is bounded and concentrates about $A(P)$ by independence. The density of the overlap law relative to $P^n$ is bounded by $1/(1-\varepsilon)$, so the same concentration holds under it. This gives the fixed-error converse.

**Construction.** For each pool of $N$ calls of type $x$, a word with empirical label distribution $u$ has an empirical class of size $M\le2^{NH(u)}$. Each edge independently guesses one of the polynomially many empirical classes uniformly and uses the uniform agreement construction inside it. Require agreement of incident class names at each vertex. Connectedness gives one class on all-pass runs. Local thinning can equalize the weight of every word in that class. Each word receives unconditional weight at least $2^{-C_xNH(u)-o(n)}$, uniform over all $N=O_h(n)$ and classes. Empty pools need no guesses. Costs of class guesses and all uniform construction overheads together are subexponential at fixed depth.

For a particular forest let $\nu_{dx}$ be the number of visits to pool $(d,x)$ divided by $n$, and $u_{dx}$ its empirical label vector. Define a law $V$ on one root by using those label vectors independently at each visit of the specified type and depth. The expected visit counts under $V$ are exactly $\nu_{dx}$, by induction on depth using the child counts. Any zero-visit vector can be assigned its original target law. Then

$$
D(V\Vert P)=\sum_{d,x}\nu_{dx}D(u_{dx}\Vert p_x),\qquad
A(V)=\sum_{d,x}\nu_{dx}(C_x-1)H(u_{dx}).
$$

For the complete-tree empirical law $W$ of the same forest, $D(W\Vert P)\ge D(V\Vert P)$. In fact their difference is $D(W\Vert V)$ because $\log(V/P)$ has equal averages under both laws. If $a(f)$ is the probability of passing with that forest before final rejection, the word bounds give

$$
\log\frac{P^n(f)}{a(f)}
\le n\sum_{d,x}\nu_{dx}
\left[C_x H(u_{dx})+\sum_i u_{dx}(i)\log p_x(i)\right]+o(n)
=n[A(V)-D(V\Vert P)]+o(n).
$$

Keep forests with $D(V\Vert P)\le R+\delta_n$ where $\delta_n=(|\mathrm{supp}\,P|+1)\log(n+1)/n$. The discarded target mass is at most $2^{-nR}$ by counting complete-tree empirical classes and using $D(W\Vert P)\ge D(V\Vert P)$. Let $L_n$ be the constrained maximum at $R+\delta_n$. The ratio bound lets a final independent coin reduce all retained weights to $2^{-nL_n-o(n)}P^n(f)$. Only the agreed aggregate counts are needed since both weights depend solely on those counts. No coin is used to decide whether inconsistent proposals match.

The accepted law is the target conditioned on the retained set. Its total variation distance is precisely the discarded mass. Compactness and continuity give $L_n\to L(R)$. For fixed positive allowance use a cutoff $\delta_n$ alone, discarding at most $1/(n+1)$ mass. For exact output retain everything. This completes the proof.

## 5. Scope and precedent

The constant-coefficient case is close to established results on [smooth Rényi entropy and source coding with errors](https://arxiv.org/abs/1512.06499) and [steepest approximations in a variation ball](https://arxiv.org/abs/1706.05264). The log-sum identity belongs to the family of [variational entropy formulas](https://arxiv.org/abs/1701.07796). Related nesting appears in [recursive risk measures](https://arxiv.org/abs/2010.07220). The question worth comparing against prior work is the combination of heterogeneous graph costs, endogenous visits, one global accuracy budget and attainment with independent pool proposals plus count-based rejection. No priority claim has been established.

The proof uses growing blocks with **fixed depth first**. Its empirical alphabet may grow rapidly in depth. It does not supply uniform finite-block overheads as depth grows, a conversion theorem for arbitrary resources, or a theorem for networks that carry hidden shared memory between stages. In particular, $2^{L(R)}$ need not equal a one-trial price. The replacement experiment uses only the one-trial exact tree result.


