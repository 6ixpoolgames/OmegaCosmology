# When a pair of routes can be counted separately

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-coherent-histories.html)

> A matrix on pairs of histories (the decoherence functional) is what every coherent device with phase-controlled couplings can see, and exactly what is needed to predict it; its nonzero entries fix the finest classical partition, and an exact permanent classical record has at most g times r cells.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Needed by:** [Which quantum differences count as facts?](2026-12-21-finest-undisturbed-record.md)
- **Supports:** [The quantum turn and QFT pivot](../concept/quantum-turn.md)

**In brief (paraphrase).** Part II of research note 20 asks when the routes of a quantum process may be given ordinary probabilities. Its answer works on a finite grid of questions. Keep a matrix on pairs of histories until a physical record makes the pair's cross term vanish. Under specified phase-controlled devices that matrix is both enough and necessary to predict responses. The finest partition that can be treated classically under a strong test is read off its nonzero entries, and for a bounded Hamiltonian an exact classical record that never gets disturbed again is capped at $g\cdot r$ cells.

**In the book (15 Dec 2026, compiler).** `manuscript (13_Records)` §A.2 and §A.3 use this: when ordinary probabilities may be added, and the finest partition that a given set of later tests allows. `manuscript (05_Access)` §5.4 gives the idea in plain words.

### The question

An interferometer with a detector in the way gives each route weight one half. With the detector removed, one exit can be certain. A description that gives each route one half and then adds probabilities downstream fails that second experiment. The note asks what has to be kept, and when it can be dropped.

### The law on pairs

On a finite ordered grid, with occupation projectors $P_j(x)$ and evolution $U_j$ between slots, the class operators are $C_h=P_n(h_n)U_n\cdots P_1(h_1)U_1$ and the matrix is $D_G(h,k)=\operatorname{tr}(C_h\rho C_k^\dagger)$. The note says the framework is established and the finite grid avoids needing a measure on all continuous paths. $D_G$ is a positive semidefinite Gram matrix with trace one, and the sum of all its entries is also one. Omitting a question sums its label on both indices. Discarding a record multiplies each entry by an indicator that the labels agree.

**Worked example.** For an equal splitter followed by its inverse, the contributions to the first exit form $\tfrac14\begin{pmatrix}1&1\\1&1\end{pmatrix}$. The sum of every entry is 1, the diagonal alone gives one half. The other exit has negative off-diagonal entries that cancel its diagonal sum. The two output laws differ because a physical interaction differs.

### Necessary and sufficient, with the stated controls

Suppose a coherent device responds to the occupation labels at the declared slots and leaves them unchanged at the instant of coupling. Then its final state is $\sum_{h,k}D_G(h,k)A_h\sigma A_k^\dagger$, so $D_G$ suffices. Conversely, with $M=\prod_jd_j$ strings of phase settings, a two-arm probe and two reference phases, the port imbalances give the real and imaginary parts of $K=FD_GF^\dagger$, and $D_G=M^{-2}F^\dagger KF$. If two candidate matrices differ by $\Delta$, one of the two port tests has total variation distance at least $\|\Delta\|_F/(2\sqrt2)$. The proof gives no cheap way to find the discriminating setting; full reconstruction can need order $M^2$ settings. Phase references, coherent routing and timing are physical requirements, and charge conservation supplies none of them.

### The finest classical partition under a strong test

Fix a family of grids closed under common refinement. Require that copying a label of a grid's histories and leaving the copy inaccessible changes none of the paired responses on any allowed finer grid, including later dates. Join two histories whenever some refinement has a nonzero entry between histories restricting to them. **Theorem (as stated):** the connected components are the unique finest partition meeting the requirement, up to names and null cases, and they carry compatible ordinary probabilities $p_G(A)=\|\sum_{h\in A}C_h|\psi\rangle\|^2$ as the grid is refined. By the counting assumptions of note 12 such a record has log count $H(p_G)$. This holds for the strong test only: without phase controls it is a sufficient certificate that can miss distinctions a restricted interface would treat as classical, and an exact zero differs sharply from a tiny nonzero entry.

### Why an exact permanent tree can be too small

Let the generator be a time-independent bounded Hamiltonian, possibly on an infinite lattice, let the initial state sit in an occupation cell of rank $g$ with state rank $r$, and allow a later test of return to the cell over an open interval of dates. **Theorem (as stated):** any partition passing the strong test has at most $gr$ positive cells, however late the grid ends. The proof turns on a matrix element that is an entire function of time, so vanishing on an interval forces vanishing at zero. **Illustration (compiler):** a pure state ($r=1$) in a cell of rank 2 can have at most two permanent cells, whatever the grid. Unbounded room alone does not evade the obstruction; unbounded generators, discrete ticks and approximate agreement are outside it.

