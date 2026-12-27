# Proofs and assumptions

[Summary](Sharing.md) · [Literature](Literature.md) · [Earlier agreement theorem](../Shared-Access-r1/Agreement.md)

All logarithms are base two. A wire dimension is a positive integer. A graph is finite, connected and loopless. Distinct edge sources are statistically independent. Only deterministic conventions are shared globally. Optimizations allow new sources and operations for each block length, all finite. Arbitrary exact probabilities and unbounded finite local computation are available. No conclusion is claimed about efficient implementation.

## 1. An inequality for unconditional label probabilities

Let $a_w$ be the probability of success with common label w. Write $s=\sum_w a_w$, and $r_w=a_w/s$ for $s>0$. For a positive real t define the test

$$
\mathcal I(t):\qquad \sum_w a_w^{1/t}\le1 .
$$

This is equivalent to $s\le(\sum_w r_w^{1/t})^{-t}$. When $t>1$, the negative logarithm of the upper bound is $(t-1)H_{1/t}(r)$. Equivalently, for every law u on the positive a's,

$$
tH(u)+\sum_w u_w\log a_w\le0 .
$$

Indeed the left side has maximum $t\log\sum_w a_w^{1/t}$ by tilting to the normalized $a_w^{1/t}$.

Define the two linear programs

$$
 A=\min_{x\ge0}\{\sum_e x_e:\ \sum_{e\ni v}x_e\ge1\text{ for each }v\},
\quad
 C=\min_{x\ge0}\{\sum_e x_e:\ \sum_{e\in\delta(S)}x_e\ge1\text{ for every }\varnothing\ne S\subsetneq V\}.
$$

Here $\delta(S)$ is the set of edges crossing the cut. Without a heralding condition, quantum Finner gives $\mathcal I(A)$ by taking an optimum dual vertex weighting and applying Hölder. The derivation and the matching independent-source construction are in [the first note](../Shared-Access-r1/Agreement.md). In the rest of this note, **any tuple of passing outputs with at least two different labels must have zero probability**. There is no extra veto after the sites pass.

## 2. Classical converse for any graph

Use a finite independent variable per edge and include each site's private randomness as a separate variable. Any source sending different classical values to its endpoints can expose the whole pair as one edge variable, with each endpoint using its own part. Local outputs are deterministic given these inputs. Write P for the product input law. Tilt the law conditional on success to an arbitrary label distribution u, preserving the input law given each successful label. Denote the tilted input law by Q and its label by W. The supports of different labels are disjoint, so

$$
 D(Q\Vert P)=\sum_w u_w\log (u_w/a_w).
$$

**Splicing.** On the set of successful inputs, the values on any cut determine W. Otherwise take two successes of different labels coinciding on that cut. Keep one side's interior variables and private coins from the first success, the other side's from the second. By independence the spliced input has positive probability. Every site passes and the labels disagree, which is forbidden. The claim remains true under Q.

Order all independent input variables arbitrarily. Under Q put

$$
 z_j=H(X_j)-H(X_j\mid W,X_{<j})\ge0.
$$

For any cut F, summing z over its edge variables gives at least $H(X_F)-H(X_F\mid W)=H(W)$ by subadditivity, conditioning and splicing. Hence $\sum_j z_j\ge C H(W)$, also when W is constant. But by the chain rule and W being a function of the input,

$$
 \sum_j z_j=\sum_j H(X_j)-H(X)+H(W)\le D(Q\Vert P)+H(W).
$$

The inequality follows by subtracting the nonnegative marginal divergences from the divergence to a product. Combining these displays gives $C H(u)+\sum u_w\log a_w\le0$, proving $\mathcal I(C)$.

## 3. Quantum converse on trees and at articulation vertices

A block is a maximal biconnected subgraph, with every bridge counted as a two-vertex block. Put $B=\sum_J A(J)$ over blocks J. We show $\mathcal I(B)$ for arbitrary bipartite quantum edge states and local quantum measurements with classical passing labels. Independent mixed sources can be purified separately with the extra system sent to one endpoint. Measurements are represented by contractions $L_{v,i}$ into residual spaces, one for each passing label i. Applied to the product of edge states, their tensor product has squared norm equal to the corresponding joint probability. Impossible tuples give zero vectors, hence zero for every selection of residual basis rows.

**Relaxation.** Temporarily require only that each label map has norm at most one, without requiring the effects to sum to at most identity. Impose the same zero-vector constraint on all mixed passing tuples. For a graph on at least two vertices the values $a_i$ can still be realized by physical measurements. Choose an order of labels at one vertex and its reverse at another, with arbitrary orders elsewhere. For each vertex, let $P_i$ be the orthogonal projection onto the span of the adjoint ranges through i minus the span strictly before i in its own order. Replace $L_i$ by $L_iP_i$. Its effect is bounded by $P_i$ and these projections are orthogonal. Add a failure effect for the remainder.

Each projected row equals its original row plus a combination of earlier rows. For the all-i tuple, any changed term has at least one earlier label and none later in the respective orders. No changed term can have all labels equal, since the two opposite orders force any common label to be i. All corrections therefore vanish. **This argument preserves the diagonal probabilities only.** Other originally forbidden tuples might become nonzero. Apply Finner to the resulting physical diagonal probabilities only at the end of a recursion. No claim is made that the projection step preserves heralding. Thus the relaxed problem still obeys $\mathcal I(A)$.

