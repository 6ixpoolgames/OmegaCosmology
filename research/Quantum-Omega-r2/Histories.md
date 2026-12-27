# II. When a pair of routes can be counted separately

*Quantum Omega · research note 20 · [Part I](Quantum_Omega.md) · [Part III](Autonomous.md)*

Two routes through an interferometer each have weight one half when a detector is placed in the way. With the detector removed, one exit can be certain. A complete description must predict both experiments. Assigning each route one half and applying ordinary probability addition to everything downstream fails this elementary test.

The solution is to carry two history indices until there is a physical reason to combine their contributions as probabilities.

## 1. Where the alternatives come from

Use the spatial systems and additive conserved charges of [note 19](../Shared-Records-r1/Shared_records.md). On the entire sector of total charge $N$, assume that across a cut the physical space is

$$
\bigoplus_q \mathcal H_A(q)\otimes\mathcal H_B(N-q).
$$

Either side can recover $q$. Every one-sided question is block diagonal when compressed to the sector because the other side has orthogonal charge sectors. Within a block, recovering exactly the same question on both sides requires $E_A\otimes I=I\otimes E_B$, forcing a scalar. Therefore the finest shared sharp label is $q$. Taking all spatial cuts gives the occupations of the sites. This uses the full sector and a specified local structure. Internal states, variable totals and other possible physical systems require a separate analysis. See [Bény on shared sharp observables](https://arxiv.org/pdf/0901.3629#page=64).

This step selects questions at one date. Their answers at different dates can interfere.

## 2. A law on pairs

Fix an actual programme, including any physical controls. In a finite ordered grid $G$ write $P_j(x)$ for the orthogonal occupation projectors at slot $j$ and $U_j$ for the evolution since the last slot. Retain enough memory to use unitary dynamics, purifying the initial state if useful. Define

$$
C_h=P_n(h_n)U_n\cdots P_1(h_1)U_1,\qquad
D_G(h,k)=\operatorname{tr}(C_h\rho C_k^\dagger).
$$

This is the decoherence functional of histories. The framework is established, including work on [strong decoherence](https://arxiv.org/abs/gr-qc/9509054), [superdensity operators](https://arxiv.org/abs/1711.03119) and [complex measures on pairs of trajectories](https://arxiv.org/abs/2402.01218). We use finite grids and their compatibility maps. Existence of a countably additive complex measure on all continuous paths is not required.

* $D_G$ is a positive semidefinite Gram matrix. Its trace is one by successive resolution of the identity. The sum of **all** entries is also one because $\sum_h C_h=U_n\cdots U_1$.
* **Omit a question.** Sum over its label independently on both indices. For a projection of histories with incidence matrix $B$, the resulting matrix is $BD_GB^\dagger$. Deleting a time slot replaces the corresponding sum of projectors by the identity.
* **Ask a question and discard the answer.** Leaving a distinguishable record of $f(h)$ beyond further interaction multiplies each entry by $\mathbf1_{f(h)=f(k)}$. For a sequence of actual projective readings the diagonal gives the detected path probabilities. Making a diary of a path can itself require additional physical resources.

For an equal splitter followed by its inverse, the contributions to the first exit have matrix

$$
\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

Summing every entry gives one. Keeping only the diagonal gives one half. The other exit has negative off-diagonal entries that cancel its diagonal sum. The two observed output laws differ because a physical interaction has changed.

## 3. Can these pairs have observable consequences?

Here is an exact finite answer. Specify an interface where a coherent device can respond to the local occupation labels at the declared slots. Between slots the device has its own memory. Its interactions are controlled by the occupations and leave them unchanged at the instant of coupling. Later propagation is free to mix them. The extra operations may have a cost.

For a device starting in $\sigma$ let $A_h$ be the product of the operations it would undergo along label sequence $h$. The full unitary has the expansion $\sum_h C_h\otimes A_h$. Tracing out the original system gives

$$
\rho_{\rm device}=\sum_{h,k}D_G(h,k) A_h\sigma A_k^\dagger .
$$

Thus $D_G$ suffices for every such device, including coherent memory and delayed readout. A final occupation test can be included as one more slot. A controller that changes the occupations directly at a slot needs a larger interface. In general the branch maps or process tensor of Part I remain necessary.

**Converse.** Let each slot have $d_j$ possible labels and put $M=\prod_j d_j$. Introduce $M$ possible strings of phase settings. The character matrix is

$$
F_{sh}=\prod_j \exp(2\pi i s_j h_j/d_j),\qquad F^\dagger F=MI.
$$

Use a coherent two-arm probe. Apply phase setting $s$ on one arm and $t$ on the other. The corresponding operations are $U_s=\sum_h F_{sh}C_h$. Recombine the arms with either of two reference phases. The output port imbalances give the real and imaginary parts, up to a calibrated sign, of

$$
K_{st}=\operatorname{tr}(U_s\rho U_t^\dagger),\qquad
K=F D_G F^\dagger,\qquad
\boxed{D_G=M^{-2} F^\dagger K F.}
$$

The phases can be factored by site if the occupation alphabet is a product. Unavailable combinations may be retained as zero rows and columns. Phase references, coherent routing, timing and the ability to control multiple sites are physical requirements. Charge conservation alone supplies none of these devices.

**Resolution.** For two candidate matrices put $\Delta=D_G-D'_G$. The Frobenius norm of $F\Delta F^\dagger$ is $M\|\Delta\|_F$. Some entry therefore has modulus at least $\|\Delta\|_F$. One of the two port tests has total variation distance at least $\|\Delta\|_F/(2\sqrt2)$. Every nonzero discrepancy is consequential in this interface. The proof gives no cheap way to find the discriminating setting. Exhaustive reconstruction can require order $M^2$ settings and many preparations.

With the stated controls, equality of responses is exactly equality of these matrices. Under restricted control retain the accessible contractions and costs. The real span test of note 19 determines which differences are invisible. Two devices can have the same span and very different error or resource requirements.

## 4. The largest classical record under a strong test

Choose a family of grids closed under common finite refinement for the same undisturbed programme. For a grid $G$ consider labels $f(h)$ of its histories. Ask that making a copy of the label and leaving it inaccessible change **none of the paired responses** on any allowed finer grid, including later dates. This is a strong version of the requirement that a distinction already exists as a classical record. It is stricter than a sum rule holding by cancellation in one experiment.

Join histories $h,k$ of $G$ whenever some permitted refinement $G'$ has histories $u,v$ restricting to $h,k$ with $D_{G'}(u,v)\ne0$. Include $G$ itself. Take connected components.

**Theorem.** The components are the unique finest partition satisfying the requirement, up to names and null cases. As the grid is refined, these partitions carry compatible ordinary probabilities.

**Proof.** Separating either end of one edge would zero a nonzero entry. Every admissible label must be constant along edges and hence on components. Conversely a label constant on components removes only zeros. This proves maximality. For a component $A$ its probability is

$$
p_G(A)=\sum_{h,k\in A}D_G(h,k)=
\left\|\sum_{h\in A} C_h|\psi\rangle\right\|^2
$$

with a purification understood. The probabilities are nonnegative and sum to one since cross-component entries vanish. An edge for a finer grid projects to an edge or a single vertex for the coarser one. Whole fine components therefore map into coarse components. Coherent omission of the extra slots and vanishing cross terms give ordinary addition of component probabilities under this map. $\square$

Consequently this record has Book I's prefix property. Under the counting assumptions of [note 12](../Observer-Relativity-r1/Observer_relativity.md) its unique log count is $H(p_G)$, its effective count is $2^{H(p_G)}$, and a deterministic record has count one. If the full family is diagonal throughout, all of Book I's ordinary histories are recovered. The discrete returning pulse is such a case for its specified observations at logical ticks.

The conclusion requires the strong test. If phase controls are unavailable, the test can still serve as a sufficient certificate. It can then miss distinctions that a restricted interface could treat classically. An exact zero also differs sharply from an arbitrarily small nonzero entry. The finite code checks only the supplied grids and uses a tolerance for floating-point arithmetic.

## 5. Why an exact permanent tree can be too small

**Theorem.** Suppose the evolution is generated by a time-independent bounded Hamiltonian, possibly on an infinite lattice. The initial state is supported in an occupation cell $P$ of finite rank $g$ and has finite rank $r$. Allow a later test of return to that cell on an open interval of dates following the proposed grid. Then any partition passing §4 has at most $gr$ positive cells, however late the grid ends.

**Proof.** Purify on a reference of dimension $r$ and extend all operators by its identity. Use Heisenberg class operators, removing the net free evolution at the end of the grid. Write $w_a$ for the sum of the branch vectors in cell $a$. These are orthogonal and sum to the initial vector $\psi$. Testing return at any permitted later $s$ gives, for $a\ne b$,

$$
\langle w_b|e^{iHs/\hbar}P e^{-iHs/\hbar}|w_a\rangle=0 .
$$

The Hamiltonian is bounded, so this matrix element extends to an entire function of $s$. Vanishing on an open interval implies vanishing at zero. Orthogonality then also gives zero cross terms for $I-P$. Hence

$$
0=\|(I-P)\psi\|^2=\sum_a \|(I-P)w_a\|^2 .
$$

All nonzero $w_a$ belong to the initial cell times the reference. Its dimension is $gr$. $\square$

Only the grouped orthogonality conditions in the proof are needed for this bound. The Hamiltonian of the autonomous pulse is bounded on its fixed-particle clock sector and the initial spatial cell is finite. Unbounded room alone cannot evade this obstruction. It does not apply automatically to an unbounded generator, discrete ticks or approximate agreement. Analytic continuation of exact zeros gives no corresponding stability estimate for small errors.

The result explains why insisting on an exact classical answer at a finite date can defeat the very effect we seek. [Part III](Autonomous.md) takes the long-time limit in a different order and tests it against the physical clock.

## 6. What about incompatible settings?

Consider two available settings, a $Z$ or an $X$ readout. A pure $Z$ eigenstate has entropy profile $(0,1)$. A pure state halfway between the positive $X$ and $Z$ axes has profile $(0.600876,0.600876)$. Taking the best available breadth favours the first. Taking the guaranteed breadth favours the second. Both rules respect renaming, ignore duplicate settings, add over independent experiments with Cartesian choices and agree when there is one setting.

This small counterexample shows exactly which premises fail to settle the comparison. If a real classical switch chooses settings, its law and outcomes have the ordinary joint count. If it remains coherent, use the paired law. In the absence of a switch the menu supplies no frequencies. Neither an optimist's nor a pessimist's treatment of unrealised opportunities follows from the primitive of distinction.

[Finite implementation](quantum_omega.py) · [Checks](checks.txt)