### Incompatible settings

With a $Z$ readout or an $X$ readout available, a pure $Z$ eigenstate has entropy profile $(0,1)$ and a state halfway between the positive $X$ and $Z$ axes has $(0.600876,0.600876)$. Best-available breadth prefers the first, guaranteed breadth prefers the second. The note says both rules respect renaming, ignore duplicate settings, add over independent experiments and agree with one setting, so these premises do not settle the comparison. If a classical switch selects the setting the ordinary joint count applies; if the switch is coherent, the paired law applies; with no switch the menu supplies no frequencies.

### Interpretation

The note's reading is that $D_G$ is the right object to carry until a record exists, and that Book I's ordinary histories are recovered when the whole family is diagonal, as for the discrete [returning pulse](2026-12-14-returning-pulse.md) at its logical ticks. **Interpretation (compiler):** this bears on the [quantum turn](../concept/quantum-turn.md)'s decoherence-functional machinery, adding a necessity result for one interface and an exact limit on exact permanence. It does not address the turn's idle-qubit obstruction or the field-theory regulator.

**Later work (21 Dec 2026, compiler).** [The finest undisturbed record](2026-12-21-finest-undisturbed-record.md) takes up the idle-qubit problem for one moment and a list of tests.

### What it bears on

- [The quantum turn](../concept/quantum-turn.md): the first of its three headings (decoherence functionals and regrouping) gets a converse and a classical-partition theorem in a finite-grid scope.

### Limits

From the note. The finest-partition result needs the strong test and the stated controls. The finite code checks only supplied grids and uses a floating-point tolerance. A controller that changes occupations directly needs a larger interface, and in general the process tensor of Part I remains necessary. The $gr$ cap does not apply automatically to unbounded generators, discrete ticks or approximate agreement, and analytic continuation of exact zeros gives no stability estimate for small errors. Incompatible settings are not ranked.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. The decoherence-functional reconstruction, the finest-classical-partition theorem and the finite-rank cap on exact permanent classical records for bounded Hamiltonians (at most $gr$ cells, by analytic continuation) are sound as stated.

- **Exact zeros only; no stability estimate.** Nothing here says what happens when an entry is small but nonzero.
  [The certificate of 21 December](2026-12-21-finest-undisturbed-record.md) does not supply one: when it passes a record, the error is exactly zero.
- **Needs phase-probe control.** The reconstruction and the converse rely on the strong test and on phase references, coherent routing and timing being available.
- **Why it matters for the furnace question.** In a time-independent bounded Hamiltonian, no exact permanent classical branching can exceed a fixed finite count. The growth of the [returning pulse](2026-12-14-returning-pulse.md) in the autonomous machine ([note 18](2026-12-14-autonomous-pulse.md)) is therefore only in the long-time limit of asymptotically settled records, which is what [lasting records](2026-12-14-lasting-records.md) addresses.

### Waiting on the author

1. **Optimistic or guaranteed breadth.** The note says neither treatment of unrealised settings follows from the primitive of distinction. Which, if either, Omega should use is for the author.
2. **Is the strong test the right bar for a classical record?** The note calls it a strong version of the requirement; a weaker one would give a coarser partition.

### Check

`checks.txt` lists: interferometer, untouched output $(1,0)$, measured routes $(1/2,1/2)$, future merge detected; 36 complex phase reconstructions, coherent deletions and controller contractions with maximum error below $10^{-12}$; and a return-cell test where four initially resolved pairs all recombine under a later question. Per the script, read as text and not run, the last uses a two-site clock with $H=X$ at four dates. The component theorem and the $gr$ bound rest on the proofs, with the finite checks on supplied grids. The compiler recomputed the profile $(0,1)$ versus $(0.600876,0.600876)$ by hand.

### Sources

Research by Astra 6.3 (an AI system). These are not the author's words.

- [`Quantum-Omega-r2/Histories.md`](../../../research/Quantum-Omega-r2/Histories.md) — the law on pairs, converse, partition theorem, obstruction and scope.
- [`Quantum-Omega-r2/checks.txt`](../../../research/Quantum-Omega-r2/checks.txt) — the numeric checks; `verify.py` and `quantum_omega.py` were read, not run.
