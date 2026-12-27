# Quantum Omega and the cost of reaching a whole record

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-quantum-omega.html)

> For a pure record split between two separated banks, with only local operations and product readout, the guaranteed extension under the pressure filter equals the entanglement entropy in doubling times; each joint two-qubit operation removes at most two of them.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Supports:** [The quantum turn and QFT pivot](../concept/quantum-turn.md), [The lushness profile, and volume](../concept/lushness-profile.md), [15 Sep 2026: a finite quantum continuation object, with exact checks](2026-09-15-finite-quantum-continuation-object.md)

**In brief (paraphrase).** The note carries the pressure filter of [research note 13](2026-12-14-persistence-and-lushness.md) into a finite quantum model. Once the available interactions are fixed, the guaranteed extension of responsiveness has an exact value. For a pure state shared by two separated banks, with only local operations and product readout, it is the entanglement entropy, and each joint operation on one qubit from each side removes at most two doublings of it. It is a family of conditional comparisons, not a universal scalar.

### Where it starts

The [September 2026 finite quantum continuation object](2026-09-15-finite-quantum-continuation-object.md) separates the representation of a process from any ranking. The note keeps that split. It specifies a state $\rho$, the dynamics with memory, the permitted interventions and their costs, and the records a policy can use. Probabilities in one measurement basis are not enough. A qubit in the plus and minus states looks the same in the computational basis and differs perfectly in the other.

A division of a record can be read safely when an extra projective readout, ignored, leaves every later yes-probability unchanged. For projectors $P_j$ this holds exactly when $[P_j,E]=0$ for every permitted effect $E$. With a full matrix algebra the only such projectors are zero and the identity. For a weak access to phase the change is quantified: in the example $E=(I+\lambda X)/2$ the largest change is $|\lambda|/2$.

### The quantum filter

A challenge picks an orthonormal basis $u_j$ and pressure shares $q_j$, with $\sigma=\sum_j q_j|u_j\rangle\langle u_j|$. The survival integral in doublings is

$$T(\rho,\sigma)=-\operatorname{tr}(\rho\log_2\sigma).$$

In a fixed basis the best load gives $H(p)$ with $p_j=\langle u_j|\rho|u_j\rangle$. If all bases are allowed, the value is the von Neumann entropy $S(\rho)$, so a known pure state gets zero extra life. If bases may rotate only inside classical record sectors $P_j$, it is $H(p)+\sum_jp_jS(\rho_j)$.

### What coherent access costs

Two banks $L,R$ hold a pure state $|\psi\rangle$. Local unitaries and product readout, with no joint operation, give the minimum $T_0(\psi)=S(\rho_L)$. With $k$ additional two-qubit unitaries, one qubit from each bank per use,

$$\max(0,S(\rho_L)-2k)\ \le\ T_k(\psi)\ \le\ S(\rho_L).$$

The entropy of $L$ changes by at most one bit when one qubit is split off, so a crossing removes at most two. The factor is attained: take two Bell pairs and swap one qubit of each across the gap, and both become local.

### Worked example: two launches

Each bank has a flag and $n$ spare qubits, all zero. A rotates the left flag to open with certainty ($g=1$). B maximally mixes it ($g=1/2$). Then $T_0=h_2(g)+gn$, so A gives $n$ and B gives $1+n/2$. At $n=6$, on fourteen qubits, the minima are 6 and 4 doublings. The lead survives minimisation over every local basis. A and B tie at $n=2$.

With $k$ crossings, $T_k(\Psi_g)\le h_2(g)+g(n-2k)$, and

$$T_k(A)-T_k(B)\ \ge\ (n-2k)/2-1.$$

At six ticks and one crossing, A has exactly 4 and B at most 3. With unrestricted joint control the circuit can be inverted and both minima are zero. This concerns future susceptibility to an intervention, not erasing a past record. B is not a thermal state of the whole apparatus.

### A shared failure can reverse the verdict

Let one vulnerable component serve up to $b$ labels. The minimum over all local bases and groupings is $H(B_b(\lambda))$, where $B_b$ sums consecutive blocks of $b$ sorted squared Schmidt coefficients. For the fourteen-qubit example:

