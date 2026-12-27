# Three inspectors

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/three-inspectors.html)

> Worked example from Book I v5.2 Chapter 6 (sections 6.3 and 6.4, Appendix B.2 and B.3): three inspectors hold different pages of the same machine record; average surprise adds 0.500 bits to every page, while collision bits jump from 0.415 to 0.585 and back to 0.415.

This example carries Chapter 6 of Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§6.3](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#63-what-the-observer-has-left-to-learn) to 6.4, with the formal derivation in v5.2 [§B.2](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b2-an-observer-condition) to B.3. It is the concrete test behind [Can observer relativity explain the grouping rule?](../web/result/2026-12-14-observer-and-grouping.md).

## The story

A machine is governed by a fair switch deciding whether it runs today. When it runs, it makes a fresh fair choice between two products. Separately, an independent device issues a red or blue ticket with equal chances every day.

Three inspectors receive different pages of the same day's ledger before the product column is revealed:
- **Inspector 1** sees only the switch (working or idle).
- **Inspector 2** sees the switch and, on idle days only, the ticket colour.
- **Inspector 3** sees the switch and the ticket colour every day.

Every inspector knows when production occurred, gives the two products equal chances on working days, and knows the answer is "idle" on idle days. None can improve a product prediction using the ticket colour. Append the product (including "idle") to each page and measure the increase in bits.

## Set-up

| Inspector page | Probabilities before | Probabilities after |
| --- | --- | --- |
| Switch | $1/2, 1/2$ | $1/2, 1/4, 1/4$ |
| Ticket on idle days | $1/2, 1/4, 1/4$ | $1/4, 1/4, 1/4, 1/4$ |
| Ticket every day | $1/4, 1/4, 1/4, 1/4$ | $1/4, 1/4, 1/8, 1/8, 1/8, 1/8$ |

We compare **average surprise** (Shannon entropy $H(p) = -\sum_i p_i \log_2 p_i$) and **collision bits** ($\log_2 C(p)$, where $C(p) = 1 / \sum_i p_i^2$), defining the residual question as $R(\text{product} \mid \text{page}) = F(\text{page}, \text{product}) - F(\text{page})$ (v5.2 [§B.2](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b2-an-observer-condition)). Checked by a script (standard library, exact `Fraction` arithmetic).

## Calculation

### 1. Average surprise added (Shannon entropy)

- **Switch:** $H(1/2, 1/2) = 1$, $H(1/2, 1/4, 1/4) = 1.5$. Increase: $0.500$ bits.
- **Ticket on idle days:** $H(1/2, 1/4, 1/4) = 1.5$, $H(1/4, 1/4, 1/4, 1/4) = 2.0$. Increase: $0.500$ bits.
- **Ticket every day:** $H(1/4, 1/4, 1/4, 1/4) = 2.0$, $H(1/4, 1/4, 1/8, 1/8, 1/8, 1/8) = 2.5$. Increase: $0.500$ bits.

Every row gives $0.500$ bits — the $1/2$ working chance times $1$ bit of product choice.

### 2. Collision bits added

Using $C(p) = 1/\sum p_i^2$ and $\log_2(C(\text{after})/C(\text{before}))$:

- **Switch:** $C$ rises from $2$ to $8/3$, factor $4/3$, adding $\log_2(4/3) \approx 0.415$ bits.
- **Ticket on idle days:** $C$ rises from $8/3$ to $4$, factor $3/2$, adding $\log_2(3/2) \approx 0.585$ bits.
- **Ticket every day:** $C$ rises from $4$ to $16/3$, factor $4/3$, adding $\log_2(4/3) \approx 0.415$ bits.

| Page | Chances before the addition | Average surprise added | Collision count factor | Collision bits added |
| --- | --- | --- | --- | --- |
| Switch | $1/2, 1/2$ | $0.500$ | $4/3$ | $0.415$ |
| Ticket on idle days | $1/2, 1/4, 1/4$ | $0.500$ | $3/2$ | $0.585$ |
| Ticket every day | Four quarters | $0.500$ | $4/3$ | $0.415$ |

### 3. Why the observer principle rules out collision bits

v5.2 states the **observer principle**: "Once a record tells us when a question is live, adding details that leave its fresh uniform answer just as uncertain cannot increase what remains to be learned about the answer" (v5.2 [§6.3](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#63-what-the-observer-has-left-to-learn)).

Adding the idle-day ticket colour moves the inspector from row 1 to row 2 without changing the conditional law of the product. Under collision bits, the apparent increase rises from $0.415$ to $0.585$ bits (factor $4/3$ up to $3/2$), violating the principle. In v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight) and v5.2 [§B.3](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b3-from-refinement-to-a-price-for-a-draw), v5.2 sandwiches any intermediate grouping (such as grouping a $100$-number ticket into $17, 40, 43$) between a coarser record and the full uniform ticket to force $g(p) = p \log_2 m$, which uniquely yields Shannon entropy.

## What it shows

- **Irrelevant idle-day detail exposes the difference between candidate counts.** Both average surprise and collision count agree on uniform laws and ignore exact copies, yet they disagree on how much a fresh question adds when idle-day details are refined.
- **Probability weighting follows from the observer principle, given the book's premises.** Those premises are continuity, no change under relabelling or zero entries, the calibration $\log_2 m$ on $m$ equal chances, and measuring the residual question by the difference $F(\text{page}, \text{product}) - F(\text{page})$. Once the increase $F(\text{page}, \text{product}) - F(\text{page})$ is required not to rise under irrelevant refinements, the weight on each branch must equal its probability (v5.2 [§B.3](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b3-from-refinement-to-a-price-for-a-draw)).

## What it does not show

- **That the collision count is mathematically defective.** As v5.2 [§6.3](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#63-what-the-observer-has-left-to-learn) notes, the collision calculation answers its own question accurately (the reciprocal chance of seeing the same full page twice); it fails only when $F(\text{page}, \text{product}) - F(\text{page})$ is interpreted as what remains to be learned about the product.
- **That the subtraction premise is forced on every reader.** Using the difference $F(X,Y) - F(X)$ to measure a residual question is an explicit premise (v5.2 [§6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight)). Later proofs reach the same order without it: [plain comparisons](../web/result/2026-12-21-ranking-without-a-rate.md) and [one local test](../web/result/2026-12-21-one-local-test.md).

## Try changing it

1. **Issue a four-colour fair ticket on idle days instead of two.** Before/after probabilities become $(1/2, 1/8, 1/8, 1/8, 1/8)$ and $(1/4, 1/4, 1/8, 1/8, 1/8, 1/8)$. Average surprise still adds $0.500$ bits, while the collision factor jumps to $5/3$ ($\log_2(5/3) \approx 0.737$ bits).
2. **Run the machine $1/4$ of days instead of $1/2$ (two ticket colours).** Average surprise adds $0.250$ bits in all rows. Collision bits become $\log_2(20/19) \approx 0.074$ for rows 1 and 3 and $\log_2(11/10) \approx 0.138$ for row 2.

## Links

- Book I v5.2: v5.2 [§6.3](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#63-what-the-observer-has-left-to-learn) to 6.4, v5.2 [§B.2](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b2-an-observer-condition) to B.3
- Full chapter walkthrough: [Chapter 6: Lushness](../argument-v52/06-lushness.md) · [Appendix B: Counting](../argument-v52/b-counting.md)
- Research note entry: [Can observer relativity explain the grouping rule?](../web/result/2026-12-14-observer-and-grouping.md)
- Adjacent examples: [The model railway](the-model-railway.md) · [Two laboratories](two-laboratories.md)
