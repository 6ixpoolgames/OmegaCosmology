# Can the dying walk beat the persistent circuit in a finite physical system?

*Omega Cosmology · research note 16 · 14 December 2026*

**Any fixed finite stretch of the comparison can be implemented by an ideal local circuit with a finite supply of prepared matter. A single autonomous device with fixed finite memory cannot realise either of the two laws for all time.** Even when there is unlimited room for propagation, the rare histories responsible for the walk's lead place a much stronger demand on a quantum realisation than the mean breadth suggests.

The distinction between finite memory, finite energy, finite time and a finite number of particles is essential. They impose different restrictions. We use a fixed duration per tick throughout.

## 1. What the proposed experiment must reproduce

In [note 15, §6](../Consequential-Persistence-r1/Consequential_persistence.md) A must respond to a fresh fair binary difference at ticks $1,4,9,\ldots$. Every response succeeds. B starts at zero, takes independent fair nearest-neighbour steps and becomes inert at the first positive return time $T$. All later events in B are determined by the prefix through $T$. At horizon $n$ the breadths in bits are

$$
H_A(n)=\lfloor\sqrt n\rfloor,\qquad
H_B(n)=\mathbb E\min(T,n)\sim \sqrt{8n/\pi}.
$$

The walk returns almost surely but has **infinite mean return time**. Both facts matter. At an even horizon $n=2m$ its survival probability is $s_n=\binom{2m}{m}/4^m$. The same probability holds at $2m+1$. Hence $s_n\sim\sqrt{2/(\pi n)}$. Every still-moving history has probability $2^{-n}$, so the number of such histories is exactly

$$
N_{\rm live}(n)=2^n s_n,\qquad
\log_2 N_{\rm live}(n)=n-\tfrac12\log_2 n+O(1).
$$

At one million ticks the **mean** breadth of B is about 1,596 bits. Conditional on still moving, the breadth is 999,989.71 bits. The rare surviving histories alone contribute $n s_n$ bits to the unconditional entropy, asymptotically half the total. The other half comes from completed excursions.

## 2. Finite space and finite memory

### Change only the boundary

Let B move on a ring of $L\ge3$ sites with the same local steps and stop at its first return. The expected time to hit zero starting at $i$ is $u_i=i(L-i)$, from $u_0=u_L=0$ and $u_i=1+(u_{i-1}+u_{i+1})/2$. Thus from zero,

$$
\mathbb E T_L=1+u_1=L,\qquad H_{B,L}(n)=\mathbb E\min(T_L,n)\le L .
$$

By tick $L^2$, A has made $L$ draws, and B has made strictly fewer than $L$ in expectation. There is still positive probability of returning later. A stays ahead if it keeps the acquired distinctions and B never restarts. A only needs to follow its original schedule through this finite date for that comparison. This calculation grants B a perfect stopping device and counts just the stipulated histories. Section 3 examines that grant.

For each fixed $n$, choosing $L>n$ reproduces the infinite-line walk through that date. For each fixed $L$, waiting long enough reverses the comparison. Taking a larger experiment at each date answers a different question from following one experiment indefinitely.

| Horizon | A | B on a ring of 100 sites | B on the line |
|---:|---:|---:|---:|
| 100 | 10 | 15.92 | 15.92 |
| 10,000 | 100 | 99.42 | 159.57 |
| 1,000,000 | 1,000 | Below 100 | 1,595.77 |

The entries are in bits. The last row continues A's original schedule for comparison. For the ring entry use the rigorous ceiling, since rounding to two decimals would display 100.

### A return-time bound without walls

Suppose the motion before the first return is that of a stationary process with a normalised invariant law $\pi$, launched from that law conditional on a return set $E$ of positive measure. Then

$$
\mathbb E[T_E\mid X_0\in E]\le 1/\pi(E).
$$

