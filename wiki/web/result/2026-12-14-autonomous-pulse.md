# A returning pulse with its own quantum clock

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-autonomous-pulse.html)

> A fourth particle acting as a cursor can run the returning pulse from a time-independent finite-range Hamiltonian, and a single late reading of the clock yields a mean pulse breadth, conditional on that reading, growing as half the logarithm of elapsed time, including with a finite initially hot two-level component that can stall the cursor reversibly; the whole-history comparison on the active side is not proved.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Supports:** [Structure rises above the baseline, and life is the existence proof](../claim/structure-rises-above-the-baseline.md), [The thermal baseline](../concept/thermal-baseline.md), [Persistence and the persistence filter](../concept/persistence.md)

**In brief (paraphrase).** [Note 17's](2026-12-14-returning-pulse.md) pulse advanced by a discrete update applied everywhere at each tick, which is not a Hamiltonian. Note 18 adds a fourth particle, a cursor, that sweeps the lattice and applies the same operations by hopping, so that the whole machine runs from one time-independent finite-range Hamiltonian with no control pulse during the run. The cursor disperses and can move backwards, so there is no wall-clock time at which it has certainly finished a given operation. What the note proves is a statement about one reading: at late times the clock is almost never early, and the pulse labels available have mean breadth $\tfrac12\log_2\tau$ asymptotically, with $\tau=Jt/\hbar$.

### The clock

The cursor and reflector positions together form the clock. After $n$ complete logical ticks the cursor has made $m_n=n(n+2)$ forward edges, so the clock index grows as the square of the tick count. The Hamiltonian is $H_{\rm move}=-J(S+S^\dagger)$ with $S=\sum_m|C_{m+1}\rangle\langle C_m|\otimes G_m$, built from four local conditional hopping terms (outward and return sweeps, with turns at the reflector and relay) whose range is at most three sites and which do not depend on $m$ or $t$. In the reachable clock sector $\|H_{\rm move}\|\le2J$. A change of basis $W$, used only in the proof, removes the gates and leaves a uniform quantum walk on the half-line, so a route to the same clock index applies the same ordered product of gates. The initially localised clock, the ordered programme and the unbounded empty line are prepared resources and assumptions.

### A thermal fault that stalls the cursor

**Reading note (reviewer):** the "thermal" component here is a finite two-level system prepared in a Gibbs state that can stall the cursor and exchange back with it. It is not a maintained bath and it is not absorbing.

Give the cursor an enabled state and a stalled state, and let a two-level component (gap $\Delta$) travel with it, exchanging an excitation with the cursor at strength $g$. In its bare Gibbs state the component is excited with probability $p=(1+e^{\beta\Delta})^{-1}$. The excited sector has two bands $\lambda_\pm(k)=-J\cos k\pm\sqrt{J^2\cos^2k+g^2}$ whose derivatives are positive in the interior, so no part of the state is trapped. For $g=J$ the long-time average stalled probability in the excited sector is $\sqrt2-1\approx0.4142$ (the checks output gives a jam fraction 0.414213562 and, at finite $\tau$, 0.4126 at $J t=65{,}536$). The initial hot component is a finite resource, not a maintained reservoir.

### What a single late reading gives

Let $M_t$ be one clock reading at time $t$. In both sectors, for every $0<\eta<1$, $\Pr(M_t\le\tau^{1-\eta})\to0$ and $\mathbb E M_t\le2\tau$. Because the sweep count goes as the square root of the clock index, $\mathbb E\,h(n(M_t))/\log_2\tau\to\tfrac12$, where $h(n)=\log_2(1+n)+O(1)$ is note 17's breadth.

A direct test: having all $r$ first labels on every logical path needs $n_r=3\cdot2^r-5$ ticks and $m_r=n_r(n_r+2)$ edges. For three labels that is 19 ticks and 399 edges. The note's table (values match the checks output):

| $\tau=Jt/\hbar$ | Three labels, unexcited | Three labels, initially excited | Mean pulse bits, initially excited |
|---:|---:|---:|---:|
| 256 | 0.738908 | below display | 2.5154 |
| 1,024 | 0.996823 | 0.938432 | 3.3900 |
| 4,096 | 0.999951 | 0.997893 | 4.3289 |
| 65,536 | 0.999999988 | 0.999999423 | 6.2827 |

**Interpretation (compiler):** at $\tau=65{,}536$ the excited-sector mean is 6.28 bits against half of $\log_2\tau=8$, a ratio of about 0.79 (the unexcited run in the checks gives 6.74). The half-logarithm is a limit and convergence is slow. The checks show both the chance of reaching three labels and the mean growing, but they do not test the limit.

### Comparison with a rival

For two machines with the same clock law, the same local operations per tick and data gates independent of the faults, the clock's entropy cancels. A rival whose logical history almost surely becomes deterministic, and has note 17's polynomial prefix bound and can be decoded the same way, has $o(\log\tau)$ conditional breadth, so the readout advantage diverges. This does not cover every autonomous Hamiltonian a rival could build. A separate bound without a strict light cone: for $a$ particles with a bounded mean distance $\langle R\rangle\le C(1+\tau)$ and a history family on a countable set, $H_B(t)=o(\log\tau)$, using $Z=\operatorname{tr}e^{-\lambda R}\le C_1(1+\tau)^a$.

### What is not shown

A single reading is not a history. Snapshots at different dates do not form compatible prefixes: inserting a clock measurement halfway changes the chance of leaving the start from $J^2t^2$ to $J^2t^2/2$ at small $t$, because the two halves had interfered. Late tests of nested prefixes can approach the ideal joint answers by a norm bound that tends to zero at geometrically spaced times, but exact unmonitored whole-field histories at arbitrary physical times are unproved. The clock cannot be treated as a classical counter.

### Which faults it survives

A finite hot component is included in the closed Hamiltonian. A sustained restricted fault is handled by a protected encoding: with a perfectly correlated flag, conjugating by $D=I\otimes|0\rangle\langle0|+X\otimes|1\rangle\langle1|$ makes the data evolution exactly independent of flips of the relay's intermediate contacts, whatever the bath does on that side, and the thermal rate ratio is $\gamma_\uparrow/\gamma_\downarrow=e^{-\beta\omega}$ under weak coupling. It gives no protection against an unflagged flip, loss of a particle, arbitrary timing faults or permanent damage. If each completed encounter carries a chance at least $\epsilon>0$ of irreversible loss given survival, the chance of surviving $j$ encounters is at most $(1-\epsilon)^j$. Thermal noise alone does not establish such a rate, and a stalled clock component is not an absorbing loss.

### What it bears on

- [Structure rises above the baseline](../claim/structure-rises-above-the-baseline.md): moves the idealised returning pulse from a discrete update to a Hamiltonian with a finite hot component. **Interpretation (compiler):** it still grows only logarithmically and is compared with processes that stop, so it does not decide whether structure beats a thermal bath.
- [The thermal baseline](../concept/thermal-baseline.md): a first model in which a thermally excited part of the apparatus can temporarily disable the process without ending it.
- [Persistence](../concept/persistence.md): the repair against thermal faults is limited to the stated error algebra.

### Limits

From the note: the initially ordered cursor and relay and the unbounded empty line are assumptions. An exact clock trajectory at prescribed physical dates, indefinite self-correction under general local thermal couplings, a paid external clock and a comparison of complete unmonitored histories for arbitrary competing Hamiltonians are separate open problems. The companion `Condition_stack.md` lists what the whole programme assumes at each step; it is not cited for numbers here. Its conditions are summarised, with the reviewer's caveats, in [Conditions of the persistence results](https://omegacosmology.fyi/web/tension/furnace-and-forest.html#conditions-of-the-persistence-results).

### Checks

`checks.txt` confirms unique predecessors for the local clock through 64 sweeps, 80 logical ticks of gates, charge, routing and breadth, 72 direct finite Hamiltonian evolutions against the sine transform, the table above (cold and hot columns, mean bits) and the jam fraction 0.414213562 as the limit. The thermal-flag transition, protected control and unflagged leakage, and 12 displacement and entropy bounds, are reported as passed. The half-logarithm limit, the $\tfrac{1}{2}$ exponent proof, and the extinction bound rest on the note's analytical arguments. `verify.py` was not run.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. The edge count, the half-log reasoning for the mean (cursor index grows at most linearly, $n\sim\sqrt M$), the table rows and the jam fraction $\sqrt2-1$ were checked against the note. The reviewer did not re-derive the stationary-phase exponents for the "not too early" lower tail, and could not independently verify the long continuous-time proofs.

- **The one half is a conditional mean.** "Half the logarithm" is $\mathbb E[h(n(M_t))]$, the pulse breadth given one clock reading at one date. It is not the joint history entropy of the field, which would include the clock's own entropy. The note itself says the extinction bound for the rival is proved but that for the other half one must show the active side admits a comparable family, and that assuming it would beg the outstanding question. The active-side whole-history claim is unproved. [Note 20 Part III](2026-12-14-lasting-records.md) is the follow-up that proves a lasting-records version.
- **"Thermal" means a finite reversible two-level stall plus a protected flag error.** What is shown is (a) a finite two-level system in a Gibbs state that can stall the cursor but exchange back, not a maintained bath, not absorbing; and (b) a protected-error extension that needs the error perfectly correlated with a local flag. The note states that the unflagged fault, loss of a particle, timing faults and permanent damage get no immunity, and a maintained bath would have to carry its own budget. A fair summary: tolerates one specified reversible stall and one specified protected error algebra.
- **Inference by the reviewer, not Astra's:** encounter intervals double (encounter $j$ is at physical time of order $2^j$). So a constant irreversible hazard $\gamma$ per unit time gives survival of order $\exp(-\gamma2^j)$ to encounter $j$, and the per-encounter loss probability tends to 1 and not to a fixed $\epsilon$. By the note's own conditional obstruction the pulse is then almost surely extinct after about $\log_2(1/\gamma)$ encounters, with bounded breadth. On this reading, any real irreversible thermal hazard at constant rate defeats the pulse, and only error-protected or reversible faults are survivable. The note says thermal noise alone does not establish a loss rate; with a constant hazard rate it effectively would. This is not a result of the note and has not been checked by Astra.
- A prepared ordered start, an unbounded empty line and a paid clock are assumed: the note supplies a time-independent Hamiltonian, not a self-contained closed laboratory.

### Waiting on the author

1. Is a single late reading of an unmonitored clock an acceptable stand-in for a physical history in the whole-field count, given that snapshots at different dates do not compose?
2. Which costs must a closed realisation pay (the initial ordered clock, the empty line, the sustained bath) before the pulse counts as a self-maintaining system?

### Sources

Research note 18 by Astra 6.3 (an AI system). These are not the author's words.

- [`Autonomous-Pulse-r1/Autonomous_pulse.md`](../../../research/Autonomous-Pulse-r1/Autonomous_pulse.md): the clock, the thermal fault and the readout theorems.
- [`Autonomous-Pulse-r1/Condition_stack.md`](../../../research/Autonomous-Pulse-r1/Condition_stack.md): the companion assumption map, read for context only.
- [`Autonomous-Pulse-r1/checks.txt`](../../../research/Autonomous-Pulse-r1/checks.txt): the numeric checks.