**Articulation step.** Split the graph at a vertex v into pieces sharing only v. For each piece j contract all vertices other than v against arbitrary residual rows for a tuple of passing labels. This produces an incoming vector on the piece's legs at v. Let $M_j$ be the span of all such vectors. For label i let $N_{j,i}$ be the span of vectors for all tuples except the constant-i tuple in that piece, and let $P_{j,i}$ project onto $M_j\ominus N_{j,i}$.

In the all-i amplitude at v the unprojected input vector from piece j differs from its projection by a linear combination of vectors for nonconstant-i assignments (meaning any assignment other than all i). In the product expansion every correction has v fixed at i and a different label somewhere, hence vanishes. The contraction at v has norm at most one. Bounding it by one after inserting the projections and summing squared norms over residual rows yields

$$
 a_i\le\prod_j a_{j,i},
$$

where $a_{j,i}$ is the all-i squared norm on piece j with $P_{j,i}$ as the local label map at its copy of v. This is a relaxed heralded problem on that piece. Any passing assignment other than constant i on the other vertices is killed by $P_{j,i}$. No joint summability of these projections over labels is needed.

If piece j satisfies $\mathcal I(t_j)$, Hölder now gives $\mathcal I(\sum_j t_j)$ for the original instance. Recurse to terminal blocks and use the relaxation argument only there. This proves the claim.

The cut cost C adds under the same articulation split. A cut in a piece extends with every other piece on v's side. Conversely a nontrivial cut must split at least one piece. Thus $A\le B\le C$. B may be strengthened by grouping vertices into a smaller number of laboratories before applying the bound, a relaxation of the original physical problem. Internal edge states become local resources. Use groups with at least two resulting laboratories. The all-pass rule within a group can reject local disagreements, and global successes are unchanged.

**Tree equality.** Every bridge contributes one, giving $B=C=m$ for m edges. On each edge independently draw a common label with probabilities proportional to $r_w^{1/m}$. A site passes exactly when its incident labels agree. By connectedness every edge then has the same label. The diagonal probability is $r_w/(\sum_j r_j^{1/m})^m$. Thus the quantum upper bound is attained classically at finite size, including for nonuniform laws.

## 4. Local projections at the cut rate

For nonnegative edge rates x covering every cut at level one and growing M, the following construction uses edge alphabets $d_e$ with $\log d_e\le(x_e+o(1))\log M$. It retains exactly M global configurations of uniform independent edge symbols using only local pass tests. Every retained configuration is uniquely identifiable at every vertex. These same tests and relabelings are partial isometries on normalized entangled pairs. On success they create an exact coherent uniform GHZ state of size M.

Here are details of the part needed beyond mere nonzero SLOCC feasibility. Use rational x first, clearing a denominator k, and replace e by $kx_e$ parallel edges, with zero-weight edges omitted. Let m be the resulting edge count and $\lambda\ge k$ the minimum cut. The two-vertex case follows directly by sharing a single M-valued index across the available wires with the indicated rates. For at least three vertices invoke [Vrana and Christandl, Theorem 3](https://arxiv.org/pdf/1603.03964#page=5). Their integer orthogonal representation gives vectors $c_e\in\mathbb Z^{m-\lambda}$ orthogonal for disjoint edges, with every $m-\lambda$ of them independent. Parallel edges are distinct vertices of the line graph. Equivalently use their representation for a hypergraph with multiplicities. Every vertex sees at least $\lambda$ incident edges.

Fix a large integer base b. For edge values $0\le i_e<b$, some right side g of $\sum_e c_e i_e=g$ has at least $R\ge c b^\lambda$ solutions, where $c>0$ is independent of b. This follows by counting possible right sides. Each solution is determined by the incident tuple at any vertex, by independence of the columns for missing edges. Expand

$$
 \left\|\sum_e c_e i_e-g\right\|^2=\sum_v f_v(i_{\mathrm{incident}(v)}).
$$

Assign each integer term to an incident vertex. A cross term between disjoint edges vanishes by orthogonality. Individual $f_v$ may have either sign.

For L independent coordinates there are $R^L$ solution sequences. Sort these by the vector of local totals $\sum_{t=1}^L f_v(i_{t,\mathrm{incident}(v)})$. For fixed b the number of such vectors is polynomial in L. Keep a largest class. Each vertex now accepts exactly its specified local total. Every jointly passing sequence must solve every coordinate equation, since the sum of the local totals is zero and every squared residual is nonnegative. Thus these tests select exactly the chosen class, with no false agreements. Each vertex can infer the whole sequence. Restrict to M common sequences from the class and relabel. For coherent output use the corresponding partial permutation at each vertex, with no surviving which-label environment.

For fixed b choose L just large enough for the pigeonhole guarantee to cover M. One can take $L=(\log M+O_b(\log\log M))/\log R$ up to rounding. Each parallel wire uses $L\log b$ bits. Let b grow slowly after taking M large. Since $\log R\ge\lambda\log b-O(1)$, the original e uses at most $(kx_e/\lambda+o(1))\log M$ bits. This double limit gives a sequence for every sufficiently large M by choosing increasing thresholds. Rational approximation from above handles real x. The number of retained global assignments is M, each of probability $1/\prod_e d_e$. No efficient local decoding algorithm is assumed.
