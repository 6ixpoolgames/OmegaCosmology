# The probability of sharing a label at minimum wire cost

Research note · 26 December 2026 · Draft for mathematical review  
[Proofs](Proofs.md) · [Rates and wire budgets](Rates.md) · [Finite checks](verify.mjs) · [Prior art and open test](Literature.md) · [Previous agreement problem](../Shared-Access-r1/Agreement.md)

**A shared bit has the same geometric price at three corners of a triangle as at those corners plus a fourth station halfway along a side. The probability of obtaining the shared record can nevertheless fall exponentially.** The distinguishing constraint is that the stations start with independent pair sources, work locally and must commit before communicating.

## Same price, different probability

Fix a convex polygon of perimeter P. Place k distinct stations on the boundary, including every corner. A wire from i to j costs its Euclidean length times the logarithm in bits of its dimension. It carries a uniform shared classical label or a normalized maximally entangled pair. Each station acts on its own inputs. A successful trial produces a uniform common string of n bits. The stations send no messages during the trial. A later check may read their pass flags. If every station passes, their strings must agree. The analogous coherent task requires a single successful product of local contractions to produce an exact normalized GHZ state on $2^n$ labels after conditioning.

**Claim.** In both tasks one can achieve the geometric cost and the optimal success exponent together:

$$
 \text{wire cost}=\tfrac12 P n+o(n),
 \qquad
 s_n=2^{-(k/2-1)n+o(n)}.
$$

The probability upper bound $s_n\le 2^{-(k/2-1)n}$ holds at every n, even with arbitrary independent bipartite quantum sources and local measurements. For classical flags it suffices that the all-pass output is uniform on the common strings. For the coherent task, measure the successful state in the common basis to apply the same bound. The cost lower bound for the coherent task is a rank bound and that for the classical task is a counting bound. We make no wire cost claim here for arbitrary mixed quantum sources and arbitrary measurements with classical outputs.

| Placement on the same unit equilateral triangle | Wire cost per common bit, in the limit | Best success exponent per bit | Finite upper bound for 40 bits |
|---|---:|---:|---:|
| Three corners | 1.5 | 0.5 | $2^{-20}$ |
| Add one side midpoint | 1.5 | 1 | $2^{-40}$ |
| Add all three side midpoints | 1.5 | 2 | $2^{-80}$ |

The last column contains upper bounds. Equality at finite block length is not asserted. Each extra boundary station adds 1/2 to the exponent while the convex hull stays fixed. For each k the asymptotic construction uses only adjacent boundary edges. If desired, all stations can already be present in one experiment with unused resources retained. The task changes which stations must participate. This comparison does not rank two worlds by ethical value.

