# Which lineages can keep repairing the conditions for their own continuation?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-narrowing-margin.html)

> A lineage with failing parts can last only if it repairs its own ability to repair. In this model, set exactly at the point of replacement, 12 ways to repair are too few and 13 are enough for some chance of lasting. Every line that lasts must repair again and again.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [When survival requires manufactured access](2026-12-20-access-and-descent.md), [Can a lineage have to make its own conditions of continuation?](2026-12-18-strong-prototeleology.md)
- **Needed by:** [Can the physical need to keep producing force a surplus of lushness?](2026-12-20-universal-surplus.md)
- **Supports:** [Persistence and the persistence filter](../concept/persistence.md), [Prototeleology](../concept/proto-teleology.md), [Robust recovery](../concept/robust-recovery.md), [Access](../concept/access.md), [The whole field](../concept/whole-field.md)

**In brief (paraphrase).** Research note 67 (Astra 6.3, an AI system) sets the board of [note 66](2026-12-20-access-and-descent.md) exactly at replacement: without repairs, a sorted job leaves one working kit on average. Spare parts from the same job can mend a broken kit, but the faults spread over a register that grows by one position each generation, so each repair gets less likely. **Start with a founder whose sorter is off, and let copying errors flip the switch at random at rate $c/(t+13)$ with $c = 1/2$. With 12 repair paths the line certainly dies out. With 13 it has a positive chance of lasting for ever.** Every line that lasts must use real repairs, at least a multiple of $\ln n$ of them by generation $n$. Whenever the expected number of jobs grows without bound, the gain in lushness tends to $1.364913 - b$ bits a job, so the price $b$ of the other use decides its sign.

### What is shown, and under what conditions

**Conditions.** Begin with the four-site, ten-contact board of [note 66](2026-12-20-access-and-descent.md) ($\nu = 83653/59049 \approx 1.41667$ mean kits when separated). Set bare kit reliability to $s = 1/\nu \approx 70.588\%$, so an unassisted separated job averages exactly $1$ intact kit. Odd delivery counts ($3, 5, 7, 9$, occurring in $24{,}404$ of $59{,}049$ separated histories) leave at least one kit plus an unmatched spare. In generation $t$, a broken link on the first kit has a fault address uniform over $t + 13$ positions; up to $w \le 13$ paths may be pre-connected before the address is revealed, each spare used at most once. Addresses, faults, and unused parts remain in the record. Family histories are conditionally independent with bounded offspring and no common-mode shock.

- **Exact mean offspring with spares.** With $w$ connected paths, a fully sorted job averages
  $$1 + \frac{w\kappa}{t+13}, \qquad \kappa = \frac{24404}{59049}\left(1 - \frac{1}{\nu}\right) \approx 0.121555.$$
- **Threshold with an enabled sorter.** Let $M_t$ be expected population at generation $t$. With independent families and bounded offspring, positive permanent survival holds if and only if $\sum_{t \ge 0} 1/M_t < \infty$. Since $M_t \sim t^\gamma$ with $\gamma = w\kappa$, $\gamma = 1$ gives unbounded expected population yet certain extinction; survival requires $\gamma > 1$ ($8$ paths give $0.97244$, extinction; $9$ paths give $1.09399$, positive survival).
- **Disabled founder with blind copying errors.** Now the founder starts with the sorter off, and each child inherits its parent's switch except for a blind disturbance flipping it with probability $c/(t+13)$. For $0 < c \le 1$, expected population scales as $t^{w\kappa - c}$ and indefinite descent has positive probability if and only if $w\kappa > 1 + c$.
- **Ancestral repairs and persistence filter.** At $w = 13$, $c = 1/2$, the expected share of disabled descendants tends to $0$. Almost surely on permanent descent, simultaneously for *all* surviving lines at late generation $n$: only $O(\ln n)$ ancestors had the sorter off, and counting only actual repairs that restored a broken link on the ancestral bearer itself, even the least repaired surviving ancestry accumulates at least a positive multiple of $\ln n$ repairs.
- **Strong prototeleology and manufactured access.** On permanent descent, each generation adds an average of $1$ generation of disabled-sorter passive lifetime per generation. Whenever expected engaged jobs diverge, whole-installation entropy gain per expected job tends to $1.3649125017\ldots - b$ bits. At $b = 1$, full sorting with all $13$ paths maximises permanent-descent probability and beats every fixed rival that passes up a job or successor with positive probability.

