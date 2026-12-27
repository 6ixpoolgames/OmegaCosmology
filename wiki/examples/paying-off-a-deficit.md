# Paying off a deficit

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/paying-off-a-deficit.html)

> Worked example from Book I v5.2 Chapter 8 (section 8.4, Appendix D.3): contrasting constant-rate repayment D/r, a geometric tail 1/2 + 1/4 + 1/8 &lt; 1 that never clears 1 bit, a fixed-pass ceiling 1/(1-u), a harmonic 1/t population model, and two symmetric walkers whose survival decays as 1/n.

This example carries the time-horizon and failure-tail calculations of Chapter 8 of Book I v5.2 (written by Astra 6.3, an AI system) in [Book I v5.2, ch. 8 §8.4](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#84-how-long-is-left), with the population, walker, and deadline-bound models in [Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity). It is the concrete arithmetic behind [When does a rate beat every finite head start?](../web/result/2026-12-13-rate-and-failure.md).

## The story

A workshop begins $D$ bits behind its [thermal baseline](../web/concept/thermal-baseline.md). A steady advantage $r &gt; 0$ per shift clears $D$ after $D/r$ shifts unless a physical deadline intervenes. When the per-shift gain shrinks over time, staying positive every shift is no longer enough: $1/2 + 1/4 + 1/8 + \dots$ never recovers a single bit. Yet a system that fails with probability $1$ can still clear *any* finite deficit in expectation if its survival tail decays slowly enough, as in a $1/t$ harmonic population or two symmetric walkers.

## Set-up

| Model | Per-shift expected gain at shift $t$ | Almost-sure failure? | Cumulative sum $\sum_{t=1}^T g_t$ | Clears every finite $D$? |
| --- | --- | --- | --- | --- |
| Constant rate $r &gt; 0$ | $r$ | No | $rT$ | Yes (at $T &gt; D/r$) |
| Geometric decay | $2^{-t}$ ($1/2, 1/4, 1/8, \dots$) | — | $1 - 2^{-T} &lt; 1$ | No (capped at $1$) |
| Fixed pass chance $u &lt; 1$ | $u^{t-1}$ | Yes | $(1 - u^T)/(1 - u)$ | No (capped at $1/(1-u)$) |
| Uniform-$u$ shaft stock | $\int_0^1 u^{t-1}\,du = 1/t$ | Yes | $H_T = \sum_{t=1}^T 1/t$ | Yes (diverges $\sim \ln T$) |
| Two symmetric walkers | $\bigl[\binom{n}{\lfloor n/2 \rfloor} / 2^n\bigr]^2 \sim \frac{2}{\pi n}$ | Yes | $\sim \frac{2}{\pi} \ln T$ | Yes (on unbounded tracks) |

All numbers below were checked by a script (exact `Fraction` sums and dynamic programming for the walker).

## Calculation

### 1. Constant rate and deadlines

For $D = 8$ bits and max gain $r = 1$ bit/shift, break-even is $D/r = 8$ shifts ([Book I v5.2, ch. 8 §8.4](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#84-how-long-is-left)): $7$ shifts left cannot clear $8$ bits ($7 &lt; 8$); $10$ shifts left leaves repayment open ($10 \ge 8$). For a single recorded gate with success chance $q$ and conditional record counts $A, B$, [Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity) bounds total entropy by

$$h(q) + (1 - q)\log_2 A + q\log_2 B \le \log_2(A + B),$$

maximised at $q^\ast = B/(A + B)$. If the achievable chances lie in a narrower interval, take the nearest point of that interval.

### 2. Convergent vs divergent tails

- **Geometric halving:** $\frac{1}{2} + \frac{1}{4} + \frac{1}{8} = \frac{7}{8}$ and $1 - 2^{-20} &lt; 1$ after $20$ shifts; it never reaches $1$ bit.
- **Fixed pass chance $u &lt; 1$:** surviving $t - 1$ inspections gives $u^{t-1}$ on shift $t$ and total $1/(1 - u)$ bits ($2$ at $u = 1/2$, $5$ at $u = 4/5$, $10$ at $u = 9/10$; [Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity)).
- **Harmonic population ($u \sim \mathrm{Uniform}[0, 1]$):** (a model with one fresh bit per shift worked, the finite inspection record counted and the parameter $u$ integrated out in both options; the uniform law of $u$ is an assumption about the stock of shafts) every shaft with $u &lt; 1$ fails almost surely, yet survival to shift $t$ is $\int_0^1 u^{t-1}\,du = 1/t$ ($1/10$ bit on shift $10$). The sum $H_T = \sum_{t=1}^T 1/t$ clears $3$ bits at $T = 11$ and $8$ bits at $T = 1{,}674$.
- **Two symmetric walkers:** each avoids its forbidden bond for $n$ steps with exact probability $\binom{n}{\lfloor n/2 \rfloor}/2^n \sim \sqrt{2/(\pi n)}$ (verified by dynamic programming for $n = 0$ to $12$). Both survive with probability $\sim 2/(\pi n)$ ($n \cdot p_1(n)^2 \approx 0.6363$ at $n = 1{,}000$ vs $2/\pi \approx 0.6366$), reaching $4.0898$ over $n = 1$ to $1{,}000$ and diverging logarithmically ([Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity)).

## What it shows

- **Mortality with probability one does not fix whether a deficit can be repaid.** Both the fixed-$u$ model and the uniform-$u$ (or two-walker) models stop almost surely, yet one has a finite ceiling $1/(1 - u)$ and the other clears every finite deficit ([Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity)).
- **A strictly positive per-shift gain is not sufficient.** The condition for beating every finite deficit and staying ahead is that the accumulated excess tends to $+\infty$, not merely that each term is positive ([Book I v5.2, ch. 8 §8.4](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#84-how-long-is-left)).

## What it does not show

- **That unbounded sums occur on finite bounded tracks.** As [Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity) notes, replacing unbounded tracks with finite tracks that have accessible failure cuts off the $1/n$ tail.
- **That a positive deadline ceiling proves a winning plan exists.** The bound $h(q) + (1-q)\log_2 A + q\log_2 B$ can require incompatible operations; failing it rules out repayment, while passing it only leaves repayment open.

## Try changing it

1. **Test a deficit of $D = 6$ bits against fixed pass chance $u = 0.8$ versus uniform $u \in [0, 1]$.** The fixed-$u$ shaft caps out at $1/(1 - 0.8) = 5.0$ bits and can never clear $D = 6$; the uniform-$u$ population clears $6$ bits at shift $T = 227$.
2. **Require three independent symmetric walkers to avoid their forbidden bonds instead of two.** The survival tail sharpens from $\sim n^{-1}$ to $\sim n^{-3/2}$, which is summable: the cumulative sum over $n = 0$ to $4{,}999$ reaches $1.7720$ bits, and the rest of the tail adds only about $0.014$, so the total is finite even on unbounded tracks.

## Links

- Book I v5.2: [Book I v5.2, ch. 8 §8.4](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#84-how-long-is-left), [Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity)
- Full chapter walkthrough: [Chapter 8: Preparation](../argument-v52/08-preparation.md) · [Appendix D: Production](../argument-v52/d-production.md)
- Research note entry: [When does a rate beat every finite head start?](../web/result/2026-12-13-rate-and-failure.md)
- Adjacent examples: [Three switches](three-switches.md) · [Benches and kits](benches-and-kits.md)
