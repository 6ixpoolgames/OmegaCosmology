# Appendix C: Quantum records and lasting differences

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v51/18-quantum-records-and-lasting-differences.html) · [Book source](../../manuscript/v5.1/chapters/18_Quantum_records.md)

> *Book I v5.1, second draft (14 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; the ethical ordering is a thesis, not a result. Read the [notice for this section](index.md) first.*

## C.1 What can be counted together?

A qubit admits two perfectly distinguishable orthogonal states in any chosen basis. It admits a continuum of pure states. Most pairs cannot be perfectly distinguished in a single use. A bound on the size of a distinguishable alphabet therefore leaves a considerable choice of alphabets. To identify a particular record we must also specify the physical question, the evolution and what can subsequently be done. [5, 14]

Prepare a pure state and resolve a finite sequence of alternatives by projectors between unitary steps. For each history apply the corresponding ordered operations to the initial vector without normalising after a projection. This gives a branch vector. Adding the vectors for a group of histories and squaring the norm gives the weight of their coherent sum. Ordinary addition of the individual squared norms misses twice the real part of each pairwise inner product.

For a fixed family, pairwise orthogonality suffices for additivity under every grouping. For a pair with vectors v and w the absolute discrepancy is bounded by twice the magnitude of their inner product. A vanishing real part alone can fail after a relative phase change. Many small terms can accumulate. A numerical tolerance on individual entries is a poor substitute for a bound on the total error of the comparison.

There is a stronger question about further experiments. For a later accessible effect E the cross term involves the inner product of v with E applied to w. If arbitrary relative phases can be tested, ordinary addition for the pair under every such test requires this complex matrix element to vanish for every allowed E. Orthogonality at one date tests only the identity effect. In a path experiment an inaccessible orthogonal mark can suppress interference for every test on the particle alone. Joint control of the mark and the particle changes the family of tests.

A quantum eraser can separate a sample into groups with opposite interference patterns. Summing over the groups returns the original statistics. Selecting one group and discarding the cost and probability of the selection would misstate the access available in the experiment. The physical record of the selection matters.

## C.2 The gate with finite records

For a finite run of Chapter 10 reserve a blank three-qubit launch register and a blank two-qubit register for each tick. Prepare launch labels with amplitudes equal to the square roots of the desired probabilities. Flip the device bits indicated by the label and retain it. At each tick use the current configuration to prepare a fresh register with the four amplitudes for staying, changing the gate, changing x and changing y. Apply the indicated permutation.

Each prescribed preparation of a blank vector extends to a unitary by completing an orthonormal basis. The controlled permutations are reversible. From the initial state the retained labels determine every configuration and conversely. Distinct label sequences are orthogonal. Their squared amplitudes multiply according to the desired conditional probabilities. At sixteen ticks the cost is thirty-five initially blank qubits in addition to the device, supplied to both arms. The reduced device can have the uniform law while the entire preparation is pure.

This is a circuit for a chosen finite horizon, with specified records and controls. It neither supplies indefinitely many blank registers in a sealed finite space nor singles out this recording convention for every physical implementation. The ticket construction supplies a useful control. [10]

## C.3 The least control that can align two futures

Take two specified pure consequence states. Assume an external route label allows a unitary on one arm alone. Grant joint control of a set S of components and write B for everything left untouched. Exact alignment of the consequence states is possible precisely when the two reduced states on B agree.

Necessity follows because acting on S cannot change the marginal on B. For sufficiency diagonalise the common marginal. In the corresponding Schmidt expansions the two states have the same coefficients and the same vectors on B. Map the paired orthonormal lists on S to one another and complete the map to a unitary. More generally the largest attainable absolute overlap is the unsquared fidelity of the two marginals on B, by Uhlmann's theorem. [5]

Call a set revealing if its joint marginal differs between the two states. A correcting set must meet every minimal revealing set. Conversely, if it meets them all, its complement contains none and the alignment is possible. For a bit copied into many registers each singleton reveals it. For the two opposite signs of the equal superposition of all zero and all one, tracing out even one register removes the cross terms. The full set alone reveals the sign. The two control costs in §6.4 follow.

This gives a physical measure of separation once prices and operations are specified. Minimise the cost over the correcting sets with the required joint control. A deadline, locality or a limit on the available gates can increase the cost. A common reversible operation on both arms preserves their overlap. A common reset can make a local comparison agree by moving the distinction to a sink. A later comparison including that sink may still read it.

## C.4 Waiting and merging

Two paths in a graph can end at a node carrying the same label. To identify their consequences physically, check what the label leaves out. A later comparator may recover a difference from correlations among systems whose separate states agree.

Changing coordinates while transporting the controls and their prices preserves the alignment calculation. Waiting can change it. If the later uncontrolled state depends only on the earlier uncontrolled state, equal earlier marginals remain equal. If information can leak from a controllable register into a passing photon, a correction available this morning may require catching the photon this evening. This is a question about the opportunity to correct while waiting. A correction already completed on the full relevant state is preserved by a common subsequent evolution.

A perfect local merger and a merger for every later use therefore demand different evidence. A universal, resolution-independent choice of the complete history family for [Omega](../web/concept/omega.md) remains open. [14]

## C.5 Counting the pulse

In the discrete construction the reflector moves one site per tick, the pulse three. At a relay encounter at time t the matching response launches the pulse at t + 2 or t + 4 according to the label b. With the origin and initial spacing of the construction, s = 1 + t/4 advances to 2s + b. Scattering at the reflector supplies a fresh balanced label. Starting at s = 1, the arrival number in binary is a leading one followed by the word of returned labels. At a common tick the direction and position of a travelling pulse recover its departure time, and the delay modes identify the waiting stage and label. Distinct occupied prefixes retain orthogonal states. [11]

After n positive completed ticks let m be the integer part of (n + 2)/3. The first m nodes in binary order have split. Let k be the integer part of log₂ m. All levels before depth k have split. At depth k precisely m − 2^k + 1 of the 2^k equally weighted nodes have split. Each split contributes its weight in bits.

> H(n) = k + (m − 2^k + 1) / 2^k = log₂ n + O(1).

For a rival with a fixed number a of particles, bounded speed, bounded starting region and finitely many internal states per particle, the dimension available by tick n is at most C(1 + n)^a for a constant C. A family of mutually orthogonal nonzero branch vectors cannot be larger. Suppose its law is concentrated on countably many complete histories. Choose J of them carrying at least 1 − ε of the mass. Record which shortlisted history occurred or that the result was outside the list. Only the latter case can still require a prefix to be specified.

> H(rival at n) ≤ log₂(J + 1) + ε log₂(C(1 + n)^a).

Divide by log₂ n, take the upper limit and then let ε tend to zero. The rival's breadth divided by log₂ n tends to zero. This is why the pulse wins in this class. A countable set of prefixes at each date alone would be insufficient. The bypass of §11.5 keeps producing fresh labels indefinitely.

## C.6 A clock that has to move

A separate implementation adds a moving cursor to execute local operations along the line. A time-independent Hamiltonian couples neighbouring clock positions with the required operation on each forward move and its inverse on a backward move. In the reachable sector, changing the basis at each position by the preceding product of gates leaves a continuous quantum walk on a half-line. The position of the cursor together with the reflector specifies progress. Completing n logical ticks takes n(n + 2) forward edges. [11]

The cursor disperses. A single late reading can recover the logical labels completed at the measured clock position. At dimensionless time τ, the mean conditional breadth of those labels divided by log₂ τ tends to one half. Here τ is the hopping strength times elapsed time divided by the reduced Planck constant. The factor comes from the quadratic cost of sweeping the growing interval. A finite, initially thermal two-level component can reversibly stall the cursor in this model without destroying that leading term.

This last result concerns one reading, with a particular finite fault. It gives no continuously monitored classical clock history. It leaves open sustained thermal damage, the cost of supplying an unbounded line and a comparison with all thermal rivals under the same autonomous dynamics.
