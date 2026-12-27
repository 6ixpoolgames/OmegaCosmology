# What does it cost to keep a rival from returning?

*Omega Cosmology · research note 34 · 14 December 2026 · Book I §§11, 12 and 14.4*

**A local source of correction can earn exactly zero extra bits for doing its job and still cost a singleton a positive rate to suppress.** The expense arises when ordinary physical variation keeps restoring the conditions under which the source can act. One permanent disconnection can remove the expense.

[Note 33](../Return-and-Excision-r1/Return_and_excision.md) gave a working station a higher rate and asked what its disappearance cost. Here every station has the same raw capacity. The only change is what a physical signal can do. [Note 35](../Quantum-Singleton-r1/Quantum_singleton.md) lets the controller use destructive interference.

## 1. A bound against all policies in one hand

Fix the present, the contact rules, available controls, physical records and deadline. Let $W_T$ be a common set of $M_T$ complete record words up to deterministic bookkeeping. Suppose one available programme produces the uniform law $Q$ on these words. This is a physical preparation. There is no lottery over programmes.

Suppose every policy which keeps local correction impossible must remain inside $S_T\subseteq W_T$. Write $q_T=Q(S_T)$. For $q_T>0$,

$$
H_Q-\sup_{P:P(S_T)=1}H_P\ \ge\ -\log_2 q_T.
$$

The largest possible entropy on the allowed words is $\log_2|S_T|$. Equality requires a feasible uniform preparation there. A correlated controller faces the same bound. If no word works, exact suppression is infeasible.

If the available comparison falls $a_T$ bits short of $\log_2 M_T$, and the suppressor has up to $b_T$ further conditional bits from other channels, subtract $a_T+b_T$ from the guarantee. This includes any spare use of the hardware, controller history, environmental distinctions and heat. A fixed charge competes with the accumulated difference at the actual deadline. In the notation of the book a gap of $g$ bits gives a lushness ratio of $2^g$.

A sufficient condition for a positive gross rate is a conditional probability at least $\eta>0$ of restoring local control in each of at least $\nu T$ encounters, given every still-suppressed past **under the comparison programme**. The chain rule gives $q_T\le(1-\eta)^{\nu T}$. Independence is unnecessary. A suppressor may drive the restoration probability all the way to zero. The bound concerns how much variation can coexist with that achievement.

The same reasoning works for a physically attained maximum entropy law $Q(w)\propto 2^{-\beta E(w)}$ at a mean cost bound, with $\beta\ge0$. For $\mathbb E_P E\le\mathbb E_Q E$,

$$
H_Q-H_P=D(P\Vert Q)+\beta(\mathbb E_Q E-\mathbb E_P E)
\ge D(P\Vert Q)\ge-\log_2 q_T .
$$

The last step follows by conditioning $Q$ on $S_T$. For an arbitrary reference law a rare event can contain many high-entropy histories. Rarity alone supplies no such comparison.

The counting method is the familiar one for [constrained sequences](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). The physical question is whether continued excision imposes such a constraint.

## 2. A reversible latch that can be left alone

A controller carries a single veto $V$ along a line. Initially it is closed, $V=1$. At the entrance to each module a two-mode carrier $B$ flips the latch on one rail and leaves it alone on the other,

$$
V_j=V_{j-1}\oplus B_j.
$$

The latch persists indefinitely in the absence of the flipping interaction. All carriers are retained. Given the initial veto, the $B$ word and the successive $V$ word determine each other. This permits counting either one exactly once.

There are $m$ rounds in each module. Each has three binary carriers.

* $C_t$ holds the central command committed before the local revision.
* $X_t$ revises a local setpoint by $R_t=R_{t-1}\oplus X_t$. An independent late change can reach the local actuator after the central command is fixed.
* $P_t$ is a routing pulse. The preceding pulse primes a contact for one round. Two consecutive high pulses complete it when the veto is open.

Each module begins with $R_0=P_0=0$. The physical contact and the actuator obey

$$
A_t=(1-V_j)P_{t-1}P_t,\qquad
Y_t=C_t\oplus A_t(C_t\oplus R_t).
$$

