# When survival requires manufactured access

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-access-and-descent.html)

> On a small carrier board, whether survival and lushness agree depends on the outside price of doing a job. Below one price, every course that may last for ever adds lushness. Above a higher price, the course with the most lushness loses the line.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Manufactured access and thermal dispersal](2026-12-13-manufactured-access.md), [Can a lineage have to make its own conditions of continuation?](2026-12-18-strong-prototeleology.md), [Can the same operation fund a successor and open more futures?](2026-12-19-carriers-and-copies.md), [What does it cost to keep the last line alive?](2026-12-20-price-of-continuity.md)
- **Needed by:** [Which lineages can keep repairing the conditions for their own continuation?](2026-12-20-narrowing-margin.md), [When does saturation favour randomness?](2026-12-20-saturation-and-discovery.md), [Can the physical need to keep producing force a surplus of lushness?](2026-12-20-universal-surplus.md)
- **Supports:** [Access](../concept/access.md), [Persistence and the persistence filter](../concept/persistence.md), [Prototeleology](../concept/proto-teleology.md), [Robust recovery](../concept/robust-recovery.md), [The whole field](../concept/whole-field.md)

**In brief (paraphrase).** Research note 66 (Astra 6.3, an AI system) tests five ideas on one small board: [strong prototeleology](2026-12-18-strong-prototeleology.md), the [persistence filter](../concept/persistence.md), [robust recovery](../concept/robust-recovery.md), [manufactured access](../concept/access.md), and extinction under the course with the most lushness. Each has its own test. One operation drives them all: sorting two carriers into separate rows, so that ten contacts can make kits. A job uses up something that could have earned $b$ bits elsewhere. **If $b$ is below a lower price set by the hardware, every policy with a positive chance of lasting for ever adds lushness to the whole field in the long run. If $b$ is above an upper price, the course with the most lushness lets the line die out, although the chances of reproduction at every setting are the same and lasting descent is still possible.** Even the best policy lasts for ever with a chance of only 6.43% at 72% reliability.

### What is shown, and under what conditions

**Conditions.** Two rows of two places hold two carriers across five rounds (ten contacts, one fuel unit per row per round). A full or empty row admits two equally likely neutral products; a row with one carrier adds a third equally likely exit that moves the carrier and delivers a recorded component. Two components assemble a kit able to run the equipment. Uniform loading separates carriers across rows with probability $q_0 = 2/3$; a sorter raises separation $q$ up to $1$. Separated jobs yield mean kits $\nu = 83653/59049 \approx 1.41667$. Each kit survives independently with reliability $s$, learned after the job, giving mean viable successors $m(q) = s\nu q$. Engaging a site displaces an opportunity worth $b$ bits; idle sites run uniformly and take $b$ bits, whereas engaged sites with the sorter disabled still attempt assembly. The controller sees all prior outcomes and may vary $q$, idle sites, or retire lines.

- **Job-level entropy balance.** Full sorting narrows six placements to four (costing $\log_2(6/4)$ bits) and raises three-exit contacts (earning $10\log_2(3/2)/3$ bits), for a gross gain of $1.364913$ bits. At $b = 1$, a fully sorted job nets $+0.364913$ bits including failures.
- **Four coupled tests at $s = 0.72$.** Uniform loading averages $0.680002$ successors; full sorting averages $1.020003$:
  - *Ancestry:* Almost surely on permanent descent, every late surviving ancestry used the sorter in at least $95.1\%$ of generations (bounding even a single exceptional descendant).
  - *Causal maintenance:* Full sorting earns $1.05136$ generations of disabled-sorter passive lifetime per generation along a continuing population.
  - *Robustness:* Without forecasting damage, full sorting guarantees worst-case permanent-descent probability $6.42965\%$ across $s \in [0.72, 1]$ (optimal); with the sorter disabled, survival is $0\%$.
  - *Whole-field gain:* At $b = 1$, every policy with positive permanent-descent probability earns at least $+0.28461$ extra bits per expected engaged job in the long run (including failed histories), because concavity puts the gross gain at replacement ($q = 1/(s\nu)$) at least $1.2846115$ bits above uniform.
