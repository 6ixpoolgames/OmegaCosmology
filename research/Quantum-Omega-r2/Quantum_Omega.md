# Quantum Omega

*Omega Cosmology · research note 20 · 14 December 2026*

**A qubit has infinitely many distinct pure states. If the qubit is the only carrier, at most two different messages can be distinguished with certainty in one use.** The first fact concerns the existence of distinctions. The second concerns the resolution at which a physical system can carry them forward.

There is a precise sense in which the proposed quantum resolution exists. Specify what can interact, how strongly and for how long. One can derive the least separation at which a pair of alternatives can leave perfectly discernible records. Below it, smaller differences can still have smaller consequences. There is also a way to count how much of a distinction survives in a record without selecting a minimum acceptable probability of success.

The main result here is a derivation of **Holevo information** from the branch-neutrality argument of Book I. It applies when earlier alternatives have probabilities and their downstream records can overlap quantum mechanically. A separate construction retains interference where the earlier alternatives themselves cannot yet be assigned a joint classical law.

[Part IV · The present frame](Frame.md) applies both results to the proposed Everettian block. It gives a transport rule between hypersurfaces, an exact bound on the cost of forgetting an earlier branch and a case where the omission reverses the verdict.

[Part V · When branches meet](Merging.md) tests the construction on observer relativity, the quantum eraser and Wolfram's multiway graphs. It gives the largest possible interference at a specified common successor of two orthogonal inputs.

## 1. The object

Fix a physical present. Include the memory, controllers and environment that can affect what follows. Specify the dynamics, the spatial systems, their conserved quantities, the available interactions, their costs and the physical restrictions on combining them. At each horizon and resource budget retain

1. the response to every admissible sequence of interactions, including joint tests on systems that can actually meet,
2. the probabilities of its recorded outcomes and the residual continuation after each outcome,
3. which sequences can be composed, what can control the next step, and the maps that restrict the account to fewer systems, dates or operations.

Call this family $\Omega_Q$. Two descriptions of the same interface are equivalent when every admissible continuation gives the same law. If a distinguishing extension is later allowed, the comparison must be made at that larger scope. The laws include conditional responses to settings. A probability for which setting occurs requires the physical process that selects it.

