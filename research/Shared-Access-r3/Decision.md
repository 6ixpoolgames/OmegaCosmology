# When would quantum sources give an advantage?

27 December 2026 · Research draft · [All-graph coherent theorem](Coherent.md) · [Seven-station calculation](Seven.md) · [Finite checks](verify.mjs)

**The general question is open in this analysis.** We can rule out an improvement of the classical exponential rate for exact coherent production by a single product of local filters on every connected graph. We can also rule it out for a larger family of quantum protocols on the seven-site test graph. The remaining possibility involves unequal weights in the sources and entanglement in the unused outputs. The conjunction of those conditions has not been shown necessary on every graph.

## The exact test

Consider [the local flags task](../Shared-Access-r2/Sharing.md). The independent sources are each shared by a pair of stations. After local operations the stations report a label or failure. No communication occurs before commitment. A trial is accepted when all pass, and a trial in which all pass but report different labels has probability zero. An external referee cannot inspect the labels to decide which trials to keep. A common label need not correspond to an external truth.

Let C be the least total nonnegative edge weight giving every nontrivial graph cut at least one unit, and $a_i$ the unconditional probability that all pass with label i. On a fixed graph the following statements are equivalent:

1. Some finite-dimensional quantum protocol violates $\sum_i a_i^{1/C}\le1$.
2. Quantum resources can beat the classical exponent for some exact product target law.
3. Quantum resources can beat the classical exponent $C-1$ per uniform target bit.

For 1 to 3, write $Z=\sum_i a_i^{1/C}>1$ and let $u_i=a_i^{1/C}/Z$ on the positive labels. Run n independent copies of the protocol. Each site now passes only when every individual trial passed there and its label sequence has one prechosen empirical distribution tending to u. Joint pass implies the full sequences agree. The type has $M_n=2^{nH(u)+o(n)}$ possible words and every one has unconditional probability $2^{n\sum_i u_i\log_2 a_i+o(n)}$. Thus, conditional on joint pass, the words are exactly uniform. The exponent per uniform target bit is
$$
 -1-\frac{\sum_i u_i\log_2 a_i}{H(u)}
 = C-1-\frac{C\log_2 Z}{H(u)} < C-1.
$$
There are at least two positive labels. Restrict to the largest power of two no greater than $M_n$ to get exact fair bits at a cost of at most a factor two. A sufficiently large fixed block can be repeated, with sublinear overhead for leftover requested bits. Uniform targets are a special case of product targets. Conversely, applying the inequality in 1 to each finite block would give the full classical bound for every target in 2. This is an exponent criterion. A finite improvement over a particular classical construction need not beat the classical exponent.

## What has been established here

- **Pure bipartite sources, one passing row per label and station, any graph.** The [tree of nested cuts](Coherent.md) proves the inequality. It also yields a matching coherent construction for arbitrary prescribed independent repetitions. On the seven-site graph the new pure coherent exponent for a uniform message is 2.75 per bit, including unequal coefficients on all links.
- **General quantum measurements on seven stations, arbitrary inner pairs, flat hub and rim sources.** The [weighted rank proof](Seven.md) gives the same 2.75. This includes retaining arbitrary unused quantum systems. It tolerates subexponential spectral overhead on the hub and rim at the exponent level.
- **Earlier results.** The [tree and articulation argument](../Shared-Access-r2/Proofs.md#3-quantum-converse-on-trees-and-at-articulation-vertices) applies separately. In particular it already handles arbitrary local measurements and mixed pair sources on trees.

## What the unused outputs would have to do

Purify each pair independently at an endpoint and coherently retain every measurement environment. For success label i let $|\phi_i\rangle$ be the normalized pure residual state across stations after the label registers have been factored out. Define
$$
 g_i=\max_{\|u_v\|=1}\big|\langle\bigotimes_v u_v|\phi_i\rangle\big|^2.
$$
Locally contract each passing map against its maximizing vector, chosen in advance for that station and label. The resulting row has norm at most one and wrong-label amplitudes still vanish. The [coherent theorem](Coherent.md) gives the universal penalized bound
$$
 \boxed{\sum_i(a_i g_i)^{1/C}\le1.}
$$
Thus a product residual for each label is harmless, even when the retained registers are large. This includes the case of one station retaining everything. The result does not assert that throwing a register away makes its purification product. An inaccessible environment can carry entanglement.

For an n-bit uniform target let $\bar E=-2^{-n}\sum_i\log_2 g_i$ be the mean geometric entanglement of the normalized residuals in bits. The arithmetic–geometric mean inequality gives
$$
 s_n\le 2^{-(C-1)n+\bar E}.
$$
An improvement of $\delta$ bits per target bit requires at least $\delta n-o(n)$ bits of this average residual entanglement. This necessary condition applies to every allowed independent purification. Irrelevant ancillary entanglement can inflate this number, so it is not sufficient. On the seven-site graph the [weighted spectral bound](Seven.md#5-a-weighted-estimate-and-the-inner-pair-extension) also gives the independent requirement $\log_2 K\ge\delta n-o(n)$ on the hub and rim. Conditions on a purification constrain a candidate protocol but do not show that the resources can be exploited.

## The remaining test case

A triangle of rim vertices $a_j$ is connected to a hub h by paths $a_j-b_j-h$. The fractional vertex-covering cost by edges is 7/2. The all-cut cost is 15/4. For arbitrary quantum devices the optimal decay exponent remains bracketed by 2.5 and 2.75. A strict finite witness $\sum_i a_i^{4/15}>1$ suffices to improve the exponent. This reduces the open task to a concrete inequality with the zero-error constraint. A counterexample to an intermediate matrix inequality is not such a witness.

## Verification and attribution

Run the following from this directory with Node.js 24 or later.

~~~text
node ../Shared-Access-r2/verify.mjs
node verify.mjs
~~~

The new checks cover 768 real weighted arm instances, 256 triangle contractions, an explicit failure of a proposed projection estimate and 256 real rank-one networks with signed cancellations. They check selected ingredients and finite examples only. No simulated result resolves the unrestricted optimization. The arguments are research drafts, without an independent publication review or a claim of priority.

The underlying graph construction comes from [Vrana and Christandl](https://arxiv.org/abs/1603.03964). [Renou et al.](https://arxiv.org/abs/1901.08287) give the quantum Finner comparison that yields the vertex bound. The distinction between general protocols with communicated measurement outcomes and this single-filter question matters when comparing to [Jensen and Vrana](https://arxiv.org/abs/1807.05130). The motivation comes from [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md). The proofs here concern physical normalization of local filters and success probabilities.
