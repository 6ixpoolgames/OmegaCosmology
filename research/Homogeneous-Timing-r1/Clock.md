# Running the comparison with its own clock

*Supplement to [research note 25](Homogeneous_timing.md) · 14 December 2026*

The [uniform circuit](Machine.md) has exact histories at discrete ticks. Here a time-independent Hamiltonian generates its progress. We prove the reversal for two different observables.

1. Resolve every occupied position and mode, including the clock, at one common physical deadline.
2. Ask for a common prefix whose answers become reliable at that deadline and remain reliable at all later times. These prefixes have a compatible limiting probability law.

The first result charges every occupation distinction. The second addresses the possibility that the effect is entirely clock dispersion. Neither assumes a succession of nondisturbing measurements of the clock.

## 1. A uniform local Hamiltonian

Use the sweep of [note 18](../Autonomous-Pulse-r1/Autonomous_pulse.md) with a change of cell size. A block contains seven sites. The reflector is then at the left edge of block $n$ at the start of simulated tick $n$. In a legal run all occupied sites then lie in blocks $0,\ldots,n$. The reflector is never passed by the pulse. The head and markers move by at most one site per tick and start no farther than site one. The base is stationary. Even at tick zero all data fit in the initial block.

Use a permanent origin marker and the reflector position as clock landmarks, with one additional cursor. Treat the rotor and control as data. Give every movable or internal data mode two banks. A rightward cursor processes one whole block, applying its local collisions to bank zero and swapping each resulting mode with the bank-one mode at its streaming destination. Each destination mode has a unique source. The displacement is at most two blocks. This operation has a local unitary completion even on unused data. Neither the origin landmark nor the reflector landmark is sent through a data bank.

At the reflector the cursor processes its block, then advances with the reflector by one block and turns left. On the return pass it interchanges the two banks in each visited block including the new endpoint and the origin. At the origin it turns right in place. The new data all lie in the swept interval on a legal run. Only the cursor moves on ordinary sweep edges. To isolate the path, prohibit a rightward ordinary step into the origin, a leftward ordinary step into the reflector, and a turn at the origin in the presence of the reflector. Thus the initial right-facing coincidence has no predecessor. Each subsequent reachable clock position has exactly the previous and next edges.

After $n$ ticks the cursor has traversed $m_n=n(n+2)$ edges, since a tick costs $n+1$ outward and $n+2$ return edges. Its progress $m$ is determined by the cursor, reflector and direction. No gate consults a stored tick index. Write $G_m$ for the gate on the next edge, $V_0=I$ and $V_{m+1}=G_mV_m$. With the cursor on the legal path let

$$
S=\sum_{m\ge0}|m+1\rangle\langle m|\otimes G_m,\qquad H=-J(S+S^\dagger),\qquad J>0.
$$

