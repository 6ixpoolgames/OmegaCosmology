# III. How a quantum history becomes readable

*Quantum Omega · research note 20 · [Part I](Quantum_Omega.md) · [Part II](Histories.md)*

**There is a difference between a record that can never again be disturbed and a record whose answer settles with time.** For the autonomous returning pulse the first requirement puts a fixed ceiling on exact classical breadth. Under the second, a single compatible history of infinitely many fair binary answers emerges. We can also bound how quickly it becomes readable.

Let $T$ be dimensionless elapsed time, $Jt/\hbar$. In the autonomy model specified below, the largest leading coefficient of reliably available record entropy divided by $\log_2 T$ is

| Process | Coefficient |
|---|---:|
| Returning pulse with its own cursor | $1/2$ |
| Same device with the reversible thermal stall of note 18 | $1/2$ |
| Dispersing clock alone, with no data | $0$ |
| Any rival with an atomic law of lasting records under the resource bound in §3 | $0$ |

The clock can be found in many different places. A one-date distribution over these places can have high entropy. The zero in the table concerns answers that remain available as the clock continues to move.

## 1. A physical criterion for a lasting answer

Choose the native commuting occupation tests of the model. A finite question $P=(P_1,\ldots,P_k)$ assigns one answer to each configuration. Its rule stays fixed in time. No instrument is inserted in the actual evolution $U_s$. Write $P_a(s)=U_s^\dagger P_a U_s$. Work on an invariant sector preserved by the occupation projections.

Consider this test on every unit vector $\phi$ in that sector. Imagine two readings of the same question at late dates $s<t$. Require that their probability of disagreement tends to zero as the earlier date tends to infinity, uniformly in the later one:

$$
\sum_{a\ne b}\|P_b(t)P_a(s)\phi\|^2\longrightarrow0.
$$

**Equivalently**, each $P_a(s)$ has a strong limit $Q_a$. This means convergence on every fixed vector, with no requirement of a uniform error over all possible vectors.

**Proof.** In $(P_a(t)-P_a(s))\phi$ split the difference into $P_a(t)(I-P_a(s))\phi$ and $-(I-P_a(t))P_a(s)\phi$. The first term is a sum of at most $k-1$ mismatches. The second has squared norm equal to a sum of mismatch probabilities. Cauchy–Schwarz gives the Cauchy property for every vector. Conversely products of strongly convergent uniformly bounded operators converge strongly. The limits are orthogonal projections summing to the identity, so every mismatch vanishes. $\square$

Every limit commutes with time evolution by shifting the date. Any two such limit questions commute because their representatives commute at the same date. Their joint refinements also converge. Thus **all** passing questions for a fixed occupation algebra give a single commutative algebra of lasting records. Use the algebra they generate, with probabilities from the initial state. No choice among incompatible families is needed within this scope.

For any fixed finite group of these questions, even if read at different dates, its product of Heisenberg projectors converges on the initial state to the product of the limits as all dates go to infinity. Distinct limiting joint answers are orthogonal. The resulting probabilities are compatible under deletion. The limiting law belongs to the unmonitored dynamics. The two-reading experiment was a test for when that construction works.

## 2. Resolution available by a date

The existence of an infinite limit alone gives no scale of access. Let $\psi$ be the actual initial vector, using a finite reference for a mixed preparation. For each deadline $T$ allow a finite question $P^{(T)}$ from §1. Its number of answers can grow. Freeze that particular question for all $s\ge T$. Suppress the superscript and require

$$
e_T^2=\sup_{s\ge T}\sum_a\|(P_a(s)-Q_a)\psi\|^2\longrightarrow0.
$$

This compares the two answer amplitudes with their labels retained in orthogonal slots. It controls coherence as well as frequencies. In particular the total variation distance between $p_s(a)=\|P_a(s)\psi\|^2$ and $q(a)=\|Q_a\psi\|^2$ is at most $e_T$ by Cauchy–Schwarz. Use $H(p_T)$, the entropy actually present at the deadline. No postselection on completed runs is permitted.

