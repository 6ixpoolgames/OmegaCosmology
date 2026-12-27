# IV. The present frame on an Everettian block

*Quantum Omega · research note 20 · [Part I](Quantum_Omega.md) · [Part II](Histories.md) · [Part III](Autonomous.md)*

**A present frame fixes which distinctions have already been paid for.** If an earlier event settled a question, carrying its answer into tomorrow need not make tomorrow any broader. A description that starts tomorrow without the earlier record can mistake a perfect copy for a fresh bit.

The October formulation of Omega used *frame* for an admissible present section together with its physical state. It allowed valuers on that section, including none. Keep that meaning. A spacelike hypersurface supplies the location of the accounting boundary. Its state supplies the physical relations across it. An observer is a restricted record within that description.

On the proposed block–Everett interpretation, one complete unitary structure contains the events, the records they leave and the situated perspectives that inherit them. The present indexes a continuation of that structure. Moving the mathematical cut adds no new substance to the block. The formalism below also works without adopting Everett. It assumes Born weights and supplies no proof of phenomenal habitation or a uniquely experienced present. For background see the [overview of Everettian quantum mechanics](https://plato.stanford.edu/entries/qm-everett/).

## 1. What crosses the surface?

Use a finite directed acyclic network of physical interactions. Each wire carries a system. A complete cut $\Sigma$ separates a causally closed past from its complement. Whenever the past contains a vertex it contains that vertex's predecessors. The systems on the crossing wires jointly carry $\rho_\Sigma$, including correlations. Add idle wires for systems already at the boundary. A lattice cut is a finite analogue of a Cauchy surface.

There are two different tasks.

* To predict all downstream experiments, transport the full state on the crossing wires, along with the available interactions and resources.
* To compare histories whose common root precedes $\Sigma$, also retain how those earlier histories reach the cut. For class operators $C_h$ from that root use the operator-valued array

$$
R_\Sigma(h,k)=C_h\rho_{\rm root} C_k^\dagger .
$$

Summing both indices recovers the undisturbed state. Taking the trace of each block recovers the paired law of [Part II](Histories.md). Neither operation by itself generally retains all correlations between the earlier labels and later tests.

At a new event with unitary $U$ and declared local alternatives $P_x$, transport by

$$
R_{\Sigma'}(hx,ky)=P_x U R_\Sigma(h,k) U^\dagger P_y .
$$

For downstream class operators $L_u,L_v$, the complete paired entry is

$$
D(hu,kv)=\operatorname{tr}\!\left(L_u R_\Sigma(h,k)L_v^\dagger\right).
$$

This is an identity obtained by cutting the product of operators in two. A single normalised branch state would omit the weight of its branch. A diagonal mixture can omit interference as well. The array is bookkeeping for the common comparison. No apparatus is assumed to possess a copy of the universe.

If a physical perspective is represented by one readable projector $P$, its weight is $p=\operatorname{tr}(P\rho_\Sigma)$ and its conditional state is $P\rho_\Sigma P/p$ for $p>0$. That state answers a question conditional on the record. It cannot supply its own original weight. The full frame retains the other records and any surviving coherence.

## 2. Independence of the path between cuts

Assume that spacelike separated vertices act on disjoint factors or that their full local operations, including any readout couplings, commute in the required causal order. Keep all event locations, boundaries and tests fixed.

**Proposition.** The transported array, the complete paired law and the probabilities of all terminal records are independent of the order in which the surface passes spacelike vertices.

**Proof.** Any two orders respecting a finite partial order differ by adjacent swaps of incomparable vertices. To see this, move the first event of the desired order to the front. Every event it passes is incomparable with it. Repeat on the remainder. Each swap leaves the products on both sides of $R$ unchanged after identifying the same event labels. Composition gives the claim. $\square$

In particular the test of distinguishability in Part I is invariant under this change of description if the same physical protocols and budgets are transported. The components in Part II agree if the same family of space-time refinements is used. Moving a cut through a different set of actual events can change its state and accessible questions. The proposition concerns different ways of accounting for the **same region**.

This is a network proof. A relativistic field theory needs a causal assignment of local observables and interactions. For example [Fewster and Verch](https://arxiv.org/abs/1810.06512) establish order independence for causally disjoint probe couplings under causal factorisation. A formally available projector on an extended region need not be a physically implementable instantaneous measurement. The finite tensor factors and full occupation tests used here require justification in any continuum application.

## 3. The price of beginning the comparison too late

Let $Z$ be an existing classical record on the common side of a choice. It may be outside the choice's causal future. Its marginal law is identical under options A and B, yet the correlation of $Z$ with a later record $Y$ can differ. At the common root,

$$
\Delta=H_A(Z,Y)-H_B(Z,Y)=H_A(Y|Z)-H_B(Y|Z).
$$

Dropping $Z$ changes the difference by $I_A(Y:Z)-I_B(Y:Z)$. Consequently a common spectator cancels from the marginal term while still entering the verdict. A local intervention can affect such a correlation without signalling to the spectator.

### A sharp error bound from quantum resolution

Suppose the retained description has a quantum memory $M$ of the earlier record, in state $\rho_z$ given $z$. For each option require that given $Z=z$ the record $Y$ and this memory are independent. In particular the compression is for the accounting and does not change the machine being compared. The joint state has the form

$$
\sum_{z,y}p_z p(y|z)|z,y\rangle\langle z,y|\otimes\rho_z .
$$

Measure the remaining information in $Y$ relative to $M$ by $S(Y|M)=H(Y)-\chi(Y:M)$. Here $\chi(Y:M)$ uses the conditional states of $M$ given $Y$. On a classical memory this is ordinary conditional entropy. On a quantum memory it uses the carried-information premise of Part I. An actual restricted reader can have less access.

Let $\Delta_M=S_A(Y|M)-S_B(Y|M)$ and define the unresolved part of the earlier record by

$$
R=H(Z)-\chi(Z:M)=S(Z|M).
$$

**Theorem.** At this resolution the error in the comparison obeys

$$
\boxed{|\Delta_M-\Delta|\le R,\qquad
2^{-R}\le \frac{2^{\Delta_M}}{2^\Delta}\le 2^R .}
$$

**Proof.** For either option the change is

$$
S(Y|M)-H(Y|Z)=I(Y:Z|M)=S(Z|M)-S(Z|YM).
$$

The first equality uses conditional independence. The middle quantity is nonnegative by [strong subadditivity](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=32). Since $Z$ is classical, its conditional entropy given $YM$ is nonnegative. This also follows by adjoining a perfect copy of $Z$ and using strong subadditivity again. Each change lies in $[0,R]$. Their difference therefore lies in $[-R,R]$. $\square$

The bound is attained if one continuation copies $Z$ and the other produces a constant, when these are permitted. For a given pair the exact error is the difference between the two conditional mutual informations. They can cancel. A verdict with $|\Delta_M|>R$ is certified. Exact agreement **for every possible continuation**, including a copy and a constant, holds precisely when the memory resolves all of $Z$.

This is a quantitative version of the proposal to adjudicate from above the branching. A later frame is sufficient if it carries the relations needed to recover the comparison. The theorem can certify a sign even with an incomplete frame. It does not apply to a coherent prefix with no valid joint probabilities, or to a memory whose manipulation changes the subsequent dynamics. Use the operator array in those cases.

## 4. A reversal with two three-state systems

Prepare a pair of particles in three modes each, in the state

$$
\sqrt{0.45}|1,1\rangle+\sqrt{0.45}|2,2\rangle+\sqrt{0.10}|3,3\rangle .
$$

The left station retains its mode $Z$. The right station applies one balanced two-mode mixing gate and retains its output mode $Y$. Option A mixes modes 1 and 3. Option B mixes 1 and 2. Unused modes pass unchanged. Both operations can be made with equal resources in symmetric hardware. The station records are preserved through the comparison. Take the same record resolution on both sides.

| Quantity in bits | A | B | A minus B |
|---|---:|---:|---:|
| Output $H(Y)$ | 1.542774 | 1.368996 | +0.173779 |
| Fresh answer $H(Y|Z)$ | 0.550000 | 0.900000 | −0.350000 |
| Whole record $H(Z,Y)$ | 1.918996 | 2.268996 | −0.350000 |

A produces the more uniform output. B delivers a fair new bit on 90% of the incoming weight. A delivers one on 55%. The two spacelike operations commute. Changing their order never reverses the verdict. Discarding the earlier relation does.

For a continuously adjustable resolution use memory states $|m_z\rangle=\sqrt c\,|e\rangle+\sqrt{1-c}\,|z\rangle$ with four orthogonal basis vectors $e,1,2,3$. Distinct states have overlap $c$. For a two-state mixture with weights $p,1-p$ let

$$
f(p,c)=h_2\!\left(\frac{1-\sqrt{1-4p(1-p)(1-c^2)}}{2}\right).
$$

The memory's marginal entropy cancels, so the difference using the compressed record is

$$
\Delta_M=H_A(Y)-H_B(Y)+0.55 f(9/11,c)-0.90 f(1/2,c).
$$

It crosses zero near $c=0.881096$. At $c=0.8$ the verdict still favours B. At $c=0.9$ it favours A. The physical process being assessed has stayed fixed. What changed is how much of its earlier distinction survives in the description.

## 5. The asymptote also needs a frame

There is no general reason for two sequences of *different* late surfaces to deliver the same order. Consider two stations leaving a common event at speeds $+v$ and $-v$. In A only the right station generates fresh records, at one bit per unit of its own proper time. In B only the left does so. Assume symmetric continuing supplies. On cuts $t'=T$ in an inertial coordinate system moving at $u$, the two elapsed proper times are

$$
\tau_\pm=\frac{T}{\gamma_u\gamma_v(1\mp uv/c_{\rm light}^2)} .
$$

This follows from the [Lorentz transformation](https://ocw.mit.edu/courses/8-033-introduction-to-relativity-and-spacetime-physics-fall-2024/mit8_033_f24_lec_full.pdf#page=24). The difference grows without bound in opposite directions for opposite boosts. In the symmetric slicing it is zero. Each comparison includes different lengths of the two worldlines. The example assumes a continuing source and makes no claim about sustaining such rates with a fixed finite supply.

There are two defensible questions. For an agreed physical endpoint use the same spacetime region for both options. For an unrestricted asymptotic claim, order admissible cuts by inclusion of their pasts in a directed comparison family. Require that for every finite deficit $K$ there be a cut $\Sigma_0$ such that

$$
\Delta(\Sigma)>K\quad\text{for every admissible }\Sigma\succeq\Sigma_0 .
$$

This is the extension of rate beating offset to a family of cuts. It implies the result on every increasing cofinal slicing. The stations fail it. The limit of Part III could similarly be required over all sufficiently late cuts after transporting questions to a common root. Part III proves its result in the time of the stated lattice Hamiltonian only.

**The encompassing standpoint can be specified by compatibility across frames.** It need not be a distinguished hypersurface. At a fixed root, keep the coherent continuation data and the rules for transporting them through the block. Invariant comparisons survive legitimate changes of description. A comparison that depends on a deleted correlation or on how much of each future has been included must declare that dependence. This interpretation formalises one use of the ultimate frame. It leaves the existence of an ultimate scalar ordering open.

## 6. Can causality supply an expanding present?

An intervention at $o$ has a future region $J^+(o)$, bounded in flat spacetime by its outgoing light cone. The causal order therefore gives an invariant answer to **where a consequence could reach**. Whether the actual couplings carry any distinction there is a second question. A null boundary has causally connected points along each generator. A spacelike present section has no such links between its points. The two surfaces have different jobs.

In flat spacetime one can set $o$ at the origin. The future light front is $r=ct$. A choice of elapsed coordinate time $t=T$ cuts it at radius $cT$. A moving inertial system cuts the same cone differently. If the physical question concerns what could be influenced at $o$ and reported by a later event $p$, the causal diamond $J^+(o)\cap J^-(p)$ needs no simultaneity convention. In their common rest coordinates the events are separated by proper time $T$ and the diamond's widest sphere has radius $cT/2$. A return requirement would exclude consequences outside the diamond. Whole-field accounting cannot impose it silently.

**The common cause gives us another option.** Inside the future cone of $o$ the surfaces

$$
c^2t^2-r^2=c^2\tau^2,\qquad t>0
$$

meet every inertial worldline from $o$ at the same elapsed proper time $\tau$. No rest velocity has been selected. Put $t=\tau\cosh\eta$ and $r=c\tau\sinh\eta$. The induced metric is $(c\tau)^2(d\eta^2+\sinh^2\eta\,d\Omega^2)$. At fixed rapidity extent lengths grow as $\tau$ and volumes as $\tau^3$, even though spacetime is flat. This is the [Milne slicing](https://www.math.ist.utl.pt/~jnatar/RM-15/math_rel.pdf#page=30). The two stations in §5 tie on these surfaces. The root and elapsed proper time specify the comparison.

These sections cover the timelike interior. They miss the light front itself and the rest of the universe. A record escaping on a null generator requires separate accounting. In curved spacetime equal proper time from a point need not produce a smooth global foliation. Light cones alone also leave scale undetermined. Multiplying the metric by a positive position-dependent factor preserves every local light cone while changing proper durations and volumes. See [Surya on causal order and volume](https://arxiv.org/abs/1903.11544).

Expanding geometry need not generate distinguishable alternatives. On the ring in Part I, if the same $N$ comoving modes are kept as $L$ increases, the momentum width is $2\pi\hbar(N-1)/L$. The grid spacing grows in proportion to $L$ and its number of independent answers stays $N$. Holding physical momentum width fixed instead permits a growing mode count. Whether that capacity is populated and brought into consequential relations is the access question.

[Quantum Omega](Quantum_Omega.md) · [Part V · When branches meet](Merging.md) · [Worked checks](checks.txt)