Holding the previous state, route and command fixed, flipping $X_t$ flips $Y_t$ precisely when $A_t=1$. Agreement on the actual command can coexist with independent corrective power. This is a minimal test of local authorship of a response. It supplies neither a theory of wanting nor a proof that a regulator is an independent moral subject.

Use the right side for an XOR into a prepared actuator register. Keep every input on both settings, including unused commands, revision signals and pulses. The transformation is invertible. Internal updates and actuator positions are determined by the carriers. **Opening the contact, correcting an error and obeying the centre each add zero bits conditional on the inputs.**

The controller can prepare the incoming routes, correlate them, use earlier information and close the veto. It cannot replace the fixed interaction or take control of the actuator after the deadline. In the upper bound we even admit arbitrary joint laws on the raw labels, subject to the physical test for suppression. If an intervention can disconnect the late input at source, the word restriction must be proved again.

## 3. Solve for the best suppressor

A fair preparation of every raw carrier gives $2\cdot8^m$ equiprobable words per module. The successive veto values are themselves fair and independent under this preparation by the reversible change of variables. There is no requirement that a rival use this preparation.

To preclude every local correction, a closed veto permits every pulse string. An open veto permits precisely the strings without adjacent ones. Their count is $F_{m+2}$ with $F_1=F_2=1$, by separating strings beginning with 0 and 10. Commands and revisions remain free. The permitted fraction is

$$
q_m=\frac{4^m(2^m+F_{m+2})}{2\cdot 8^m}
=\frac{1+F_{m+2}/2^m}{2}.
$$

For $m=4$ this leaves 6,144 of 8,192 words. The fraction over $N$ modules is $(3/4)^N$. The exact price per round is

$$
\boxed{\frac{\log_2(4/3)}4=0.1037593748\ldots\ \text{bits}.}
$$

**Attainment.** Choose the new veto closed with probability $2^m/(2^m+F_{m+2})$ by controlling the incoming carrier conditional on the inherited latch. For four rounds the probability is $2/3$. When closed, send fair pulses. When open, choose each next pulse in proportion to the number of legal completions after it. The successive fractions telescope to the uniform law on allowed strings. Commands and revisions are fair. This needs no foreknowledge. Keeping the veto closed at all times would pay more.

**Require only that no contrary action ever occurs.** If the veto is open and two successive pulses are high, $C_t=R_t$ must hold. That leaves two of the four command and revision pairs for either earlier setpoint. With rows indexed by the previous pulse and columns by the next, the number of quiet words with open veto is

$$
(1,0)\begin{pmatrix}4&4\\4&2\end{pmatrix}^m (1,1)^\mathsf T.
$$

At four rounds this gives 2,848 further words, for 6,944 total. Even this enlarged class loses at least $0.05961219$ bits per round. Some favourable correlations may be impossible with independent late inputs.

**Tolerate occasional openings.** In the fair reference each module opens at least once with probability $1/4$. If the expected fraction of such modules is at most $e<1/4$, the gap is at least $N d_2(e\Vert1/4)$ bits, where $d_2$ is binary relative entropy in bits. Indeed $H_Q-H_P=D(P\Vert Q)$, grouping by the opening indicators can only decrease it, and the reference indicators are independent. Subadditivity and convexity give the bound from their mean. At $e=0.01$ it is $0.08752349$ bits per round. Every word may still have positive probability.

## 4. What the shared substrate changes

**Reinforcement.** Give both sides $k$ carriers per entrance. The inherited latch flips only when all $k$ are high. In the fair comparison the chance of an open veto after contact is at least $2^{-k}$ from either inherited state. An adjacent pulse pair then occurs with probability $1/2$ in four rounds. The gap per module is bounded by

$$
-\log_2(1-2^{-k-1})\ \le\ \text{gap}\ \le\ -\log_2(1-2^{-k}).
$$

The upper bound comes from always preventing the one flipping pattern starting with a closed veto. Every fixed finite reinforcement leaves a positive gap. There is no positive bound uniform in reinforcement. Enlarging $k$ can also increase the cost and duration of each contact.

**Shared control.** Keep all the same raw slots, but couple the latch to a carrier only at the beginning of an interval of $L$ modules. All remaining carriers still make records. The veto holds throughout that interval. In the fair comparison each individual module still opens with probability $1/4$. Yet the probability that none opens in the interval is $(1+2^{-L})/2$. A single closed latch protects them all.

