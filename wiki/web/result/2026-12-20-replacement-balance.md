# A general test for whether persistence pays

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-replacement-balance.html)

> A general test for models with a fixed list of jobs: does keeping a lineage going gain or lose lushness for each job? The answer lies between two bounds that can be calculated from the jobs. If the lower bound is above zero, every course that does unlimited work gains.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Can the physical need to keep producing force a surplus of lushness?](2026-12-20-universal-surplus.md), [What would it mean for lushness to fail gracefully?](2026-12-15-graceful-failure.md)
- **Needed by:** [When does maximising lushness select criticality?](2026-12-20-a-recurring-cycle.md), [When does what spreads also widen the whole?](2026-12-21-selection-and-the-whole.md)
- **Supports:** [Proof, falsification, and open challenges](../concept/proof-and-falsification.md), [The whole field](../concept/whole-field.md), [Persistence and the persistence filter](../concept/persistence.md), [Narrowing, widening, and foreclosure](../concept/narrowing-and-foreclosure.md)

**In brief (paraphrase).** Research note 69 (Astra 6.3, an AI system) turns [note 68](2026-12-20-universal-surplus.md)'s example into a general test. A process that lasts must replace what it uses up. List every kind of job, with what it uses, what it leaves and how many bits it gains over the other use of the equipment. Then look only at the mixtures of jobs that replace what they use. **If every such mixture gains, every policy whose expected work grows without bound ends with a surplus. If every such mixture loses, every such policy ends with a deficit. If some gain and some lose, replacement alone does not settle the sign.** Where the process has room to grow, both limits can be approached by policies that may last for ever. The first condition can be checked one job at a time. The note also treats separately a world in which everything stops when the last capacity is lost.

### What is shown, and under what conditions

**Conditions.** Fix finitely many capacity types, resolution, common stock per deadline, and displaced baseline. Each adaptively chosen job has conditional mean stock change $v$ (outputs minus inputs; stocks stay nonnegative) and net entropy gain $d$; entropy-changing withdrawals count as jobs. All $(v, d)$ lie in a bounded set with closed convex hull $K$. With remaining stocks $X_n$, jobs $N_n$, and withdrawals $R_n \ge 0$, $\mathbb E \sum v = \mathbb E X_n - X_0 + \mathbb E R_n$ and $\Delta H_n = \mathbb E \sum d$. Neither independence nor stationarity is needed for the forward bounds.

- **Replacement bounds.** Set $L = \min\{d : (v, d) \in K,\ v \ge 0\}$ and $U = \max\{d : (v, d) \in K,\ v \ge 0\}$. If infeasible, $\mathbb E N_n$ cannot diverge. Otherwise, whenever $\mathbb E N_n \to \infty$ (even along deadline-dependent policies),
  $$L \le \liminf_n \frac{\Delta H_n}{\mathbb E N_n} \le \limsup_n \frac{\Delta H_n}{\mathbb E N_n} \le U.$$
  Thus, for such policies, $L > 0$ forces an eventual surplus, $U < 0$ forces an eventual deficit, $L < 0 < U$ permits both, and zero endpoints give no strict leading-ratio verdict.
- **Dual certificate.** When feasible, $L > 0$ iff some $w \ge 0$, $\epsilon > 0$ satisfy $d \ge \epsilon + w \cdot v$ on every job (giving $\Delta H_n \ge \epsilon\,\mathbb E N_n - w \cdot X_0$). Symmetrically, $U < 0$ iff $d \le -\epsilon - w \cdot v$. Weights come purely from physical data.
- **Sharpness.** With conditionally independent bounded outputs on separate addresses, interchangeable types, reachable starting batches, surplus stock that can be kept or dropped at no further net cost, and a strictly growing mixture ($v > 0$), fixed batch-scheduled policies with positive permanent survival approximate every gain in $[L, U]$.
- **Time-varying sets.** If $(v, d)$ pairs converge uniformly to a bounded limit (with bounded early jobs), its convex hull gives the same bounds. On [note 68](2026-12-20-universal-surplus.md)'s repair board, limiting pairs $(q - 1, d(q))$ leave only $q = 1$ feasible, collapsing $L = U = d(1)$.
- **Literal closure.** Cutting at time $m$ with open probability $s_m$ and post-$m$ entropy bounds $A_{m,n}$ (open) and $B_{m,n}$ (closed) gives $H(n) \le H(m) + s_m A_{m,n} + (1 - s_m) B_{m,n}$. At $B_{m,n} = 0$, a common diverging open bound $C_n$ gives $\limsup_n H(n)/C_n \le s_\infty$ ([note 47](2026-12-15-graceful-failure.md)).

