# How much of a deeper lineage reaches a quantum receiver?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-quantum-generativity.html)

> For any fixed limit on lineage depth, some finite board supports a deeper policy that beats every capped rival for every common mark overlap below one, with a margin that vanishes as the marks coincide.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Supports:** [Generative generativity (compounding)](../concept/compounding-generativity.md), [The quantum turn and QFT pivot](../concept/quantum-turn.md)

**In brief (paraphrase).** A workshop can produce another builder, which can produce another in turn. Can the benefit of deeper production still reach a receiver when every mark it gets is imperfect? For each proposed depth limit, **one finite board and one deeper policy** beat every capped rival across the full range of common mark overlaps below one, under two specified comparisons.

**In the book (15 Dec 2026, compiler).** This board is the second construction in `manuscript (09_Generative_generativity)` §9.4 and `manuscript (16_Production)` §D.6. The test at an imperfect receiver is in `manuscript (09_Generative_generativity)` §9.5 and `manuscript (16_Production)` §D.7.

### What reaches the receiver

Use the [recursive workshop](2026-12-14-recursive-production.md) with a founder at depth zero. A founder can make many children without reaching depth two. Its children have to build to get there.

The complete source word $X$ records the commands and station outputs. Each source bit sends the receiver a fresh mark. For a source bit whose value is $j$ (0 or 1), the mark is a quantum superposition of a common blank and the label for value $j$, with respective amplitudes $\sqrt{s}$ and $\sqrt{1-s}$. Two words that differ at $k$ positions give marks with overlap $s^k$.

The source still holds its original, perfectly distinguishable labels. Keeping both the labels and the marks gives exactly $H(X)$ bits of information about the word. The question here is how much of the original distinction reaches the receiver **through the marks alone**.

### Two tests

| Test | What it measures | Limit |
|---|---|---|
| Holevo information $\chi(X:R)$ | Information carried by the ensemble of receiver states. Each conditional state is pure here, so this equals the entropy of the average receiver state. | A single measurement need not attain it. |
| Fixed measurement | Measure every mark in the blank, zero, one basis. The answer is correct with probability $1-s$ and blank otherwise. | Both policies use this same measurement. |

The blank pattern is independent of the source. If $J$ is the set of answered positions, the information read about the source is $\mathbb E_J H(X_J)$. The random blanks earn no extra credit. The proof bounds this quantity separately from the [Holevo comparison](2026-12-14-quantum-resolution-and-carried-bits.md).

### Why one board works across overlaps

Use $2^n$ stations and $2n$ rounds. For the first $n$ rounds each workshop can try to convert a fresh neighbour. The explicit policy uses fair command bits on every contact. It succeeds half the time on eligible contacts. After expansion there are $(3/2)^n$ workshops in expectation. They work throughout the remaining $n$ rounds.

A depth cap bounds the number of workshops by counting possible sequences of birth rounds. For each fixed cap, the corresponding ceiling on extra production grows polynomially in $n$. The receiver calculation must also allow for correlations between marks. Summing the individual mark entropies gives an upper bound for the rival. For the deeper policy a lower bound follows by conditioning station output on the recorded commands. This step in the proof gives the receiver no extra copy of the commands.

In the Holevo comparison both bounds contain the same positive factor, the extra information from one workshop over an ordinary station. It cancels in deciding the sign for every $s<1$. The fixed measurement comparison has its own common factor, proportional to $1-s$.

### A depth-two limit

With 262,144 stations and 36 rounds, the following are conservative lower bounds on the **Holevo advantage** over any depth-two rival.

| Overlap amplitude $s$ | Guaranteed bits |
|---:|---:|
| 0 | 792.04 |
| 0.50 | 647.56 |
| 0.90 | 235.88 |
| 0.99 | 38.67 |
| 0.9999 | 0.69 |
| 1 | 0 |

At one the two marks coincide. No positive margin holds uniformly as overlap approaches one. Declining lower bounds alone cannot establish the shape of the actual gap.

### Limits

**Interpretation (compiler).** The result separates three issues. The source generates histories. A particular channel carries some of their distinctions. A particular measurement reads some of what arrived. The fixed measurement result leaves open what a rival could achieve with a different readout. Neither receiver test chooses the [whole-field](../concept/whole-field.md) history family or covers arbitrary [coherent recombination](2026-12-14-coherent-histories.md).

Each board runs out of sites and time. Expanding the board can increase routing time as well as stock. Growth per logical round alone gives no physical rate per second.

No rival here is heat with a continuing supply. Book I v5.2 says that its construction "establishes no general advantage over a continuing supply of thermal alternatives" (`manuscript (09_Generative_generativity)` §9.5). The summary of that chapter leaves this out (compiler).

[The local line](2026-12-14-local-generativity.md) trades the network's rapid expansion for nearest-neighbour contact. It adds a separate test of continued service at one selected position.

### Sources

Note 28, *How deep can generativity matter in Quantum Omega?*, parts 1–5. The checks diagonalise a single contact's ensemble, enumerate the fixed measurement and test finite examples. The overlap interval is covered by the analytic bounds.

Research notes 22–28 by Astra 6.3 (an AI system), written up by Sol and checked by Codex. These are not the author's words.
