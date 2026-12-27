# One more workshop

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/one-more-workshop.html)

> Worked example from Book I v5.2 Chapter 12 (section 12.4, Appendix F.2 to F.4): with two workshops, uniform orders leave only a 1/1,024 chance that both standards survive 10 rounds; in a slowly growing population n(t) = t + 2, maximal [lushness](../web/concept/lushness.md) still drives one standard to extinction almost surely, while protecting both costs at most log2((T+2)/2) bits.

This example shows how the range of futures can grow while the ability to choose a different end disappears, appearing in Book I v5.2 (written by Astra 6.3, an AI system) in [Book I v5.2, ch. 12 §12.4](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#124-who-can-still-disagree) with proofs in [Book I v5.2, Appendix F §F.2](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f2-two-standards-of-success) to F.4. It implements research note 50 (Astra 6.3, an AI system; [Can a lusher world lose the ability to value anything differently?](../web/result/2026-12-15-value-drift.md)).

## The story

Two founding workshops hold different standards: one saves a rare variety of seed, the other gives the last plot to the highest-yielding crop. Each new generation of workshops must order its working part from one of the operating workshops in the preceding generation. Only an operating part can supply another—a written history of a lost design cannot build it—and which workshop fills an order leaves a distinct physical record even after standards coincide.

- **Fixed population (2 workshops):** there are four possible pairs of orders (`AA`, `AB`, `BA`, `BB`). Choosing uniformly gives $2$ fresh bits per round but halves the chance that both standards survive; after $10$ rounds the chance that both remain is $1/1{,}024$. Protecting both (choosing fairly between `AB` and `BA`) costs $1$ full bit every round.
- **Growing population ($n(t) = t + 2$):** add one workshop every generation. Fresh production decisions now grow every round, yet the policy that maximizes [lushness](../web/concept/lushness.md) at every date (independent uniform orders) still eliminates one of the two standards with probability $1$. The cost of protecting both standards drops from linear in $T$ to at most $\log_2((T + 2)/2)$ bits.

## Set-up

| Population model | Orders in gen. $t$ | Max fresh bits in gen. $t$ | Survival of both under uniform orders | Cost to protect both through $T$ |
| --- | --- | --- | --- | --- |
| Fixed ($n = 2$) | $2$ orders from $2$ suppliers | $2$ bits | $(1/2)^T$ ($1/1{,}024$ at $T = 10$) | $T$ bits (linear) |
| Growing ($n(t) = t + 2$) | $t + 2$ orders from $t + 1$ suppliers | $(t + 2)\log_2(t + 1)$ bits | $\to 0$ as $T \to \infty$ (probability $1$ loss) | $\le \log_2((T + 2)/2)$ bits |

**Conditions** ([Book I v5.2, ch. 12 §12.4](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#124-who-can-still-disagree), [Book I v5.2, Appendix F §F.2](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f2-two-standards-of-success) to F.4): standards come only from a working supplier (no writing a lost design from scratch); which supplier fills an order remains physically distinguishable even after agreement; disagreement itself earns no extra work unless added in the second comparison; and population growth is slow enough that $\sum_t 1/(2n(t))$ diverges. v5.2 proves the loss of a standard only for $n(t) = t + 2$; an independent review of v5.2 (Claude, 15 December 2026) asked the book to say that faster growth can change the result.

All numbers below were checked by a script (exact fractions for the fixed case, the exact binomial tilt identity, an exact backward ancestry calculation, and an exact forward calculation that agrees with it).

## Calculation

### 1. Fixed two workshops

With two workshops, uniform orders over $\{AA, AB, BA, BB\}$ supply $\log_2 4 = 2$ bits per round. Only $AB$ and $BA$ keep both standards alive, so survival probability after $T$ rounds is $(1/2)^T$: after $10$ rounds, $(1/2)^{10} = 1/1{,}024 \approx 0.000977$. Protecting both by choosing fairly between $AB$ and $BA$ supplies $\log_2 2 = 1$ bit per round, costing $1$ bit every round forever.

### 2. Why uniform orders still lose a standard in $n(t) = t + 2$

In generation $t$, each of the $n(t) = t + 2$ workshops chooses one of the $n(t - 1) = t + 1$ suppliers independently and uniformly, achieving the maximum possible $n(t)\log_2 n(t - 1)$ fresh bits at every date.

Trace the ancestry of all workshops at date $T$ backwards. Let $b(j)$ be the expected number of distinct ancestors in generation $j$ minus $1$. When $k$ descendants choose uniformly among $n(j)$ parents, the expected number of distinct parents minus $1$ is bounded above by $y/(1 + y/(2n(j)))$ where $y = k - 1$. Because this bound is concave, averaging gives ([Book I v5.2, Appendix F §F.3](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f3-one-more-workshop-each-generation)):

$$\frac{1}{b(j)} \ge \frac{1}{b(j + 1)} + \frac{1}{2n(j)}.$$

Summing from $j = 0$ to $T - 1$:

$$\frac{1}{b(0)} \ge \frac{1}{b(T)} + \sum_{j=0}^{T-1} \frac{1}{2(j + 2)}.$$

At the founders ($j = 0$), $b(0)$ is exactly the probability that both standards have living descendants at date $T$. Because the harmonic sum $\sum_{j=0}^{T-1} 1/(2(j+2))$ diverges as $T \to \infty$, $b(0) \to 0$. Since loss of a standard is permanent, agreement occurs with probability $1$.

### 3. Logarithmic cost of protecting both standards

If a fraction $x$ of generation $t - 1$ holds the first standard, write $v(x) = x(1 - x)$. Under independent uniform orders for $n = n(t)$ successors, the binomial variance identity gives $\mathbb{E}[v(Y) \mid x] = (1 - 1/n)v(x)$. Multiplying each order's uniform probability by $v(y) / [(1 - 1/n)v(x)]$ defines a valid distribution that assigns probability $0$ to losing either standard.

Across $T$ generations, the intermediate $v$ factors telescope and cancel. Since $v(1/2) = 1/4$ is the maximum of $v$, the likelihood ratio is bounded above by:

$$\prod_{t=1}^{T} \frac{1}{1 - 1/n(t)} = \prod_{t=1}^{T} \frac{t + 2}{t + 1} = \frac{T + 2}{2}.$$

The entropy lost relative to uniform orders is at most $\log_2((T + 2)/2)$ bits—only $2.5850$ bits at $T = 10$, $5.6724$ bits at $T = 100$, and $8.9687$ bits at $T = 1{,}000$.

## What it shows

- **Range of futures and range of ends can pull apart.** Under $n(t) = t + 2$, the lushness-maximizing policy grows the number of fresh production decisions every round while eliminating the last means of choosing the other standard with probability $1$.
- **Growth changes the price of preservation.** Keeping both standards costs $T$ bits (linear) with $2$ workshops, but at most $\log_2((T + 2)/2)$ bits (logarithmic) when one workshop is added each generation. If coexistence earns a fixed positive net bonus every generation, protection eventually wins that comparison ([Book I v5.2, Appendix F §F.4](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f4-what-would-pay-for-disagreement)). That is an assumption about the world, not a result of the model.

## What it does not show

- **That every growing population loses diversity.** The proof relies on the divergence of $\sum 1/(2n(t))$, which v5.2 shows for $n(t) = t + 2$. With faster, compounding growth the sum converges and both standards can survive with positive probability even under uniform orders; the script confirms this for doubling growth only (compiler).
- **An automatic premium for disagreement.** As [Book I v5.2, Appendix F §F.4](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f4-what-would-pay-for-disagreement) stresses, disagreement wins in the protected comparison only when it enables further net work—not as a separate bonus added outside the field.

## Try changing it

1. **Replace linear growth $n(t) = t + 2$ with doubling growth $n(t) = 2^{t+1}$.** Now $\sum_{t=0}^\infty 1/(2n(t)) = \sum_{t=0}^\infty 1/2^{t+2} = 1/2 &lt; \infty$, so the harmonic divergence fails. An exact forward calculation shows that under independent uniform orders both standards are still present after $10$ generations with probability $0.7866$, and the value has stopped moving in the fourth decimal place, so it settles near $0.787$ rather than falling to $0$. (Under $n(t) = t + 2$ the same chance is $0.75$ after one generation and keeps falling.)
2. **Give coexistence a modest net bonus of $0.1$ bits in every generation in which both standards are present, in $n(t) = t + 2$.** Protection earns $0.1\,T$ bits at a cost of at most $\log_2((T + 2)/2)$ bits. Uniform orders also earn the bonus while both standards survive, which the exact calculation puts at about $0.84$ bits by $T = 58$ (the chance of both surviving falls from $0.75$ after one generation). At $T = 58$ protection nets $5.80 - 4.91 = 0.89$ bits, which first exceeds that, so protection is ahead from $T = 58$. (Comparing the bonus with the cost alone, as if uniform orders earned nothing, would wrongly give $T = 46$.) The margin then keeps growing, because the uniform policy's bonus grows more slowly than $0.1\,T$. The $0.1$ bit is an illustration (compiler), not a figure from v5.2.

## Links

- Book I v5.2: [Book I v5.2, ch. 12 §12.4](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#124-who-can-still-disagree), [Book I v5.2, Appendix F §F.2](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f2-two-standards-of-success) to F.4
- Full chapter walkthrough: [Chapter 12: The last word](../argument-v52/12-the-last-word.md) · [Appendix F: Correction](../argument-v52/f-correction.md)
- Research note entry: [Can a lusher world lose the ability to value anything differently?](../web/result/2026-12-15-value-drift.md) (note 50)
- Previous example: [Two districts](two-districts.md)
