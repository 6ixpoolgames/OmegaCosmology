# V. When branches meet

*Quantum Omega · research note 20 · [The present frame](Frame.md) · [Main argument](Quantum_Omega.md)*

**Two paths in a graph can reach the same node. Two orthogonal states of a closed quantum system cannot evolve into the same state under the same unitary.** The distinction between a node and a complete state determines what a merger means for Omega.

## 1. What has merged?

Wolfram's [multiway construction](https://bulletins.wolframphysics.org/2021/02/multiway-turing-machines/) identifies recurring states and retains multiple paths to them. He explicitly discusses how the chosen equivalence of states changes the mergers. His [account of quantum mechanics](https://www.wolframphysics.org/technical-introduction/potential-relation-to-physics/basic-concepts-of-quantum-mechanics/) also distinguishes merging in the model from an observer's inability to tell states apart. The analysis here tests a proposed interpretation of an individual graph in ordinary quantum mechanics. It assumes no general equivalence of the two theories.

At least four situations have the same appearance in a drawing.

1. **The same events were listed in two orders.** Swapping commuting spacelike events gives the same physical process. Treating their two orderings as two futures would count a choice of description.
2. **A local register has reset.** A reversible operation can send $|i\rangle|0\rangle$ to $|0\rangle|i\rangle$. The register has one successor. The distinction remains in the second system.
3. **Different histories have the same future response.** A single node may suffice for predicting the next step under specified tests. If the histories were already classical, their previous probabilities and earlier distinctions still enter the joint count. For a current node $Y$ determined by history $X$, $H(X)=H(Y)+H(X|Y)$. The last term is exactly what counting nodes alone discards.
4. **Two amplitudes feed one outcome.** A relative phase can affect the outcome if no remaining record prevents interference. The two incoming terms then require the paired law of [Part II](Histories.md). Assigning them classical probabilities in advance may change the prediction.

## 2. A sharp constraint on a proposed quantum merge

Take two orthogonal inputs $|0\rangle,|1\rangle$ at one cut and a common isometric evolution $V$ to another. Let $P_y$ be the mutually exclusive, exhaustive output nodes at the declared resolution. Include loss and failure. Write

$$
a_y=\|P_yV|0\rangle\|^2,\quad b_y=\|P_yV|1\rangle\|^2,\quad
z_y=\langle 0|V^\dagger P_y V|1\rangle .
$$

On input $(|0\rangle+e^{i\phi}|1\rangle)/\sqrt2$ the output probability is

$$
p_y(\phi)=\frac{a_y+b_y}{2}+\operatorname{Re}(e^{i\phi}z_y).
$$

The graph and the separate transition probabilities supply the first term. They need not determine the second.

**Theorem.** Put $c_y=\sqrt{a_y b_y}$. Allow any internal dimension at each output. The entire set of possible interference terms is given by

$$
|z_y|\le c_y,\qquad \sum_y z_y=0 .
$$

In particular, for any one selected node $v$ the largest possible amplitude of its probability oscillation is

$$
\boxed{\max |z_v|=\min\left\{c_v,\ \sum_{y\ne v}c_y\right\}.}
$$

**Proof.** The two-by-two matrices with diagonal $a_y,b_y$ and upper off-diagonal $z_y$ are positive by construction. They sum to the identity. Conversely, given these conditions, call the matrices $G_y$. The map $|\psi\rangle\mapsto\bigoplus_y\sqrt{G_y}|\psi\rangle$ is an isometry realising them. The triangle inequality gives the displayed upper bound. Attain it by taking $z_v$ real and positive and distributing its negative across the other nodes within their capacities. $\square$

**A single shared successor cannot exhibit phase-dependent probability.** Every other node has $c_y=0$, so the shared term must vanish too. If that successor has positive weight from both inputs, its two internal images must be orthogonal. If the node is one-dimensional such a graph has no isometric realisation with these inputs and outputs. The result is about one common output cut. A later operation can open additional outputs.