For a direct proof take the events that the last visit to $E$ up to the present was exactly $j$ ticks ago. They are disjoint. Stationarity gives each probability $\Pr_\pi(X_0\in E,T_E>j)$. Summing proves the bound. Equality holds in the ergodic case by [Kac's recurrence theorem](https://www.math.unipd.it/~ponno/docs/AM1%26MH/LN_2012.pdf#page=43).

For a Markov process started instead from a preparation $\mu$ on $E$ with density $d\mu/d\pi\le K$, the same integral bounds the mean by $K$. This requires a bound on the preparation relative to equilibrium. A singular launch, an arbitrary first passage to a different set, or a changing external drive needs a separate argument. The free walk on the whole integer line has no uniform equilibrium probability to normalise. Finite energy alone does not supply one.

### A finite controller cannot hide the tail in unobserved states

Allow internal randomness, hidden states and even quantum memory. Include all the persistent memory of the source, controller and clock. Suppose a fixed linear map $Q$ advances the unnormalised state conditional on still being active, so $s_n=\operatorname{tr}(Q^n\rho)$ in the quantum case. Classically $Q$ is a substochastic transition matrix with the sum of entries replacing the trace. For example $Q$ can include all active outcomes of a repeated quantum instrument. Assume the dimension of this linear representation is finite.

If $s_n\to0$, positivity gives $\|Q^n\rho\|_1\to0$. On the span of $\rho,Q\rho,Q^2\rho,\ldots$, powers of $Q$ therefore tend to zero on every basis vector. In finite dimension they tend to zero in operator norm. Some power contracts that span by a factor below one. Iterating in blocks gives $s_n\le C a^n$ for constants $a<1$ and finite $C$. In particular the mean lifetime is finite.

**An autonomous finite memory cannot have both almost certain closure and the tail required by B.** This proof needs no surviving archive of trajectories. It still applies if the same memoryless source of fresh noise is freely available on every tick. An external timer with an unbounded count, or a bath retaining unbounded predictive memory, changes the premise.

A has a separate problem. Let $v$ be any initial state in a finite linear representation, $P$ its fixed unconditional evolution and $f$ a linear readout of the probability of a challenge. The sequence $fP^jv$ satisfies a linear recurrence of order at most the representation dimension by Cayley–Hamilton. Once that many successive entries vanish, all later entries vanish. Gaps between square ticks are arbitrarily long and followed by a certain challenge. A fixed finite autonomous controller cannot supply that exact schedule either.

## 3. What does it cost to stop?

In a thermal Markov model with equilibrium weights $\pi_i>0$ and detailed balance $\pi_iP_{ij}=\pi_jP_{ji}$, a permitted transition into a state has a permitted reverse. An absorbing state with incoming transitions violates that condition. This applies to the specified dynamics at equilibrium. Driven systems, exported records and effectively irreversible transitions at other scales require their own models. See [Maes on local detailed balance](https://arxiv.org/abs/2011.09200).

For an explicit model keep the ring. Place zero at energy zero and all other sites at energy $\Delta\ge0$. From each other site move as before. From zero leave with probability $r=e^{-\beta\Delta}$, choosing either neighbour equally, and otherwise stay. Here $\beta=1/(k_{\rm B}T_{\rm bath})$. Launch the first excursion separately. The post-launch matrix obeys detailed balance with weights $1,r,\ldots,r$. For $r>0$ its stationary history entropy per tick is

$$
h_{\rm ring}=\frac{h_2(r)+Lr}{1+(L-1)r}.
$$

The walker eventually departs again with probability one. For a probability at least $1-\epsilon$ of remaining at rest for $m$ ticks following a return, this particular trap needs

$$
\beta\Delta\ge-\ln\!\left[1-(1-\epsilon)^{1/m}\right].
$$

One million ticks with 99% reliability require about $18.42$ in these units. No fixed finite depth gives permanent closure in this model. Its positive stationary path entropy coexists with zero equilibrium entropy production. Multiplying a count of random steps by $k_{\rm B}T_{\rm bath}\ln2$ would be unjustified. [Landauer's principle](https://arxiv.org/abs/1306.4352) concerns entropy reduction in an erasure process under specified thermodynamic conditions.

The ring is an effective thermal model. If the bath remains active after the visible walker stops, the complete field may still be generating distinctions. A calculation that stops counting the bath on the date of return cannot establish whole-field extinction.

## 4. A bound that survives changes to the walk

The original reversal depends on the amount of historical variety that can be realised on a long excursion. We can bound this without assuming fair steps or even a random walk.

Let $T$ be a closing time after which the continuation is determined. Suppose $\Pr(T>t)\le C/\sqrt{1+t}$. Let $K(t)$ bound the number of distinguishable histories through $t$ ticks, including all the physical degrees of freedom in the comparison. A common independent background can first be cancelled. Write $f(t)=\log_2 K(t)$. The following result concerns a bound on **histories**, which needs physical justification. A bound on the number of current positions will not do.

Set $U=\min(T,n)$. Given $U=t<n$, the entire record is specified by its prefix through $t$. At $t=n$ use the full prefix. Therefore

$$
H_B(n)\le H(U)+\mathbb E f(U).
$$

The first term is bounded uniformly. Compare the law of $T$ with the normalised reference probabilities proportional to $(1+t)^{-2}$. The cross entropy is a constant plus $2\mathbb E\log_2(1+T)$, finite by the tail bound. Grouping all late times into one cannot increase entropy.

**Theorem.** If $f(t)=o(t)$, then $H_B(n)=o(\sqrt n)$. Indeed $f(t)\le C_\epsilon+\epsilon t$ for any $\epsilon>0$ with a suitable constant, and $\mathbb E U=O(\sqrt n)$. Divide by $\sqrt n$ and let $\epsilon$ decrease to zero.

A more quantitative version follows by summing $[(t+1)^\alpha-t^\alpha]\Pr(U>t)$. For $0<\alpha\le1$ and $f(t)=O(t^\alpha)$ we get

| Growth of the upper bound on bits for a history family | Upper bound on B's mean breadth |
|---|---|
| $\alpha<1/2$, including a logarithmic bound | $O(1)$ |
| $\alpha=1/2$ | $O(\log n)$ |
| $\alpha>1/2$ | $O(n^{\alpha-1/2})$ |

If A can sustain $\lfloor\sqrt n\rfloor$ bits, every sublinear bound of this kind on B destroys the reversal. Whether A can be sustained still needs checking. A slower fall in the probability of survival would change the result.

## 5. Physical settings in which history capacity is bounded

### Quantum histories with exact decoherence

Take the complete closed system, with the controller, any ancillas and the environment included. In a family of exactly decoherent histories, the branch vectors $C_x|\psi\rangle$ for distinct histories are orthogonal. For a mixed initial state of finite rank $r_0$ purify by a reference of dimension $r_0$. If the final physical branch vectors occupy a subspace of dimension $D(t)$ before adjoining that reference, then

$$
K(t)\le r_0 D(t).
$$

This is the rank argument of [Diósi](https://arxiv.org/pdf/gr-qc/9409028#page=3). It needs no readable diary. It does require orthogonality in the full system. In particular it cannot be transferred to an arbitrary classical stochastic trajectory by counting the internal states of a particle. With a pure initial state and exact records of the walk through $n$ steps, the live histories alone require $\log_2 D(n)\ge n+\log_2 s_n$.

There is a robust variant for records actually retrievable. For $M$ equiprobable live paths encoded in states $\rho_j$ on a $D$-dimensional space, any decoder with effects $E_j$ has mean success at most $\sum_j\operatorname{tr}(E_j)/M=D/M$, since $\rho_j\le I$. A fixed nonzero success fraction still requires dimension proportional to $M$. This variant asks for a readout, which is stronger than the book's general use of a history.

### Finite carriers with room to move

Take at most $k$ particles with a fixed number of internal levels on a $d$-dimensional lattice. Start in a bounded region. Allow local motion with a strict maximum number of lattice spacings per tick. Outside those particles the rest is fixed and carries no trail. The number of sites available by tick $t$ is $O((1+t)^d)$. Even treating all carriers as distinguishable, the dimension is at most $C(1+t)^{dk}$ with a constant for internal levels. Exact quantum histories then have at most $O(\log(1+t))$ bits of capacity. Section 4 bounds B's mean by a constant. This model also excludes the indefinite square-tick circuit. An indefinitely growing medium that can store the trail would change the resource count.

### Allow arbitrarily soft radiation

Consider an ideal free boson model with a finite number $g$ of species, no free zero modes, and accessible mode energies at tick $t\ge1$ bounded below by $a\|\ell\|_1/t$ for positive integer vectors $\ell$ in dimension $d$, with $a>0$. A massless field in a box of side proportional to the elapsed time with fixed boundary conditions and no zero mode is an example. This gives the system growing room even as we hold the excitation energy budget $E$ fixed. We assume this mode count bounds all available record carriers apart from polynomial factors. It is a spectral assumption, not a theorem about all space-times.

Under a **hard** energy bound on the branch subspace, let $D_E(t)$ be the number of states at energies up to $E$. Counting by the Gibbs partition function gives, for any $\beta>0$,

$$
\begin{aligned}
\ln D_E(t)&\le \beta E+\ln Z_t(\beta),\\
\ln Z_t(\beta)&\le g\sum_{j\ge1}\frac{(e^{ja\beta/t}-1)^{-d}}{j}
\le g\,\zeta(d+1)\left(\frac{t}{a\beta}\right)^d .
\end{aligned}
$$

The first inequality counts each state below $E$ with weight at least $e^{-\beta E}$. The second expands $-\ln(1-e^{-\beta\varepsilon})$ per mode and sums geometric series. Balancing the terms in $\beta$ bounds $\log_2 D_E(t)$ by a constant times $(Et/a)^{d/(d+1)}$ for positive $E$. This is a direct state count. For the related entropy maximisation under a mean energy constraint see [Winter, §IV](https://arxiv.org/pdf/1507.07775#page=7).

In three spatial dimensions the bound is $O(t^{3/4})$. Applied to the return tail in §4 this gives

$$
\boxed{H_B(n)=O(n^{1/4})}.
$$

There is room under this upper bound on available state space for a permanently active A to generate $\sqrt n$ bits. The bound does not construct A. In this model, reproducing the **exact** set of live B histories at fixed tick duration requires an energy ceiling growing at least linearly with $n$, by comparing $n-O(\log n)$ to the state count.

A bound on mean energy alone does not justify a hard cutoff. There is a useful weaker assumption than a cutoff. Suppose the initial state is pure, the histories exactly decohere, and the probability-weighted mixture of normalised branches at each horizon has a uniformly bounded **second energy moment**. Split the closing times $U$ into bins $t/2<U\le t$ at dyadic scales, truncating the final bin at $n$. A bin of probability $p$ has $p=O(t^{-1/2})$. At its end, its conditional mean energy is at most $C/\sqrt p$ by Cauchy–Schwarz. Orthogonality gives the conditional Shannon entropy as the quantum entropy of that mixture. The Gibbs entropy bound $S\ln2\le\beta\bar E+\ln Z_t$ gives a contribution after multiplying by $p$ of at most $C' t^{3/4}p^{5/8}=O(t^{7/16})$. Sum over the geometric scales and include the bounded entropy of the bin label. This gives $H_B(n)=O(n^{7/16})$, still below the square-root order. The energy moment is required for the branch mixtures, which need not equal the undisturbed state after inserting arbitrary projections.

## 6. A finite local implementation and its control

For a chosen finite horizon $N$ use a board of $N+1$ rows, one for each time, with columns $-N,\ldots,N$. Every site has a fixed finite set of blank registers. A front moves from one row to the next and at most one column sideways. The same board, gates and time slots are available to either option. One initial mode bit is set deterministically. Copy it forward with the front. A fixed local mark at each square row specifies the challenge schedule. A mark at column zero supplies the return test.

At an enabled site rotate a fresh binary register by a Hadamard. In B its label sends the next signal along one of two diagonal paths. A returning signal at column zero after launch sends no further signal. In A the new label selects the matching contact on a marked row and the signal continues to the next row. All unvisited registers stay blank. Retain the source registers and use reversible controlled flips into blank destination rails. With separate incoming rails, every gate has a bounded local neighbourhood and a constant number of layers suffices per row. Retaining the inputs is what allows the update, including stopping, to be completed to a unitary. Different generated strings remain orthogonal and have the required products of fair Born probabilities. Nothing is drawn on unused rows of a stopped branch.

This is an ideal finite circuit with $O(N^2)$ prepared sites and an externally scheduled finite sequence of local layers. Degenerate logical energies at the endpoints are compatible with the gates. Preparation, control, time and blank memory are resources. The construction does not derive its clock from a thermal system or exhibit a self-contained eternal apparatus. The comparison is exact for the stipulated records. A finite implementation can leave a finite lead that persists if all subsequent conditional breadths agree.

**Control.** Generate a fair bit on each row under both policies whether or not the signal uses it. Retain those bits as independent physical records. The observed device histories have exactly the original laws. The complete breadth is now $N$ on each side, because every other record is a deterministic function of those $N$ bits and the known setting. This is why one must specify how the randomness arises before assigning the walker a whole-field advantage.

## 7. Verdict

The infinite reversal is a counterexample for the stipulated stochastic law. It fails as an autonomous fixed finite-memory experiment, as a first return under the bounded equilibrium preparations above, and as an exactly decoherent family under either of the finite-resource carrier models. Locality by itself permits the walk. Finite energy by itself leaves the accessible spectrum unspecified. An infinite medium, an unbounded external clock, fresh low-entropy registers or a different physical status for stochastic histories would each require another comparison. A common slowing of both clocks could also change the spatial and energy budgets per draw.

The result narrows the physical objection to the ethical argument. It does not prove that preserving a particular relation universally maximises lushness. A finite model can lose both sources of fresh branching, a thermal successor can remain active, and a deterministic relation can persist at lushness one.

The [verification code](verify.py) and [results](checks.txt) cover the ring, leakage, first-return histories, finite circuit records and state-count inequalities.
