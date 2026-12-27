# Nonuniform random number generation (Knuth-Yao and Han-Hoshi)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/random-number-generation.html)

> Knuth and Yao's 1976 tree-sampling lower bound and Han and Hoshi's 1997 interval algorithm for simulating target distributions from coin flips; uncited in Book I v5.2 and linked here (compiler) to Appendix C.

*Entry (generated):* **outside** · status **compared** · standing **stated** · updated 2026-12-16

- No typed links yet.

> **Nonuniform random number generation** (information theory and algorithms, 1976 and 1997): generating exact samples from a target probability distribution using the fewest random bits.
> [Wikipedia](https://en.wikipedia.org/wiki/Non-uniform_random_variate_generation); key papers: Knuth and Yao 1976 (book chapter; no DOI, so no link checked); [Han and Hoshi 1997](https://doi.org/10.1109/18.556116).

| Facts | |
|---|---|
| Field | Information theory and algorithms |
| Originator | Donald E. Knuth and Andrew C. Yao (1976); Te Sun Han and Mamoru Hoshi (1997) |
| Relation to the framework | Compared (uncited in v5.2; compiler's link via v5.2 review) |
| First appearance in the sources | 15 December 2026, an independent review of Book I v5.2 (Claude), which names both works as uncited background for Appendix C |
| Last updated | 16 December 2026 |

### What it is

Donald E. Knuth and Andrew C. Yao (1976, "The complexity of nonuniform random number generation", in *Algorithms and Complexity: New Directions and Recent Results*, Academic Press, pp. 357–428) modelled exact sampling from a discrete distribution by binary decision trees driven by independent fair coin flips, proving that the expected number of flips is at least the Shannon entropy $H(Y)$ and at most $H(Y) + 2$. Te Sun Han and Mamoru Hoshi (1997, *IEEE Transactions on Information Theory* 43(2), 599–611) generalised this with the interval algorithm, partitioning $[0,1)$ into subintervals matching the input and target laws so that an arbitrary discrete source can simulate an arbitrary target distribution at the optimal asymptotic entropy ratio.

### How the framework uses it

Book I v5.2 does **not** cite Knuth and Yao (1976) or Han and Hoshi (1997); this link is the **compiler's**, following the review of v5.2 (Claude, 15 December 2026), which names both works as uncited background and asks for them to be cited in Ref [12]. In `manuscript (15_Delivery)` §C.2 and `manuscript (15_Delivery)` §C.3, the replacement theorem bounds the expected number $C(n)$ of extra binary draws needed to convert $n$ copies of a supply sequence $X$ into $n$ copies of a promised sequence $Y$ on a finite calendar of $T$ dates. The lower bound pads a decision tree to count stopping information, and the upper bound partitions a probability interval twice at each date and overlaps input pieces with target extensions.

### Where the framework differs

The compiler notes two structural differences between the classical papers and Appendix C (compiler):

- **Sequential deadlines:** Knuth–Yao and Han–Hoshi convert an entire source block into a target block without intermediate delivery dates. Appendix C enforces a causal calendar of $T$ deadlines, so the asymptotic rate is governed by the worst prefix entropy shortfall $D = \max_{0 \le t \le T} [H(Y,t) - H(X,t)]$ rather than only the final entropy difference.
- **Biased draws and batching:** `manuscript (15_Delivery)` §C.2 lets the converter set arbitrary conditional probabilities on each binary draw at unit cost, and `manuscript (15_Delivery)` §C.3 uses prefix-free interval coding across $n$ independent copies to achieve $nD \le C(n) \le nD + K\sqrt{n} + 2T$.

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Flagged by the review as uncited standard background for Appendix C's tree bound and interval construction | the review of v5.2 (Claude, 15 December 2026) |
| 15 Dec 2026 | Causal interval-overlap and decision-tree proof of the replacement theorem (uncited) | `manuscript (15_Delivery)` §C.2, `manuscript (15_Delivery)` §C.3 |

### Sources

| Source | Supports |
|---|---|
| `manuscript (15_Delivery)` §C.2, `manuscript (15_Delivery)` §C.3 | Replacement-theorem lower bound and interval-partition construction |
| The review of v5.2 (Claude, 15 December 2026) | Names Knuth–Yao (1976) and Han–Hoshi (1997) as uncited background |
