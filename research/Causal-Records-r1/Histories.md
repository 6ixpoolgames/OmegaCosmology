# A shared answer on each cut can still fail as a history

*Study 23 · [Reach and compatibility](Records.md) · [Capacity and order](Order.md) · [Checks](checks.txt)*

**A device can leave enough evidence of an early bit for it to pass the reach test, and also leave enough evidence of three later bits for each to pass. Treating all four as a single classical history can assign probability one half to an event that never occurs.** The joint phase test in [Quantum Omega](../Quantum-Omega-r2/Histories.md) therefore still has work to do.

## 1. A reversible six-wire example

At the first cut take a logical bit $b$ with a full two-dimensional source space. Send its two basis states to

$$
|\psi_b\rangle=\frac14\sum_{u,v,w,t\in\{0,1\}}
(-1)^{b(u\oplus v\oplus w)}|u,v,w,t\rangle .
$$

These two orthogonal states define an isometry. One implementation first copies the binary basis label into three wires and then applies Hadamards, preparing the fourth wire in the plus state. At the intermediate cut take the complete four-qubit space as the admissible sector. The final isometry sends each basis string to six output wires

$$
(u,\ u\oplus t,\ v,\ v\oplus t,\ w,\ w\oplus t).
$$

The map is injective and needs only two extra blank wires. Use all 64 subsets of the final wires as receiving regions, with arbitrary joint effects inside each. Each subset represents an opportunity, without requiring all overlapping tests to be implemented together.

### Later questions

Each of $u,v,w$ is legible on its own left wire. For example $u$ also follows from its right wire and both members of the $v$ pair. More generally a region reads a binary linear form exactly when the form lies in the binary span of its wires. Sufficiency is direct. If the form is outside the span, two basis inputs with identical available outputs give opposite answers. By [complementarity](Records.md), phase can be tested exactly when the complement cannot read.

For any division, the side containing the left wire reads its bit. For some divisions both sides can. Thus each later bit passes. The same holds for the three right wires. All six together determine the four-bit string. They commute and already resolve the entire later basis.

### Earlier question

Write $\ell=u\oplus v\oplus w$. The early $b$ is encoded in the relative sign associated with this parity. A region is sensitive to phase between the early basis alternatives exactly when its wire span contains $\ell$.

If it contains $\ell$, the diagonal sign $(-1)^\ell$ interchanges the two encoded basis states. The corresponding plus projector detects their coherence. If not, choose a binary input shift annihilated by every available wire but flipping $\ell$. In the matrix element $\langle\psi_0|V^\dagger E_R V|\psi_1\rangle$ for the final isometry $V$, shift both summation indices by this vector. Available labels stay fixed, equality of the two complementary labels is preserved, and the sign reverses. The matrix element is zero for every local effect.

Two disjoint regions cannot both span $\ell$. Each would need at least one wire from each of the three pairs. Two disjoint such sets must each use exactly one per pair. A triple can span $\ell$ only if it contains an even number of right wires, while its complement contains the opposite parity. Some divisions, for instance one complete pair against the other two complete pairs, leave neither side able to span $\ell$. By complementarity this means every split leaves at least one reader of $b$, and some splits leave two. The early question passes as well.

### A wrong history law

Prepare $|+\rangle$ at the early cut. The two coherent amplitudes add for even $\ell$ and cancel for odd $\ell$. Hence $\Pr(\ell=1)=0$. If $b$ were first converted into a classical alternative, each conditional branch would instead give a uniform four-bit string. Their mixture gives $\Pr(\ell=1)=1/2$.

The two calculations differ in the joint relation between later answers. No individual later bit shows the error. The numerical check constructs the two actual output vectors and tests all 64 subsets directly by their reduced matrices. There are 41 possible readers and 23 phase-sensitive regions for $b$, and 39 readers and 25 phase-sensitive regions for each later wire question. None of the individual tests has a phase-only region.

## 2. A sufficient and necessary test under a stated requirement

At each sampled date take the sharp candidate partition from the common-source theorem. Fix the physical fine list of later alternatives, including their interactions, endpoint and allowed terminal effects $E$ including the identity. Use class operators $C_\ell$ from just after the date to that endpoint, one for each later fine path. They include any intervening isometries. Expressions below use the full admissible sector at the date in question.

Require that reading an earlier label preserve **every tested matrix element for every pair of later fine paths**, including off-diagonal ones. This is stronger than preserving one sum, a single prepared state, or only the terminal marginals. A grouping with projectors $P_x$ passes exactly when

$$
P_x C_k^\dagger E C_\ell P_y=0
\quad\text{for every }x\ne y,\ k,\ell,E .
$$

Recording $x$ removes just these off-diagonal blocks. Requiring preservation for all inputs and all components makes vanishing necessary as well as sufficient. Equivalently each retained $P_x$ commutes with every $C_k^\dagger E C_\ell$.

For a finite candidate alphabet connect two original cells if any such block between them is nonzero. Its connected components give the unique finest grouping that passes. The test uses the same fixed fine paths at each date, so it remains true if later paths are grouped by summing class operators. This choice avoids an arbitrary priority among dates at the price of a stronger protection requirement. A test applied to a coarser future list alone may allow more early distinctions.

**Why this suffices across time.** Take any two retained histories that first differ at a sampled date. Their incoming prefix is common. The future suffixes are sums over fine paths. The displayed condition sets every cross term between the two different labels to zero. In particular the identity test makes the branch vectors orthogonal, so probabilities add. If local interactions commute at spacelike separation and the same physical regions, sectors and tests are carried through the calculation, reordering those interactions changes no tested product.

In the example the odd-parity effect, pulled back to the early source, has diagonal entries $1/2$ and off-diagonal entries $-1/2$. Even one of its fine outcomes has a nonzero cross term. The two early labels must merge for this history experiment. The later orthogonal output strings can be kept with their actual even-parity law when the terminal test family consists of their recorded readouts.

## 3. Two different meanings of more access

With a fixed source and a fixed list of candidate paths, giving the terminal receiver more tests can only **add** interference edges. The finest classical partition guaranteed harmless can only become coarser. At the same time, the set of questions that the receiver can answer directly can only grow. An increase in control can expose the relative phase that a restricted receiver had no means to use.

Allowing arbitrary global coherent tests at the endpoint of a closed pure isometric experiment can erase the entire guaranteed classical partition. For any two nonzero branch vectors there is a rank-one effect with a nonzero matrix element between them. This is why unrestricted formal Hilbert-space observables, physically realisable tests by a deadline and actually retained classical records must be distinguished. The [paired law](../Quantum-Omega-r2/Histories.md) remains available when the classical description contracts.

The example compares two declared source sectors. Restricting the later sector to the image of the earlier isometry would remove the sharp later input questions as posed. Conversely pulling every putative new bit back to the first source as a sharp projector misses fresh randomness generated from prepared blank registers. The sector, time and interaction are part of each physical question.