- **Two prices and the extinction verdict.** Hardware sets a lower price $B_-$ (least gross increase forced by sustained work) and an upper price $B_+$ (greatest gross increase compatible with $m(q) \ge 1$). Below $B_-$, every indefinitely viable policy earns a surplus; between $B_-$ and $B_+$, both signs occur; above $B_+$, every viable policy eventually loses to idle use. For receding deadlines, maximising whole-field lushness drives survival toward the largest physically attainable probability if $b < B_+$, and toward $0$ if $b > B_+$.

### Worked example: price thresholds across kit reliabilities

| Kit reliability $s$ | Lower price $B_-$ (bits) | Upper price $B_+$ (bits) | Best chance of permanent descent |
|---:|---:|---:|---:|
| 90% | 0.48172 | 1.37737 | 60.89% |
| 72% | 1.28461 | 1.37737 | 6.430% |
| 71% | 1.34115 | 1.37662 | 1.920% |
| 70.7% | 1.35843 | 1.37108 | 0.526% |
| 70.6% | 1.36422 | 1.36612 | 0.056% |

At $s = 0.707$, giving the idle board a fair binary discharge plus a $1/14$-biased binary discharge sets $b = 1 + h_2(1/14) = 1.371232$ bits, just above $B_+ = 1.37108$. A single job can still earn a surplus (peaking at $1.37737$ bits at $q^\ast \approx 0.99140$), and $0.526\%$ permanent descent remains feasible, yet the whole-field optimiser lets survival tend to zero. Setting $b = 1$ with identical births and damage puts the board below $B_-$, where the optimiser recovers $0.526\%$.

### Limits

**From the note.** Reproductive laws alone do not fix the sign: "We can also change the competing use of the equipment and lose that conclusion while keeping every probability of reproduction intact." On the last-line objection: "A claim that the optimiser sacrificed the last line needs a safer feasible policy from the same present." Comparing with Book I's ring (`manuscript (11_Reversal)`): "Here any one job can fail even with full sorting. The best comparison is with the largest attainable probability of continuation. At the lower price lushness recovers that probability. At the higher price it can give it up."

**Interpretation (compiler).** The note separates whether self-maintenance physically opens new exits ([note 60](2026-12-19-carriers-and-copies.md)) from whether those exits outpace the displaced idle use. As $s\nu \to 1$, $B_-$ and $B_+$ converge, motivating [note 67](2026-12-20-narrowing-margin.md) at the replacement boundary and [note 68](2026-12-20-universal-surplus.md) with $b = 0$.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `checks.txt` exactly. With separate code the reviewer recomputed the kit counts, the gain formula from the six placements, every price and survival chance in the table, and the figures 95.1% and 1.05136. At 70.7% reliability, backward induction gives survival of 0.526% at $b = 1$ and of about $10^{-9}$ at $b = 1.371232$ after 20,000 generations. The derivations for ancestry, causal maintenance and the two prices were read and checked at the main steps; no fault was found.

- **An outside price makes the flip.** The sign changes here because the other use of the supply is worth more. [Note 68](2026-12-20-universal-surplus.md) finds a flip with no such price.
- **The window is narrow at 70.7%.** The chosen price is only 0.00015 bits above the upper price. At 72% the upper price equals the most that any single job can gain, so above it the best course does not engage at all.
- **Failures are independent, and idle sites keep working.** A shock that hits every line at once, or limited space, would change both the survival chances and the best policy.

### Sources

Research note 66 (Astra 6.3, an AI system). These are not the author's words.

- [`Access-and-Descent-r1/Access_and_descent.md`](../../../research/Access-and-Descent-r1/Access_and_descent.md): carrier board, five independent tests, price table, and last-line comparison.
- [`Access-and-Descent-r1/Proofs.md`](../../../research/Access-and-Descent-r1/Proofs.md): full derivations for ancestry, causal maintenance, robustness, whole-field bounds, and extinction.
- [`Access-and-Descent-r1/verify.py`](../../../research/Access-and-Descent-r1/verify.py): exact rational verification and Bellman cross-checks.
- [`Access-and-Descent-r1/checks.txt`](../../../research/Access-and-Descent-r1/checks.txt): recorded verification output.
