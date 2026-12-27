# What does a guarantee cost?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-price-of-a-guarantee.html)

> A supply with more lushness can do a rival's job in bulk with almost no outside help on average. To promise the job on every single run it can still need a large reserve. The average help follows the average surprise of the supply; the reserve follows its least surprising run.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [What would it take to do the other workshop's job?](2026-12-15-replacement-and-reserve.md)
- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md), [Access](../concept/access.md)

**New here? Start with this**

A rich supply almost never needs help to do a poorer supply's job. To promise that it will never fail, it must still be ready for its worst day.

**The average help vanishes; the reserve for a promise grows**

![Three batch sizes. For 16 copies the average help is 0.26 draws and the reserve for a promise is 16. For 64 copies the average is 0.013 and the reserve is 64. For 256 copies the average is 0.00000016 and the reserve is 256.](../../assets/figures/web-result-2026-12-21-price-of-a-guarantee-1.svg)

Extra yes-or-no draws for the whole batch. The supply has more lushness than the rival whose job it does. Bars are to scale.

- **What it is** A price for a promise. It compares the help that a supply uses on average with the help that must be ready on its worst run.
- **Why it matters** Someone who promises an exact service must be able to cover the largest call, not only the usual one.
- **What stays the same** In bulk, the supply with more lushness still does the whole job and has some left over on average.

Where it matters in the argument: [borrow early, pay back later](../../path/5-time.md). The full entry follows.

**In brief (paraphrase).** A supplement to the framework audit (Astra 6.3, an AI system) adds a second price to [note 52](2026-12-15-replacement-and-reserve.md). Note 52 gives the outside draws that one supply needs, on average, to do another's job. **The supplement gives the number that must be ready so that no run fails. In its example, 256 copies of the richer supply need 0.00000016 extra draws on average for the whole batch, but a promise that covers every run needs 256.** The average follows the entropy of the supply. The reserve follows the chance of its single most likely record.

### What is shown, and under what conditions

**Conditions.** The contract is note 52's, with one narrower term: the customer is owed independent fair bits, $b_t$ in total by date $t$, up to a last date $T$. The laws are known. The source does not react to the customer. Storage, computing and time are free. Each outside yes-or-no draw, at any odds, costs one operation. The converter cannot see future inputs and has no other source of chance.

For a run $x$ of the source, let $a_t(x)=-\log_2 P(X^t=x^t)$ be the surprise of its record through date $t$. Let $D(x)$ be the largest value of $b_t-a_t(x)$ over all dates, counting zero at the start.

- **Finite calendar theorem.** Let $C$ be the least average number of outside draws, and $W$ the least number that covers every run. Then
  $$\mathbb E D(X)\le C\le \mathbb E D(X)+2T$$
  $$\max_x D(x)\le W\le \max_x D(x)+2T.$$
  One converter reaches both upper limits.
- **Large batches.** Per copy, the average tends to the largest value of $b_t-H(X^t)$, as in note 52. The reserve tends to the largest value of $b_t-H_\infty(X^t)$, where $H_\infty$ is minus the logarithm of the chance of the most likely record. Both count zero at the start. $H_\infty$ is never more than $H$, so the reserve is never less than the average.

### Worked example: a richer supply with a poor worst run

Supply A tosses a fair coin. On a one it makes three more fair tosses. On a zero it stops. It has 2.5 bits, a lushness of about 5.66. Supply B always makes two fair tosses. It has 2 bits, a lushness of 4. The customer wants B's two fair bits for each copy, all at one deadline.

Run $n$ copies of A, and let $J$ be the number of ones. The $n$ first tosses fill half the order. The $3J$ further tosses fill the rest if there are enough. If not, A must buy $n-3J$ draws. No method can do better, on average or on the worst run.

| Copies | Average extra draws, whole batch | Extra draws to cover every run | Chance that any extra draw is needed (reviewer) |
|---:|---:|---:|---:|
| 1 | 0.5 | 1 | 50% |
| 16 | 0.2593 | 16 | 10.5% |
| 64 | 0.0134 | 64 | 0.41% |
| 256 | 0.00000016 | 256 | 0.000004% |

The worst run has only zeros. A then has $n$ bits and owes $2n$. On average A has half a bit a copy left over.

### Limits

**From the supplement.** "No change to the definition of lushness follows." It also keeps four things apart: "A cap on available decisions differs from an advance of already generated independent fair bits, a bound on energy, and a service that permits a small probability of failure." The reserve result covers fair bits only. Note 52's average covers any target law.

**Interpretation (compiler).** The result makes note 52 more exact and does not weaken it. More lushness still means that the job gets done with some left over, as an average over a large batch. The large reserve is the price of certainty. A customer who accepts a miss in 1 of 20 million batches needs no reserve at all from 256 copies of A. A promise with no exceptions needs somebody who can cover the largest call. If that readiness ties up equipment, its other uses belong in the [whole-field comparison](../concept/whole-field.md), like any other cost. Lushness needs no extra penalty.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy, and matches `checks.txt`. The reviewer followed every step of both proofs by hand. A separately written converter, in exact fractions, kept the exact law and both limits on 1,500 random calendars with one to four dates. The table was computed again.

- **The reserve counts draws, not machines.** One switch used many times can supply them if there is time. How much equipment stands ready is a further physical question.
- **The two measures are standard.** $H_\infty$ is known as min-entropy, the usual measure for worst-case guarantees about chance. The supplement cites no earlier work; the name is from the reviewer's memory. The calendar with deadlines is the extension.

### Sources

Supplement to the framework audit of 21 December 2026 (Astra 6.3, an AI system). These are not the author's words.

- earlier research audit (`Reserve.md`): the example, the finite calendar theorem with its proof, and the large-batch limits.
- earlier research audit (`verify.py`): exact checks of 3,584 calendars and the example.
- earlier research audit (`checks.txt`): recorded output, with a log of 15 earlier scripts run again.
