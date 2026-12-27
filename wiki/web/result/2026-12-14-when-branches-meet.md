# When branches meet: mergers, the quantum eraser and what a graph node hides

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-when-branches-meet.html)

> Two orthogonal inputs sent through one isometry can interfere at a chosen output by at most min(c_v, sum of the other c_y), a lone shared successor cannot show phase dependence, and the interference an eraser can restore is the root fidelity of the markers left outside its reach.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Supports:** [The quantum turn and QFT pivot](../concept/quantum-turn.md)

**In brief (paraphrase).** Part V of research note 20 tests what it means for two branches to "merge", a question prompted by Wolfram's multiway graphs and the quantum eraser. In ordinary quantum mechanics two orthogonal states of a closed system cannot evolve into the same state under one unitary, so a node in a drawing is not a complete state. The part gives a sharp test for when two inputs can show interference at a common output, a formula for how much interference an eraser can restore, and the role of causal access. It says the physical thesis that every branch eventually merges does not follow.

**In the book (15 Dec 2026, compiler).** The eraser is in `manuscript (13_Records)` §A.2. The limit on how far two records can be made to agree is in `manuscript (13_Records)` §A.5.

### The question

Four situations look alike in a drawing. The same commuting events listed in two orders. A reversible reset that sends $|i\rangle|0\rangle$ to $|0\rangle|i\rangle$, so the register has one successor and the distinction moves to a second system. Different histories with the same future response, where $H(X)=H(Y)+H(X|Y)$ and a node count keeps only the first term. And two amplitudes feeding one outcome, which need the paired law of [coherent histories](2026-12-14-coherent-histories.md). The part analyses an interpretation of a single graph in ordinary quantum mechanics and assumes no general equivalence with Wolfram's theory.

### A sharp constraint on a quantum merge

Take orthogonal inputs $|0\rangle,|1\rangle$, a common isometry $V$, and exhaustive output nodes $P_y$ including loss. With $a_y=\|P_yV|0\rangle\|^2$, $b_y=\|P_yV|1\rangle\|^2$, $z_y=\langle0|V^\dagger P_yV|1\rangle$ and $c_y=\sqrt{a_yb_y}$, the output probability on $(|0\rangle+e^{i\phi}|1\rangle)/\sqrt2$ is $p_y(\phi)=\tfrac{a_y+b_y}2+\operatorname{Re}(e^{i\phi}z_y)$.

**Theorem (as stated).** The possible interference terms are exactly those with $|z_y|\le c_y$ and $\sum_yz_y=0$, for any internal dimension at each output, and for a chosen node $v$

$$\max|z_v|=\min\Big\{c_v,\ \sum_{y\ne v}c_y\Big\}.$$

The proof uses the positive $2\times2$ matrices with diagonal $a_y,b_y$ and off-diagonal $z_y$ summing to the identity, and an explicit isometry from their square roots. A **lone shared successor** therefore cannot show a phase-dependent probability, since every other node has $c_y=0$. If it has weight from both inputs, its two internal images must be orthogonal, and if the node is one-dimensional no such isometry exists. This is about one common output cut; later operations can open further outputs. On two balanced exits one can have $z_+=1/2$ and $z_-=-1/2$: at one phase all weight goes to the first exit, at the opposite phase to the second. With a surviving record, $z_\pm=0$ on the same visible graph with the same separate probabilities. A weighted graph of classical edges cannot tell these apart.

### The eraser

For a balanced signal with conditional marker states $|e_0\rangle,|e_1\rangle$, split between a part $A$ the eraser can operate on and a remainder $B$, the unsorted plus probability is $(1+\operatorname{Re}(e^{i\phi}\langle e_0|e_1\rangle))/2$, flat for orthogonal markers. Sorting by measuring the marker in the plus/minus basis gives conditional plus probabilities $(1\pm\cos\phi)/2$ with equal weights, so the unsorted pattern stays flat. Undoing, a second controlled flip before recombination, changes the physical evolution and restores the fringe. **Theorem (as stated):** with unrestricted operations on the indicated systems the best sorted visibility and the best controlled-recovery visibility are equal and both are

$$V^{\max}=\|C_A\|_1=\|\sqrt{\rho_B^0}\sqrt{\rho_B^1}\|_1,$$

the root fidelity of the markers outside the eraser's reach. For equal priors $D_B^2+(V^{\max})^2\le1$ with $D_B=\tfrac12\|\rho_B^0-\rho_B^1\|_1$, with equality for pure records in $B$.

