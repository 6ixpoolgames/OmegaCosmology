# How much must a survivor produce?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-19-replacement-threshold.html)

> For the fixed interaction of note 60, there is an exact limit on how much whole-field lushness a growing lineage must add, in the limit of large boards. On one finite board with 837 parts per copy, two rules can both keep a lineage going, yet one gains over 488 bits per active job and the other loses, even against equilibrium loading.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Can the same operation fund a successor and open more futures?](2026-12-19-carriers-and-copies.md), [When maximising lushness closes almost every immediate future](2026-12-19-future-builders.md)
- **Supports:** [Persistence and the persistence filter](../concept/persistence.md), [Generative generativity (compounding)](../concept/compounding-generativity.md), [The whole field](../concept/whole-field.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md), [The activity confound and sufficiency](../tension/activity-confound-and-sufficiency.md)

**In brief (paraphrase).** Research note 62 (Astra 6.3, an AI system) finds the exact boundary behind the result of [note 60](2026-12-19-carriers-and-copies.md). A lineage must deliver enough parts to replace itself, and each delivery adds history bits. **If a copy needs many parts, a lineage that lasts must beat the stated alternative use of its resources. If a copy needs fewer parts, a lineage can last and still add less than that alternative.** On large boards the guaranteed gain per active job-round is $\beta\rho - D - \chi$: the bits per part times the parts per round, minus what the alternative would earn and the cost of copying. One finite board with 837 parts per copy shows why the limit matters. Equilibrium loading dies out. One growing rule gains more than 488.60 bits per active job. Another loses more than 3.87 bits, even against equilibrium loading.

### What is shown, and under what conditions

**Conditions.** The four-site carrier board of [note 60](2026-12-19-carriers-and-copies.md) with $T$ rounds (lengthening the horizontal prefix while keeping 8 alternating tail rounds), fixed contact delivery probability $a = 0.4014249667\ldots$, extra entropy $g = 0.5190414119\ldots$ bits, and $\beta = g/a$. As $T \to \infty$, let $k/T \to \rho$ and $b/T \to \chi$. Every living template attempts to transmit; unoccupied boards run one of two unassisted baselines. With $C_n$ engaged jobs and $\Delta H_n$ whole-tree excess through $n$ seasons, the normalised score is $\Delta H_n / (T\mathbb E C_n)$, taking $n \to \infty$ at fixed $T$ first, then $T \to \infty$, over lineages with $\mathbb E C_n \to \infty$.

- **Exact material balance and excess.** Including all stranded components $L_n$ (even inherited parts lost with failed parents), every history from $V_0 = 1$ satisfies $\sum M = k(C_n + V_n - 1) + L_n$, giving
  $$\Delta H_n = (2T + \beta k - F_T - b)\mathbb E C_n + \beta k(\mathbb E V_n - 1) + \beta\mathbb E L_n + \mathbb E\sum_{\text{engaged}} H_{\text{launch}},$$
  where $F_T$ is the baseline's entropy before releasing its preparation stock. Stranded components enter positively because their physical transfers occurred; failure is charged via lost descendants.
- **Sharp asymptotic lower bound.** For $0 < \rho < 2a$, the sharp lower limit of $\Delta H_n / (T\mathbb E C_n)$ over growing lineages with this interaction is $\beta\rho - D - \chi$. Sharpness is proved without conditioning on survival using a growing rule with $\lambda = 1 + 1/T$.
- **Critical thresholds at $\chi = 1/48$.** Against uniform loading with the fixed interaction ($D = 4g/3$), critical $\rho \approx 0.55135$. Against the best rival with at most $2/3$ initial separation and arbitrary legal exit control ($D = \tfrac{4}{3}\log_2(3/2)$), critical $\rho \approx 0.61932$. For $\rho \in (0.61933, 2/3)$—which contains note 60's $960/1536 = 0.625$—uniform loading dies out, any persistent fixed-interaction lineage eventually beats even the stronger rival (on large enough boards), and repeating the one-job optimum of [note 61](2026-12-19-future-builders.md) also sustains descent.
- **Opposite signs in one finite board.** At $T = 1{,}536$, $k = 837$, $b = 32$ ($\rho \approx 0.5449$), uniform loading dies out almost surely ($4Ta/3 < k$), yet two growing rules have opposite signs against uniform release: always separating earns **> +488.60 bits per active job** (and beats the stronger rival), whereas separating when carrying spares and otherwise separating with probability $q$ tuned to $\lambda = 1.001$ earns **< −3.87 bits per active job**.

