# Entropy and information (Claude E. Shannon)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/shannon.html)

> Shannon entropy measures the average information of a finite probability distribution in bits; Book I v5.2 borrows the formula to define log lushness and derives it from an observer premise.

*Entry (generated):* **outside** · status **borrowed** · standing **stated** · updated 2026-12-16

- No typed links yet.

> **Shannon entropy** (information theory, 1948): for a discrete probability distribution $p = (p_1, \dots, p_n)$, the average information is $H(p) = -\sum_i p_i \log_2 p_i$ bits.
> [Wikipedia](https://en.wikipedia.org/wiki/Entropy_(information_theory)); key paper: [Shannon 1948, Part I](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) and [Part II](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x).

| Facts | |
|---|---|
| Field | Information theory |
| Originator | Claude E. Shannon (*Bell System Technical Journal* 27, 379–423 and 623–656, 1948) |
| Relation to the framework | Borrowed (formula used for log [lushness](../concept/lushness.md); cited as Ref [4] in Book I v5.2) |
| First appearance in the sources | 15 Dec 2026 in Book I v5.2 (`manuscript (06_Lushness)` §6.2); earlier drafts and notes also use Shannon entropy |
| Last updated | 16 December 2026 |

### What it is

In *A Mathematical Theory of Communication* (1948), Claude E. Shannon defined the entropy of a discrete probability source as $H = -\sum_i p_i \log_2 p_i$ (in bits). It measures the average surprise of a draw, vanishes for a certain outcome, reaches its maximum $\log_2 n$ on $n$ equally likely outcomes, and sets the minimum average code length for lossless compression. Under staged disclosure it obeys the chain rule $H(X, Y) = H(X) + \sum_i p_i H(Y \mid X = i)$.

### How the framework uses it

Book I v5.2 (drafted by Astra 6.3, an AI system) cites Shannon (1948) as Ref [4] (`manuscript (20_References)`). In `manuscript (06_Lushness)` §6.2, the draft introduces average surprise $\log_2(1/p)$ as one of two candidate history counts alongside the collision count. In `manuscript (06_Lushness)` §6.4, it identifies the resulting breadth as Shannon entropy: "This quantity is Shannon entropy." Raising two to that number of bits gives [lushness](../concept/lushness.md): "A single certain history supplies zero bits and has lushness one."

Appendix B (`manuscript (14_Counting)` §B.1 and `manuscript (14_Counting)` §B.4) derives $H(p) = -\sum_i p_i \log_2 p_i$ and its chain rule $H(X, Y) = H(X) + \sum_i p_i H(Y \mid X = i)$ from continuity, symmetry, uniform calibration, and the [observer principle](../claim/observer-principle.md).

### Where the framework differs

Shannon's 1948 theory concerns communication channels, source coding, and statistical properties of symbol sequences. Book I v5.2 applies the same formula to finite physical history records and converts bits to an effective count $2^H$ rather than stopping at code length (compiler). Book I v5.2 also treats the choice to measure an unresolved question by the difference $F(X, Y) - F(X)$ as an explicit premise rather than an engineering assumption about message length (`manuscript (06_Lushness)` §6.4).

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Book I v5.2 (Astra 6.3) cites Shannon (1948) as Ref [4] for average surprise and Shannon entropy in defining lushness | `manuscript (06_Lushness)` §6.2; `manuscript (06_Lushness)` §6.4; `manuscript (14_Counting)` §B.1; `manuscript (14_Counting)` §B.4 |

### Sources

| Source | Supports |
|---|---|
| `manuscript (06_Lushness)` §6.2 | Average surprise candidate and citation [4] |
| `manuscript (06_Lushness)` §6.4 | Identification of Shannon entropy and $2^H$ lushness |
| `manuscript (14_Counting)` §B.1 | Comparison of Shannon count with collision count |
| `manuscript (14_Counting)` §B.4 | Formula $H(p) = -\sum p_i \log_2 p_i$ and chain rule |
| `manuscript (20_References)` | Ref [4] bibliographic entry |