For two balanced exits one can instead have $z_+=1/2,\ z_-=-1/2$. At one phase all weight goes to the first exit. At the opposite phase all weight goes to the second. A surviving record can also give $z_+=z_-=0$ on exactly the same visible graph with the same separate transition probabilities. A weighted graph of classical edges alone cannot distinguish these cases.

For more inputs the exact test is one positive matrix $G_y$ per outcome, with the specified diagonal and $\sum_yG_y=I$. Output dimensions impose $\operatorname{rank}G_y\le\dim P_y$. Individual pairwise bounds alone cannot replace joint positivity. A common descendant in a rewrite system need not obey this model unless the proposed inputs are orthogonal physical states with one common evolution.

## 3. The quantum eraser locates the missing distinction

Take a balanced signal with paths 0 and 1. Write its two conditional marker states as $|e_0\rangle,|e_1\rangle$ on the part $A$ available to a proposed eraser and the remainder $B$ outside that operation. Include any purification with the remainder when necessary. Before recombination the state is

$$
\frac{|0\rangle|e_0\rangle+e^{i\phi}|1\rangle|e_1\rangle}{\sqrt2}.
$$

The unsorted plus probability is $(1+\operatorname{Re}(e^{i\phi}\langle e_0|e_1\rangle))/2$. Orthogonal markers give one half at every phase. A later operation on the markers alone, with every outcome retained in the total, cannot change the signal marginal.