For example, with sufficient memory in the state, a recorded operation $a$ with outcome $x$ has a completely positive branch map $\Phi_{x|a}$. Summing over outcomes gives a trace-preserving map. The unnormalised state after a recorded sequence is the composition of its branch maps applied to the initial state. Its trace is the probability. Its normalised value, where defined, determines the remaining tests. Coherent controls stay inside the dynamics until a record exists. These are the finite continuation construction of September 2026 and [note 14](../Quantum-Omega-r1/Quantum_Omega.md), using the framework of [quantum processes with memory](https://arxiv.org/abs/1512.00589).

**What changes in this note.** [Part II](Histories.md) gives a representation in terms of pairs of histories, a physical test which can recover it, and a rule for extracting its largest undisturbed classical part under explicit conditions. [Part III](Autonomous.md) obtains an exact limit of lasting records for a continuous-time machine. We first need to say what it means for this field to resolve a difference.

## 2. The scale at which a difference becomes a whole answer

For two possible preparations $u,v$ and the same permitted tests $\pi$ at horizon $t$ and budget $B$, define

$$
d_{t,B}(u,v)=\sup_\pi\frac12\sum_x
\left|p(x|u,\pi)-p(x|v,\pi)\right|.
$$

With equal prior chances the optimal success probability is $(1+d_{t,B})/2$, understood as a supremum. At zero the two preparations are equivalent for every such test. A positive value means some interaction can carry a difference forward. At one a perfect decision is possible if the optimum is attained. This distance is a pseudometric by the triangle inequality. Its zero classes are exact. Pairwise closeness below a positive tolerance generally fails transitivity.

For two states on a fully available register, the distance is $\tfrac12\|\rho-\sigma\|_1$. Projecting onto the positive part of $\rho-\sigma$ attains it. See the [Holevo–Helstrom theorem](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5). Perfectly readable labels require mutually orthogonal supports. There can be at most $d$ in a $d$-dimensional carrier. An entangled partner brought into the test enlarges the carrier.

### An exact physical resolution

Suppose two hypotheses differ by a displacement $a$ through a unitary $\exp(-iaG/\hbar)$. The available generator has spectral endpoints $g_-,g_+$ separated by $W>0$. Use one interaction, arbitrary preparations within the band and a full final test. For $0\le |a|W/\hbar\le\pi$,

$$
\boxed{d_{\max}(a)=\sin\!\left(\frac{|a|W}{2\hbar}\right),\qquad
a_{\rm first}=\frac{\pi\hbar}{W}.}
$$

**Proof.** For a pure probe the overlap of the two outputs is a probability-weighted average of phases on an arc of width $|a|W/\hbar$. Rotate the arc to centre it on the real axis. Every term has real part at least the cosine of half the width. Equal amplitudes at the two endpoints attain the bound. A spectator cannot enlarge the arc. Purification gives the same upper bound for mixed probes. The trace distance between two pure states with overlap modulus $c$ is $\sqrt{1-c^2}$. The first zero of the optimal overlap occurs at width $\pi$. For endpoints that cannot be populated exactly, interpret the result as a supremum. See also [Ziman and Sedlák on unitary discrimination](https://arxiv.org/abs/1003.1488).

For spatial translations $W$ is available momentum width. For elapsed time it is energy width. With a two-level probe the outputs can become identical again at twice the first separation. Perfect distinction at one separation does not give a grid on which every more distant point is distinct. More probes, longer interactions, a phase reference and different bandwidths change the answer. An energy expectation alone is a different constraint.

### A bound on the entire interaction

The same obstruction survives changes of basis and feedback. Start from the same pure state and compare two evolutions with generators $H_0(t),H_1(t)$ on the full system, including apparatus and any coherent control of further probes. Let $\operatorname{diam}$ denote largest minus smallest eigenvalue. Define the available difference in action by

$$
\mathcal A=\int_0^t \operatorname{diam}(H_1(s)-H_0(s))\,ds .
$$

The angle $\arccos|\langle\psi_0(t)|\psi_1(t)\rangle|$ is at most $\mathcal A/(2\hbar)$. In the interaction picture of the first evolution the relative generator is a unitary conjugate of $H_1-H_0$. Removing the instantaneous component of the derivative parallel to the state leaves speed equal to the standard deviation of this generator divided by $\hbar$. The standard deviation is at most half the spectral diameter. Integrating the speed bounds the angle between endpoints. Thus a perfect answer requires $\mathcal A\ge\pi\hbar$ under these assumptions. A common control can orient the probe to exploit the difference. A conditional coupling that reveals an otherwise global phase changes the generator on the full system and must itself be included. See [Aharonov, Massar and Popescu on distinguishing Hamiltonians](https://arxiv.org/pdf/quant-ph/0110004#page=3).

### A finite universe of translations

On a ring of circumference $L$ take $N$ consecutive momentum modes $p_j=2\pi\hbar j/L$ with $j=0,\ldots,N-1$. Translate their equal superposition. Two translates have overlap

$$
\frac1N\sum_{j=0}^{N-1} e^{-2\pi i j(x-y)/L}.
$$

The $N$ shifts $x_0+kL/N$ are mutually orthogonal and exhaust the dimension. Any origin $x_0$ works. Every intermediate shift still specifies a different ray for $N>1$. Every amplitude in this band is determined by its samples on any one of these grids by finite Fourier inversion. The probability density can contain $2N-1$ Fourier modes because probabilities involve differences of momenta.

Here the resolution for a complete alphabet is $L/N$. The first perfect binary separation optimised over probes is $L/[2(N-1)]$. They answer different physical questions even in a model whose dynamics and dimension are completely known. Neither identifies a universal Planck lattice.

## 3. How much of a distinction survives?

A relay receives a classical label $X=i$ with probability $p_i$. Downstream the available register has state $\rho_i$. Let $\mathcal E=\{p_i,\rho_i\}$ and $\bar\rho=\sum_i p_i\rho_i$. A noisy relay can preserve part of the original distinction. Calling every unequal state a whole alternative overcounts what the register can resolve. Counting only perfectly orthogonal states makes an arbitrarily small overlap catastrophic.

Let $F(\mathcal E)$ be the number of bits of the source distinction carried by the register. Consider all finite ensembles in a fixed dimension, including repeated states. Use the following premises.

* **Calibration.** $F$ is finite and nonnegative. Identical records give zero. Mutually orthogonal pure records give the classical $H(p)$ from [note 12](../Observer-Relativity-r1/Observer_relativity.md).
* **Neutrality.** Renaming labels, dropping impossible labels and changing all coordinates by a common unitary leave the number unchanged.
* **Refinement.** Replace one entry of weight $x$ and state $\bar\rho$ by the subentries $xp_i,\rho_i$. The change in $F$ depends only on $x$ and the ensemble installed there. The unchanged entries can be arbitrary.

The last premise extends [note 5](../Uniqueness-of-Lushness-r1/Uniqueness_of_lushness.md). The physical average state stays fixed during the refinement. The labels whose transmission is being assessed become more detailed. The premise says that the amount of this additional distinction carried inside the selected group is independent of the other groups. It is consequential. Section 4 gives a reasonable task that violates it.

**Theorem.** These premises select exactly one count in bits,

$$
\boxed{F(\mathcal E)=\chi(\mathcal E)
=S(\bar\rho)-\sum_i p_i S(\rho_i),\qquad
L_{\rm carried}=2^{\chi}.}
$$

Here $S(\rho)$ is Shannon entropy in bits of the eigenvalues of $\rho$. This is the established [Holevo quantity](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=48). The argument below explains how the proposed neutrality rule reaches it. No continuity assumption on $F$, optimisation over measurement bases or formula for averaging refinements is required beyond the classical calibration.

### Step 1. Derive the weights

Write $g_{\mathcal E}(x)$ for the increment. Dividing one entry into identical copies costs zero, since it costs zero in a background of identical states. Also $g_{\mathcal E}(x)\ge0$ by taking the background to consist solely of the mean state of the group.

Divide the entry of weight $x+y$ into identical entries of weights $x,y$ and refine each using $\mathcal E$. Alternatively refine once and then divide each new entry into identical copies in those proportions. Both routes produce the same final ensemble. Hence

$$
g_{\mathcal E}(x+y)=g_{\mathcal E}(x)+g_{\mathcal E}(y),
\qquad g_{\mathcal E}(1)=F(\mathcal E).
$$

Nonnegativity gives monotonicity. Rational subdivision and squeezing give $g_{\mathcal E}(x)=xF(\mathcal E)$ for all real probabilities. Grouping a labelled ensemble now gives the breadth of its group means plus the probability-weighted breadth within groups.

### Step 2. Remove the information by a reversible change with a forgotten key

In dimension $d$ use the $m=d^2$ unitaries $W_j$ obtained by combining cyclic shifts with the diagonal phases of the discrete Fourier transform. Include the identity. Averaging their conjugations sends every state to $I/d$. The phases remove off-diagonal entries and the shifts average the diagonal.

Define $G(\rho)=F(\{1/m,W_j\rho W_j^\dagger\})$. Consider the joint labels $(i,j)$ with weights $p_i/m$ and states $W_j\rho_i W_j^\dagger$. Grouping first by $i$ leaves identical mean states. Grouping first by $j$ leaves a rotated copy of the original ensemble inside each group. Thus

$$
\boxed{F(\mathcal E)=\sum_i p_iG(\rho_i)-G(\bar\rho).}
$$

The random key is an auxiliary counting experiment. No set of free physical controls has been added to the universe under comparison.

### Step 3. All pure inputs have the same $G$

$G(I/d)=0$. Apply the boxed identity to any uniform orthonormal basis of pure projectors. Their mean $G$ is $\log_2d$. Since every pure projector belongs to such a basis and $G\ge0$, the supremum $M$ of $G$ on pure inputs is finite.

For any pure $P,Q$, choose a common unitary $V$ taking $P$ to $Q$. Rotate the entire defining ensemble of $G(P)$ by $V$. It still averages to $I/d$. Applying the identity again gives

$$
G(P)=\frac1m\sum_j G(VW_j P W_j^\dagger V^\dagger)
\le \frac{G(Q)+(m-1)M}{m}.
$$

One term is $G(Q)$ because the list includes the identity. Take the supremum over $P$. This forces $M\le G(Q)$ for every pure $Q$. The common value must be $\log_2d$.

### Step 4. Use the spectrum

Apply Step 2 to the spectral ensemble of an arbitrary $\rho$. Orthogonal calibration now gives $S(\rho)=\log_2d-G(\rho)$. Substitution proves the formula. Conversely entropy concavity gives nonnegativity, and the entropy of the unchanged mean cancels when a group is refined. The formula satisfies every premise. $\square$

If a classical sector $Z$ is readable and each sector has its own quantum register, the answer is $I(X:Z)+\sum_z p_z\chi_z$. Refine the source into $(X,Z)$ and group in both orders. The readable sector contributes $H(Z)$ in one order and $H(Z|X)$ in the other. No unitary connecting different charge sectors is needed.

## 4. What the count measures

**Two equal alternatives.** For pure records with overlap modulus $c$, the mean has eigenvalues $(1\pm c)/2$. For the optimal two-endpoint probe of §2 write $\theta=|a|W/\hbar$ on the first half-turn.

| Phase width | Best single decision | Carried bits | Effective carried count |
|---|---:|---:|---:|
| $0$ | 50% | 0 | 1 |
| $\pi/2$ | 85.36% | 0.600876 | 1.517 |
| $\pi$ | 100% | 1 | 2 |

In between, $F=h_2(\sin^2(\theta/4))$, where $h_2$ is binary entropy. Independent conditional copies of the same binary source replace $c$ by $c^k$. Even infinitely many copies cannot convey more than the source's one bit. Two independent sources can convey two.

**What if there are many weak alternatives?** Fix a pure reference output in dimension $d\ge2$. Suppose every conditional pure record is produced from the same initial state with action difference at most $\mathcal A$ relative to the reference evolution. Put

$$
\alpha=\min\{\mathcal A/(2\hbar),\pi/2\},\qquad
q=\min\{\sin^2\alpha,1-1/d\}.
$$

The sharp ceiling on carried bits when arbitrary rotations within that budget are allowed is

$$
\boxed{F_{\max}=h_2(q)+q\log_2(d-1).}
$$

Every output has squared overlap at least $\cos^2\alpha$ with the reference. The largest eigenvalue of the average is therefore at least this large and at least $1/d$. Spreading the remaining weight equally gives the entropy bound. It is attained by choosing uniformly among $\sqrt{1-q}|0\rangle\pm\sqrt q|j\rangle$ for $1\le j<d$, with the reference $|0\rangle$. A two-dimensional rotation by $\arcsin\sqrt q$ produces each state within budget. Their signs cancel the off-diagonal terms in the average. At fixed dimension the bound tends to zero as the action vanishes. At fixed positive action it grows without bound if arbitrarily many independent modes are supplied. The availability of modes is a separate physical resource.

**Four labels on one qubit.** Choose uniformly from the two $Z$ states and the two $X$ states. The basis by itself is absent from the register because both averages equal $I/2$. Given either basis the bit is perfectly readable. The theorem assigns one carried bit. Any single measurement without the basis extracts at most half a bit of mutual information.

For a measurement outcome, normalise its nonzero effect to a state with Bloch components $x,z$. The basis remains fair. Conditional on the basis, the posterior binary entropies are $h_2((1+x)/2)$ and $h_2((1+z)/2)$. Their sum is at least one since $h_2((1+u)/2)\ge1-u^2$ and $x^2+z^2\le1$. The scalar inequality follows by expanding $1-h_2((1+u)/2)$ in positive even powers with coefficients summing to one. Measuring $Z$ attains half a bit. See [DiVincenzo and colleagues](https://arxiv.org/abs/quant-ph/0303088) and [Holevo's bound](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=50).

This example locates the substantive assumption. Two groups can require incompatible decoders. The optimal information obtainable by a single chosen measurement fails the refinement premise. The whole response family retains that fact.

**The missing source.** An unlabelled $I/2$ can be written as a mixture of either pair of basis states. An arbitrary decomposition supplies no physical label. A pure global state can contain perfectly correlated records even though its own von Neumann entropy is zero. Applying the formula to an invented ensemble or to the density matrix of the entire universe would lose the distinction between a source, a carrier and a coherent alternative.

## 5. What is fixed and what remains open

The physical law supplies probabilities, including the Born rule here. Perfectly distinguishable history labels recover Book I's $L=2^H$. The carried count measures how much of such a distinction reaches another system. The tests available at a given budget determine what can be extracted. These are three questions about one field. Adding the answers would count the same distinction repeatedly.

Part II shows how compatible histories can emerge and why the full coherent response cannot always be replaced by a single lottery. Part III shows how a system with bounded energy and unbounded room can yield a growing family of lasting, mutually compatible records even when exact finite-time permanence fails.

**Distinction can be primitive without a primitive unit of distance.** In the models here the scale at which a distinction becomes a whole answer follows from the relation between systems. Deriving a universal spatial resolution would require a physical restriction on all available probes and interactions. The quantum postulates used here do not supply it. Whether maximising any one of these counts is ethically sufficient is a further question.

[Part II · Coherent histories](Histories.md) · [Part III · Lasting records](Autonomous.md) · [Part IV · The present frame](Frame.md) · [Part V · When branches meet](Merging.md) · [Verification](checks.txt)
