# Prior art, research position and an open test

26 December 2026 · [Findings](Sharing.md) · [Converse and construction](Proofs.md) · [Rates and wire budgets](Rates.md)

## What is already in the literature

- [OpenAI, Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md) gives the mean-width price. [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) develops stability under additional errors. The convex-hull price and its invariance under adjoining a boundary site are prior work. Here only the Euclidean meaning is relevant.
- [Pengbin Feng, Arithmetic Tensor Geometry and the Cost of Sharing Information, §3.7](https://arxiv.org/html/2612.21913v1#S3.SS7) already discusses the probability loss for an explicit triangle filter attaining the asymptotic price. Do not claim the observation that cheap conversions can be rare. [Euclidean tensor geometry bounds fidelity of post-selected circuits](https://arxiv.org/abs/2612.39574) treats fidelity under a different circuit model. Neither a bound on conditional fidelity nor a specific construction's yield alone gives the optimum probability in our flag problem.
- [Renou et al., Limits on correlations in networks for quantum and no-signaling resources](https://arxiv.org/abs/1901.08287) give the quantum Finner inequality. Their Appendix F optimizes a single joint event given binary marginals. The earlier [agreement note](../Shared-Access-r1/Agreement.md) applies that inequality across all labels and constructs a conditional law. The Finner upper bound is an elementary consequence. A central issue here is that a successful trial must be recognizable without comparing the labels.
- [Vrana and Christandl, Entanglement distillation from Greenberger-Horne-Zeilinger shares](https://arxiv.org/abs/1603.03964) already prove the graph min-cut extraction rate and supply the integer orthogonal representation and quadratic equations. The projection proof here selects a class of sequences with fixed local totals to read off an actual probability without a free degeneration parameter. This step may count as a standard restriction argument. The min-cut result is not ours.
- [Jensen and Vrana, The asymptotic spectrum of LOCC transformations](https://arxiv.org/abs/1807.05130) and [Error exponents for entanglement transformations from degenerations](https://arxiv.org/abs/2409.01130) study conversion probability in broader or differently resourced protocols. This research note neither solves general LOCC nor assumes that an arbitrary local linear map has unit physical success probability.
- [Optimal Communication Rates and Combinatorial Properties for Common Randomness Generation](https://yanjunhan2021.github.io/paper/ISIT21.pdf) studies an interactive public transcript. [Bell nonlocality in quantum networks with unreliable sources](https://arxiv.org/abs/2501.14027) studies fair postselection. Here the stations do not interact before committing, and the successful subensemble may be highly correlated. Its probability is charged in full.

The initial search covered tensor geometry, postselected circuits, monomial extraction, noninteractive simulation, common randomness generation, network Finner inequalities and stochastic conversion rates. No directly equivalent characterization was identified in this pass. This is a search result, not a priority claim. Further comparison should include induced matchings, multipartite graph capacities, zero-error distributed sampling, conditioning costs and fractional connectivity relaxations.

## What to submit to scrutiny first

The strongest candidate is a theorem about the information exposed to the success check. A central comparison sees vertex constraints. A conjunction of local flags sees every graph cut in the classical model. The tree converse says arbitrary entangled pair resources cannot improve the latter probability there, even at finite alphabet size. The fixed-polygon result is the simplest application to explain.

The most serious review risks are whether the hard local projection construction and entropy converse already appear under different names, and whether the projection proof for the relaxed quantum maps is correct. In that proof the last physicalization can introduce forbidden mixed labels. It is used only to bound diagonal entries by Finner, after all recursive splitting. Applying it earlier could invalidate the recursion.

An independent review should also check the restriction to single product branches in the coherent variant. Aggregating exponentially many successful transcripts can change an exponent. A referee who reads the labels, a common source distributed ahead of time, or even a few interactive messages defines a different experiment. No novelty for ordinary shared randomness, no evidence for ethical sufficiency, and no impact on Access Lab's confidence intervals is claimed.

## A specific seven-site test

Take a triangle of three rim sites $a_1,a_2,a_3$. Join each to one hub h through its own intermediate station $b_i$. Thus the links are the three rim edges and the six segments $a_i b_i,b_i h$. The graph has one block.

The vertex optimum A is 7/2. Put 1/6 on each rim edge, 2/3 on each $a_i b_i$, and 1/3 on each $b_i h$. Every vertex has incident weight one. Summing the seven singleton constraints proves optimality.

The cut optimum C is 15/4. Put 1/4 on each rim edge and 1/2 on each segment of a spoke. A cut splitting the rim crosses two rim edges and at least one spoke segment. A cut leaving the rim intact crosses at least two spoke segments. For a matching lower bound, take the cut constraints for each $\{a_i\},\{b_i\},\{a_i,b_i\}$ with multipliers 1/4, 3/4 and 1/4 respectively. Each edge is counted exactly once. The multipliers sum to 15/4. The [verification script](verify.mjs) checks all 63 cuts up to complementation.

For a uniform n-bit target with local flags, the classical exponent is 11/4. The quantum exponent is in $[5/2,11/4]$. The missing quarter bit per target bit amounts to a factor of $2^{n/4}$ on the probability scale before subexponential corrections. This is room left by the bounds. It is not evidence of a quantum advantage.

A stronger quantum converse could try to prove $\sum_w a_w^{4/15}\le 1$ on this graph, where $a_w$ is unconditional probability of passing with w. Conversely, a quantum construction beating the classical exponent would demonstrate a genuine separation. Neither result follows from the present calculations.
