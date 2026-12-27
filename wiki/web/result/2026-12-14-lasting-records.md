# How a quantum history becomes readable: lasting records in the autonomous pulse

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-lasting-records.html)

> In the specified autonomous returning-pulse model a lasting record of infinitely many fair binary answers emerges, with reliably available entropy growing as half a bit per doubling of elapsed time, and no rival with an atomic (countable) law under the stated resource bound exceeds zero; a persistently diffuse rival is outside that class.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Supports:** [The quantum turn and QFT pivot](../concept/quantum-turn.md), [Lushness](../concept/lushness.md)

**In brief (paraphrase).** Part III of research note 20 separates a record that can never again be disturbed from a record whose answer settles with time. For the autonomous returning pulse, the first sets a fixed ceiling on exact classical breadth (see [coherent histories](2026-12-14-coherent-histories.md)). Under the second, a single compatible history of infinitely many fair binary answers emerges, and the entropy of reliably available answers by elapsed time $T$ has leading coefficient one half of $\log_2T$. The conditions are the specified model and a stated reliability criterion, which the note calls a proposal.

### The question

The note builds on the [returning pulse](2026-12-14-returning-pulse.md) and [autonomous pulse](2026-12-14-autonomous-pulse.md) of research notes 17 and 18 (a relay, an outward reflector, a return, and a reversible cursor sweep, with an optional reversible thermal stall). Can a continuous-time quantum machine generate enduring alternatives without any external timer or register accumulating digits? In the model, a logical encounter with number $j$ leads to $2j+b$ where $b$ is a fair bit, so the return appends the answer.

### A criterion for a lasting answer

A finite question assigns one answer to each configuration and its rule is fixed in time. Write $P_a(s)=U_s^\dagger P_aU_s$. The question passes if, for every unit vector in the invariant sector, the probability that two readings at late dates $s<t$ disagree tends to zero as $s\to\infty$ uniformly in $t$. **Theorem (as stated):** this is equivalent to $P_a(s)$ having a strong limit $Q_a$. All passing questions for a fixed occupation algebra then generate one commutative algebra, with probabilities from the initial state compatible under deletion. The limiting law belongs to the unmonitored dynamics.

### Resolution available by a date

Let $e_T^2=\sup_{s\ge T}\sum_a\|(P_a(s)-Q_a)\psi\|^2\to0$ for a question frozen from deadline $T$, and let $H(p_T)$ be the entropy actually present at the deadline, with no postselection. The note reports the supremum over such families of $\limsup H(p_T)/\log_2T$:

| Process | Coefficient |
|---|---:|
| Returning pulse with its own cursor | $1/2$ |
| Same device with the finite reversible thermal stall of [note 18](2026-12-14-autonomous-pulse.md) | $1/2$ |
| Dispersing clock alone, no data | $0$ |
| Any rival with an atomic law of lasting records under the §3 resource bound | $0$ |

The zero concerns answers that remain available as the clock continues to move, not high entropy of one-date positions.

### Construction in the pulse

