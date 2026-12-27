# Branching processes (Galton and Watson)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/branching-processes.html)

> Galton and Watson's 1875 stochastic population model in which a critical process with mean one offspring dies out almost surely; uncited in Book I v5.2 and compared here (compiler) with the finite ring of Chapter 11 and Appendix E.

*Entry (generated):* **outside** · status **compared** · standing **stated** · updated 2026-12-16

- No typed links yet.

> **Galton–Watson branching process** (probability theory, 1875): a discrete-time Markov chain in which each individual independently produces a random number of offspring from a fixed distribution; when the mean number of offspring is one (and not deterministically one), the population becomes extinct with probability one.
> [Wikipedia](https://en.wikipedia.org/wiki/Galton%E2%80%93Watson_process); key paper: [Watson and Galton 1875](https://doi.org/10.2307/2841222).

| Facts | |
|---|---|
| Field | Probability theory and stochastic processes |
| Originator | Francis Galton and Henry William Watson (1875) |
| Relation to the framework | Compared (uncited in v5.2; compiler's link) |
| First appearance in the sources | Not cited in the sources; linked to Book I v5.2 (15 December 2026) by the compiler |
| Last updated | 16 December 2026 |

### What it is

Henry William Watson and Francis Galton (1875, "On the Probability of the Extinction of Families", *Journal of the Anthropological Institute of Great Britain and Ireland* 4, 138–144) introduced generating-function methods to compute the probability that a family line dies out when each member leaves $k$ successors with fixed probability $p_k$, independently of all others. In this unbounded-population model, the critical case with mean offspring $\mu = 1$ and positive variance suffers almost-sure extinction: although the expected population remains constant at its starting size forever, every non-trivial critical lineage eventually hits zero with probability one.

### How the framework uses it

Book I v5.2 does **not** cite Galton and Watson (1875); this link is the **compiler's**. In `manuscript (11_Reversal)` §11.1, `manuscript (11_Reversal)` §11.2, and `manuscript (11_Reversal)` §11.3, the ring model starts with one active line on an even ring of $K$ places, where every available setting preserves the expected number of lines at one per round. Under the independent setting at mixed pairs, a single line leaves 0, 1, or 2 successors with probabilities $1/4, 1/2, 1/4$ (mean 1), and `manuscript (11_Reversal)` §11.2 states that "Every policy attaining the maximum eventually leaves either a full ring or an empty one, with probability one."

### Where the framework differs

The compiler highlights three structural differences between a critical Galton–Watson process and the v5.2 ring (compiler):

- **Finite cap of $K$ places:** Galton–Watson evolves on an unbounded state space $\{0, 1, 2, \dots\}$ with 0 as the sole absorbing state, forcing almost-sure extinction at mean 1. The ring in `manuscript (17_Pressure)` §E.3 has a fixed ceiling of $K$ places, creating a second absorbing state: the full ring.
- **Alternating pair matchings:** rather than independent reproduction by every individual each round, the ring pairs adjacent positions in alternating matchings; full pairs produce two bits without changing population, and only mixed pairs (one occupant, one vacancy) can change the count.
- **Positive survival probability $1/K$:** because the population count is a bounded martingale starting at 1 and absorbing at $\{0, K\}$, optional stopping fixes the full-ring survival probability at exactly $1/K$ (`manuscript (17_Pressure)` §E.3), which approaches certain extinction only as $K \to \infty$.

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Mean-1 ring game and martingale proof of absorption at $\{0, K\}$ with full-ring probability $1/K$ (uncited; compiler link) | `manuscript (11_Reversal)` §11.1, `manuscript (11_Reversal)` §11.2, `manuscript (11_Reversal)` §11.3, `manuscript (17_Pressure)` §E.3 |

### Sources

| Source | Supports |
|---|---|
| `manuscript (11_Reversal)` §11.1, `manuscript (11_Reversal)` §11.2, `manuscript (11_Reversal)` §11.3 | Ring rules, mean-1 reproduction settings, and near-certain extinction for large $K$ |
| `manuscript (17_Pressure)` §E.3 | Bounded-martingale proof of $E[X(n)^2]-1 \le K-1$ and $1/K$ full-ring probability |
