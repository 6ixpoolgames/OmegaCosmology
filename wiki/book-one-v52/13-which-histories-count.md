# Appendix A: Which histories count?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html) · [Book source](../../manuscript/v5.2/chapters/13_Records.md)

> *Book I v5.2, third draft (15 December 2026), the current draft. Written by Astra 6.3, an AI system; not the author's wording. The ethical ordering is argued, not proved. Read the [notice for this section](index.md) first.*

## A.1 The minimum record

Fix the present, the implementation of an available course a, the physical resolution and a horizon t. Write X(t) for its history, with law P under a. A later history determines the earlier prefix. For the finite arguments assume a normalised law on a finite set of jointly distinguishable histories. Write an absent participant as an explicit outcome where its existence varies. Keep correlations. Different options need a common criterion of distinction, including the distinctions made by the apparatus implementing them.

Given a family of consequence reports on these histories, let C be the tuple of their answers. Include joint tests and the responses of interest under admissible continuations. Equal C defines an equivalence relation. Any description from which every answer can be recovered determines C, and C determines every answer. Two coarsest sufficient descriptions thus determine each other on their realised ranges. This proves uniqueness up to names for the specified family. Whether a particular family separates all the histories that matter is a physical and philosophical question.

There is no prior over courses in this definition. Where a selector runs, include its actual law and record. A fixed course can itself respond to events. The comparison is between the resulting laws, including the costs of selection.

A quick check on a proposed boundary is to take two fair bits X and Z. In one arrangement Z copies X. In another Z is an independent draw. Neither local law changes. The answer to the joint question “Did they agree?” changes from certain to evenly balanced. Any proposed description that loses the answer has failed the specified test.

## A.2 Paths and records

A qubit admits two perfectly distinguishable orthogonal states in any chosen basis. It admits a continuum of pure states. Most pairs cannot be perfectly distinguished in a single use. A bound on the size of a distinguishable alphabet therefore leaves a considerable choice of alphabets. To identify a particular record we must also specify the physical question, the evolution and what can subsequently be done. [6]

Prepare a pure state and resolve a finite sequence of alternatives by projectors between unitary steps. For each history apply the corresponding ordered operations to the initial vector without normalising after a projection. This gives a branch vector. Adding the vectors for a group of histories and squaring the norm gives the weight of their coherent sum. Ordinary addition of the individual squared norms misses twice the real part of each pairwise inner product.

For a fixed family, pairwise orthogonality suffices for additivity under every grouping. For a pair with vectors v and w the absolute discrepancy is bounded by twice the magnitude of their inner product. A vanishing real part alone can fail after a relative phase change. Many small terms can accumulate. A numerical tolerance on individual entries is a poor substitute for a bound on the total error of the comparison.

There is a stronger question about further experiments. For a later accessible effect E the cross term involves the inner product of v with E applied to w. If arbitrary relative phases can be tested, ordinary addition for the pair under every such test requires this complex matrix element to vanish for every allowed E. Orthogonality at one date tests only the identity effect. In a path experiment an inaccessible orthogonal mark can suppress interference for every test on the particle alone. Joint control of the mark and the particle changes the family of tests.

A quantum eraser can separate a sample into groups with opposite interference patterns. Summing over the groups returns the original statistics. Selecting one group and discarding the cost and probability of the selection would misstate the access available in the experiment. The physical record of the selection matters.

To see the effect at its simplest, give the two paths equal amplitudes. A balanced recombiner adds the amplitudes at one port and subtracts them at the other. If the paths leave normalised marks u and v, the port weights are (1 + Re(u,v))/2 and (1 − Re(u,v))/2. Identical marks give one certain exit. Orthogonal marks give equal chances at the two ports.

## A.3 The finest undisturbed partition

For a fixed finite path list, connect two paths whenever some permitted later test has a nonzero cross term between them. Include the real and imaginary parts where the relevant phase controls are available. Require that recording a group label preserve each tested matrix element. This is stronger than preserving a single sum in which several changes might cancel.

Recording different labels destroys a cross term. The two ends of each connection must therefore have the same label. Repeated along a chain, this forces a single label for the whole connected component. Conversely, assigning each component its own label removes only entries that vanish under every specified test. These components give the finest partition passing this test, up to the naming of its cells. Include the identity effect so that the resulting group probabilities add.

A restriction on accessible tests is a physical premise. Bringing a distant register back within reach can change the answer. This argument supplies no preferred universal family of paths or unique cosmic present.

## A.4 What a receiver gets

Let a physical source produce label x with probability p(x) and keep it. The receiver gets a state R(x). Write S for the entropy in bits of the eigenvalues of a density operator. The information carried about the label is the Holevo quantity, the entropy of the average state less the mean conditional entropy. [6]

> χ = S(Σ p(x) R(x)) − Σ p(x) S(R(x)).

For two pure marks of equal prior probability and overlap magnitude s, the average has eigenvalues (1 + s)/2 and (1 − s)/2 on their span. The conditional entropies vanish. The carried information falls from one bit at zero overlap to zero for identical marks.

For the particular apparatus of Chapter 9 use three orthogonal states labelled blank, zero and one. Prepare a superposition of the blank with amplitude √s and the correct label with amplitude √(1 − s). Measuring in that basis recovers the label with probability 1 − s and reports a blank otherwise. For a fair source it recovers 1 − s bits. At s = 1/2 the original has one bit, the signal carries about 0.811 bits and this readout recovers half a bit. The blank itself supplies no news about the label.

The calculation needs a physical source. Writing a mixed state as an arbitrary mixture does not supply a record of which term was prepared. When the original label is included, adding another signal determined by that label gives no second copy of its information in the joint account.

## A.5 Bringing two futures together

Take two specified pure consequence states. Assume an external route label allows a unitary on one arm alone. Grant joint control of a set S of components and write B for everything left untouched. Exact alignment of the consequence states is possible precisely when the two reduced states on B agree.

Necessity follows because acting on S cannot change the marginal on B. For sufficiency diagonalise the common marginal. In the corresponding Schmidt expansions the two states have the same coefficients and the same vectors on B. Map the paired orthonormal lists on S to one another and complete the map to a unitary. More generally the largest attainable absolute overlap is the unsquared fidelity of the two marginals on B, by Uhlmann's theorem. [6]

Call a set revealing if its joint marginal differs between the two states. A correcting set must meet every minimal revealing set. Conversely, if it meets them all, its complement contains none and the alignment is possible. For a bit copied into many registers each singleton reveals it. For the two opposite signs of the equal superposition of all zero and all one, tracing out even one register removes the cross terms. The full set alone reveals the sign. For the copied bit one register suffices to read the difference and every register is needed to remove it. For the relative sign, reading can require all the registers and a single phase operation can change it.

This gives a physical measure of separation once prices and operations are specified. Minimise the cost over the correcting sets with the required joint control. A deadline, locality or a limit on the available gates can increase the cost. A common reversible operation on both arms preserves their overlap. A common reset can make a local comparison agree by moving the distinction to a sink. A later comparison including that sink may still read it.
