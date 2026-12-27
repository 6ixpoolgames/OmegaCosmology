# What flows through a completed Everettian block?

*Study 22 · [Programme](../Withdrawal-r1/Programme.md) · [Local gains](Local.md) · [A finite record carrier](Capacity.md) · [Checks](checks.txt)*

**Born weight is conserved under recorded branching. The sensitivity of a Hill count to further branching can depend on the entire future of a branch. The two agree for every recorded tree exactly at order one.** All fixed orders still give consistent totals for the same terminal records when a spacelike surface crosses commuting events in a different order.

## 1. The block and the cut

Use Block–Everett completion as the proposed interpretation. There is one branching structure. It contains the comparisons of earlier and later records. It does not acquire new material as a global present moves. A [frame](../Quantum-Omega-r2/Frame.md) identifies an admissible cut and the state across it. Fix a common root, actual controls and costs, a physical region, an endpoint and a resolution of consequential distinctions. A change of policy is compared from the common root. The measure on the outcomes of a policy does not supply a prior on policies.

Use unitary quantum mechanics and the Born weights as premises. No claim about phenomenal habitation or a unique preferred basis follows. See [Everettian quantum mechanics](https://plato.stanford.edu/entries/qm-everett/) and [Fewster and Verch](https://arxiv.org/abs/1810.06512) for the interpretation and the causal composition of local measurements respectively.

A closed pure state remains pure. Its spectral effective count is one at every order. The object in this study is a joint record of consequences, or a specified quantum carrier of such a record. A mixed marginal alone does not identify which histories have been recorded. Copying a label already present in the joint record adds no new alternative.

## 2. Where the fluid analogy is exact

Let an earlier retained label $i$ have Born weight $p_i$. The later joint record has orthogonal sectors for the earlier answers. Write its density operator as

$$
\sigma=\bigoplus_i p_i\sigma_i,\qquad \mathrm{tr}\,\sigma_i=1.
$$

For positive $q\ne1$ define the spectral effective count $D_q(\sigma)=(\mathrm{tr}\,\sigma^q)^{1/(1-q)}$. At one use $D_1=2^{S(\sigma)}$ with entropy in bits. For diagonal records this is exactly the Hill count. Let $V_i=D_q(\sigma_i)$. Then

$$
\boxed{D_q(\sigma)=\left[\sum_i p_i^q V_i^{1-q}\right]^{1/(1-q)},\qquad
\log_2D_1(\sigma)=H_1(p)+\sum_i p_i\log_2D_1(\sigma_i).}
$$

Proof follows by taking the power of each orthogonal block separately and summing traces. At one expand the log of each eigenvalue $p_i\lambda_{ij}$. These formulas are identical to the [pressure-work volume](../Fluid-Orders-r1/Pressure-work.md) for each fixed order. An equal-weight conditional record on $d_i$ alternatives has $V_i=d_i$ at every order. In general $V_i$ is an effective occupied count and can be smaller than the available dimension. It can itself depend on the chosen order. The identity by itself cannot select that order.

The normalised pressure weights from Study 21 now have a precise meaning. Hold the earlier weights fixed and vary the effective counts within the sectors. The sensitivity of the log of the whole count to a proportional expansion of sector $i$ is

$$
\boxed{w_i=\frac{\partial\ln D_q}{\partial\ln V_i}
=\frac{p_i^q V_i^{1-q}}{\sum_j p_j^q V_j^{1-q}}.}
$$

The derivative is a mathematical sensitivity. For a discrete change multiplying $V_i$ by $c$ the exact ratio of whole counts is $[1+w_i(c^{1-q}-1)]^{1/(1-q)}$, with limit $c^{p_i}$ at one. The inverse effective volume per unit of weight is $p_i/V_i$. The corresponding pressure per effective unit is proportional to $(p_i/V_i)^q$. This is a statement about the counting functional, with no force acting between worlds.

## 3. A conserved weight with a boundary condition

Take a finite, compatible family of classical records which retain all earlier labels. Let $T$ denote a terminal cut, $\ell$ a complete recorded history reaching it, $P_\ell$ its Born weight, and $h$ an earlier prefix. On a partial order $h$ denotes the restriction of the terminal history to the earlier recorded region. Write $p_h=\sum_{\ell\succeq h}P_\ell$. At fixed $T$ define

$$
\nu_{q,T}(h)=\frac{\sum_{\ell\succeq h}P_\ell^q}{\sum_\ell P_\ell^q}
=\frac{p_h^q D_q(T|h)^{1-q}}{\sum_j p_j^q D_q(T|j)^{1-q}} .
$$

These are exactly the sensitivities above. Every earlier weight is the sum of its children, for **every** order, because every leaf has one recorded prefix on the chosen cut. The measure can be propagated back through the completed record structure. No signal is sent into the past. The terminal condition is part of the mathematical question.

**Theorem.** Moving the terminal boundary farther into the block leaves the weights of every old terminal atom unchanged if and only if $q=1$ or all positive old terminal atoms have equal conditional $D_q$ for the new extension.

**Proof.** Each old factor $P_\ell^q$ is multiplied by $\sum_j P(j|\ell)^q=D_q(j|\ell)^{1-q}$ before one common renormalisation. The ratios survive precisely when these multipliers are identical. At one all are unity. $\square$

Hence Shannon is unique within the Hill family if the response weights must be computable from the current cut and consistent under **arbitrary** subsequent recorded refinements. This statement is stronger than order independence for different paths between fixed cuts. A block theory may retain the terminal boundary as part of the comparison. Then the theorem explains the dependence without ruling out any order.

For equal early weights let A create $m$ independent fair records while B creates none. The conserved Born weights remain $1/2$. The fraction of terminal sensitivity attributed to A becomes

$$
\nu_{q,T}(A)=\frac{1}{1+2^{(q-1)m}} .
$$

At order two ten new bits give A only $1/1025$ of the sensitivity. Its position in the completed field accounts for the difference. No observer in A finds their original probability altered.

**Finite tolerance.** For $m>0$ and $0<\epsilon<1/2$, requiring $|\nu_{q,T}(A)-1/2|\le\epsilon$ is equivalent to

$$
|q-1|\le\frac1m\log_2\frac{1+2\epsilon}{1-2\epsilon}.
$$

At $m=100$ even a one-percentage-point tolerance forces $|q-1|\le0.000578$ for this test. This is conditional on imposing the tolerance. A horizon-independent fixed order different from one eventually fails any such fixed tolerance.

**Could the order run with the cut?** Give two additional positive, unequal spectator atoms no further descendants except a deterministic continuation. The ratio of their reweighted masses changes from $(p_1/p_2)^{q_{\rm old}}$ to $(p_1/p_2)^{q_{\rm new}}$. Preserving that ratio first forces equal orders. Splitting just a third atom then forces order one. This rules out a universal repair by picking a new scalar order on each of these cuts when every old share must be retained.

## 4. Long-lived sectors and the rate of lushness

Suppose a fixed finite number of positive sectors each subsequently produces $m_i(t)$ fair bits, up to sublinear corrections, along an agreed family of physical endpoints, with $m_i(t)/t\to r_i$. At order one the asymptotic rate of log breadth is $\sum_i p_i r_i$. Above one it is the slowest rate and below one it is the fastest. This follows by bounding the finite sum of exponentials between its largest term and that term times the number of sectors.

For a running order $q(t)=1+\lambda/t$, take the limit directly,

$$
\lim_{t\to\infty}\frac{\log_2D_{q(t)}}{t}
=-\frac1\lambda\log_2\sum_i p_i2^{-\lambda r_i}
$$

for fixed nonzero $\lambda$, with the weighted mean at zero. Thus approaching one in the order parameter can leave a finite change in the asymptotic rate. Different choices of late physical cuts can include different amounts of activity. The time parameter is part of this example, with no preferred cosmic slicing implied.

## 5. Where the literal fluid picture stops

For a nonrelativistic scalar wavefunction $\psi=\sqrt{\rho}\exp(iS/\hbar)$, the [Madelung equations](https://www.iue.tuwien.ac.at/phd/kosik/node72.html) give $\partial_t\rho+\nabla\cdot(\rho\nabla S/m)=0$ away from nodes, with quantum potential $-(\hbar^2/2m)\Delta\sqrt{\rho}/\sqrt{\rho}$. The potential depends on derivatives of the density. It cannot in general be replaced by a pressure law depending on local density alone. This current lives in configuration space. A transverse surface in that space is not a list of Everettian branches.

Before a record is established, keep the [paired histories](../Quantum-Omega-r2/Histories.md). A later test $E$ with $\langle\psi_h|E|\psi_k\rangle\ne0$ can be sensitive to a relative phase. A permanent split into classical probabilities can give the wrong answer. Reversing a marking interaction can restore interference if the required systems are controlled. A shared unitary never maps two orthogonal complete inputs to the same complete output.

A check on partial records is the pure state $\sqrt p\,|0\rangle|e_0\rangle+\sqrt{1-p}\,|1\rangle|e_1\rangle$. For the path register the inverse order-two count is its purity,

$$
D_2^{-1}=p^2+(1-p)^2+2p(1-p)|\langle e_0|e_1\rangle|^2.
$$

For equal amplitudes this ranges from one effective spectral state at identical marks to two at orthogonal marks. It quantifies entanglement with the marking system in this pure example. It is not the number of objectively existing worlds. The pressure identity in §2 presupposes orthogonal recorded sectors at the resolution being counted.