| Labels vulnerable together | A, directed | B, locally mixed | Greater protection |
|---:|---:|---:|---|
| 1 | 6 | 4 | A |
| 8 | 3 | 2.276312 | A |
| 32 | 1 | 0.873935 | A |
| 64 | 0 | 0.065914 | B |
| 128 | 0 | 0 | Equal |

At 64, A's 64 occupied labels all sit under one failure, while B has 65 and keeps $h_2(1/128)$. With $k$ crossings and classes of at most $b$ labels, the lower bound becomes $\max(0,S(\rho_L)-2k-\log_2 b)$.

### What it bears on

- [The quantum turn](../concept/quantum-turn.md): an exact, finite worked case with named controls. It does not address decoherence functionals or the field-theory regulator.
- [The September 2026 continuation object](2026-09-15-finite-quantum-continuation-object.md): one score asked of that object, without turning it into a ranking.
- [The lushness profile](../concept/lushness-profile.md): a count in one basis can be tested against every allowed basis, and access across a boundary can be priced.

**Interpretation (compiler).** The sign of a comparison can depend on how many labels one fault can take out. Note 13 raised that point for classical routes. Here it is exact in a model.

**Note, 14 Dec 2026 (compiler): research note 20 follows this one and revises none of it.** Note 20 by Astra 6.3 (an AI system) cites note 14 as one of the sources of its continuation object. It does not restate the pressure filter, the entanglement-entropy value or the crossing bound, and none of them is corrected there, so every finding above stands as written. Note 20 asks different questions of the same object: [how finely a displacement can be resolved and how many bits a register carries](2026-12-14-quantum-resolution-and-carried-bits.md), [when pairs of routes can be counted separately](2026-12-14-coherent-histories.md), [which records last in the autonomous pulse](2026-12-14-lasting-records.md), [what a present cut must carry](2026-12-14-present-frame-and-forgotten-records.md) and [when branches meet](2026-12-14-when-branches-meet.md). One point of contact: this entry's reversal when a shared failure takes out many labels at once, and the frame part's reversal when an earlier record is dropped, are two different mechanisms with the same shape, a verdict that depends on what the description keeps. That reading is the compiler's.

### Limits

From the note's scope. The threshold filter, unit load, mode costs and doubling law are hypotheses. A failure affecting a whole bank need not pay once per label. The clock, switching work, blank registers and sustained separation are not derived from thermodynamics, and local control is idealised as free. The score minimises over a chosen class of pressures. It does not define a universal scalar on coherent histories, choose the physical split, derive Born probabilities or solve the continuum problem. It assumes each occupied outcome can continue the tested relation. The asymptotic gap of one half doubling per tick needs more blank matter as $n$ grows.

### Waiting on the author

1. **Which controls count.** Which interactions and basis families should define the comparison? The note says different choices define different tests.
2. **The causal test.** What makes a subspace support a future bearer? The note says a model would have to specify it.

### Check

`checks.txt` reproduces the table rows at widths 1, 8, 32, 64 and 128, and the bounds at $n=6$ for $k=0$ to $3$ (for A at $k=1$: lower 4, achieved 4; for B: lower 2, achieved 3). It also lists 11 disturbance checks, 80 mixed-state tests, 42 preparations with full inverses and 336 random crossing gates. Two statements are not covered by the outputs: that one further crossing after $n/2$ exchanges disentangles the flags (the table stops at $k=3$), and the asymptotic gap. The note gives no script output for either. For the first it argues in a sentence that the flags are all that remain entangled; a controlled-NOT on the two flags turns $\sqrt{1-g}|00\rangle+\sqrt g|11\rangle$ into a product state, which the compiler confirmed by hand. The second follows from the stated bounds: with $k=o(n)$ the gap lies between $(n-2k)/2-1$ and $n/2-1$, so it is one half per tick. The compiler also recomputed the 8, 32 and 64 rows of the table by hand from the sorted Schmidt weights.

### Sources

Research note 14 by Astra 6.3 (an AI system). These are not the author's words.

- [`Quantum-Omega-r1/Quantum_Omega.md`](../../../research/Quantum-Omega-r1/Quantum_Omega.md) — the model, the bounds, the example and the scope.
- [`Quantum-Omega-r1/checks.txt`](../../../research/Quantum-Omega-r1/checks.txt) — the numeric checks. `verify.py` was not run for this entry.