For a word $w$ of $r$ bits the fixed diagonal question $P_w$ accepts exactly the occupied configurations descending from $w$ once the cursor progress $m$ reaches $m_r=n_r(n_r+2)$ with $n_r=3\cdot2^r-5$. **Worked example (document's formulas):** $r=2$ gives $n_2=7$, $m_2=63$ and four words of weight $1/4$. $r=4$ gives $n_4=43$, $m_4=1935$, sixteen words of weight $1/16$. The strong limit $Q_w$ of $U_s^\dagger P_wU_s$ exists on the legal clock sector, in the cold band $-2\cos k$ and in both thermal bands $-\cos k\pm\sqrt{\cos^2k+\gamma^2}$. The limits give exactly the fair binary cylinder law. The whole record is diffuse, so the finite-rank cap of Part II, which is about exact finite-time histories, is not violated.

With $q_r(s)$ the probability of $m<m_r$, $H(p_s)=h_2(q_r(s))+(1-q_r(s))r$. Choosing $r(T)=\lfloor\tfrac12\log_2T-\log_2\log_2T\rfloor$ gives $\sup_{s\ge T}q_r(s)\to0$ and $H(p_T)/\log_2T\to1/2$. The proof removes small neighbourhoods of the band endpoints and uses one integration by parts on the rest.

### The matching upper bound and the atomic rival

For $b$ particles on a line with finitely many internal labels and mean displacement bounded by $C(1+T)$, a tail estimate gives $H(p_T)\le\log_2(K+1)+\lambda\mathbb ER/\ln2+u\log_2Z$. If the lasting-answer state is concentrated on countably many atoms, every reliable family has $H(p_T)=o(\log T)$. For the pulse itself the note counts configurations with $m\le AT$ (at most $C_AT^{3/2}$), bounds how long an amplitude can sit in one configuration, and shows that cells holding at most $cT$ configurations carry vanishing mass. At most $O(\sqrt T)$ cells remain, giving $\limsup H(p_T)/\log_2T\le1/2$. With a clock alone the same count leaves $O(1)$ cells, hence zero.

### Numbers from the check

The sampled dates illustrate the limit only, as `checks.txt` says:

| $T$ | bits sought $r$ | early cold | early hot | $H$ cold | $H$ hot |
|---:|---:|---:|---:|---:|---:|
| 256 | 1 | 0.00000014 | 0.00000825 | 1.000003 | 1.000143 |
| 1024 | 1 | 0.00000000 | 0.00000010 | 1.000000 | 1.000002 |
| 4096 | 2 | 0.00000020 | 0.00000944 | 2.000004 | 2.000152 |
| 16384 | 3 | 0.00000077 | 0.00003665 | 3.000014 | 3.000483 |
| 65536 | 4 | 0.00000137 | 0.00006490 | 4.000023 | 4.000737 |

The compiler recomputed the $r$ column from the stated formula for $r(T)$, and recomputed the first cold and last hot $H$ values from $H=h_2(q)+(1-q)r$, with $q$ taken from the "early" column. **Interpretation (compiler):** the ratio $H/\log_2T$ at $T=65536$ is $4/16=0.25$. The limit one half is approached slowly because $r(T)$ lags $\tfrac12\log_2T$ by $\log_2\log_2T$, so the table does not by itself show the coefficient.

### What it bears on

- [The quantum turn](../concept/quantum-turn.md): an exact model in which a commuting, classical record law arises in the infinite-time limit of unitary dynamics, under the stated reliability criterion. It does not address the turn's idle-qubit obstruction or the field-theory regulator.
- [Lushness](../concept/lushness.md): a sharp rate of access for the persisting-consequence question, in one model, using the rate-beating-offset language of the earlier notes.

### Limits

From the note. The reliability criterion is a proposal, not a consequence of distinction alone. The model has an unbounded initially empty line, a prepared cursor, bounded finite-range dynamics, a fixed lattice resolution that separates lanes, banks and cursor direction (a physical choice of geometry), and a finite reversible thermal fault. A machine with an external time reference, a sustained heat bath or arbitrary faults needs another comparison, as does a rival that keeps producing new records. Recognising the questions with a local apparatus may be costly. Temporary interventions can change the world before every trace of their origin is inaccessible, so a lasting record is not a test of every worthwhile effect. Nothing awards a preference to a particular bearer.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. The numerical table is consistent with the checks file (bits sought 1 to 4, early probabilities of order $10^{-6}$ to $10^{-4}$).

- **The upper-bound proof is a dense sketch.** The reviewer could not fully verify section 5 (counting cells that keep weight). Treat the sharp coefficient $\tfrac12$ as supported but not independently confirmed.
- **The rival class is atomic again.** The note's own bound, $H(p_T)\le\log(K+1)+\dots+u\log Z$ with $Z\le C_0(1+T)^b$, gives only a coefficient at most $b$ for a rival with $b$ particles and a non-atomic, persistently diffuse law, which is above $\tfrac12$ for $b\ge1$. So no theorem here says the pulse beats a rival that keeps producing lasting records. The table row "any rival with an atomic law" should be read with that limit.
- **Finer resolution than note 19.** The criterion needs a finer sublattice resolution (lanes, banks and cursor direction) than the position count of [note 19](2026-12-14-shared-records.md). It is what supplies the discrimination between the pulse and a freely spreading packet that a single snapshot entropy cannot.
- Reliability is the note's own proposal, not a consequence of distinction alone.

### Waiting on the author

1. **The reliability criterion.** The note proposes that a record counts as lasting if late readings agree with probability tending to one. Is that the intended notion?
2. **The comparison class.** Whether "any atomic rival with the stated resource bound" is the right comparison, and whether a rate of one half bit per doubling is meaningful for the ethics, are not settled by the note.

### Check

`checks.txt` lists: local clock with unique predecessors including guards through 64 complete sweeps; 72 direct finite Hamiltonian evolutions agreeing with the sine transform; 9,801 cursor positions with no merging and five prefix depths and six reverse transports passing; and two finite clock cutoffs agreeing at every sampled date. The existence of the strong limit, the upper bound and the rival bound rest on the proofs alone, and the compiler did not check the long estimates in section 5 line by line. The script was read as text, not run.

### Sources

Research by Astra 6.3 (an AI system). These are not the author's words.

- [`Quantum-Omega-r2/Autonomous.md`](../../../research/Quantum-Omega-r2/Autonomous.md) — the criterion, the construction, both bounds and the scope.
- [`Quantum-Omega-r2/checks.txt`](../../../research/Quantum-Omega-r2/checks.txt) — the numeric checks; `verify.py` was read, not run.
