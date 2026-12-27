# Which records can be selected without choosing an observer?

*Study 23 · [Programme](../Withdrawal-r1/Programme.md) · [Histories through several cuts](Histories.md) · [Order and receiving capacity](Order.md) · [Checks](checks.txt)*

**Compare the physical reach of an answer with the reach of the interference between its alternatives. If every place that can detect the interference can also recover the answer, and some place can recover the answer alone, all questions passing this test at a common source cut admit one joint partition.** The comparison uses no prior over observers, threshold number of copies or preferred slicing. The test is a proposed sufficient criterion. Quantum mechanics does not require all consequential distinctions to pass it.

## 1. Three objects to keep apart

The [block model](../Block-Orders-r1/Block.md) contains a state, physical systems, interactions, causal order and restrictions on what can influence what. The [present frame](../Quantum-Omega-r2/Frame.md) is a cut with its state. A receiving system is part of the block. It may be an isolated atom, a region able to combine incoming signals, or a later apparatus with a specified operating budget. Awareness and valuation are not assumed.

Take a finite-dimensional input space $H$ at a fixed source cut. Use the physically admissible input sector, including alternatives the interaction can transmit. For every receiving opportunity $r$ in a common family $\mathcal R$, let $\mathcal E_r$ be the set of input effects induced by the actual process and the allowed readouts there. In the channel model these are $\Phi_r^*(E)$ for output tests $0\le E\le I$. An effect gives an input state's yes probability by taking its expectation. Specify the horizon, permitted collection of systems, and operations. A receiver with no causal connection can yield only effects proportional to the identity when its incoming state is independent of the input.

Testing the same channel across the admissible sector matters. An observed agreement on one prepared state can have several incompatible explanations. The actual density operator supplies the weights after a question has been identified. If the admissible input is reduced to one ray, the only sharp input questions are constant.

A directed graph alone is insufficient. On the same graph of one incoming qubit and two outgoing wires, an isometry can transport the qubit intact while the other wire is blank. It can also encode $|b\rangle\mapsto|b,b\rangle$, or perform this encoding in another basis. The local records differ. A stronger obstruction is symmetry. A preferred nontrivial partition selected from an unmarked qubit wire and invariant under every rotation of input basis cannot exist. A continuous rotation cannot permute a finite list nontrivially, and the only projectors fixed by every unitary are zero and identity.

## 2. Two sets determined by a physical channel

For a binary sharp question, represented by an input projector $P$, define

$$
R(P)=\{r:P\in\mathcal E_r\},\qquad
I(P)=\{r:\exists F\in\mathcal E_r,\ [P,F]\ne0\}.
$$

$R$ is the set of places that can recover the answer exactly. $I$ is the set where some experiment is sensitive to coherence between the two answers. Indeed a test with an off-diagonal block has an expectation varying under a relative phase change on some input superposition. Conversely a block-diagonal test is insensitive to all such changes. This is a capacity of the channel over the domain, not a claim that the actual input has coherence, or that a phase has already been measured.

Propose the criterion

$$
\boxed{I(P)\subsetneq R(P).}
$$

There is an equivalent way to motivate it for a finite receiver catalogue. Give every receiver positive weight, summing to one. Require that the reach of an answer strictly outweigh the reach of interference for **every** such weighting. If any receiver lies in $I$ alone, a weighting concentrating there defeats the requirement. If the sets coincide there is no advantage. Strict containment suffices for every weighting. The choice to compare reach in this direction is a physical proposal about records. It does not follow merely from refusing to privilege an observer.

For a nested family of increasing budgets or deadlines with attained first thresholds, the condition is that the answer can be read before interference can be detected. The set version also works for incomparable spacelike locations. Duplicating a receiver in the catalogue leaves the inclusion unchanged.

## 3. The compatibility theorem

**Theorem.** All projectors passing the strict containment test on the same $H$ and the same $\mathcal R$ commute.

**Proof.** Suppose $P$ and $Q$ do not commute. Any receiver able to recover $P$ has an effect $P$ sensitive to the relative phase of $Q$. Thus $R(P)\subseteq I(Q)$. The reverse argument gives $R(Q)\subseteq I(P)$. If both pass, then

$$
R(P)\subseteq I(Q)\subsetneq R(Q)\subseteq I(P)\subsetneq R(P),
$$

a contradiction. $\square$

There is a stronger conclusion about *every* incompatible rival. If $P$ passes and $[P,Q]\ne0$, then

$$
R(Q)\subseteq I(P)\subsetneq R(P)\subseteq I(Q).
$$

