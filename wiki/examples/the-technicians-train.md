# The technician's train

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/the-technicians-train.html)

> Worked example from Book I v5.2 Overview (sections 0.3 and 0.4): a punctual train gives 16 histories (4 bits, [lushness](../web/concept/lushness.md) 16), a 50%-reliable train gives 17 histories (3 bits, lushness 8), and a train late 1 morning in 17 beats the punctual service at 17 effective histories.

This example opens Book I v5.2 (written by Astra 6.3, an AI system) in v5.2 [§0.3](https://omegacosmology.fyi/book-one-v52/00-overview.html#03-a-first-measurement) and v5.2 [§0.4](https://omegacosmology.fyi/book-one-v52/00-overview.html#04-what-would-change-the-verdict). It shows how probability weighting turns a larger raw list of possible histories into a smaller lushness, and how a slightly faulty schedule can still score above a punctual one if the record stays narrow.

## The story

A technician takes the morning train to run an experiment. When she arrives on time, the experiment produces one of sixteen equally likely results. When she arrives late, the experiment is cancelled and the record contains a single entry, *cancelled*.

Compare two railways from the same morning:

- The **punctual service** gets her to the laboratory on time every day.
- The **unreliable service** gets her there on time half the time and late half the time.

We record both whether the train arrived on time and what happened to the experiment. Counting raw possibilities favours the unreliable service (seventeen possible histories against sixteen), because cancellation is a new entry. [Lushness](../web/concept/lushness.md) weighs each history by its probability and reverses that verdict.

## Set-up

| Quantity | Punctual service | Unreliable service (50% late) | Review case (late 1 in 17) |
| --- | --- | --- | --- |
| Chance train is on time | $1$ | $1/2$ | $16/17$ |
| Chance train is late (cancelled) | $0$ | $1/2$ | $1/17$ |
| Experiment outcomes if on time | $16$ equal ($1/16$ each) | $16$ equal ($1/32$ each) | $16$ equal ($1/17$ each) |
| Raw number of possible histories | $16$ | $17$ | $17$ |
| Record entries on a late morning | none | $1$ (*cancelled*) | $1$ (*cancelled*) |

All numbers below are checked by a script (standard library, exact fractions).

## Calculation

Write $H$ for the Shannon entropy of the joint record in bits, where one bit settles a fair two-way question, and $L = 2^H$ for **[lushness](../web/concept/lushness.md)** (the effective number of distinct histories).

### 1. Punctual service

Every morning gives one of $16$ equally likely histories, each with probability $p = 1/16$:

$$H_{\text{punctual}} = -16 \times \frac{1}{16}\log_2\frac{1}{16} = \log_2 16 = 4\text{ bits}.$$

$$L_{\text{punctual}} = 2^4 = 16.$$

### 2. Unreliable service (50% late)

Using the grouping rule (learning the train's arrival first, then the experiment if on time):

- The train arrival is a fair two-way draw: $1$ bit.
- Half the time the train is on time, adding $4$ bits from the $16$ equal experiment results.
- Half the time the train is late, adding $0$ bits because the record has only one entry (*cancelled*).

$$H_{\text{unreliable}} = 1 + \frac{1}{2}(4) + \frac{1}{2}(0) = 3\text{ bits}.$$

Directly from the seventeen history probabilities ($16$ histories at $1/32$ and $1$ history at $1/2$):

$$H_{\text{unreliable}} = -16\left(\frac{1}{32}\log_2\frac{1}{32}\right) - \frac{1}{2}\log_2\frac{1}{2} = \frac{16 \times 5}{32} + \frac{1}{2} = 2.5 + 0.5 = 3\text{ bits}.$$

$$L_{\text{unreliable}} = 2^3 = 8.$$

Making the train unreliable adds one raw possibility ($17 &gt; 16$) yet cuts lushness in half, from $16$ to $8$.

### 3. Late one morning in seventeen (review case)

The book's v5.2 [§0.3](https://omegacosmology.fyi/book-one-v52/00-overview.html#03-a-first-measurement) gives only the 50% case. An independent review of v5.2 (Claude, 15 December 2026) proposed a second case on the same train, which is not in the v5.2 text: suppose the train is late $1$ morning in $17$ and on time $16$ mornings in $17$. Then each of the $16$ experiment outcomes has probability $(16/17)\times(1/16) = 1/17$, and *cancelled* also has probability $1/17$. All $17$ histories are now equally likely:

$$H_{1/17} = \log_2 17 \approx 4.08746\text{ bits}, \qquad L_{1/17} = 2^{\log_2 17} = 17 &gt; 16.$$

Under the same narrow record, a small fault raises lushness above the punctual service.

## What it shows

- **Probability weighting matters.** Raw counts of possible histories fail immediately: adding a high-probability failure mode increases the raw count from $16$ to $17$ while cutting effective futures from $16$ to $8$.
- **Making one event certain can open the future.** A punctual railway removes $1$ bit of arrival uncertainty to unlock $4$ bits of experiment outcomes, netting $+1$ bit over the 50%-reliable service (v5.2 [§0.3](https://omegacosmology.fyi/book-one-v52/00-overview.html#03-a-first-measurement)).
- **The count does not automatically reward reliability.** When the failure rate is small ($1/17$), the extra failure outcome balances the experiment outcomes and scores $17$ against $16$ (the same kind of case as the faulty gate in the earlier draft v5.1, [§14.1](https://omegacosmology.fyi/book-one-v51/14-what-could-prove-us-wrong.html#141-the-sixty-fifth-history)).

## What it does not show

- **Which railway is better overall.** The record stops at the laboratory door and compresses the technician's entire day off into one word, *cancelled* (v5.2 [§0.4](https://omegacosmology.fyi/book-one-v52/00-overview.html#04-what-would-change-the-verdict)). A complete comparison must include what the technician does on a cancelled day, what the experiment results enable, and what keeping the railway punctual costs elsewhere.
- **Anything about energy or heat.** The model has no [thermal baseline](../web/concept/thermal-baseline.md) or energy cost. It counts only the record of the train and the experiment.
- **That the 1-in-17 case is the book's own.** v5.2 [§0.3](https://omegacosmology.fyi/book-one-v52/00-overview.html#03-a-first-measurement) does not contain it. The review suggested it, so that the chapter would not imply that the count always rewards reliability.

## Try changing it

1. **Raise punctuality from 50% to 75%.** With $16$ outcomes at $3/64$ each and cancellation at $1/4$, the record has $H \approx 3.811278$ bits ($L \approx 14.04$). The 75% service still trails the punctual service ($16$), because a $25\%$ cancellation rate loses more experiment breadth than the arrival bit adds.
2. **Give the technician four equally likely activities on a cancelled day (still 50% late).** Each of the four day-off outcomes has probability $1/8$, while the sixteen experiment outcomes remain $1/32$ each: $H = 1 + \frac{1}{2}(4) + \frac{1}{2}(2) = 4.000$ bits ($L = 16$). The two services tie exactly—showing how sensitive a narrow record is to what the analyst chooses to leave out.

## Links

- Book I v5.2: v5.2 [§0.3](https://omegacosmology.fyi/book-one-v52/00-overview.html#03-a-first-measurement), v5.2 [§0.4](https://omegacosmology.fyi/book-one-v52/00-overview.html#04-what-would-change-the-verdict)
- Full chapter walkthrough: [Overview](../argument-v52/00-overview.md)
- Related concepts: [Lushness](../web/concept/lushness.md), [The whole field](../web/concept/whole-field.md)
- Faulty-gate challenge (note 46, Limits): [Can maximum lushness end the game?](https://omegacosmology.fyi/web/result/2026-12-15-when-play-ends.html#limits)
