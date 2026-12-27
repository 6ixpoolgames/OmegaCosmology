# Two laboratories

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/two-laboratories.html)

> Worked example from Book I v5.2 Chapter 7 (sections 7.1 to 7.3, Appendix C.1 to C.4): a replacement laboratory supplies 60 draws against 48 over 24 mornings, needs an 8-bit reserve by morning 4, breaks even at morning 12, and ends 12 bits ahead.

This example carries Chapter 7 of Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§7.1](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#71-a-customer-with-a-deadline) to 7.3, with the general contract proved in v5.2 [§C.1](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c1-a-calendar-of-fair-draws) to C.4. It is the concrete model behind research note 52 (Astra 6.3, an AI system; [What would it take to do the other workshop's job?](../web/result/2026-12-15-replacement-and-reserve.md)).

## The story

An existing laboratory supplies a customer with two independent fair binary draws every morning for twenty-four mornings. The customer keeps her uses secret and may change them every day.

A replacement laboratory offers three independent fair binary draws every morning for the same fee, but it needs four mornings to install its equipment and supplies nothing during installation. Over the full twenty-four mornings the new laboratory delivers more draws ($60$ against $48$), yet the customer declines because her first order is due tomorrow.

To honour the old contract without knowing what the customer does with the draws, the new laboratory borrows independent fair draws from a reserve during installation, delivers two per morning to the customer once its equipment starts, and puts the third aside to repay the reserve.

## Set-up

| Quantity | Old laboratory | New laboratory |
| --- | --- | --- |
| Contract length $T$ | $24$ mornings | $24$ mornings |
| Installation delay | $0$ mornings | $4$ mornings (supplies $0$ draws on mornings $1$–$4$) |
| Supply rate once running | $2$ fair bits / morning | $3$ fair bits / morning |
| Cumulative bits owed $b(t)$ | $2t$ | — |
| Cumulative bits produced $a(t)$ | — | $3\max(0, t - 4)$ |
| Total draws over $24$ mornings | $48$ | $60$ |

Conditions for the general bulk theorem (v5.2 [§7.3](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#73-a-use-we-have-yet-to-invent), v5.2 [§C.2](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c2-a-contract-for-arbitrary-finite-signals) to C.4): a finite calendar, known signal laws, customers who only receive signals (no follow-up requests that depend on earlier answers), free storage and conversion, an interest-free repayable advance, and costs averaged per order over large batches of independent orders.

All numbers below are checked by a script (standard library, exact integers).

## Calculation

Write $b(t) = 2t$ for the cumulative fair bits owed by morning $t$, and $a(t) = 3\max(0, t - 4)$ for the cumulative fair bits produced by the new laboratory through morning $t$ ($t = 0, 1, \dots, 24$).

### 1. Cumulative shortfall and minimum reserve

By v5.2 [§C.1](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c1-a-calendar-of-fair-draws), a reserve of $r$ independent fair bits suffices if and only if $r + a(t) \ge b(t)$ for every morning $t$:

$$r_{\min} = \max_{0 \le t \le 24} \bigl(b(t) - a(t)\bigr).$$

Track $b(t) - a(t)$ across the contract:

| Morning $t$ | Owed $b(t)$ | Produced $a(t)$ | Shortfall $b(t) - a(t)$ | Net balance $a(t) - b(t)$ |
| --- | --- | --- | --- | --- |
| $0$ | $0$ | $0$ | $0$ | $0$ |
| $1$ | $2$ | $0$ | $2$ | $-2$ |
| $4$ | $8$ | $0$ | **$8$** | $-8$ |
| $5$ | $10$ | $3$ | $7$ | $-7$ |
| $12$ | $24$ | $24$ | $0$ | **$0$** |
| $24$ | $48$ | $60$ | $-12$ | **$+12$** |

- **Peak shortfall:** $8$ bits at morning $4$.
- **Why $7$ bits cannot work:** by morning $4$ the customer must be able to distinguish $2^8 = 256$ equally likely binary strings. Seven borrowed fair bits can generate at most $2^7 = 128$ distinct strings; no output arriving on morning $5$ can fill the gap on morning $4$ (v5.2 [§7.2](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#72-how-much-to-borrow)).
- **Repayment date:** after morning $4$, the new laboratory delivers $2$ bits per morning and puts $1$ bit per morning into repayment. Repaying $8$ bits takes $8$ mornings, so the reserve is restored in full at morning $4 + 8 = 12$, where $a(12) = b(12) = 24$.
- **Final surplus:** at morning $24$, $a(24) - b(24) = 60 - 48 = 12$ independent fair bits remain to spare, independent of everything the customer received.

### 2. Link to the general batch theorem

For general finite correlated signals $X$ and $Y$ over $n$ independent orders, v5.2 [§C.2](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c2-a-contract-for-arbitrary-finite-signals) proves that the least expected number of outside binary draws $C(n)$ obeys

$$nD \le C(n) \le nD + K\sqrt{n} + 2T, \qquad D = \max_{0 \le t \le T}\bigl(H(Y,t) - H(X,t)\bigr).$$

Here $X$ and $Y$ are already independent fair binary draws, so $K = 0$ and the exact single-order reserve is $D = 8$ bits with exact net surplus $\Delta = H(X, 24) - H(Y, 24) = 12$ bits.

## What it shows

- **Two operational meanings of a [lushness profile](../web/concept/lushness-profile.md).** Plotted in bits, the largest vertical dip of the new profile below the old one ($8$ bits) is the minimum advance needed to honour every deadline; the gap at the final date ($+12$ bits) is the surplus left after repaying the advance (v5.2 [§7.2](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#72-how-much-to-borrow)).
- **Use-independent replacement.** Because the new laboratory reproduces the exact joint distribution of the old laboratory's signals on every date, the guarantee holds for every customer use that depends only on those signals. The book states the condition (v5.2 [§7.1](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#71-a-customer-with-a-deadline)): the same joint distribution, on the same dates, in the same relation to everything else the customer can consult. If the old laboratory had been reporting the weather at sea, the new one would have more to do than match the proportion of rainy days.

## What it does not show

- **That replacement works without an advance.** If no $8$-bit reserve is available, the customer cannot accept the new laboratory even though its final total is $12$ bits higher.
- **That the single-order bill equals $D$ for general correlated laws.** For non-uniform or correlated signals, the largest shortfall in average information need not give the exact bill for one order: a supplier cannot in general get an independent fair answer from one biased draw (v5.2 [§7.3](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#73-a-use-we-have-yet-to-invent)). The bound is $nD \le C(n) \le nD + K\sqrt{n} + 2T$, so $D$ is the rate per order only in large batches.
- **That the contract covers adaptive follow-up questions or equipment costs.** Allowing the customer to choose later requests after seeing earlier answers raises the bill ([The second question](the-second-question.md)), and the model omits the physical cost of the reserve, storage, and converter (v5.2 [§C.4](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c4-repayment)).

## Try changing it

1. **Extend installation from $4$ mornings to $6$ mornings (still $24$ mornings total).** Now $a(t) = 3\max(0, t-6)$. The peak shortfall rises to $12$ bits at morning $6$, repayment finishes at morning $18$ ($a(18) = b(18) = 36$), and the final surplus drops from $12$ to $6$ bits.
2. **Shorten the contract to $10$ mornings (still $4$-morning installation).** The peak shortfall is still $8$ bits at morning $4$, while the final balance becomes $a(10) - b(10) = 18 - 20 = -2$ bits: the new laboratory never finishes repaying the advance before the contract ends.

## Links

- Book I v5.2: v5.2 [§7.1](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html#71-a-customer-with-a-deadline) to 7.3, v5.2 [§C.1](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html#c1-a-calendar-of-fair-draws) to C.4
- Full chapter walkthrough: [Chapter 7: Replacement](../argument-v52/07-replacement.md) · [Appendix C: Delivery](../argument-v52/c-delivery.md)
- Research note entry: [What would it take to do the other workshop's job?](../web/result/2026-12-15-replacement-and-reserve.md) (note 52)
- Next example: [The second question](the-second-question.md)
