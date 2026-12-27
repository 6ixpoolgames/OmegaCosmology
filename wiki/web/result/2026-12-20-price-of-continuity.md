# What does it cost to keep the last line alive?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-price-of-continuity.html)

> For a builder with full control, one comparison fixes the price of keeping at least one line alive until a deadline. If a job gains more than the least cost of replacing itself, the price falls to nothing as the deadline moves away. If it does not, the price grows without limit.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Can a builder manufacture its own route out of the extinction gamble?](2026-12-20-building-a-spare.md), [Extinction and the work that survives it](2026-12-20-extinction-and-production.md), [When maximising lushness closes almost every immediate future](2026-12-19-future-builders.md)
- **Needed by:** [When survival requires manufactured access](2026-12-20-access-and-descent.md), [When does work create a dependence on its maker?](2026-12-26-work-that-needs-its-maker.md)
- **Supports:** [Persistence and the persistence filter](../concept/persistence.md), [Generative generativity (compounding)](../concept/compounding-generativity.md), [The lushness profile, and volume](../concept/lushness-profile.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** Research note 65 (Astra 6.3, an AI system) asks how much lushness a builder gives up to guarantee that at least one line survives to a deadline $n$. The builder can set the chance of every history of its own work. **A job that gains over idle equipment is not enough. Let $A$ be the most a single job can gain, and $I$ the least it must give up to leave one successor on average. If $A > I$, the best course almost surely keeps a line as the deadline recedes, and the price of certainty falls to zero. If $A \le I$, the best course almost surely loses every line, and the price grows without bound.** The price is exactly $-\log_2 s_n$ bits, where $s_n$ is the chance that a line survives under the unrestricted best course. The result extends to [note 61](2026-12-19-future-builders.md)'s 960-component machine.

### What is shown, and under what conditions

**Conditions.** One builder starts on a complete finite tree through $n$ generations; idle sites earn $R$ bits per job and cannot restart a lost line. Each active job has $N$ distinguishable histories, with $N_j$ yielding $j \in \{0, \dots, D\}$ identical children ($D \ge 2$, $N_0, N_D > 0$), uniform law $p_j = N_j/N$, generating function $f(z) = \sum_j p_j z^j$, and local surplus $A = \log_2 N - R > 0$. The controller has full conditional control over local distributions using earlier active records, including serialised sibling communication for constrained certainty.

- **Exact continuity-price identity.** Under the unrestricted optimum $P_n^\ast(T) = 2^{-R c(T)} / Z_n$ on active trees $T$, restricting to trees with a generation-$n$ survivor yields
  $$\text{cost of guaranteed continuity in bits} = -\log_2 s_n,$$
  where $s_n = 1 - Y_n/Z_n$ obeys $Z_{n+1} = 2^A f(Z_n)$ ($Z_0 = 1$) and $Y_{n+1} = 2^A f(Y_n)$ ($Y_0 = 0$).
- **Replacement cost $I$ and adaptive bound.** Minimum local entropy forfeited for mean offspring $\ge 1$ is $I = \min_{\mathbb E_\nu j \ge 1} D_{\rm KL}(\nu \| p) = \max_{z \ge 1} \log_2(z / f(z))$. With $a = \log_2 z_\ast$, every adaptive rule with $C$ engaged jobs and $X$ final successors obeys
  $$\Delta H_n \le (A - I)\,\mathbb E C + a(1 - \mathbb E X).$$
  When $A \le I$, no burst buys unbounded excess; $A > I$ holds iff some fixed rule combines positive surplus with mean $> 1$.
- **Three-regime phase transition as $n \to \infty$.**
  - **$A > I$:** $s_n \to 1$ with $-\log_2(1 - s_n) = \Theta(D^n)$; continuity price tends to **0**.
  - **$A = I$:** $s_n = \Theta(n^{-2})$; continuity price grows as **$2\log_2 n + O(1)$ bits**.
  - **$0 < A < I$:** $s_n$ decays geometrically ($s_{n+1}/s_n \to g'(L) < 1$); continuity price grows **asymptotically linearly** in $n$.
- **960-component carry machine ([note 61](2026-12-19-future-builders.md)).** At $b = 32$ with carried partial assemblies, the unrestricted optimum's extinction probability $q_n(0)$ satisfies $-\log_2 q_n(0) = \Theta(\lambda^n)$ ($3.00818554 < \lambda < 3.00818555$), so guaranteed continuity costs only $2^{-\Theta(\lambda^n)}$ bits—though every finite deadline still allows immediate failure with positive probability.

### Worked example: the four-round carrier board

Running [note 60](2026-12-19-carriers-and-copies.md)'s board for 4 horizontal rounds (8 fuel units, 3 components per copy, no carry, at most 2 children) gives $N = 26{,}756$ histories: $N_0 = 12{,}800$, $N_1 = 13{,}440$, $N_2 = 516$. The uniform local optimum averages **0.540888 children** and dies out. An inactive board earns $F = 13.7047625\ldots$ bits plus a binary discharge worth $b$ bits. Replacement costs $I = 0.526115$ bits, giving critical price $b_\ast = \log_2(N_1 + 2\sqrt{N_0 N_2}) - F = 0.476697\ldots$ bits. Comparing two installations with second-outlet probability $1/16$ ($b = 0.337290$) vs $1/8$ ($b = 0.543564$):

| Best whole-tree policy | $b = 0.337290$ bits ($A > I$) | $b = 0.543564$ bits ($A < I$) |
|---|---:|---:|
| Local one-job gain $A$ | 0.665522 bits | 0.459248 bits |
| Continuity at 1 generation | 52.16% | 52.16% |
| Continuity at 10 generations | 12.40% | 3.45% |
| Continuity at 20 generations | 49.19% | 0.505% |
| Continuity at 24 generations | 99.86% | 0.246% |
| Continuity price at 24 generations | ≈ 0.002 bits | ≈ 8.67 bits |
| Long-horizon limit | 100% (price → 0) | 0% (price → ∞) |

### Limits

**From the note.** The note bounds the physical scope of the exact price formula and contrasts it with [note 64](2026-12-20-building-a-spare.md)'s restricted ring:

- "The cost formula here depends on how finely a machine can control production. In the restricted ring, even a survival probability above a half can coexist with an arbitrarily large cost of guaranteeing survival. In the fully controlled tree that probability puts the cost below one bit."
- "Whether a system can actually direct its production that way is a further physical question."

**Interpretation (compiler).** Note 65 gives one criterion for builders with full control of their own histories: $A > I$. It does not cover notes 63 and 64, where the controls are restricted. A positive local surplus ($A > 0$) does not guarantee preservation unless it exceeds replacement cost $I$; below $I$, the optimum harvests the surplus and lets the lineage die out. [Note 68](2026-12-20-universal-surplus.md) shows the same split with a weaker control and no separate price for engaging.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `price.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `price.txt` exactly. With separate code the reviewer recounted the 26,756 histories, found $I = 0.526115$ by scanning every law with one child on average, and reproduced $b_\ast = 0.476697$ and the survival chances and prices at 1, 10, 20, 24 and 48 generations. The price identity was checked by listing all 508 trees of a small three-generation example. The three regimes follow from the proof, which the reviewer read and checked at the main steps. The proof for the 960-component machine takes its bounds from note 61, and the reviewer took those as given.

- **Full control is the strong premise.** The price falls below one bit once $s_n$ passes a half because the builder can shift the chance of any history. [Note 64](2026-12-20-building-a-spare.md)'s lone line has only a few fixed gates, so it can pay over 98,000 bits with $s_n$ above one half.
- **Each deadline has its own optimum.** The dip and recovery in the table (52.16%, 12.40%, 99.86%) compare different policies. No extinct line revives.
- **The criterion assumes identical children.** Unfinished parts carried to a child need the separate treatment of the 960-component machine.

### Answered by the author (15 Dec 2026)

When $0 < A \le I$, the course with the most lushness lets the line die out, and a guarantee costs ever more. Does [caring that caring can continue](../claim/caring-that-caring-can-continue.md) ask us to pay? The author was asked about the same choice, a course certain to keep caring going against a larger future: "Lushness decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1). On that answer, no (compiler). The statement is older than this note. The ranking is at order one, the Book I count; see [which order measures lushness](2026-12-26-which-order-measures-lushness.md).

### Sources

Research note 65 (Astra 6.3, an AI system). These are not the author's words.

- [`Building-a-Spare-r1/Price_of_continuity.md`](../../../research/Building-a-Spare-r1/Price_of_continuity.md): continuity-price identity, replacement cost $I$, adaptive bound, three-regime phase transition, and 960-component proof.
- [`Building-a-Spare-r1/price.py`](../../../research/Building-a-Spare-r1/price.py): enumeration, integer checks, and recursions.
- [`Building-a-Spare-r1/price.txt`](../../../research/Building-a-Spare-r1/price.txt): recorded verification output.
- [`Carriers-and-Copies-r1/checks.txt`](../../../research/Carriers-and-Copies-r1/checks.txt): integer enclosures used in the 960-component proof.
- `chat, 2026-12-15`, H1: the author's answer of 15 December 2026.
