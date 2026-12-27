# The second question

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/the-second-question.html)

> Worked example from Book I v5.2 Chapter 7 (section 7.4, Appendix C.5): a laboratory with one fair bit per specimen each morning meets any test list booked in advance with mean top-up at most sqrt(n)/2, but falls exactly one bit per specimen short when the customer reads the first report before choosing the second test.

This example carries the interactive limit in Chapter 7 of Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§7.4](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#74-the-second-question), with the batch calculation proved in v5.2 [§C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer). It is the concrete model behind [What if the customer can ask a second question?](../web/result/2026-12-15-follow-up-questions.md).

## The story

A laboratory classifies each specimen as A or B with equal chances on morning 1. On morning 2, the customer requests test A or test B. A matching test returns two fresh fair bits; a mismatch returns a blank. The service consists solely of these reports.

The laboratory receives one fair draw per specimen each morning. Compare two contracts:
1. **Booked in advance:** the customer submits her morning-2 test list before seeing morning-1 classifications.
2. **Adaptive follow-up:** the customer reads morning-1 reports before choosing each morning-2 test.

In the first contract, extra outside bits per specimen vanish in large batches. In the second, the customer requests the matching test every time, creating a permanent shortfall of one bit per specimen.

## Set-up

| Quantity | Booked in advance | Adaptive follow-up |
| --- | --- | --- |
| Morning 1 classification | Fair A or B ($1$ bit / specimen) | Fair A or B ($1$ bit / specimen) |
| Morning 1 supply | $1$ fair bit / specimen | $1$ fair bit / specimen |
| Morning 2 supply | $1$ fair bit / specimen | $1$ fair bit / specimen |
| Morning 2 demand per match | $2$ fresh fair bits | $2$ fresh fair bits |
| Morning 2 demand per mismatch | $0$ bits (blank) | $0$ bits (blank) |
| Matches $J$ in a batch of $n$ | $J \sim \mathrm{Binomial}(n, 1/2)$ | $J = n$ (worst-case policy) |

Conditions (v5.2 [§7.4](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#74-the-second-question), v5.2 [§C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer)): exact joint distribution on every deadline, pooled draws across a batch of $n$ independent specimens, and outside binary draws bought whenever the batch's second-morning demand exceeds its $n$-bit supply.

All numbers below are checked by a script (standard library, exact `Fraction` and binomial sums).

## Calculation

### 1. Morning 1 and in-advance booking

Morning 1 needs $1$ fair bit per specimen and receives $1$ fair bit per specimen — zero shortfall.

When tests are booked in advance, each specimen matches independently with probability $1/2$, so the match count $J \sim \mathrm{Binomial}(n, 1/2)$. Morning 2 needs $2J$ bits with $n$ bits in hand, so the top-up is $\max(0, 2J - n)$. Put $S = 2J - n$ ($\mathbb{E}[S] = 0$, $\operatorname{Var}(S) = n$). By symmetry:

$$\mathbb{E}[\max(0, 2J - n)] = \frac{1}{2}\mathbb{E}[|S|] \le \frac{1}{2}\sqrt{\mathbb{E}[S^2]} = \frac{\sqrt{n}}{2}.$$

Per specimen, the mean top-up is at most $1/(2\sqrt{n}) \to 0$ (v5.2 [§C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer)):

| Batch size $n$ | Exact $\mathbb{E}[\max(0, 2J - n)]$ | Bound $\sqrt{n}/2$ | Mean top-up per specimen |
| --- | --- | --- | --- |
| $1$ | $1/2 = 0.500$ | $0.500$ | $0.500$ |
| $4$ | $3/4 = 0.750$ | $1.000$ | $0.188$ |
| $10$ | $1.230$ | $1.581$ | $0.123$ |
| $100$ | $3.979$ | $5.000$ | $0.040$ |
| $400$ | $7.974$ | $10.000$ | $0.020$ |

### 2. Adaptive follow-up

Reading morning 1 first lets the customer match every specimen ($J = n$). Morning 2 needs $2n$ fair bits against $n$ supplied, so the shortfall is **exactly $n$ bits ($1$ bit per specimen)** for every $n \ge 1$. The entropy deficit $H(Y, 2) - H(X, 2) = 3 - 2 = 1$ bit per specimen proves necessity (v5.2 [§C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer)).

## What it shows

- **Passive and adaptive contracts have different prices.** Nothing changed in the distribution of the first-morning report; the extra $1$ bit per specimen comes solely from the customer's physical ability to choose the second request after seeing the first answer (v5.2 [§7.4](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#74-the-second-question)).
- **Worst-case promise versus realised history.** Promising to serve any permitted follow-up forces the supplier to budget for the most demanding enquiry ($2$ bits on morning 2), whereas counting what actually occurred on Tuesday must use the enquiry actually made (v5.2 [§7.4](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#74-the-second-question)).

## What it does not show

- **That the single-order bill is zero even for non-adaptive bookings.** At $n = 1$, booking in advance still has an exact expected top-up of $1/2$ bit (half the time the test matches and needs $1$ extra bit); only the per-specimen rate vanishes as $n$ grows.
- **That the passive bulk proof automatically constructs a uniform adaptive converter.** As v5.2 [§C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer) notes, the general contract, where a request can change the supply itself, has a rate given by a backward rule (work back from each deadline using the largest reply entropy over the permitted requests). The book says its uniform construction for coordinated enquiries lies beyond the passive proof of v5.2 [§C.3](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c3-a-construction-meeting-every-deadline), and points to working note 53 for the technical treatment.

## Try changing it

1. **Give a matching test $3$ fresh fair bits instead of $2$ (supply still $1$ bit per morning).** Even when tests are booked in advance, expected morning-2 demand becomes $(1/2) \cdot 3 = 1.5$ bits per specimen, leaving a permanent in-advance shortfall of $0.5$ bits per specimen (verified at $0.5000$ per specimen for $n = 100$). Under adaptive follow-up, the shortfall doubles to $2$ bits per specimen.
2. **Bias the specimens to $3/4$ type A and $1/4$ type B (back to $2$ bits on a match).** Now the morning-1 report carries only $h(1/4) \approx 0.811$ bits, so the $1$ bit supplied on morning 1 leaves $0.189$ bits unused, which can be stored for morning 2 (this uses the entropy rule of v5.2 [§C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer) with free storage; it is the page's own calculation, not a figure in v5.2). Booking "all A" in advance then needs $0.811 + 1.5 = 2.311$ bits against $2$ supplied, a shortfall of $0.311$ bits per specimen. Booking "all B" needs $0.811 + 0.5 = 1.311$ bits, so there is no shortfall. Adaptive follow-up needs $0.811 + 2 = 2.811$ bits, a shortfall of $0.811$ bits per specimen, not $1$.

## Links

- Book I v5.2: v5.2 [§7.4](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#74-the-second-question), v5.2 [§C.5](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c5-when-the-next-request-depends-on-the-answer)
- Full chapter walkthrough: [Chapter 7: Replacement](../argument-v52/07-replacement.md) · [Appendix C: Delivery](../argument-v52/c-delivery.md)
- Research note entries: [What if the customer can ask a second question?](../web/result/2026-12-15-follow-up-questions.md) · [What would it take to do the other workshop's job?](../web/result/2026-12-15-replacement-and-reserve.md)
- Adjacent examples: [Two laboratories](two-laboratories.md) · [Three switches](three-switches.md)