| Coupling schedule | Negative log probability of no opening in $N$ modules | At $N=255$ |
|---|---:|---:|
| Every module | $N\log_2(4/3)$ | 105.835 bits |
| Intervals of length $1,2,4,\ldots$ | $\log_2(N+1)-1-\log_2(1-2^{-(N+1)})$ | about 7 bits |
| Only at launch | $1-\log_2(1+2^{-N})$ | below 1 bit |

In the middle row $N=2^j-1$. Multiply the factors using $(1-x)\prod_{i=0}^{j-1}(1+x^{2^i})=1-x^{2^j}$ with $x=1/2$. Simply holding the veto closed costs at most one bit per interval. Thus even almost sure eventual reopening under the reference can coexist with zero long-run cost per round to prevent it. The table reports counting bounds. The first is attained by the local schedule above.

**Permanent bypass.** Give the same initial apparatus a selector that routes every command straight to the actuator and sends every remaining carrier into a harmless record, with the same number of distinguishable outputs. A singleton now attains the full fair rate while excluding every local revision. This is the equality mechanism of [note 31](../Ethical-Sufficiency-r1/Ethical_sufficiency.md). Physical admissibility by itself permits it.

A shared substrate can make the next source of variation cheap to produce. It can also expose the whole population to one lasting change. The informative biological comparison is diversification from surviving lineages against rebuilding the means of diversification after their loss. [Erwin's review of post-extinction recoveries](https://pmc.ncbi.nlm.nih.gov/articles/PMC33225/) describes how survivors and the reconstruction of ecological opportunities both matter. It does not measure that saving in bits or show what follows extinction of all life.

## 5. A finite physical time for the comparison

Implement each bit as one excitation on two rails. A controlled rotation of a blank prepares amplitudes $\sqrt{1-p},\sqrt p$. The arithmetic is reversible. Record the carriers in orthogonal modes, move the latch by swaps, and retain all earlier carriers. No hidden tape of classical random numbers drives the preparation. A common fixed programme selector may be propagated along the line by reversible copying of its classical label. The initial choice earns no entropy. On the four-round apparatus both exhibited policies fit the same padded schedule of a constant number of local gates per module.

For a finite schedule $U_0,\ldots,U_{L-1}$ with $L=cN$ edges, use a single clock excitation and the time-independent Hamiltonian, in units $\hbar=1$,

$$
H=\frac{\gamma}{L}\sum_{j=0}^{L-1}\sqrt{(j+1)(L-j)}
\left(|j+1\rangle\langle j|\otimes U_j+\mathrm{h.c.}\right).
$$

Place the clock positions beside their fixed-size modules. Each step has bounded range and coupling at most $\gamma$. On the path with data $U_{j-1}\cdots U_0|\psi\rangle$ at position $j$, removing the accumulated gates leaves the weighted line. This is the restriction of $(\gamma/L)\sum_{i=1}^L X_i$ on $L$ auxiliary spins to their symmetric subspace, by counting one-spin flips between excitation levels. Those spins are a mathematical representation. At $t_*=\pi L/(2\gamma)$ all spins have flipped, so the actual clock factors out at the last position with phase $(-i)^L$. See [Christandl and colleagues on state transfer](https://arxiv.org/abs/quant-ph/0309131) and the [gate clock in note 25](../Homogeneous-Timing-r1/Clock.md).

The first gap is therefore $2\gamma\log_2(4/3)/(\pi c)$ bits per unit of scheduled physical time at completion. The test of a late intervention can use a prepared local probe at the corresponding gate. No monitoring of intermediate clock positions is assumed.

This is a sequence of finite comparisons, with a common deadline within each. It consumes prepared registers and uses precisely engineered couplings. It proves neither indefinite operation on a closed finite stock nor resistance to continued thermal damage. The probability law is that of the specified terminal records. The global pure state has zero von Neumann entropy.

[Checks](checks.txt) · [Source](verify.py) · Run `python -I -B verify.py` using Python 3.10 or later. Includes the latch, exact word counts, sequential preparation and a numerical check of the clock equation.