The table reports the supremum over such families of $\limsup H(p_T)/\log_2 T$. The pulse attains the stated value as a limit with one nested series of questions. This is a capacity for reliable records. A comparison of temporary consequences, an externally timed sequence of different questions, or the costs of collecting all the information requires the larger object in Part I. The reliability criterion is a proposal, not a consequence of distinction alone.

## 3. A bound for every atomic rival

Assume a fixed finite number $b$ of particles on a line with finitely many internal labels. Let $R$ be the sum of their absolute positions. Suppose the actual unmonitored law has $\mathbb E R\le C(1+T)$. Bounded hopping with bounded range and degree gives this condition by bounding the commutator with $R$ on the fixed-particle sector. A fixed initial region suffices.

We need a tail estimate. If $K$ answer cells cover mass $1-u$, set $\lambda=(1+T)^{-1}$. Group the rest into a final cell, then resolve its configurations using the comparison distribution proportional to $\exp(-\lambda R)$. Nonnegativity of relative entropy gives

$$
H(p_T)\le \log_2(K+1)+\lambda\,\mathbb E R/\ln 2+u\log_2 Z,\quad
Z=\sum_z e^{-\lambda R(z)}\le C_0(1+T)^b .
$$

Indeed the conditional entropy on that tail is bounded by its conditional mean cost divided by $\ln 2$ plus $\log_2 Z$. The partition sum follows by multiplying $b$ geometric sums with finite internal multiplicity. The zero-mass case needs no conditional law.

Suppose the actual state on the algebra of lasting answers is concentrated on countably many atoms. For every $\eta>0$, some fixed $K$ of them carry probability at least $1-\eta$. Any limit partition puts those atoms in at most $K$ cells. At the deadline the corresponding physical cells therefore leave $u\le\eta+e_T$. Divide the bound by $\log_2 T$, then send $\eta$ to zero. Every reliable family has $H(p_T)=o(\log T)$.

This includes a countable tree which eventually stops making new permanent distinctions almost surely, provided it exhausts the lasting answers. The rival can have a different clock and infinite mean time to its last split. Loss of one particular bearer does not establish the premise.

## 4. Constructing the records in the pulse

Use the three-particle programme of [note 17](../Returning-Pulse-r1/Returning_pulse.md) and the fourth particle of [note 18](../Autonomous-Pulse-r1/Autonomous_pulse.md). The relay is fixed, the reflector moves outward, the pulse returns, and the cursor performs a reversible sweep. A logical encounter with number $j$ leads to $2j+b$ where $b$ is a fair bit. In binary the return appends the answer. The time of return is determined by the earlier answers. There is no physical register accumulating digits.

**Spatial resolution used here.** Distinguish the propagation lanes, bank and cursor direction as well as the lattice cell. One explicit realisation places each finite mode of each particle on its own subsite in a fixed size cell. Relabel a basis vector $|x,\ell\rangle$ as $|cx+\ell\rangle$ with fixed $c$ larger than the number of modes. Conjugate the local Hamiltonian by this encoding. It keeps the particle count and spectrum and replaces a range $R_0$ by at most $cR_0+c-1$. Occupation of these subsites now resolves the modes. This is a physical choice of lattice geometry. The single-date result of [note 19](../Shared-Records-r1/Shared_records.md) used coarser positions. That result alone would not justify full prefix recovery.

On the legal cursor path, let $m\ge0$ denote progress and $V_m$ the data unitary through those controller edges. The transformation $W=\sum_m |m\rangle\langle m|\otimes V_m$ gives

$$
U_s=W\big(e^{-isH_c}\otimes I_{\rm data}\big)W^\dagger,\qquad
m(n)=n(n+2).
$$

Here $H_c$ acts on the cursor path and its finite thermal component in units of $J$. The initial state has $m=0$ and data $\xi$. Every occupied data configuration at a given $m$ identifies its past label prefix. At a logical boundary, position, direction and stage recover the earlier departure or waiting time. Between boundaries the two banks distinguish processed from unprocessed modes, and the return pass is a permutation. A split at the reflector has one occupied input and two outputs with disjoint supports from every other prefix. These are properties of the actual update checked in notes 17 and 18.

The first $r\ge1$ bits have been generated on every path once

$$
n_r=3\cdot 2^r-5,\qquad m_r=n_r(n_r+2).
$$

