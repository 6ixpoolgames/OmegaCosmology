# Two sites and three

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/two-sites-and-three.html)

> Worked example from Book I v5.2 Chapter 10 (sections 10.1 and 10.2, Appendix E.1 and E.2): under a doubling load, one bit buys one extra year without a lease, a 1-year lease cuts two equal sites to 6 months, and on three sites C starts with more bits (1.436 vs 1.252) yet less time (5.333 vs 6 months) until four post-survival tests put B ahead.

This example connects [lushness](../web/concept/lushness.md) to the time a service can stay running under a growing load in Book I v5.2 (written by Astra 6.3, an AI system), appearing in [Book I v5.2, ch. 10 §10.1](https://omegacosmology.fyi/book-one-v52/10-is-greater-lushness-enough.html#101-how-much-time-does-a-bit-buy) to 10.2 with proofs in [Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load) and [Book I v5.2, Appendix E §E.2](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e2-three-sites-and-four-readings). It implements research notes 13 and 29 (Astra 6.3, an AI system; [When does lushness measure how long caring can continue?](../web/result/2026-12-14-persistence-and-lushness.md) and [What does a bit buy before the lease expires?](../web/result/2026-12-14-finite-pressure.md)).

## The story

An operator wants to keep a service running as long as possible. A single random draw selects which site will operate. Before the draw is made, an adversary divides a unit load across the sites. Each site's share doubles every year and cannot be transferred later. Extra service time is measured from the date on which a site carrying the entire load would fail.

- **Two equal sites:** without a deadline, an adversary who wants the service to fail as soon as possible on average splits the load $1/2$ and $1/2$, giving $1$ extra year ($1$ bit buys $1$ year). Add a $1$-year lease, and the adversary puts the entire load on one site, cutting the guarantee to $6$ months.
- **Three sites with a $1$-year lease:** arrangements A, B, and C assign different weights out of $18$ to the three sites. Arrangement C has higher initial entropy than B ($1.436$ bits vs $1.252$ bits), yet B lasts longer on average ($6$ months vs $5.333$ months). Once the surviving site runs fair binary tests before the lease expires (readings taken after half a year, equipment supplied on the same terms to both arrangements), the fourth test flips the bit count back in B's favour.

## Set-up

| Arrangement | Site weights (out of $18$) | Initial entropy $H(p)$ (bits) | Mean extra time, $1$-year lease | Bits after $4$ fair tests |
| --- | --- | --- | --- | --- |
| Two equal sites | $9, 9$ | $1.000000$ | $6$ months ($1/2$ yr) | — |
| A | $12, 3, 3$ | $1.251629$ | $4$ months ($1/3$ yr) | — |
| B | $9, 8, 1$ | $1.251629$ | $6$ months ($1/2$ yr) | $3.251629$ |
| C | $10, 4, 4$ | $1.435521$ | $5.333$ months ($4/9$ yr) | $3.213298$ |

**Conditions** ([Book I v5.2, ch. 10 §10.1](https://omegacosmology.fyi/book-one-v52/10-is-greater-lushness-enough.html#101-how-much-time-does-a-bit-buy) to 10.2, [Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load) to E.2): the adversary chooses a fixed division of the load in advance; each site's share doubles per unit time and cannot be moved; sites have separate vulnerabilities (a single shared power supply collapses the gain to zero); and in the lease case every duration is clipped at $L$ doublings.

All numbers below were checked by a script (exact fractions for weights and survival chances, the integer identity, and a brute-force search over load divisions that confirms the prefix formula).

## Calculation

### 1. Two equal sites, with and without a lease

If site $i$ receives share $q_i$, it lasts $\log_2(1/q_i)$ doublings longer than a site carrying the full load. The mean extra duration is:

$$\sum_i p_i \log_2\!\left(\frac{1}{q_i}\right) = H(p) + D_{\text{KL}}(p \Vert  q) \ge H(p),$$

with equality when $q = p$. For two equal sites ($p = (1/2, 1/2)$), splitting the load $1/2$ and $1/2$ gives $H(p) = 1$ year ($12$ months). Trying an uneven split $q = (3/4, 1/4)$ gives $\log_2(4/3) \approx 0.4150$ years ($4.98$ months) on the first site and $\log_2(4) = 2$ years on the second, raising the mean to $1.2075$ years ($14.49$ months).

With a lease clipping each duration at $L$ doublings, sorting $p_i$ in decreasing order gives the exact prefix formula ([Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load)):

$$F(L, p) = \min_{k} \bigl[ P_k H(p_{\text{prefix}}) + (1 - P_k) L \bigr].$$

For two equal sites, $F(L, p) = \min(1, L/2)$. At $L = 1$ year, putting the whole load on one site gives $0$ on half the histories and $1$ year on the other half, cutting the minimum mean to $6$ months. The shortest lease that preserves the full unrestricted year is $L = 2$ years.

### 2. Three sites: A, B, and C under a 1-year lease

For $L = 1$, at most one site can receive more than half the load, so the adversary puts the entire load on the most probable site $p_1$, giving minimum mean duration $1 - p_1$ years:

- **A** ($12, 3, 3$): $H(A) = 1.251629$ bits; mean extra time $1 - 12/18 = 1/3$ year ($4$ months).
- **B** ($9, 8, 1$): $H(B) = 1.251629$ bits; mean extra time $1 - 9/18 = 1/2$ year ($6$ months).
- **C** ($10, 4, 4$): $H(C) = 1.435521$ bits; mean extra time $1 - 10/18 = 4/9$ year ($5.333$ months).

A and B have identical entropy because of the exact integer identity $12^{12} \times 3^6 = 9^9 \times 8^8$, yet B buys $2$ more months of service than A. Meanwhile C leads B by $0.183891$ bits initially while offering $2/3$ of a month less service.

### 3. Four tests reverse the ranking

Now let any surviving installation run $m$ independent fair binary tests before the lease expires. The total entropy is $H(p) + (1 - p_1)m$. Because B survives with probability $9/18$ against C's $8/18$, B gains $1/18 \approx 0.055556$ bits per test on C. After $3$ tests, C still leads ($2.768854$ vs $2.751629$ bits). After $4$ tests, B overtakes C: $3.251629$ bits against $3.213298$ bits.

## What it shows

- **Shannon entropy is the exact persistence guarantee under an unrestricted doubling load, in this model.** The sites are independent, the load doubles each period, the shares are fixed before the draw and cannot be moved, and there is no deadline or shared failure mode. Then the least mean extra time, in doubling periods, equals $H(p)$.
- **A deadline can separate initial bits from service time.** Under a $1$-year lease, C has more initial bits than B ($1.436$ vs $1.252$) but less expected service time ($5.333$ vs $6$ months).
- **Counting what happens in the extra time reconciles the two.** Once the surviving site does fresh work ($4$ fair tests), the complete count shifts to B without adding a separate prize for longevity.
- **Equal entropy profiles can hide different structures.** A and B share the exact same entropy ($1.251629$ bits) because $12^{12} \times 3^6 = 9^9 \times 8^8$, yet differ by $2$ months under the same lease.

## What it does not show

- **That time always tracks [lushness](../web/concept/lushness.md) without fresh work.** If the surviving installation runs fewer than $4$ tests—or runs none at all—C keeps the higher bit count despite lasting less time on average.
- **Protection against shared vulnerabilities.** If both sites share a single power supply, the adversary attacks that supply and the extra time falls to zero even though the site distinction remains in the records.

## Try changing it

1. **Remove the 1-year lease ($L \to \infty$) on B and C.** Without a deadline, the worst-case mean extra time equals $H(p)$ in years: B lasts $1.251629$ years ($15.02$ months) while C lasts $1.435521$ years ($17.23$ months). C wins on both bits and time.
2. **Extend the lease to $L = 2$ years on A, B, and C.** Evaluating the prefix formula $F(2, p)$ gives $8.00$ months for A, $12.00$ months for B, and $10.67$ months for C. B still leads C in expected service time at $L = 2$ because concentrating the load on the single most probable site remains the adversary's best move.

## Links

- Book I v5.2: [Book I v5.2, ch. 10 §10.1](https://omegacosmology.fyi/book-one-v52/10-is-greater-lushness-enough.html#101-how-much-time-does-a-bit-buy) to 10.2, [Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load), [Book I v5.2, Appendix E §E.2](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e2-three-sites-and-four-readings)
- Full chapter walkthrough: [Chapter 10: The ethical step](../argument-v52/10-the-ethical-step.md) · [Appendix E: Pressure](../argument-v52/e-pressure.md)
- Research note entries: [When does lushness measure how long caring can continue?](../web/result/2026-12-14-persistence-and-lushness.md) (note 13) · [What does a bit buy before the lease expires?](../web/result/2026-12-14-finite-pressure.md) (note 29)
- Next example: [The ring](the-ring.md)
