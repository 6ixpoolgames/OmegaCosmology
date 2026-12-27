# A returning pulse with its own quantum clock

*Omega Cosmology · research note 18 · 14 December 2026*

**A fourth particle can run the returning pulse with a time-independent, finite-range Hamiltonian.** The particle acts as a moving controller. At each reading of its progress the data implement the prescribed logical operations exactly. At late physical times the available pulse labels have mean breadth asymptotic to half the logarithm of elapsed time, in dimensionless units. This remains true with a thermally excited component that can temporarily disable the controller.

The result concerns a physical readout of progress. The controller disperses and can travel backwards. There is no prescribed wall time at which it is certain to have just completed a given operation. Section 5 shows how accurately a growing prefix can be recovered. Section 7 distinguishes a finite hot component, repeated noise on a specified protected channel and general thermal damage.

## 1. What has to be implemented

In [note 17](../Returning-Pulse-r1/Returning_pulse.md) the relay receives a pulse on one of two contacts, uses the appropriate transfer to recharge and launches again. The reflector returns the pulse with a fresh superposition of two labels. The interval until the next return encodes the earlier label. Encounter numbers follow $s'=2s+b$, where $b$ is the latest label. The history is recoverable from the positions and internal modes at a completed logical tick. Write $h(n)$ for the breadth in bits of those histories through $n$ logical ticks. Then $h(0)=0$ and

$$
h(n)=\log_2(1+n)+O(1).
$$

Previously, all local scattering and movement operations advanced together at each tick. Taking particle number as a conserved energy did not provide a Hamiltonian that generated those operations.

We keep the unbounded initially empty line, the same three particles and their transferable excitation. Add one controller particle, called the cursor, and a second bank of modes for the one pulse. There is no separate clock cell left behind after a visit. The second bank is another internal label of the particle. Use $\hbar=1$ and hopping strength $J>0$. Physical time is $t$, with dimensionless time $\tau=Jt$. In ordinary units $\tau=Jt/\hbar$.

