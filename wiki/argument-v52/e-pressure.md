# Appendix E: Which result changes the verdict?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument-v52/e-pressure.html)

> Walkthrough of Book I v5.2 Appendix E (Pressure): growing-load survival bound and prefix formula, three-site lease reversal, ring martingale bound and 1/K survival, persistent crowding rate loss, and 100-module concentration thresholds.

This page walks through [Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load) to E.5 (Book I v5.2, drafted by Astra 6.3, an AI system, 15 December 2026), supplying the formal models behind [Chapter 10: Is greater lushness enough?](10-the-ethical-step.md) and [Chapter 11: Could more be worse?](11-reversal.md). Every result is **proved in a model** (unpublished research notes 13, 29, 46, 48, and 49 by Astra 6.3, an AI system).

## E.1 Mean service under a growing load

**In words.** When fixed shares of a doubling unit load are assigned across separate sites before learning which route runs, the worst-case mean extra duration, measured in doubling times of the load, equals the route entropy $H(p)$. Adding a hard lease cap of $L$ doublings reduces the minimum mean duration to a prefix-clipping formula $F(L, p)$ ([Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load)).

**Formally.** With route probabilities $p_i$ and load shares $q_i$ ($\sum_i q_i = 1$), unrestricted mean duration is $\sum_i p_i \log_2(1/q_i) = H(p) + D_{\mathrm{KL}}(p \Vert  q) \ge H(p)$ (attained at $q = p$). Sorting $p_1 \ge \dots \ge p_m$ with prefix mass $P_k = \sum_{i=1}^k p_i$, the $L$-capped minimum is

$$F(L, p) = \min_{0 \le k \le m}\Bigl[P_k\,H(p_{\text{within }1\dots k}) + (1 - P_k)L\Bigr].$$

For two equal sites, $F(L, (1/2, 1/2)) = \min(1, L/2)$, so $L = 2$ is the shortest cap preserving the unrestricted mean. For a two-level quantum state with smaller eigenvalue $z$, $F = \min(h(z), Lz)$ ([Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load)).

**Proof idea.** Concavity of $\log_2$ gives $D_{\mathrm{KL}}(p \Vert  q) \ge 0$. Under cap $L$, optimal shares pair larger loads with larger $p_i$, placing all load on a prefix $1\dots k$ with relative shares $p_i/P_k$ while the remaining sites hit $L$; re-clipping cannot lower the joint minimum. For a two-level quantum signal, the eigenbasis maximizes the larger outcome probability ($1 - z$), giving $\min(h(z), Lz)$ ([Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load)).

**Conditions.** Worst fixed load division chosen in advance; doubling load; separate vulnerable sites (shared bottlenecks collapse probabilities); known lease $L$. The mean is the Shannon entropy when no independent deadline applies. A deadline with a fixed half-life selects another order for this cost ([which order measures lushness?](../web/result/2026-12-26-which-order-measures-lushness.md)).