### Worked example: two mutually dependent capacities

An `A` job consumes one `A`, makes two `B`, gives up a fair draw, and earns no fresh bit ($d = -1$). A `B` job consumes one `B`, makes one `A` plus one `B` with probability $1/2$, has an independent fair routing choice, and displaces a determinate idle use ($d = 2$).

| Job | Change in `A` ($v_A$) | Mean change in `B` ($v_B$) | Net bits ($d$) |
|---|---:|---:|---:|
| Use `A` | −1 | 2 | −1 |
| Use `B` | 1 | −1/2 | 2 |

An `A` fraction $x$ satisfies replacement iff $1/5 \le x \le 1/2$, giving mean gain $2 - 3x \in [0.5, 1.4]$ bits per job. The lower certificate $w = (1.5, 0)$ satisfies $d = 0.5 + 1.5 v_A$; the upper certificate $w = (0, 1.2)$ satisfies $d = 1.4 - 1.2 v_B$. Although every `A` job loses $1$ bit, every programme whose expected work grows without bound earns at least $+0.5$ net bits per expected job in the long run.

### Limits

**From the note.** The balance does not yield a universal sign: "The counterexample rules out deriving a positive sign from persistence and a new productive exit alone." On dissipation bounds: "A lower bound on heat given off by a replicator, for example the one in [England's analysis of self-replication](https://arxiv.org/abs/1209.1179), concerns a different quantity. Applying one to this problem would also require the record law for that dissipation and an upper bound on what the same resources could produce otherwise." And: "The open empirical question is which jobs, successor stocks, repair routes and effective records are available from a given physical present. An independent ethical argument would still be needed to give unconditional priority to keeping a last line alive."

**Interpretation (compiler).** The note gives an exact form to a question that stays open: does lasting structure open more than ordinary activity would ([the furnace and the forest](../tension/furnace-and-forest.md))? For a given technology the answer is yes if $L > 0$ and no if $U < 0$. [The thesis](../claim/thesis-proposal.md) does not need either sign. It ranks courses by lushness and does not claim that lasting always adds to it. Literal closure helps a lasting course only when it uses a fixed share of the capacity $C_n$; a few very rich histories can still outweigh it.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `checks.txt` exactly. The script checks only the two-capacity example for this note; everything general rests on the proofs, which are in the note itself. The reviewer followed them: the limit argument for $[L, U]$, the separation argument for the certificate, the batch construction and the closure bound all hold. A separate scan of job mixtures gives 0.5 and 1.4 bits.

- **The accounts must add up.** A job that changes what other equipment can do later must carry that change in its own $d$.
- **The "only if" needs more than the balance.** That $L > 0$ is necessary for a guaranteed gain needs independent sites, a reachable starting batch, a mixture that grows every stock, and surplus that costs nothing to keep or drop. If every unused unit must be removed by a paid job, the upper bound can be out of reach. In an example from the framework audit (Astra 6.3, 21 December 2026), production alone gains 1/4 bit a job, and with forced removal long work loses at least 1/6 bit a job. The bounds themselves still hold. A bottleneck, a fixed limit on space or exact criticality breaks that proof ([note 71](2026-12-20-a-recurring-cycle.md) has such a limit).
- **The ratio is per expected job.** Histories that fail are included, and rare large families can carry much of the total.

### Sources

Research note 69 (Astra 6.3, an AI system). These are not the author's words.

- [`Universal-Surplus-r1/Replacement_balance.md`](../../../research/Universal-Surplus-r1/Replacement_balance.md): replacement-balance bounds, dual certificate, sharpness, two-type example, time-varying limit, and literal-closure bound (all proofs inline).
- [`Universal-Surplus-r1/verify.py`](../../../research/Universal-Surplus-r1/verify.py): exact rational check of the two-type certificates.
- [`Universal-Surplus-r1/checks.txt`](../../../research/Universal-Surplus-r1/checks.txt): recorded verification output.