The method uses the Hamiltonian computer of Feynman. See [Nagaj on local clocks](https://arxiv.org/abs/0908.4219) and [de Falco and Tamascelli on cursor dispersion](https://arxiv.org/abs/quant-ph/0604067). The particular sweep, its resource bounds and the defect model below are the applications considered here.

## 2. A clock made of positions

The cursor starts on the relay facing right. At the start of logical tick $n$ the reflector is at site $n$ and the pulse is in bank 0 somewhere between the relay and reflector. These are invariant conditions of the working programme. At the first tick all particles coincide.

The following table gives **forward edges** of a graph of local configurations. The Hamiltonian will include every reverse edge. The cursor's direction is an internal state. A forward edge on the leftward sweep moves the cursor left.

| Cursor condition | Operation on the data | Change to clock positions |
|---|---|---|
| Rightward at $x$, away from the reflector | Apply the local scattering rule to bank 0, then send each mode to its destination in bank 1 | Advance cursor by one |
| Rightward at the reflector | Same operation, with the relay taking priority at the shared initial site | Advance reflector and cursor by one, turn cursor left |
| Leftward away from the relay | Swap both banks at the current site | Step left by one |
| Leftward at the relay | Swap both banks there | Turn right without moving |

Here “send” is a swap of bank 0 mode $q$ at $x$ with bank 1 mode $q$ at $x+v(q)$, where $v\in\{-3,0,3\}$. Each pair has a unique source. A newly written destination cannot be processed again as old data on the same sweep. At the end of the outward pass all occupied destinations of the working pulse are in $[0,n+1]$. The return pass thus restores bank 0 exactly. The gates are defined on the entire data space by local unitaries, including modes never occupied in a normal run.

Three local exclusions keep the inverse unambiguous. A rightward step away from the reflector may not enter the relay site. A leftward step may not enter the reflector site. The turn at the relay requires the reflector to be absent. In particular the initial configuration has no predecessor. At a legal leftward position coincident with the reflector, the only predecessor is the outward turn. The other leftward positions have a unique preceding step from their right. The rightward positions have their unique predecessor from the left or at the relay. No inverse edge from the reachable path enters a different clock path.

There are $n+1$ outward steps and $n+2$ return steps. The number of forward edges to the end of $n$ complete ticks is

$$
m_n=\sum_{a=0}^{n-1}(2a+3)=n(n+2),\qquad n(m)=\lfloor\sqrt{m+1}\rfloor-1 .
$$

The integer $m$ labels a configuration of the physical cursor and reflector. It is not stored in a register or supplied to any gate. The reflector replaces the end mark of a growing clock tape. The price of visiting distant sites is quadratic in the simulated tick count.

## 3. The generating Hamiltonian

Let $C_m$ denote those clock configurations and $G_m$ the unitary on the data at the forward edge from $m$ to $m+1$. On the accessible sector define

$$
S=\sum_{m\ge0}|C_{m+1}\rangle\langle C_m|\otimes G_m,\qquad
H_{\rm move}=-J(S+S^\dagger).
$$

The sum is a description in clock order. To implement it, at every lattice site put the four conditional hopping terms in §2 and their adjoints. Each term inspects the cursor, the presence of the relay or reflector locally and the adjacent guards, then applies its indicated gate. Its support extends at most three sites on either side. The cursor moves in the same matrix element as the gate. Empty sites away from the cursor do nothing. The local rule is independent of both $m$ and $t$. On the physical sector with one cursor the number of available edges is bounded. In the reachable clock sector $\|H_{\rm move}\|\le2J$. Adding a constant rest energy per cursor makes the energy bounded below by zero there without changing any probability.

The number of each species and the transferred charge of note 17 commute with these terms. Bare energy is conserved, and the full time-independent Hamiltonian is conserved as well. The initial localised clock and ordered programme are prepared resources. No control pulse is applied during evolution. Finite interaction range gives the usual effective propagation bound. Continuous time permits small tails beyond the effective cone. See [Nachtergaele, Sims and Young](https://arxiv.org/abs/1810.02428).

Write $V_0=I$ and $V_m=G_{m-1}\cdots G_0$ for $m>0$. In the basis defined by

$$
W=\sum_m |C_m\rangle\langle C_m|\otimes V_m,
$$

the gates disappear from the hopping term. Indeed $V_{m+1}^\dagger G_m V_m=I$. The operator $W$ is a change of description used in the proof, never a global physical control. Starting at $C_0$ with data $\psi$ gives the exact state

$$
|\Psi(t)\rangle=\sum_{m\ge0} a_m(t)|C_m\rangle V_m|\psi\rangle .
$$

The amplitudes belong to a uniform quantum walk on the half-line, starting at its endpoint. Moving backwards undoes an earlier gate. Two routes ending at the same $m$ implement the same ordered product because the inverse pairs cancel. Conditioning on the clock cannot introduce a wrong computation. It can reveal that less has been done than was expected.

## 4. A thermal fault that actually stops motion

Give the cursor an enabled state $R$ and a stalled state $D$. A two-level component travels with it. Both the defect and the component have excitation energy $\Delta>0$. Prepare the cursor enabled and prepare the component in its bare Gibbs state at inverse temperature $\beta$. Its excitation probability is $p=(1+e^{\beta\Delta})^{-1}$. We do not prepare the whole computer at equilibrium.

Let $P_R$ project onto the enabled state. Add a local exchange with strength $g>0$ and allow propagation only when enabled. Omitting the constant rest energies and conserved pulse charge, the Hamiltonian is

$$
H=H_{\rm move}\otimes P_R+
\Delta(N_D+N_e)+g\bigl(|D,0\rangle\langle R,1|+|R,1\rangle\langle D,0|\bigr).
$$

Identity factors are implicit. The excitation can enter the controller, blocking propagation altogether in that component of the state. It can also return. The Hamiltonian is bounded below by $-2J-g$ before the rest-energy shift. The exchange acts wherever the cursor is. It never consults the logical programme. The same $W$ still separates the data from the clock and defect dynamics.

The initially unexcited sector is the original walk. In the excited sector use the sine waves $\sqrt{2/\pi}\sin((m+1)k)$, $0<k<\pi$, on the half-line. Apart from the common $\Delta$ the matrix at $k$ and its eigenvalues are

$$
B(k)=\begin{pmatrix}-2J\cos k & g\\ g &0\end{pmatrix},\qquad
\lambda_\pm(k)=-J\cos k\pm\sqrt{J^2\cos^2 k+g^2}.
$$

Both bands propagate. Their derivatives are

$$
\lambda'_\pm(k)=J\sin k\left(1\mp\frac{J\cos k}{\sqrt{J^2\cos^2 k+g^2}}\right)>0
$$

in the interior. A strictly immobile band would trap part of the initial state forever. The reversible exchange prevents that here. The initial hot component has not been replaced by a statistical assumption of perfect repair.

For $g=J$ the long-time average stalled probability in the initially excited sector is

$$
\frac1\pi\int_0^\pi\frac{\sin^2 k}{1+\cos^2 k}\,dk=\sqrt2-1.
$$

This follows by averaging $\sin^2(t\sqrt{g^2+J^2\cos^2 k})$ in each two-state oscillation. The corresponding average for the Gibbs preparation is $p(\sqrt2-1)$. This is ensemble occupancy, with no claim about a continuously monitored trajectory.

## 5. What can be read at a late physical time?

Let $M_t$ be the result of a **single** clock reading at time $t$. No measurement is made during the evolution. Both thermal sectors satisfy, for each $0<\eta<1$,

$$
\Pr(M_t\le\tau^{1-\eta})\longrightarrow0,\qquad
\mathbb E M_t\le 2\tau .
$$

**Proof.** In the sine representation the initial packet is proportional to $\sin k$. The unexcited dispersion is $-2J\cos k$. In the excited sector the two projectors and their derivatives are bounded for fixed $g>0$. Remove the intervals within $\delta$ of 0 and $\pi$. Their total squared norm is $O(\delta^3)$ for all time. On the remaining interval each band satisfies $|\lambda'(k)|/J\ge c\delta$ for some fixed $c>0$. Writing the final sine as two exponentials adds terms $\pm(m+1)k/\tau$ to the phases. The derivative remains bounded away from zero by $c\delta/2$ for $m\le\tau^{1-\eta}$ and sufficiently large $\tau$ if $\delta=\tau^{-a}$ with $a=\min(\eta/2,1/8)$. Integration by parts gives a uniform amplitude bound $O(1/(\tau\delta^2))$ there. Summing squared norms proves an early probability bound of order $\delta^3+\tau^{-1-\eta}\delta^{-4}$, which vanishes. The commutator of the clock index with the hopping Hamiltonian has norm at most $2J$, giving the mean bound.

Consequently $\mathbb E\log_2(1+M_t)/\log_2\tau\to1$. The lower bound follows by keeping the probability above the cutoff and taking $\eta$ small. The upper bound follows from concavity. Since the physical sweep count grows as the square root of the clock index, the pulse breadth conditional on that reading obeys

$$
\boxed{\lim_{\tau\to\infty}
\frac{\mathbb E\,h(n(M_t))}{\log_2\tau}=\frac12.}
$$

One can read the last completed tick by reversing only the unfinished part of the sweep after finding the clock, or by decoding its basis records. This is an output experiment. Its statistics do not require postselecting a fast subensemble. Its readout cost would have to be included if an apparatus actually performed it.

**A direct test.** To have all $r\ge1$ first labels on every logical path requires $n_r=3\cdot2^r-5$ ticks and $m_r=n_r(n_r+2)$ controller edges. Query that prefix if $M_t\ge m_r$, otherwise record “early”. Conditional on availability each prefix has probability $2^{-r}$. For every $r=\lfloor(1/2-\epsilon)\log_2\tau\rfloor$ with $0<\epsilon<1/2$, the probability of “early” tends to zero. This follows from $m_r=O(\tau^{1-2\epsilon})$. The result is about the actual pulse labels, independently of the entropy in the clock reading itself.

For example three labels require 19 ticks or 399 clock edges. The finite calculations use $g=J$ and compare two sufficiently distant reflecting cutoffs in the numerical clock.

| $\tau$ | Chance three labels are available, unexcited | Initially excited | Mean pulse bits, initially excited |
|---:|---:|---:|---:|
| 256 | 0.738908 | Below displayed precision | 2.5154 |
| 1,024 | 0.996823 | 0.938432 | 3.3900 |
| 4,096 | 0.999951 | 0.997893 | 4.3289 |
| 65,536 | 0.999999988 | 0.999999423 | 6.2827 |

## 6. What is still missing from the history claim?

At a single date the joint entropy of clock and decoded pulse is $H(M_t)+\mathbb E h(n(M_t))$. For two machines using the identical clock law, with the same number of local operations per logical tick and unitary data gates independent of clock faults, the clock term cancels. If the rival's logical history is almost surely eventually deterministic, has the polynomial prefix bound of note 17, and can be decoded in the same way, its conditional output has $o(\log \tau)$ bits. To see this, bound its logical breadth by $C_\epsilon+\epsilon\log_2(1+n)$ and average over the clock. Hence the readout advantage diverges. This comparison does not include every possible autonomous Hamiltonian a rival could build.

The joint laws of snapshots at successive times need not form compatible prefixes. For small $t$ the chance to leave $m=0$ is $J^2t^2+O(t^4)$ in the unexcited sector. Inserting a clock measurement halfway changes it to $J^2t^2/2+O(t^4)$. The alternatives of moving in the first or second half had interfered. Treating them as separate classical events would change the experiment.

There is a useful intermediate guarantee. For a fixed requested prefix, group its distinct physical outputs at the first complete logical boundary into projectors. Pull them back through the known ideal product $V_{m_r}$ to the data space. In the $W$ description they can be copied coherently without touching the clock. This is a mathematical comparison operation, which could be nonlocal. Their probabilities on the initial data are uniform, and later prefix projectors refine the earlier ones on that state because different earlier words have disjoint descendants.

An actual conditional decoder agrees with the ideal copy on $m\ge m_r$ and says “early” elsewhere. Applied coherently, the norm difference is at most $2\sqrt{\Pr(M_t<m_r)}$, also for a purification of the finite Gibbs component. For several readings compare the sequences by replacing one operation at a time, with ideal operations first. The ideal copies leave the clock law unchanged. The total norm error is bounded by the sum of these bounds. At geometrically spaced times and $r$ growing as in §5 the tail sum tends to zero by the polynomial estimate in the proof. Thus late tests of nested prefixes can approach the ideal joint answers. Unlimited external output registers are not supplied to the autonomous system.

This gives a controlled approximation to consistent late observations. Exact unmonitored, prefix-consistent whole-field histories at arbitrary physical times remain unproved. At any fixed clock reading the logical state is exact. Under bounded hopping, the amplitude to be at the start is analytic in time and nonzero initially. It cannot vanish identically on a late interval. The clock cannot be treated as an irreversible classical counter.

### An extinction bound without a strict light cone

We can carry the competitor's half of note 17 into continuous time. Suppose a finite number $a$ of particles on a line has finite internal labels and a finite-rank initial state. Require a consistent history family with orthogonal branch vectors, using a finite reference to purify if needed. Let $R=\sum_{i=1}^a |x_i|$. Require the probability-weighted mixture of normalised branches to satisfy $\langle R\rangle\le C(1+\tau)$. A local bounded hopping Hamiltonian with bounded displacement and bounded degree gives this estimate by bounding the commutator with $R$. Intervening nonselective projections that commute with $R$ preserve its mean at the instant of projection. Arbitrary interventions require a separate movement budget.

Put $\lambda=(1+\tau)^{-1}$. Summing over positions and internal states gives

$$
Z=\operatorname{tr} e^{-\lambda R}
\le C_0\left(\frac{1+e^{-\lambda}}{1-e^{-\lambda}}\right)^a
\le C_1(1+\tau)^a .
$$

Assume the complete history law is concentrated on countably many histories. For any $\eta>0$ choose $K$ of them of total mass at least $1-\eta$. Group all prefixes outside their prefixes into one cell of probability $q\le\eta$. For $q>0$ let $\sigma$ be the normalised branch mixture on that cell. Its entropy in bits equals the conditional history entropy by orthogonality. The [Gibbs entropy inequality](https://arxiv.org/pdf/1507.07775#page=7), here with distance serving as a mathematical cost, gives

$$
H_B(t)\le\log_2(K+1)+qS(\sigma)
\le\log_2(K+1)+\frac{\lambda\langle R\rangle}{\ln 2}
+\eta\log_2 Z .
$$

If $q=0$ the extra cell contributes nothing. Divide by $\log_2(1+\tau)$ and then send $\eta$ to zero. The result is $H_B(t)=o(\log \tau)$ even when arbitrarily distant sites have nonzero amplitudes. This does not require a common controller. It does require that B has records of the stated kind.

For the other half one must show that A admits a comparable family and that the pulse labels can be recovered from it without supplying fresh distinctions at readout. The late prefix test gives a route to that claim. Assuming the claim directly would beg the outstanding question.

## 7. How much thermal damage can this withstand?

**A finite hot component.** Sections 4 and 5 include it in the closed Hamiltonian. The initially excited sector remains mobile despite repeated coherent exchanges. An initially thermal two-state system is a finite resource. It is not a reservoir maintained at a temperature. The initially ordered cursor and relay and the unbounded empty line remain assumptions.

**A sustained but restricted local thermal error.** Here is a separate extension. At the relay let $X$ exchange its two intermediate contacts $F_0,F_1$ and fix the other states. Add a local two-state flag with excitation gap $\omega>0$. Use the encoding

$$
D=I\otimes|0\rangle\langle0|+X\otimes|1\rangle\langle1|.
$$

Conjugate the entire Hamiltonian, including the flag energy, by $D$. Only terms touching the relay change. Couple the relay to an environment through $S_+=X\otimes|1\rangle\langle0|$ and $S_-=S_+^\dagger$. A physical flip now changes which contact is occupied whenever an intermediate state is present, and changes the flag with it. In the decoded description $D^\dagger S_+D=I\otimes|1\rangle\langle0|$. The data evolution is exactly independent of that coupling, however many such errors occur. The operation of the relay uses the corrected contact. One can include a local bath Hamiltonian explicitly with an interaction proportional to $S_+\otimes B+S_-\otimes B^\dagger$, where $B$ is a bath operator. The factorisation holds for any bath dynamics acting solely on that side.

In a weak-coupling thermal description the two jump rates may obey $\gamma_\uparrow/\gamma_\downarrow=e^{-\beta\omega}$ because the jump operators change the full energy by $\pm\omega$. See [Bravyi and Haah, Eq. 3](https://arxiv.org/pdf/1112.3252#page=6) for the rate convention and [Lidar and Whaley](https://arxiv.org/abs/quant-ph/0301032) for protected subsystems. This extension protects against the specified error algebra. It assumes a perfectly correlated flag. A maintained external bath has its own states and energy budget. A complete comparison must include them.

**An unflagged fault.** The same encoding leaves $X\otimes I$ unchanged. A contact flip without the flag reaches the logical data. The proof gives no immunity to this error, loss of a particle, arbitrary timing faults or permanent damage to the transfer hardware. If on each completed encounter there is a conditional probability at least $\epsilon>0$ of *irreversible* loss given survival so far, the chance of surviving $j$ encounters is at most $(1-\epsilon)^j$. Independence is unnecessary. This is a conditional obstruction. Thermal noise alone does not establish such a permanent loss rate, and a stalled clock component is not an absorbing loss.

## 8. Status

The clock is internal, spatially local and continuous in time. The exactly computed conditional outputs, the growth of recoverable pulse information and tolerance to the specified reversible fault are positive results. An exact clock trajectory at prescribed physical dates, indefinite self-correction under general local thermal couplings, and a comparison of complete unmonitored histories for arbitrary competing Hamiltonians are separate outstanding problems.

[Condition map](Condition_stack.md) · [Verification script](verify.py) · [Numerical output](checks.txt)