The last node of depth $r-1$ has number $2^r-1$ and splits at tick $3(2^r-1)-2$. For a word $w$ of length $r$, define one fixed diagonal question $P_w$. At $m\ge m_r$ it accepts precisely those occupied basis configurations descending from $w$. It vanishes at earlier $m$ and on configurations outside the programme. Complete the partition by a residual answer.

### Why a strong limit exists

At each $m$ pull the accepted data subspace back by $V_m^\dagger$ and call its projector $B_{w,m}$. It is zero below the threshold. These projections increase with $m$. Indeed every accepted configuration is sent into the span of its accepted descendants by the next gate. Even when a parent splits, its image is a single vector inside that larger span. Their strong limit $B_w$ projects onto the closed union. Different words at one depth have orthogonal limits. After both child thresholds have been crossed their union exhausts the parent's occupied descendants, giving $B_w=B_{w0}+B_{w1}$.

The clock escapes every fixed finite initial segment in probability for every square-summable input. In its sine representation the cold band is $-2\cos k$. With the reversible stall and fixed coupling $\gamma=g/J>0$ the two hot bands, up to a constant, are

$$
-\cos k\ \pm\sqrt{\cos^2 k+\gamma^2},\qquad 0<k<\pi .
$$

Each derivative is positive in the interior. Changing variables to energy makes any fixed-site amplitude a Fourier transform of an integrable function, which tends to zero. Finite sums of product vectors are dense. On a product vector the squared error in replacing $B_{w,m}$ by $B_w$ is an average against the clock weights of a bounded sequence tending to zero. Escape makes this average vanish. Consequently

$$
\boxed{\operatorname*{s-lim}_{s\to\infty} U_s^\dagger P_w U_s
=W(I_{\rm clock}\otimes B_w)W^\dagger=Q_w .}
$$

This holds on the legal clock sector with arbitrary data. It also holds in the direct sum of the two thermal sectors. On the actual preparation $\|B_w\xi\|^2=2^{-r}$, since this is already the descendant weight for every $m\ge m_r$. The residual limit has zero weight. Thus the commuting limits give exactly the fair binary cylinder law for every finite word. The entire limiting record is diffuse. The finite-rank obstruction of Part II applies to exact finite-time histories, whereas the projections here are limits taken at infinity.

### How quickly the bits become available

Let $q_r(s)$ be the probability of $m<m_r$ on the unobserved state at time $s$. At later clock indices all the words have equal weight and the actual and ideal labelled vectors agree on $\xi$. Below the threshold the entire physical answer is residual while the ideal weight lies in the words. Hence at any date

$$
\sum_a\|(P_a(s)-Q_a)\psi\|^2=2q_r(s),\qquad
H(p_s)=h_2(q_r(s))+(1-q_r(s))r .
$$

Choose $r(T)=\lfloor\tfrac12\log_2 T-\log_2\log_2 T\rfloor$ for large $T$. Then $m_r=O(T/(\log T)^2)$. In either thermal sector $\sup_{s\ge T}q_r(s)\to0$. To see this remove intervals of width $\delta$ at the two band endpoints in the initial sine wave. They have squared norm $O(\delta^3)$. On the remaining compact interval the minimum speed is positive. For $m<m_r$ and $s\ge T$, the phases with slopes shifted by $\pm(m+1)/s$ stay away from stationary points for large $T$. One integration by parts bounds each amplitude by $C_\delta/s$. Summing squares costs $O_\delta(m_r/T^2)$. First take $T$ large, then $\delta$ small.

This proves reliability and $H(p_T)/\log_2 T\to1/2$ without any monitoring of progress during the run.

## 5. Why the clock cannot inflate the coefficient

To prove the matching upper bound, consider **any** reliable family of stationary occupation questions, even ones designed to extract additional distinctions from the clock. We need two estimates.

**How many configurations occur?** For fixed $A>0$ take the set $\mathcal C_T$ of basis configurations on the programme with $m\le AT$. Its size is at most $C_A T^{3/2}$. At each $m$ there are $O(1+\sqrt m)$ occupied data configurations and a finite thermal multiplicity. The norm of the commutator of $H_c$ with the clock index is at most two, so $\mathbb E M_s\le2s$ for the initial clock at the origin. For $T\le s\le2T$ the probability outside $\mathcal C_T$ is at most $4/A$. With the clock alone, $|\mathcal C_T|=O_A(T)$.

