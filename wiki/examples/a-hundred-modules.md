# A hundred modules

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/a-hundred-modules.html)

> Worked example from Book I v5.2 Chapter 11 (section 11.4, Appendix E.5): placing 100 modules across 100 sites flips from full dispersal (100% delivery) to full concentration (1% delivery) at 192 post-connection bits when only the chosen site works, or at 19,364 bits when all sites work.

This example shows how concentration can beat dispersal again even under diminishing returns in Book I v5.2 (written by Astra 6.3, an AI system), appearing in [Book I v5.2, ch. 11 §11.4](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#114-when-concentration-wins-again) with the dynamic-programming model in [Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn). It implements research note 49 (Astra 6.3, an AI system; [Can the survivors build their way out of diminishing returns?](../web/result/2026-12-15-building-channels.md)).

## The story

An operator must place $K = 100$ identical modules across $K = 100$ possible sites before a fresh uniform draw reveals which single site holds an opportunity. Once the site is announced, modules cannot move in time.

Putting one module at every site guarantees delivery ($100\%$). Putting all $100$ at one site misses the opportunity $99$ times out of $100$ ($1\%$ delivery). Yet each module at the chosen site also rotates a weak contact by $\pi/(4K) = \pi/400$ without intermediate readout. A single module opens the connection with probability $\sin^2(\pi/400) \approx 6.17 \times 10^{-5}$ (about six times in a hundred thousand). All $100$ modules together rotate the contact by $\pi/4$ and open it with probability $1/2$, giving an overall connection probability of $(1/100)(1/2) = 1/200$—more than $80$ times higher than even placement.

Meanwhile, each module can also do ordinary work that suffers diminishing returns when modules share a site: $n$ modules split between two outputs yield only the binomial occupation entropy $C(n)$ rather than $n$ full bits. When a prepared bank of $b$ fresh fair bits awaits behind the connection, a single extra bit in $b$ flips the optimal fixed placement from complete dispersal to complete concentration.

## Set-up

| Placement ($K = 100$) | Delivery chance | Opening chance if delivered | Overall connection chance | Ordinary work per site |
| --- | --- | --- | --- | --- |
| One per site ($1, 1, \dots, 1$) | $100\%$ ($1$) | $\sin^2(\pi/400) \approx 6.17 \times 10^{-5}$ | $6.17 \times 10^{-5}$ | $C(1) = 1$ bit |
| All at one site ($100, 0, \dots, 0$) | $1\%$ ($1/100$) | $\sin^2(\pi/4) = 1/2$ | $1/200$ ($0.005$) | $C(100) \approx 4.369$ bits |

**Conditions** ([Book I v5.2, ch. 11 §11.4](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#114-when-concentration-wins-again), [Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn)): $K = 100$ identical modules and $K = 100$ sites; a fixed placement chosen before an independent uniform site draw; coherent weak-contact rotation of $\pi/(4K)$ per module; a prepared bank supplying $b$ independent fair bits if opened; installation leaves the modules available for ordinary work; and ordinary work records only the total at each of two outputs ($C(n)$ is the entropy of $\text{Binomial}(n, 1/2)$).

All numbers below were checked by a script (dynamic programming over all integer partitions of $100$, and over all partitions of $10$ for the $K = 10$ variant).

## Calculation

### 1. Site contribution and dynamic programming over all partitions

Write $p(n) = \sin^2(n\pi/(4K))$ for the opening probability with $n$ modules at the chosen site, and $C(n)$ for the entropy of the $\text{Binomial}(n, 1/2)$ occupation count. Let $a = 1$ when only the chosen site does ordinary work, and $a = K = 100$ when all sites do ordinary work whether chosen or not.

Apart from the common destination record ($\log_2 K$), the total expected bits for a fixed placement $(n_1, \dots, n_K)$ is $\frac{1}{K}\sum_{i=1}^K w(n_i)$, where:

$$w(n) = a\,C(n) + h(p(n)) + b\,p(n).$$

To check every possible partition of $K = 100$ modules (including intermediate stacks, not just even vs all-in-one), set $V(0) = 0$ and compute:

$$V(m) = \max_{1 \le n \le m} \bigl[ V(m - n) + w(n) \bigr], \qquad m = 1, \dots, 100.$$

### 2. Exact crossover thresholds for $K = 100$

Running the dynamic programme across all partitions confirms that no partial concentration wins at the boundary; the optimum jumps directly from $[1, 1, \dots, 1]$ to $[100]$:

| Regime | Last integer $b$ favouring one per site | First integer $b$ favouring all at one site | Exact crossover $b^\ast$ |
| --- | --- | --- | --- |
| Ordinary work at destination only ($a = 1$) | $191$ | $192$ | $191.8187$ |
| Ordinary work at every site ($a = 100$) | $19{,}363$ | $19{,}364$ | $19{,}363.2679$ |

When only the chosen site works ($a = 1$), concentrating loses $100\,C(1) - C(100) \approx 95.63$ in ordinary work, but the opening record is worth $h(1/2) - 100\,h(p(1)) \approx 0.90$ more under concentration, so the net loss is about $94.73$ (summed across sites before dividing by $100$). The extra opening chance is $p(100) - 100\,p(1) \approx 0.4938$, so the crossover is $94.73 / 0.4938 \approx 191.82$, and $b \ge 192$ repays it. When all $100$ sites work ($a = 100$), the ordinary-work penalty is $100$ times larger, pushing the threshold to $19{,}364$ bits.

## What it shows

- **Diminishing returns do not settle concentration forever.** Even when crowding modules cuts ordinary output per module, opening a new high-yield channel can repay the crowding loss and flip the verdict back to $1\%$ delivery.
- **The threshold depends sharply on opportunity cost.** Letting non-selected sites do ordinary work multiplies the required post-connection yield by about $100$ (from $192$ to $19{,}364$ bits).
- **No intermediate stack at the thresholds.** The dynamic programme over all partitions of $100$ prefers either one module per site or all at one site at $b = 191, 192$ and at $b = 19{,}363, 19{,}364$. The book reports only the best fixed placements at these values ([Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn)); a reason for the all-or-nothing shape is not given there.

## What it does not show

- **That concentration wins in general.** As [Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn) notes, the result depends on a coherent weak contact, a prepared bank already in place, and the stated alternative use of every module.
- **That fixed placements settle recorded random placements.** If a physical selector can draw and record a placement $x$ with probability $P(x)$, the selector's own entropy $H(P)$ enters the total and changes the answer.

## Try changing it

1. **Shrink the problem to $K = 10$ modules and $10$ sites (angle $\pi/40$ per module).** Running the same dynamic programme over all partitions of $10$ lowers the first integer $b$ favouring all-at-one-site to $b = 16$ when only the destination works ($a = 1$), and $b = 166$ when all sites work ($a = 10$).
2. **Allow a recorded random placement at $K = 100$, $a = 1$, $b = 191$.** For fixed placements, $b = 191$ still favours one-per-site ($1.0127$ bits above the destination record). Allowing a recorded selector to choose among only these $101$ placements (the $100$ concentrated ones and the one even one), with the optimal weights proportional to $2^{A(x)}$, puts probability $0.9901$ on concentration and lifts the total to $7.6669$ bits, mostly because of the $\log_2 100 \approx 6.64$ selector bits. This is an illustration chosen for this page (compiler), not a figure from v5.2; it shows only that the fixed-placement thresholds answer a different contract.

## Links

- Book I v5.2: [Book I v5.2, ch. 11 §11.4](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#114-when-concentration-wins-again), [Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn)
- Full chapter walkthrough: [Chapter 11: Could more be worse?](../argument-v52/11-reversal.md) · [Appendix E: Pressure](../argument-v52/e-pressure.md)
- Research note entries: [Can the survivors build their way out of diminishing returns?](../web/result/2026-12-15-building-channels.md) (note 49) · [What breaks the advantage of concentration?](../web/result/2026-12-15-concentration-and-radiation.md) (note 48)
- Next example: [Two districts](two-districts.md)