The sum specifies the action in path order. Physically each term is a bounded-range hop controlled by the local landmarks and direction, with its adjoint. The same terms occur in every block. Vacuum away from the cursor needs no preparation. There is a fixed number of particles. The spectrum on this sector is contained in $[-2J,2J]$ and a constant shift by $2J$ puts it above or at zero. The dynamics conserve the generating Hamiltonian. The control states and vacuum geometry are ideal resources. Finite interaction range in continuous time permits small propagation tails, as in [Lieb–Robinson bounds](https://arxiv.org/abs/1810.02428).

This is the Hamiltonian clock construction discussed by [Nagaj](https://arxiv.org/abs/0908.4219) and [de Falco and Tamascelli](https://arxiv.org/abs/quant-ph/0604067). With $W=\sum_m |m\rangle\langle m|\otimes V_m$, conjugating by $W^\dagger$ removes all the gates from the clock. Put $s=Jt/\hbar$. From clock position $\ell$ and a data vector $\eta$ the state at elapsed time $s$ is exactly

$$
\sum_{m\ge0}K_{m\ell}(s)|m\rangle\otimes V_m V_\ell^\dagger\eta,
$$

where $K$ is the free half-line propagator. The clock distribution is independent of the data and programme.

## 2. The clock seldom falls many rounds behind

Let $M$ have law $|K_{m\ell}(s)|^2$. With $F_d=i^d J_d(2s)$, reflection in the forbidden site $-1$ gives

$$
K_{m\ell}=F_{m-\ell}-F_{m+\ell+2}.
$$

Indeed $F$ is the full-line kernel by Fourier transformation, $F_{-d}=F_d$, and the difference has the correct initial condition and vanishes at site $-1$. See the [Bessel integral formulas](https://dlmf.nist.gov/10.9). The [recurrence](https://dlmf.nist.gov/10.6) gives $F_d-F_{d+2}=i^d(d+1)J_{d+1}(2s)/s$. Telescope over $d=m-\ell,m-\ell+2,\ldots,m+\ell$. For any positive integer $L$,

$$
\boxed{\Pr(M<L)\le(\ell+1)^2\left(\frac{L+\ell}{s}\right)^2.}
$$

For each of the $\ell+1$ terms the norm on $0\le m<L$ is at most $(L+\ell)/s$, since $\sum_{j\in\mathbb Z}J_j(2s)^2=1$ by Parseval or the [Bessel sum identity](https://dlmf.nist.gov/10.23). Apply the triangle inequality. In particular $\Pr(M<L)\le(L/s)^2$ from the origin.

The commutator with the position operator has norm at most two in clock units. Thus $\mathbb E M\le\ell+2s$. For fixed $\ell$ these estimates imply

$$
\mathbb E\left|\log\frac{1+M}{1+s}\right|=O_\ell(1)\qquad(s\ge1).
$$

For the positive log tail use Markov's inequality at ratio $e^u$. For the negative tail the event $1+M<(1+s)e^{-u}$ is empty when the right side is at most one. Otherwise take $L$ the integer part of that right side. Then $L+\ell\le(1+\ell)(1+s)e^{-u}$ and the boxed bound is at most $4(\ell+1)^4 e^{-2u}$. Integrate both tails over $u\ge0$.

## 3. All occupations at a common deadline

Let $H_P(k)$ denote the logical prefix entropy under programme $P$ and $\mathcal H_P(s)$ the Shannon entropy of the entire resolved occupation at a common elapsed time. The latter concerns a specified measurement distribution. The underlying pure state has zero von Neumann entropy throughout.

From launch, conditional on clock index $m$, the occupied data are exactly those after $m$ forward gates. All the prefix labels are distinct even partway through a sweep. The completed tick number is $\lfloor\sqrt{m+1}\rfloor-1$. By the deterministic time bounds in [the machine proof](Machine.md), the conditional entropy differs from $H_P(\lfloor\tfrac12\log_8(1+m)\rfloor)$ by a bounded amount. There can be an extra unfinished tick. Since $H_P$ changes by at most three bits per logical round, §2 yields

$$
\mathcal H_P(s)=H(M)+H_P(k_s)+O(1),\qquad
k_s=\left\lfloor\tfrac12\log_8(1+s)\right\rfloor.
$$

All entropies here are finite at finite $s$ by the mean bound and the finite alphabet. The term $H(M)$ is exactly the same for the two programmes. Subtracting proves the reversal for the full one-date occupation distribution. In the walk case the initial Early advantage is $A\sqrt{k_s}+O(\log k_s)$.

### Starting from an actual trigger configuration

Choose a fixed occupied prefix $w$ ending with the trigger at round $n$. Choose a cursor edge $\ell$ for that branch just after the trigger digit is written and before any response-dependent action. The two programmes have identical physical data there apart from the controllable selector. The control may be built to compute both flags in the same time and consult that selector only at a released-pair decision. The beginning and end of this interval are determined by the prefix. Initialise both continuations with the same hit configuration and clock position $\ell$, setting the response as the intervention. A triggered configuration is a basis outcome with positive weight at suitable finite times of the original propagation.

For every $m\ge\ell$, $V_m V_\ell^\dagger\eta$ is exactly the forward programme on that branch. All $m<\ell$ together involve only finitely many gates and bounded data entropy for this fixed start. Their weight tends to zero. Apply the same clock bound with fixed $\ell$. The entropy difference at time $s$ from the hit is the logical conditional difference at $k_s$ up to $O_w(1)$. Thus **Build wins by $c\log_2 k_s+O_w(1)$** from every such fixed state. The constant need not be uniform over the possible hits. Advancing the common origin of time by a fixed amount changes neither sign.

This is a physical continuation comparison. It requires no ability to select a different response on other branches. It does not assert that an unobserved quantum clock has a first classical arrival, or that continuously monitoring it is free.

## 4. A nested record without reading the clock during the run

There is also a comparison within the uninterrupted evolution. Use the lasting-answer criterion of [Quantum Omega III](../Quantum-Omega-r2/Autonomous.md). For each prefix length $r$ choose a common clock threshold $L_r$ by which all branches have generated at least $r$ digits. Take increasing thresholds with $L_r\le C\,8^{2r}$ by §1 and the uniform delay bound.

For a word $w$ of length $r$, define a fixed diagonal projector $P_w$ accepting all occupied descendants of $w$ at all $m\ge L_r$ and nothing earlier. Include the cursor index and both data banks in the spatial resolution. A residual answer completes the measurement. In the frame of $W$, at each clock position the data projector is $B_{w,m}=V_m^\dagger P_{w,m}V_m$. These projections increase with $m$. Every accepted configuration is carried into the span of its accepted descendants by the next forward gate, even when it splits. They have a strong limit $B_w$. At any fixed depth the limits are orthogonal and each parent's limit is the sum of its children's limits, since the corresponding equalities hold above both thresholds.

The clock escapes any fixed initial segment in probability by §2. This holds for any finite superposition of starting indices and hence by density for any square-summable input. On product states the squared error of replacing $B_{w,m}$ by $B_w$ averages a bounded sequence tending to zero against those escaping probabilities. By density the argument extends to the whole legal sector. Therefore

$$
\operatorname*{s-lim}_{s\to\infty} U_s^\dagger P_w U_s
=W(I\otimes B_w)W^\dagger=Q_w .
$$

The $Q_w$ commute, form a nested record, and give the logical word probabilities on the preparation. For any fixed completed hit prefix, conditioning on its limiting projector gives the ordinary conditional cylinder law. Above the prefix threshold this selects exactly the descendants with that prefix. Below it only finitely many gates are involved on this preparation. The same conclusion about the two signs follows.

### Accuracy at a finite deadline

With $q_r(s)=\Pr(M<L_r)$ from launch, the answer distribution is exactly the logical distribution with total weight $1-q_r(s)$, plus a residual of weight $q_r(s)$. There is no postselection. Its entropy is

$$
h_2(q_r(s))+(1-q_r(s))H_P(r).
$$

The sum of squared labelled vector errors relative to the limiting questions is $2q_r(s)$ on the preparation. At late indices the ideal and physical answer vectors coincide. At earlier indices the physical answer is residual and the ideal answers lie in the word slots.

For large $s$ choose

$$
r(s)=\left\lfloor\tfrac12\log_8\!\left(\frac{s}{\ln s}\right)\right\rfloor.
$$

Then $L_{r(s)}=O(s/\ln s)$ and $\sup_{u\ge s}q_{r(s)}(u)=O((\ln s)^{-2})$. The absolute entropy error is $o(1)$ since each digit carries at most three bits. This also holds for a fixed conditioned prefix, taking $r$ beyond its length. The clock is allowed to disperse and run backwards. No arbitrary sequence of sharp finite-time readings has been assumed.

## 5. Extent of the result

The full one-date calculation and the reliable-prefix calculation have different meanings. Their agreement on both signs is useful evidence within the model. A unique prescription for which histories count in our universe is a further question, as the [discussion of multiple quasiclassical realms](https://arxiv.org/abs/gr-qc/9404013) illustrates. The construction assumes an unbounded homogeneous line of finite-dimensional cells, perfectly maintained local couplings, fixed occupation resolution, and an isolated particle sector. It supplies no unlimited heat bath, fault tolerance, cosmological expansion or model of a local reader. The proof is an existence result for this Hamiltonian and these physical questions.