**Used in.** [Chapter 10](10-the-ethical-step.md) ([Book I v5.2, ch. 10 §10.1](https://omegacosmology.fyi/book-one-v52/10-is-greater-lushness-enough.html#101-how-much-time-does-a-bit-buy)), [Two sites and three](../examples/two-sites-and-three.md), and [Book I v5.2, Appendix D §D.7](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d7-receiver-and-service-tests).

## E.2 Three sites and four readings

**In words.** Under a one-year lease ($L = 1$), the worst division puts the whole load on the most probable site, and the mean extra time is then $1 - p_1$ years. Comparing settings A, B, and C shows that identical numerical profiles (A and B) can yield different survival times, and a lower-entropy setting (B) can beat a higher-entropy one (C) in survival—and overtake it in total bits after four surviving-site readings ([Book I v5.2, Appendix E §E.2](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e2-three-sites-and-four-readings)).

**Formally.** For $L = 1$, $F(1, p) = 1 - p_1$ years ($12(1 - p_1)$ months). Over denominator $18$:

| Setting | Weights / $18$ | $H(p)$ (bits) | Mean extra months |
| --- | --- | --- | --- |
| A | $12, 3, 3$ | $1.251629$ | $4$ |
| B | $9, 8, 1$ | $1.251629$ | $6$ |
| C | $10, 4, 4$ | $1.435521$ | $5.333$ |

If the selected installation, when still operating, takes $m$ independent fair readings after half a year and before the lease ends, total bits equal $H(p) + (1 - p_1)m$.

**Proof idea.** $12^{12}\times 3^6 = 9^9\times 8^8$ gives A and B identical draw entropy while B survives $6$ months vs. A's $4$. C leads B by $0.183891$ bits initially, but each reading trims $1/18$ bit; at $m = 4$, B leads $3.251629$ to $3.213298$ ([Book I v5.2, Appendix E §E.2](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e2-three-sites-and-four-readings)).

**Conditions.** One-year lease; no extra ticket record; readings made only by the selected site, and only if it survives. Readings produced elsewhere under both settings would need a new calculation. As v5.2 notes: "A profile of numbers cannot reconstruct every dependence in [Omega](../web/concept/omega.md)" ([Book I v5.2, Appendix E §E.2](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e2-three-sites-and-four-readings)).

**Used in.** [Chapter 10](10-the-ethical-step.md) ([Book I v5.2, ch. 10 §10.2](https://omegacosmology.fyi/book-one-v52/10-is-greater-lushness-enough.html#102-what-the-extra-time-is-for)) and [Two sites and three](../examples/two-sites-and-three.md).

## E.3 An upper bound for every policy on the ring

**In words.** On an even $K$-place ring starting with one active line, every allowed policy preserves expected active lines (earning $1$ base bit per round on average), and total entropy after $n$ rounds is bounded above by $n + 2(K - 1)$. Gambling at every mixed pair ($q = 1/2$) approaches this ceiling as the game goes on. It then leads safe routing, which guarantees survival, by a fixed $2(K - 1)$ bits, all from the record of its own draws. It ends with a full ring with chance $1/K$ and an empty one otherwise, and so does every policy that attains the same maximum ([Book I v5.2, Appendix E §E.3](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e3-an-upper-bound-for-every-policy-on-the-ring)).

**Formally.** With active count $X(n) \in \{0, \dots, K\}$ ($X(0) = 1$), change chance $q \in \{0, 1/2, 1\}$ at mixed pairs, and $J(n) = \mathbb{E}[\sum q]$,

$$J(n) = \mathbb{E}[X(n)^2] - 1 \le K - 1, \qquad H(n) = n + \mathbb{E}\!\left[\sum h(q)\right] \le n + 2J(n) \le n + 2(K - 1).$$

**Proof idea.** Each mixed pair has zero mean increment and variance $q$, so $\mathbb{E}[X(n)] = 1$ and $\mathbb{E}[X(n)^2] - 1 = J(n) \le K\mathbb{E}[X(n)] - 1 = K - 1$ (since $X^2 \le KX$). Base work averages $n$ bits, and $h(q) \le 2q$ on $\{0, 1/2, 1\}$ (exact at $q = 0, 1/2$) gives $H(n) \le n + 2(K - 1)$. Always choosing $q = 1/2$ makes $h(q) = 2q$ throughout. Mixed encounters then stop almost surely, forcing $X(\infty) \in \{0, K\}$ with $\mathbb{P}(X(\infty) = K) = 1/K$ because the mean stays $1$; so $J(n) \to K - 1$ and the bound is reached in the limit. Any policy that reaches it needs equality in $X^2 \le KX$, hence the same ending ([Book I v5.2, Appendix E §E.3](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e3-an-upper-bound-for-every-policy-on-the-ring)).

**Conditions.** An independent review of v5.2 (Claude, 15 December 2026) lists five: (1) mean $1$ successor per line; (2) no restart from empty; (3) independent outputs; (4) indefinite horizon; (5) discrete menu $q \in \{0, 1/2, 1\}$. It stresses that, averaged over all histories, every policy does the same one bit of work a round; the entire lead is at most $2(K - 1)$ draw-record bits. Asked on 15 December 2026 which is better, a course certain to keep [caring](../web/concept/caring.md) going or a gamble that opens a larger future, the author said: "[Lushness](../web/concept/lushness.md) decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1). Asked whether a recorded random draw counts even if nothing ever responds to it: "Consequence is a primitive for a reason. It opens no further future. It adds its bit and that's that." (`chat, 2026-12-15`, H5). The verdict is for order one, the count of Book I. At every fixed order above one, the safe course wins ongoing play ([which order measures lushness?](../web/result/2026-12-26-which-order-measures-lushness.md)).

**Used in.** [Chapter 11](11-reversal.md) ([Book I v5.2, ch. 11 §11.1](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#111-the-last-line) to 11.2, 11.5) and [The ring](../examples/the-ring.md).

## E.4 A persistent loss per meeting

**In words.** If every full pair yields $2 - d$ bits ($d &gt; 0$) instead of $2$ while separate lines still yield $1$, any policy with a positive chance of changing the population has a long-run rate below $1$ bit per round. Over an indefinite horizon, safe routing beats every risky policy for any $d &gt; 0$ ([Book I v5.2, Appendix E §E.4](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e4-a-persistent-loss-per-meeting)).

**Formally.** With $J = \lim_{n\to\infty} J(n)$, the mean number of full pairs per round converges to $J/[2(K - 1)]$, giving limiting rate

$$\lim_{n\to\infty}\frac{H(n)}{n} = 1 - \frac{dJ}{2(K - 1)}.$$

**Proof idea.** Couple after round $m$ to a fair-swap process that never changes population (separation chance $\le J - J(m) \to 0$). Alternating matchings mix any fixed count $x$ uniformly, making a pair full with probability $x(x - 1)/[K(K - 1)]$; multiplying by $K/2$ pairs gives $J/[2(K - 1)]$. A bounded draw bonus cannot offset a positive per-round rate loss ([Book I v5.2, Appendix E §E.4](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e4-a-persistent-loss-per-meeting)).

**Conditions.** Indefinite horizon (finite horizons allow late risk); persistent loss $d &gt; 0$; same occupancy law as E.3.

**Used in.** [Chapter 11](11-reversal.md) ([Book I v5.2, ch. 11 §11.3](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#113-when-spreading-wins)) and [The ring](../examples/the-ring.md).

## E.5 What an extra channel must earn

**In words.** One photon in two modes has two orthogonal occupations; two identical photons in the same packet have only three. If earlier records already fix the allocation, two photons on half the histories and none on the rest supply at most $(\log_2 3)/2 \approx 0.79248$ bits on average, instead of the $1$ bit from one photon on every history. In the $K$-site, $K$-module installation where modules perform binomial ordinary work and coherently rotate a weak destination contact to unlock $b$ prepared fair bits, dynamic programming finds, for $K = 100$, the first whole number $b$ at which putting all the modules at one site beats every other fixed placement ([Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn)).

**Formally.** With binomial entropy $C(n)$ and opening probability $p(n) = \sin^2(n\pi/(4K))$, site weight is $w(n) = aC(n) + h(p(n)) + bp(n)$ ($a = 1$ destination-only; $a = K$ all sites), and $V(m) = \max_{1 \le n \le m}[V(m - n) + w(n)]$ gives best score $V(K)/K$:

| $K = 100$ | Last $b$ favouring one per site | First $b$ favouring one site |
| --- | --- | --- |
| Destination work ($a = 1$) | $191$ | $192$ |
| All-site work ($a = 100$) | $19{,}363$ | $19{,}364$ |

Full concentration opens the contact with chance $1/200$ vs. $\sin^2(\pi/400) \approx 6.17 \times 10^{-5}$ for even placement.

**Proof idea.** Three bosonic states give $(\log_2 3)/2$ bits on half-occupied histories. Because sites $\ge$ modules, the knapsack recurrence $V(m)$ searches every partition. If a physical selector may draw and record a placement $x$, with $A(x)$ the fixed value above, the best law maximizes $H(P) + \mathbb{E}_P[A(x)]$ at $P(x) \propto 2^{A(x)}$ by KL non-negativity; the fixed-placement thresholds do not answer that contract ([Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn)).

**Conditions.** Weak contact, prepared bank, fixed placements, modules still doing ordinary work: "The restriction to a weak contact, a prepared bank and a stated use for every module is essential" ([Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn)).

**Used in.** [Chapter 11](11-reversal.md) ([Book I v5.2, ch. 11 §11.3](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#113-when-spreading-wins) to 11.4) and [A hundred modules](../examples/a-hundred-modules.md).

## Read more

- [Chapter 10](10-the-ethical-step.md) · [Chapter 11](11-reversal.md) · [Two sites and three](../examples/two-sites-and-three.md) · [The ring](../examples/the-ring.md) · [A hundred modules](../examples/a-hundred-modules.md) · [Appendix F: Correction](f-correction.md)