**Proof sketch.** On every cut separating the stations, at least n bits of wire dimension must cross. Integrating over orientations and offsets gives the half-perimeter bound. Weight each vertex by 1/2 in the quantum Finner inequality. The probability that all output any specified string is bounded by the geometric mean with these exponents of their individual probabilities. Summing after taking power $2/k$ gives the success bound. Conversely, the boundary cycle with 1/2 unit per edge covers every cut. The local projections in [the construction](Proofs.md#4-local-projections-at-the-cut-rate) extract $2^n$ matching terms using $n/2+o(n)$ bits per edge. Every selected term has the same input weight. In the coherent version the projections keep their phases.

## What changed from the first agreement problem

A later referee could previously read the labels, then keep exactly the trials in which they matched. Here a site either passes with a label or reports failure. Only pass flags can be used to accept a trial. Every accepted trial must agree. A site may pass without knowing whether the others passed. Call this **heralded agreement**. This is stricter than comparing the labels after the trial. It does not require common knowledge of success before communication.

On a four-site path, give each of the three edges an independent uniform label from M possibilities. The same sources support both designs.

* With an unrestricted referee, the first two sites output the first edge label, the other two the last edge label. The referee accepts with probability $1/M$.
* With local flags, each inner site passes exactly when its two incident labels agree. The endpoints always pass. All pass with probability $1/M^2$.

Both probabilities are optimal, including against arbitrary independent quantum pair sources. For a million possible labels the second task is a million times less likely to succeed. This is a finite equality.

## The graph law

Write $A(G)$ for the least total nonnegative edge weight that puts at least one unit at every vertex. Write $C(G)$ for the least total nonnegative edge weight that puts at least one unit across **every nontrivial cut**. Every singleton cut is a vertex constraint, hence $C\ge A$. Work on a finite connected graph with at least two stations, independent edge sources of freely chosen finite sizes, no common external randomness, and no communication before commitment. Output alphabets and all local systems are finite for every block. Interactions between stations after commitment are excluded except for checking flags.

Let p be a distribution on a finite alphabet. Require the common word on success to have exactly law $p^{\otimes n}$. Define $L(t,p)=(t-1)H_{1/t}(p)$ for $t>1$ and $L(1,p)=0$. Entropies are in bits. The optimal decay exponent means $\lim -\log_2(\sup s_n)/n$ over designs in the stated class.

| Access test | Classical independent pairs | Quantum independent pairs, classical outputs |
|---|---|---|
| Referee compares all labels | $L(A,p)$ | $L(A,p)$ |
| Referee checks local flags only | $L(C,p)$ | Between $L(B,p)$ and $L(C,p)$ |

Here $B(G)$ sums the vertex-covering costs A of the graph's blocks, counting each bridge as a two-vertex block. It satisfies $A\le B\le C$. The bounds coincide on trees, cycles, complete graphs and graphs assembled from such blocks at articulation vertices. We leave the unrestricted quantum case when $B<C$ open. Further grouping can improve B. In particular, for a tree with m edges, the exact best probability for **any** single finite target law r is

$$
 \boxed{\quad s^*(r)=\left(\sum_w r(w)^{1/m}\right)^{-m}.\quad}
$$

A common label determined in advance is trivial. A common **random** label with a specified conditional law need not be. Exactness matters. For any fixed conditional total variation error strictly between zero and one, the classical exponent becomes $(C-1)H_1(p)$, with the same change for each quantum bound. There must still be zero false agreements. This differs from allowing a nonzero chance of disagreement when all flags pass.

## Two meanings of probability in a tensor conversion

For the coherent problem with normalized maximally entangled wires and one successful product of local contractions, optimizing the wire dimensions gives a third answer. For an exact weighted GHZ target with squared amplitudes $p^{\otimes n}$ the exponent is

$$
 \boxed{\quad C(G)H_0(p)-H_\infty(p).\quad}
$$

The source is flat on each wire. Exact Schmidt rank sees every nonzero term, and the largest amplitude limits the normalization that the local filters can retain. The conditional classical problem can instead select a nonuniform distribution on each independent edge. These tasks have the same rate for uniform targets.

| Three stations on a triangle, p = (0.8, 0.2) | Success exponent in bits per letter |
|---|---:|
| Classical or quantum flags, exact law, arbitrary independent pairs | 0.401338 |
| Same, fixed positive tolerance in the common law | 0.360964 |
| Exact coherent output from maximally entangled pairs, a single product filter | 1.178072 |

Neither a successful branch of arbitrarily small probability nor an unlimited number of corrected measurement outcomes is free in this model. Interactive protocols, many accepted corrected branches and preinstalled common randomness are different resources.

## Consequence for Omega

Shared access has at least two operational questions. What resources make the relation possible? What fraction of the actual trials can use it? In the triangle experiment these separate at a fixed geometric price. In the path experiment even the information allowed at the success test changes the scaling.

Agreement itself creates no independent content when all outputs are deterministic functions of records that already exist. If a downstream test activates b fresh fair bits only upon success and all original records remain, the extra Shannon breadth in that finite classical model is $s b$ bits. This is the connection to [production after access](../Network-Orders-r1/Production.md). An entropy order in an access exponent does not by itself determine the ethical score of the whole field.

## Status

Candidate derivations based on published results. No novelty or priority claim. The geometric comparison concerns the Euclidean shared-index price used in arithmetic tensor geometry. It does not extend the number-theoretic approximation theorem. See [the research audit](Literature.md) before describing the contribution.