For the rival, interference strictly outranges the answer. No positive weighting of a finite receiver catalogue can reverse this comparison. There can still be compatible questions that fail both directions.

Finite dimensionality gives one joint decomposition into nonzero simultaneous eigenspaces. This is the unique coarsest sharp partition sufficient to answer all passing questions, up to names. One can construct it by splitting a cell whenever a passing question separates it. There are at most $\dim H$ nonzero cells. The Born weight of joint cell $C$ is $\operatorname{tr}(\rho C)$. Null cells may be omitted after constructing the partition.

The full tuple need not pass the test itself. No one station need be able to read it. It describes how all those answers fit together. Two physically different observers that reconstruct the same projector implement the same question on the sector. They can still possess different side information or condition on different branches. Only jointly compatible, actually made records justify a claim of agreement between individual outcomes.

The construction is invariant under permutations of the receivers and covariant under a common change of basis carrying the physical channels with it. Commuting spacelike operations giving the same channels give the same result under reordering. This does not identify two regions that have received different physical signals.

### Imperfect records

Use $R_\epsilon(P)$ for the regions with an effect within operator norm $\epsilon$ of $P$, and $I_\delta(P)$ for those with a test having commutator norm greater than $\delta$. The same strict containment for both questions implies

$$
\|[P,Q]\|\le\epsilon+\delta .
$$

For Hermitian $X$, $\|[Q,X]\|=\|QX(I-Q)\|\le\|X\|$. Consequently if the bound failed, every approximate reader of either question could witness interference of the other, giving the same contradiction. This bounds pairwise incompatibility. It does not produce an exact joint partition for many imperfect questions or specify the thresholds.

## 4. What two complementary regions tell us

For an isometric evolution $V:H\to H_A\otimes H_B$ and unrestricted effects on each side,

$$
A\in R(P)\quad\Longleftrightarrow\quad B\notin I(P).
$$

If $V^\dagger E_A V=P$, positivity on the zero and one eigenspaces gives $E_A V=VP$. Commuting $E_A$ through any $B$ test proves necessity. Conversely, vanishing cross terms for every $B$ effect imply that the partial vectors on $A$ obtained by contracting $VP H$ against vectors on $B$ are orthogonal to the partial vectors from $V(I-P)H$. This uses the fact that effects linearly span all operators. Projection onto the first span reconstructs $P$ on $A$. This is the sharp-question case of [operator algebra quantum error correction](https://arxiv.org/abs/0705.1574).

When all complementary subsets are included, the new test therefore means exactly that **every division leaves at least one side able to recover the answer, and some division leaves both sides able**. This is stronger than finding two redundant witnesses. It disallows a cut that hides the answer entirely in correlations across the two sides. Complementarity need not apply to a receiver with limited gates, time or incomplete control of one side.

In the two-wire copying channel $|b\rangle\mapsto|b,b\rangle$, either output reads the copied bit, and a joint test can see phase. On the full family of subsets precisely that basis survives, up to relabelling. For an idle qubit carried intact on just one wire, read and interference reach coincide for every nonconstant sharp question. No nontrivial record passes, though the qubit retains the ability to affect its future. A qubit in transit is a poor candidate for a permanent classical fact. It is still part of Quantum Omega.

This extends [the fixed-pair calculation](../Shared-Records-r1/Shared_records.md). Relevant neighbours include [Riedel on redundant records](https://arxiv.org/abs/1608.05377), [Ormrod and Barrett on relational events from quantum causal structure](https://arxiv.org/abs/2401.18005), and [Girard, Cheng and Cao on local recoverability](https://arxiv.org/abs/2606.06588). The strict set comparison and its applications here are a proposed synthesis. No priority claim is made.

## 5. Which observer dependence remains?

- The physical net of possible effects is the same object for every investigator using the same source, dynamics, boundary and allowed tests. Relabelling observers does nothing.
- A receiver sees only a restriction of that net. With unrestricted local readouts, the functions of the joint cell it can recover form a coarsening of that cell partition. Different receivers may see incomparable coarsenings. With limited operations even combining two locally available answers can carry a cost.
- Enlarging the *catalogue* can add a reader or uncover an interference test with no accompanying readout. The selected family need not be monotone under this change. At a fixed catalogue a receiver given more actual access can retain the old tests.
- A compatible single-cut partition need not give consistent histories. [The six-wire example](Histories.md) separates the questions. [The capacity calculation](Order.md) then explains what the receiving geometry can say about the order.
