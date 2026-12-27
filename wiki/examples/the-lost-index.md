# The lost index

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/the-lost-index.html)

> Worked example from Book I v5.2 Chapters 5 and 6 (sections 5.1, 5.3, and 6.4): an index for 100 seed drawers gives up log2(100) = 6.64 bits of search variety to gain 19.8 bits of downstream crop tests, netting 13.16 bits (a factor of about 9,100 in [lushness](../web/concept/lushness.md)).

This example spans Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§5.1](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#51-access-without-an-index), v5.2 [§5.3](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#53-the-productive-constraint), and v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight). It shows how a constraint that collapses a hundred possible searches into one can still yield a massive net gain in lushness once downstream consequences are included.

## The story

A seed collection of $100$ drawers loses its index. Every packet is still intact, and the caretaker can rebuild the index in six weeks, but only three days remain for planting (v5.2 [§5.1](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#51-access-without-an-index)).

Follow the collection into the next season (v5.2 [§5.3](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#53-the-productive-constraint)). The required packet is equally likely to sit in any of the $100$ drawers, and there is time for only **one search**. If the curator opens the right drawer, the crop supports $20$ independent binary tests with two equally likely outcomes apiece. If she opens any other drawer, none of those tests can run.

Compare two arrangements:

- **Unindexed collection:** the curator tries a drawer independently of where the right packet actually lies, giving $100 \times 100 = 10{,}000$ equally likely $(\text{right drawer}, \text{tried drawer})$ pairs. She hits the right packet $1$ time in $100$.
- **Indexed collection:** the drawer tried is fixed by the index, so all independent search variety disappears, and she obtains the $20$ tests every time.

## Set-up

| Quantity | Unindexed collection | Indexed collection |
| --- | --- | --- |
| Number of drawers ($N$) | $100$ (uniform) | $100$ (uniform) |
| Searches allowed | $1$ | $1$ |
| $(\text{right drawer}, \text{tried drawer})$ pairs | $10{,}000$ equal ($1/10{,}000$ each) | $100$ equal ($1/100$ each) |
| Chance of hitting the right packet | $1/100$ | $1$ |
| Downstream tests if hit ($T$) | $20$ fair binary tests ($20$ bits) | $20$ fair binary tests ($20$ bits) |
| Downstream tests if missed | $0$ | none (never misses) |

All numbers below are checked by a script (standard library, exact fractions).

## Calculation

Write $H$ for the Shannon entropy of the joint record $(\text{right drawer}, \text{tried drawer}, \text{test outcomes})$ in bits, and $L = 2^H$ for [lushness](../web/concept/lushness.md).

### 1. Unindexed collection

Using the grouping rule from v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight):

- Learning which drawer holds the right packet supplies $\log_2 100 \approx 6.643856$ bits.
- Learning which drawer the curator tried (independent of the right drawer) supplies another $\log_2 100 \approx 6.643856$ bits, for $\log_2 10{,}000 \approx 13.287712$ bits in total for the pair.
- With probability $1/100$, the two drawers match and the crop yields $20$ bits of test outcomes; with probability $99/100$, it yields $0$ bits.

$$H_{\text{unindexed}} = 2\log_2 100 + \frac{1}{100}(20) + \frac{99}{100}(0) = 2\log_2 100 + 0.2 \approx 13.487712\text{ bits}.$$

Direct summation over the $100 \times 2^{20}$ hit histories (each of probability $1/(10{,}000 \times 2^{20})$) and the $9{,}900$ miss histories (each of probability $1/10{,}000$) gives the exact same value.

### 2. Indexed collection

- Learning which drawer holds the right packet still supplies $\log_2 100 \approx 6.643856$ bits.
- The drawer tried is now fixed by the index, adding $0$ bits.
- The crop is obtained every time, adding $20$ bits with probability $1$.

$$H_{\text{indexed}} = \log_2 100 + 20 \approx 26.643856\text{ bits}.$$

### 3. Net balance

Comparing the two arrangements reproduces v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight) step for step:

- **Search variety given up by indexing:** $\log_2 100 \approx 6.643856$ bits (v5.2: about $6.64$).
- **Average test breadth gained by indexing:** $20 - \frac{1}{100}(20) = \frac{99}{100}(20) = 19.8$ bits.
- **Net gain:**
  $$\Delta H = H_{\text{indexed}} - H_{\text{unindexed}} = 19.8 - \log_2 100 \approx 13.156144\text{ bits}$$
  (v5.2: just over thirteen bits).

In effective history counts, keeping the index multiplies lushness by:

$$\frac{L_{\text{indexed}}}{L_{\text{unindexed}}} = 2^{\Delta H} \approx 9{,}128.4.$$

## What it shows

- **A raw inventory misses access.** Before and after the fire, all $100$ seed packets are still in the cabinet; only a measure that tracks what can be reached in time registers the loss (v5.2 [§5.1](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#51-access-without-an-index)).
- **A constraint can pay for itself downstream.** Here, removing $6.64$ bits of wandering search unlocks $19.8$ bits of crop experiments, netting $+13.16$ bits, if that is the complete difference between the two arrangements (v5.2 [§5.3](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#53-the-productive-constraint), v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight)).
- **The gain requires genuine causal dependence.** v5.2 adds an explicit condition: the $20$ answers must actually depend on obtaining the crop, not come from a separate machine that merely stamps the variety's name on a printout (v5.2 [§5.3](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#53-the-productive-constraint)).

## What it does not show

- **That every index always wins.** If the downstream tests are too few (see below), or if maintaining the index costs more elsewhere than $13.16$ bits, the balance reverses.
- **What the thirteen bits are worth ethically.** v5.2 closes the section with the curator's own question—what she can do with thirteen bits—signalling that counting breadth is not yet a full value judgement (v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight)).

## Try changing it

1. **Cut the downstream experiments from $20$ tests to $6$ tests (still $100$ drawers).** The test gain drops to $(99/100) \times 6 = 5.94$ bits, which is less than the $6.643856$ bits of search variety lost: $\Delta H \approx -0.703856$ bits. The unindexed search now scores higher. Breakeven occurs at $T^\ast = \log_2 100 / (99/100) \approx 6.710966$ tests, so $7$ tests is the smallest integer where the index comes out ahead ($\Delta H \approx +0.286144$ bits).
2. **Grow the cabinet from $100$ to $1{,}000$ drawers (still $1$ search and $20$ tests).** Search variety lost rises only logarithmically to $\log_2 1000 \approx 9.965784$ bits, while the test gain rises to $(999/1000) \times 20 = 19.98$ bits, leaving a net gain of $+10.014216$ bits (a [lushness](../web/concept/lushness.md) factor of about $1{,}034.1$).

## Links

- Book I v5.2: v5.2 [§5.1](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#51-access-without-an-index), v5.2 [§5.3](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#53-the-productive-constraint), v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight)
- Full chapter walkthroughs: [Access](../argument-v52/05-access.md), [Lushness](../argument-v52/06-lushness.md)
- Related concepts: [Access](../web/concept/access.md), [Lushness](../web/concept/lushness.md), [Narrowing and foreclosure](../web/concept/narrowing-and-foreclosure.md)