**Worked numbers (compiler arithmetic from the stated bound).** If $B$ holds pure records of overlap 0.8, then $V^{\max}=0.8$, $D_B=0.6$ and $0.36+0.64=1$. The carried information of the two labelled preparations is $h_2(0.9)=0.469$ bits. For $n$ conditionally independent markers with unit access cost and every overlap $c$, addressing $k$ of them leaves visibility $c^{n-k}$. With $n=6$ and $c=0.5$, reaching visibility $0.1$ needs $6-\lfloor\log0.1/\log0.5\rfloor=6-3=3$ markers, which leaves $0.125$. If every marker is perfect, any nonzero visibility needs access to all $n$. For a fair binary source $n$ perfect copies still carry one bit jointly, while the cost of restoring interference has grown to $n$.

### Why the light cone matters, and observer relativity

Causality limits which markers can be reached. For a record leaving an event in an exactly outward null signal in flat spacetime, a recovery attempt starting a positive time later cannot overtake it, unless a prearranged reflector, collector, return channel or later mixing exists. The note calls this an idealised causal channel and not a claim about a finite-energy photon. For a classical question $X$ and registers $A,B$, the unresolved amount $U(X|A)=H(X)-\chi(X:A)$ obeys $U(X|A)-U(X|AB)=I(X:B|A)\ge0$, by strong subadditivity, with equality exactly when the joint state is recoverable from $XA$ by a channel on $A$. Take two independent fair bits $A,B$ and $X$ their parity: each alone leaves one unresolved bit and together they leave zero, with a product state and no entanglement. The note's conclusion is that the nested-information comparison of observers does not need entanglement.

### Interpretation

The note's reading is that a graph of Omega can merge nodes with the same remaining response while keeping the earlier history, its weight and, where amplitudes can interfere, their cross terms, and that merging is then a lossless simplification. **Interpretation (compiler):** this keeps scope narrow: it constrains when a merger picture can be literal, and says nothing about whether any rewrite system's nodes correspond to physical amplitudes. The parity example bears on the [observer principle](../claim/observer-principle.md): in a quantum setting the information left unresolved about a question never rises as registers are added, an identity once unresolved is defined as $H-\chi$. It does not prove the principle's bridge between two senses of breadth.

### What it bears on

- [The quantum turn](../concept/quantum-turn.md): the turn's statement that local undoing cannot erase records leaked elsewhere gets a formula and a cost model in this scope.
- [The observer principle](../claim/observer-principle.md): see the interpretation above.
- [Undoing a distinction](2026-12-14-undoing-a-distinction.md) (note 21): the root fidelity of the markers left outside reach is the same quantity; note 21 adds which groups of carriers can bring it to one, for pure records and arbitrary joint control on the controlled set, and the condition (one-way no-signalling) under which a merger survives a later cut.

### Limits

From the note. Proof of the two-input bound assumes orthogonal physical inputs with one common evolution, and a common descendant in a rewrite system need not obey it. For more inputs the exact test is one positive matrix per outcome with $\operatorname{rank}G_y\le\dim P_y$, and pairwise bounds alone do not replace joint positivity. The eraser results grant unrestricted control of the named systems, an upper bound. A labelled calibration experiment does not establish a pre-existing classical path. Even a demonstration of confluence in a rewrite model would leave the correspondence with physical records and amplitudes to be supplied.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound. The interference bound at a shared successor, eraser visibility equal to root fidelity and the cost formula are standard quantum-information style results and are well hedged. They have little bearing on the furnace question; the returning-pulse results ([note 17](2026-12-14-returning-pulse.md)) do not depend on them. The parity example gives the monotone inequality $U(X|A)\ge U(X|AB)$ only. It is not a proof of the observer principle's bridge between two senses of breadth.

### Waiting on the author

1. **What a merge is for Omega.** The note offers four readings of a merge. Which does the author intend by "branches meeting", if any?

### Check

`checks.txt` lists: 100 entangled marker pairs where fidelity, optimal sorting and controlled recovery agree; 181 phases where unsorted singles stay flat and coherent reversal restores the fringe; 65 marker budgets agreeing with exhaustive subset comparison; and 300 sharp two-input bounds attained with zero modulation at the lone common output. The strong-subadditivity identity, the light-cone example and the parity case rest on proof or direct computation. The script was read as text, not run.

### Sources

Research by Astra 6.3 (an AI system). These are not the author's words.

- [`Quantum-Omega-r2/Merging.md`](../../../research/Quantum-Omega-r2/Merging.md) — the merger bound, the eraser formulas, the cost model and the scope.
- [`Quantum-Omega-r2/checks.txt`](../../../research/Quantum-Omega-r2/checks.txt) — the numeric checks; `verify.py` was read, not run.
