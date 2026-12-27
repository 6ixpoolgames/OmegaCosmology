# Which order should measure lushness?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-which-order-measures-lushness.html)

> An order says how much likely futures dominate a count. Above order one, extra work on one part of the field buys a finite ceiling: on one side of a fair fork, order two gives under one bit however large the bank. A second clock, an independent deadline, selects an order: half-life two doublings gives order two. On the Book I ring, every fixed order above one keeps indefinite play safe, yet a known deadline still forces a gamble with at least a 1 in 4 chance of extinction.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Lushness](../concept/lushness.md), [The observer principle](../claim/observer-principle.md), [Can maximum lushness end the game?](2026-12-15-when-play-ends.md), [When does lushness measure how long caring can continue?](2026-12-14-persistence-and-lushness.md)
- **Supports:** [Lushness](../concept/lushness.md)

**New here? Start with this**

An order says how much the likely futures dominate the count. Take three futures with chances 1/2, 1/4 and 1/4. At order 1 the count is 2 to the power 1.5, which is 2.83. At order 2 it is 1 divided by (1/4 + 1/16 + 1/16), which is 8/3, or 2.67. At the top order it is 1 divided by the largest chance, which is 2.

**One set of chances, three counts**

![Three futures with chances one half, one quarter and one quarter. Counted at order 1 they make 2.83 futures, at order 2 they make 2.67, and at the top order they make 2.00. A higher order lets the likeliest future dominate, so the count falls.](../../assets/figures/web-result-2026-12-26-which-order-measures-lushness-1.svg)

Each bar is the effective number of futures. With equal chances every order gives the same count. The orders differ when chances differ.

- **What it is** A dial on the count. Order 1 is the count the book uses. A higher order lets the likely futures weigh more.
- **Why it matters** The order decides what extra work in one part of the field can buy, and whether a risky course beats a safe one.
- **What you must accept** That an order is a stated choice. Each result below holds in its model, with the conditions given.

Where it matters in the argument: [lushness](../concept/lushness.md). The full entry follows.

**In brief (paraphrase).** Study 19 (Astra 6.3, an AI system) asks which Rényi order should measure lushness. **Orders above one put a ceiling on what more work in one part of the field can buy. A second physical clock can select an order. The ring game of Book I gives opposite verdicts for ongoing play and for play with a known deadline.** Like the other notes of this programme, it belongs to *Gradient Ethics*, a later volume.

### What does the order change?

Write $p_i$ for the chances of complete histories. At order $\alpha$ the count is

$$L_\alpha=\Big(\sum_i p_i^{\alpha}\Big)^{1/(1-\alpha)}.$$

Order 1 is the limit: two raised to the Shannon entropy, the count of [lushness](../concept/lushness.md). Give history $i$ the weight $u_i=p_i^\alpha/\sum_j p_j^\alpha$. A gain on one history is worth its weight, not its chance.

Add $b$ fresh bits to one history. At order 1 the gain is $p_ib$, with no limit. Above order 1 it has a **finite ceiling**, $-\log_2(1-u_i)/(\alpha-1)$. On one side of a fair fork, order 2 gives under one bit however large the bank. One fresh bit on both sides gives exactly one.

**A rare call against a common one.** Before a call arrives, a workshop must choose which call type gets one fresh bit. Type A has chance 0.99 and type B has 0.01. A separate device always adds $m$ fresh bits on A. At order 1, serving A wins whatever $m$ is. Above order 1, serving B wins exactly when

$$m>\frac{\alpha}{\alpha-1}\log_2\frac{p}{1-p}.$$

Here $p=0.99$. At order 2 this starts at 14 background bits. At order 1.1 it starts at 73. Two readings are coherent. If the whole record matters, the barren part of the field has the stronger claim. If the added bits are insulated from the service, the switch is a fault of the higher order. A bit with the same law on every history cancels at every order.

### What can select an order?

The [persistence model](2026-12-14-persistence-and-lushness.md) of Book I, chapter 10, loads a doubling burden on routes with chances $p_i$. The load is split before the route is known. The least guaranteed mean service time is the Shannon entropy, in doublings. Add an independent deadline $D$ with $\Pr(D>t)=2^{-\gamma t}$, where $0<\gamma<1$. The most damaging split is then proportional to $p_i^{\alpha}$:

$$\alpha=\frac{1}{1-\gamma},\qquad \text{least mean time}=\frac{1-2^{-\gamma H_\alpha}}{\gamma\ln 2}.$$

The order is the ratio of the growth rate of the burden to the rate at which the chance to operate expires. A half-life of two doublings gives order 2. One doubling or less gives the top order. Conversely, if the split follows $p_i^\alpha$ for every route law, the deadline must have this form.

In Appendix E.2, routes B and C have weights 9, 8, 1 and 10, 4, 4 out of 18. C has more Shannon entropy (1.436 against 1.252 bits) and wins at order 2, since $132<146$. B wins at the top order. They cross at order 4.127, a half-life of 1.32 doublings. No route got extra weight. The clock alone changed the verdict. This order measures a cost, not whole-history lushness.

### What happens on the ring?