**How long can an amplitude occupy one configuration?** Let $G_\delta$ remove small energy neighbourhoods of the finitely many band endpoints, using a spectral projection of the full generator on the legal sector. Write $b_\delta=\|(I-G_\delta)\psi\|^2$. Then $b_\delta\to0$ and $G_\delta$ commutes with every limit $Q_a$. For any basis configuration $z$ in this sector and any vector $\phi$,

$$
\int_{\mathbb R}|\langle z|U_s G_\delta\phi\rangle|^2\,ds
\le C_\delta\|\phi\|^2 .
$$

To verify the uniform constant, conjugate by $W$. A basis configuration becomes one clock basis vector times one normalised data vector. The sine wave at site $m$ is uniformly bounded independently of $m$. On each retained band, change variable from $k$ to energy in the amplitude integral. Plancherel bounds the integral of its square by a constant times the momentum integral of the squared vector divided by the band speed. The retained speeds are bounded below. Sum over the finitely many bands using Cauchy–Schwarz. The bound is independent of the data vector, site and deadline. A finite purification reference only multiplies the counting constant.

**Count the answers that can keep their weight.** For the question at deadline $T$, let $S_a$ be the set of configurations in $\mathcal C_T$ assigned to $a$. Call a cell small when $|S_a|\le cT$ for some fixed $c>0$. Sum over all small cells and average over $s\in[T,2T]$. In the amplitude of each such cell replace the actual projected vector by $U_s Q_a\psi$, then remove its excluded energies. Restriction to $S_a$ can only decrease the two errors. Their summed squared norms are bounded by $e_T^2$ and $b_\delta$, respectively, because the $Q_a$ commute with the cutoff. The remaining contribution satisfies

$$
\frac1T\sum_{a\ {\rm small}}\sum_{z\in S_a}
\int_T^{2T}|\langle z|U_sG_\delta Q_a\psi\rangle|^2\,ds
\le c C_\delta\sum_a\|Q_a\psi\|^2=c C_\delta .
$$

The squared norm of three summed vectors is at most three times the sum of their squared norms. Include the probability outside the cutoff and use the fact that every $p_s$ is within $e_T$ of the same limit law. The total probability of small cells **at the deadline** obeys

$$
u_T\le 4/A+3(e_T^2+b_\delta+cC_\delta)+2e_T .
$$

Choose $A$ large, then $\delta$ small, then $c$ small and finally $T$ large. The right side can be made arbitrarily small. The number of remaining cells is at most $|\mathcal C_T|/(cT)=O_{A,c}(\sqrt T)$. Apply §3's tail estimate to the actual configuration distribution. Its mean displacement is $O(1+T)$ since positions are bounded by a constant times $1+\sqrt m$ on the programme. We obtain

$$
\limsup_{T\to\infty}\frac{H(p_T)}{\log_2 T}\le\frac12 .
$$

With only a clock, the same calculation gives $O_{A,c}(1)$ remaining cells and a zero coefficient. The proof puts no prior ban on counting the controller. Its contribution is limited by how long an answer can remain available.

## 6. Scope

This is a comparison of **lasting** physical records. For the specified model it gives a compatible classical law, its sharp leading rate of access and an advantage over each fixed atomic rival. In particular the gap beats any finite offset. It does not establish that every effect worth admitting leaves such a record. A temporary intervention can change the world before every trace of its origin has become inaccessible.

The model uses an unbounded initially empty line, a prepared cursor, bounded finite-range dynamics, the fixed resolution in §4 and a finite reversible thermal fault. The questions are functions of the full spatial configuration. Recognising them with a local apparatus may have a substantial cost. A machine with an external time reference, a sustained heat bath, arbitrary faults, or a rival that keeps producing new records after a particular relation dies requires a different comparison. None of the proofs awards a preference to a particular bearer.

[Back to Quantum Omega](Quantum_Omega.md) · [Numerical checks](checks.txt)