**Sorting.** For markers $|0\rangle,|1\rangle$ on $A$ and identical states on $B$, measure the marker in the plus/minus basis. The two conditional plus probabilities are $(1+\cos\phi)/2$ and $(1-\cos\phi)/2$. The outcomes have equal weights. The unsorted pattern remains flat. Seeing either conditional pattern requires joining the records. This is compatible with the spacelike arrangements in [Ma and colleagues](https://arxiv.org/abs/1206.6578).

**Undoing.** If a controlled flip created the marker, a second controlled flip on path and marker before recombination restores one common marker state. The unsorted signal can now show a full fringe. This operation changes the physical evolution of the signal. Sorting the old data cannot do that. Throwing away a readable file also fails when another system retains the distinction.

### How much coherence can be recovered?

Put $C_A=\operatorname{tr}_B |e_1\rangle\langle e_0|$ and $\rho_B^i=\operatorname{tr}_A|e_i\rangle\langle e_i|$. With unrestricted operations on the indicated systems,

$$
\boxed{V_{\rm sorted}^{\max}=V_{\rm controlled}^{\max}
=\|C_A\|_1
=\|\sqrt{\rho_B^0}\sqrt{\rho_B^1}\|_1.}
$$

The first quantity is the probability-weighted average fringe visibility after sorting. The second is the maximum unsorted visibility after a unitary on $A$ controlled by the signal path before recombination. The last quantity is root fidelity, with no square. See [Miatto and colleagues on partial access](https://arxiv.org/pdf/1502.07030#page=2) and [Watrous on fidelity](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

**Proof.** For marker effects $E_j$ summing to identity, the probability of $j$ times its conditional visibility is $|\operatorname{tr}(E_j C_A)|$. Sum and choose phases to align the terms. Every phased sum of the effects is a contraction, since it is the compression of a diagonal unitary by the isometry with components $\sqrt{E_j}$. The sum is at most $\|C_A\|_1$. A unitary attaining trace-norm duality has a spectral measurement attaining equality. The same unitary on one arm gives the optimum for coherent control. Maximising the overlap over that unitary is the purification characterisation of fidelity. $\square$

For equal prior path preparations let $D_B=\tfrac12\|\rho_B^0-\rho_B^1\|_1$. Then

$$
D_B^2+(V^{\max})^2\le1.
$$

To see this choose purifications with the maximal overlap. Their trace distance is $\sqrt{1-(V^{\max})^2}$ and discarding a system cannot increase it. For pure records in $B$ equality holds, and the carried information of the two labelled test preparations is $h_2((1+V^{\max})/2)$ bits. This links the resolution in [Part I](Quantum_Omega.md) to [which-path complementarity](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154). A labelled calibration experiment does not establish a pre-existing classical path in the coherent experiment.

**One perfect copy outside the operation forces zero visibility.** For independent conditional pure records left outside, their overlap moduli multiply. Many weak traces can have the same practical effect. A joint record can also be perfect while each local part is individually uninformative. The relevant question is what the entire excluded system can distinguish.

### What does a merger cost?

Suppose a binary alternative imprints $n$ conditionally independent markers, with single-marker overlap moduli $c_j$. Give access to a set $A$ at cost $\sum_{j\in A}b_j$ and allow full coherent control there. The sharp visibility remaining available at budget $B$ is

$$
V(B)=\max_{A:\,\sum_{j\in A}b_j\le B}\ \prod_{j\notin A}c_j .
$$

This follows by applying the formula to each allowed set. With unit costs, address the markers with the smallest overlaps first. If every overlap is $c\in(0,1)$, addressing $k$ of them gives $c^{n-k}$. To reach visibility $\nu\in(0,1]$ requires at least $\max\{0,n-\lfloor\log\nu/\log c\rfloor\}$ markers. If every marker is perfect, full access to all $n$ is necessary for any nonzero visibility in this model.

For a fair binary source, $n$ perfect copies still carry one bit jointly. The cost of restoring interference has grown to $n$ units. The extra copies change how hard it is to reverse the distinction without creating extra independent answers. Actual access costs can be shared, and causal separation can make some subsets unavailable at any price. Those differences belong in the admissible operations.

## 4. Why the light cone matters

Fix the operation's origin and deadline. Causality limits which markers can be reached and jointly processed. Conservation, noise and the budget can restrict that set further. Giving the eraser full control of the accessible part gives an upper bound. An inaccessible system must remain outside the relevant interaction throughout the experiment for the bound to apply in this form.

For example let a record leave event $o$ in an exactly outward null signal in flat spacetime. A recovery attempt beginning at the same location a positive time later cannot overtake it. In units with $c=1$, at time $t$ the record has radius $t$ and the later influence can reach at most $t-\delta$. If no prearranged reflector, prepositioned collector, other return channel or later mixing brings the information back, that record is unavailable to this attempt. A perfect escaped marker then forbids local recoherence for every such later operation.

This is conditional on the propagation and control model. A wave packet with tails, a prearranged eraser, a boundary that reflects radiation or a larger comparison including the outgoing system changes the question. Global unitarity and local practical irreversibility can coexist. The fixed-speed example is an idealised causal channel, not a claim that a finite-energy photon has exact point support on a null ray.

## 5. Does observer relativity require entanglement?

For a classical question $X$ and quantum registers $A,B$ let the unresolved amount be $U(X|A)=H(X)-\chi(X:A)$. Then

$$
\boxed{U(X|A)-U(X|AB)=I(X:B|A)\ge0.}
$$

This is [strong subadditivity](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=32). Equality has a sharp meaning. In finite dimensions the joint state can then be recovered from $XA$ by a channel acting on $A$ alone, with no additional input from $X$. See [Hayden, Jozsa, Petz and Winter](https://arxiv.org/abs/quant-ph/0304007). Implementing that channel can carry its own physical cost.

Take two independent fair classical bits $A,B$ and let $X$ be their parity. Each bit alone leaves one unresolved bit. Together they leave zero. The two registers are in a product state and every relevant density matrix is diagonal. No entanglement is required. If the registers cannot exchange signals or meet, each has its own restricted access. Their relation still belongs to the full field.

The condition is that we compare the same question on the same process with nested information. Changing the interaction to ask a different incompatible question falls outside that comparison. Joint access, physical influence and entanglement play distinct roles.

## 6. Consequence for Omega

An update order, a distinguishable earlier history, a current state and an accessible future response can each have a different equivalence relation. A useful graph of Omega may merge nodes with the same remaining response while retaining the earlier history and its weight. When amplitudes can interfere it must also retain their cross terms. Once those conditions are met, merging can be a lossless simplification of the representation.

The unrestricted physical thesis that every branch eventually merges does not follow. Even a demonstration of confluence in a rewrite model would leave the correspondence between its nodes, physical records and quantum amplitudes to be supplied.

[Main argument](Quantum_Omega.md) · [Numerical checks](checks.txt)