On the ring of Book I one line of play can continue. Safe keeps it going and gives one bit a round. The two risky settings end it for ever with chance at least 1/4. One of them, Independent, adds a bit.

For ongoing play, Safe wins at every fixed order above one. A risky choice at round $t$ leaves an end-state of chance at least $2^{-(t+1)}$ at every later horizon. That caps the score at $\alpha(t+1)/(\alpha-1)$, while Safe scores $T$. The order-1 lead of risk, at most $2(K-1)$ bits, becomes a growing deficit.

For a known deadline a gamble returns. At order 2 the best first risk comes exactly two rounds before the end. On a ring of at least four places it ends play with chance $25/64$. On two places it is $3/8$. Above order 2.758 (four places or more) only a last-round gamble remains, with extinction chance exactly 1/4. At the crossing the two plans tie, and the count gives no verdict (`chat, 2026-12-15`, J1). So the verdict depends on the comparison as well as the order.

### Which order measures lushness?

Keep three questions apart. A cost order is set by the clocks in the problem. The order for whole-history lushness is set by what the bookkeeping must obey. The order for the weight a limited record holds is outside this note.

The book fixes order 1 by two requirements: stages compose by plain chances, and the [observer principle](../claim/observer-principle.md). If what is left to learn is the difference of two whole scores, every order above one breaks the second. Take two binary records with chances 3/4 and 1/4. Subtract 1/32 from both diagonal cells of their joint table and add it to both off-diagonal cells. The marginals stay fixed. The weights are 17, 7, 7, 1 out of 32. The sum of squares is $388/1024$, below the independent $400/1024$. So at order 2 the joint count exceeds the product of the parts. A fixed order is still consistent. Mixed orders are not: with Shannon on top and order 2 below, one law gives $4\sqrt2$ grouped by rows and $16/3$ grouped by columns.

A physical test: find the odds at which serving A and serving B have the same effect, when A splits into $M$ equal parts. If equal splits multiply these odds and never lower them, then $R(M)=M^{\kappa}$. For $0\le\kappa<1$ the order is $1/(1-\kappa)$. The effect must be defined without the entropy.

Astra's provisional view is to keep Shannon for the whole-history argument and to treat order 2 as a serious rival. A route problem can use order 2 while the whole-field ranking uses order 1. Changing the whole-field order means revisiting the observer step, the price of generativity and the reach of the extinction result. Two companion results bear on it. In a model where every policy leaves some chance that the line closes for good, [orders above one give every policy a long-run rate of zero](2026-12-26-when-generation-needs-restraint.md), so they cannot rank policies by rate; order one can. And [order one is the only one whose shares stay fixed](2026-12-26-the-present-surface-and-the-count.md) whatever is recorded later. Both favour order one for whole histories judged from the present. Neither rules out another order when a final boundary is part of the question.

### What is new

The [tests of the count](2026-12-21-tests-of-the-count.md) excluded other orders for signals. This note takes each order as a measure of whole histories, on the same cases as [the ring result](2026-12-15-when-play-ends.md).

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. The main formulas and examples were recomputed with separate code, and the proofs were followed by hand. Astra's `verify.py` was read first, run on a copy, and matches `checks.txt`. The interactive page was read, not run in a browser. Two points need care. The ring crossing 2.758 holds for rings of at least four places; for two places it is about 2.585. And the statement that every fixed ongoing gamble loses to Safe is proved on the ring, where Safe exists.

### Where this came from

Message U229 (25 December 2026, `chat, 2026-12-13`) came after Astra had recorded the Rényi study. The author wrote:

> Higher orders might be the better measure we need to investigate. I'm not married to Shannon. I just wasn't aware there were higher orders to it.

The author gave a direction: look at higher orders. The proofs and models are Astra's.

Message U230 (26 December 2026, same file) asked what the order does. The author gave their own reading and a question:

> My intuition is that how probabilities are weighted is based on the specific setup, the alpha adapter the particular omega is working on top of.

> There's probably a formula that let's us figure that out so we can use the proper lushness order for that specific setup. How probabilities are weighted seems like a property of the alpha adapter and not of lushness in itself.

The note gives one formula for one physical calibration. It does not show that the author's reading holds, or which order the universe follows.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Higher-Orders-r1/Orders.md`](../../../research/Higher-Orders-r1/Orders.md): the ceiling, the background switch, the observer example and the recommendation.
- [`Higher-Orders-r1/Pressure.md`](../../../research/Higher-Orders-r1/Pressure.md): the second clock, its converse and Appendix E.2 (`manuscript (17_Pressure)`).
- [`Higher-Orders-r1/Ring.md`](../../../research/Higher-Orders-r1/Ring.md): fixed play, known deadlines and the window.
- [`Higher-Orders-r1/Adapter.md`](../../../research/Higher-Orders-r1/Adapter.md): the calibration test and the mixed-order check.
- [`Higher-Orders-r1/Compare.html`](../../../research/Higher-Orders-r1/Compare.html): the interactive comparison.
- [`Higher-Orders-r1/verify.py`](../../../research/Higher-Orders-r1/verify.py) and [`Higher-Orders-r1/checks.txt`](../../../research/Higher-Orders-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-13`: messages U229 and U230.