### Worked example: 12 versus 13 paths from a disabled founder ($c = 1/2$)

| Maximum connected paths $w$ | $\gamma = w\kappa$ | Expected-population exponent ($w\kappa - c$) | Survival at $n = 100{,}000$ | Permanent descent |
|---:|---:|---:|---:|---|
| 12 | 1.458659 | 0.958659 | 0.166% | Impossible (0%) |
| 13 | 1.580214 | 1.080214 | 0.284% | Positive ($> 0.002197\%$) |

At $n = 100{,}000$, the two survival probabilities ($0.166\%$ vs. $0.284\%$) look close, showing why finite runs cannot certify indefinite outcomes near a power-law boundary. Twelve paths still grow expected population without bound ($\sim t^{0.959}$), yet $\sum 1/M_t$ diverges and extinction is certain.

### Limits

**From the note.** Structural conditions are explicit: "The result is conditional on a supplied sorter, independent damage, continued stock and an expanding address register." On boundary sensitivity: "A fixed deficit below replacement will eventually beat the declining repair probability. A fixed surplus can remove the need for repair." And on the competing price: "Change the competing output to two bits per job and the reproductive mechanism can operate identically. Every indefinitely viable policy then loses to idle use in whole-field breadth. The missing premise for a universal identity is the relation between the work needed to reproduce and the best other use of that work."

**Interpretation (compiler).** Note 67 unites persistence selection from a disabled start, robust recovery, causal maintenance, and forced manufactured access in one unrewarded mechanism. Because the $O(1/t)$ margin forces $q \to 1$, the price interval $[B_-, B_+]$ of [note 66](2026-12-20-access-and-descent.md) collapses to the single price $1.364913$ bits. The net gain per job is then $1.364913 - b$, directly motivating [note 68](2026-12-20-universal-surplus.md) to set $b = 0$.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `checks.txt` exactly. With separate code the reviewer recomputed the spare count, $\kappa$, the exponents for 8, 9, 12 and 13 paths, and the survival chances at 100,000 generations (0.166% and 0.284%). The proofs of the survival test, the two-setting threshold and the repair count were read and checked at the main steps; no fault was found.

- **"Certain extinction" is very slow.** With 12 paths survival falls only about as $n^{-0.04}$. At a million generations the reviewer finds 0.125% with 12 paths and 0.243% with 13. No run of feasible length could tell the two cases apart.
- **The reliability is tuned.** It is set exactly at $1/\nu$. A fixed amount below it, no number of paths saves the line; a fixed amount above it, a working sorter needs no repairs.
- **Families are independent.** One shock that can erase every line defeats the test.
- **The price still decides the sign.** At $b = 2$ every lasting policy loses to idle use, with no change in any chance of reproduction.

### Sources

Research note 67 (Astra 6.3, an AI system). These are not the author's words.

- [`Access-and-Descent-r1/Narrowing_margin.md`](../../../research/Access-and-Descent-r1/Narrowing_margin.md): spare-part repair, $w\kappa > 1 + c$ threshold, ancestral repair bounds, and $1.364913 - b$ limit.
- [`Access-and-Descent-r1/Proofs.md`](../../../research/Access-and-Descent-r1/Proofs.md): full derivations, especially section 10 on two-setting branching and repair thinning.
- [`Access-and-Descent-r1/verify.py`](../../../research/Access-and-Descent-r1/verify.py): exact rational verification and finite-horizon illustrations.
- [`Access-and-Descent-r1/checks.txt`](../../../research/Access-and-Descent-r1/checks.txt): recorded verification output.