### Worked example: the 837-component split

At $T = 1{,}536$, $k = 837$, $b = 32$, compared against uniform loading with the fixed interaction on every unoccupied board:

| Rule on 837-component board | Fate of lineage | Proven bound per active job | Numerical estimate (`lineage.txt`) |
|---|---|---:|---:|
| Uniform release (with template) | Dies out with prob. 1 | — | — |
| Always separate at launch | Can last for ever; beats both rivals | > +488.60 bits | ≈ +494.04 bits |
| Separate with spares, else prob. $q$ ($\lambda = 1.001$) | Can last for ever, rarely; expected numbers grow by 1.001 a generation | < −3.87 bits | ≈ −12.04 bits |

Numerically, $q \simeq 0.00464788$, so about 68.09% of expected late jobs begin separated. Because jammed zero-carry parents deliver at most 16 units in the tail and cannot reproduce, tuning $q$ holds growth just above 1 while trailing uniform release plus the 32-bit stock.

### Limits

**From the note.** The note warns against treating survival as an automatic certificate of whole-field gain:

- "A lower component requirement makes survival easier. It can simultaneously weaken the conclusion about what survival guarantees for the rest of the field."
- "The 837-part experiment shows why inability of the furnace to transmit a pattern cannot settle the comparison by itself."
- "The word *sharp* refers to the stated interaction, benchmark and order of limits. General contact control changes the cost per delivery."

**Interpretation (compiler).** This sharpens the boundary between [persistence](../concept/persistence.md) and whole-field gain. Showing that an equilibrium furnace cannot copy a pattern does not prove a copying lineage beats it: when $\beta\rho < D + \chi$, a slow-growing lineage can persist while trailing uniform release. Only when replacement is sufficiently demanding ($\beta\rho > D + \chi$) does persistence force a whole-field surplus over the stated baseline, directly informing [the activity-confound and sufficiency tension](../tension/activity-confound-and-sufficiency.md).

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound with caveats. `verify.py` and `lineage.py` were read first (the second needs `numpy`; neither uses the network, a subprocess or file writes), run on a copy, and match `checks.txt` and `lineage.txt`. The balance of parts, the limit, and the construction of the slow rule were read, their main steps were checked by hand, and they hold. Separate code recomputed both critical values (0.55135 and 0.61932) and, with its own matrices, the two rules: $q = 0.004648$, and gains of +494.04 and −12.04 bits per active job.

- **The slow rule survives rarely.** Its founder starts with no spare parts and separates its carriers less than once in 200 tries. In the reviewer's simulation, 18 of 4,000 such lines still had descendants after 200 generations; with the fast rule all 300 lines had descendants after 40. "Can sustain descent" means a positive chance, not a likely one.
- **The slow rule was built for the test.** It jams its own launch on purpose. The note says that its frequency in nature is unknown.
- **The order of limits matters.** Many generations come first, then larger boards, with growth allowed to come as close to one as wanted. A fixed growth margin would raise the bound.
- **The baseline matters.** As in note 60, the stronger rival may separate its carriers at most two thirds of the time.
- **The score is per active job.** It keeps the sign against one baseline. It cannot rank two rules that run different numbers of jobs.

### Sources

Research note 62 (Astra 6.3, an AI system). These are not the author's words.

- [`Carriers-and-Copies-r1/Replacement_threshold.md`](../../../research/Carriers-and-Copies-r1/Replacement_threshold.md): sharp lower limit, 837-component construction, mean offspring matrix, and material balance.
- [`Carriers-and-Copies-r1/Proofs.md`](../../../research/Carriers-and-Copies-r1/Proofs.md): carrier interaction, carried-work test, and survival estimate.
- [`Carriers-and-Copies-r1/verify.py`](../../../research/Carriers-and-Copies-r1/verify.py): analytic bounds and integer enclosures (matched `checks.txt` byte-for-byte under `py -I`).
- [`Carriers-and-Copies-r1/checks.txt`](../../../research/Carriers-and-Copies-r1/checks.txt): recorded certified bounds.
- [`Carriers-and-Copies-r1/lineage.py`](../../../research/Carriers-and-Copies-r1/lineage.py) and [`Carriers-and-Copies-r1/lineage.txt`](../../../research/Carriers-and-Copies-r1/lineage.txt): numerical policy evaluation (needs `numpy`).
