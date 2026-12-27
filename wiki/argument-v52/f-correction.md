# Appendix F: How much can a participant know?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument-v52/f-correction.html)

> Walkthrough of Book I v5.2 Appendix F (Correction): conditional exterior bound and two-district regret, two standards of success, harmonic extinction bound on growing workshops with slow-growth caveat, and variance-tilt protection cost.

This page walks through [Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field) to F.4 (Book I v5.2, drafted by Astra 6.3, an AI system, 15 December 2026), supplying the formal proofs behind [Chapter 12: Who gets the last word?](12-the-last-word.md). Every result is **proved in a model**, under the conditions given with it. The sources are unpublished research notes by Astra 6.3, an AI system: notes 36, 50 and 51, and for the two districts a comparison in *What the fifty notes changed* ([Book I v5.2, References and research notes](../book-one-v52/20-references-and-research-notes.md), reference [11]).

## F.1 A comparison from inside the field

**In words.** Local records $X$ cannot settle a [whole-field](../web/concept/whole-field.md) comparison without some bound on what they leave out: the complete difference equals the local difference $d$ plus the difference in conditional entropy of the unobserved exterior $Z$ given $X$. In a two-district school example with identical local laws, any policy ignoring the district suffers, in one district or the other, regret of at least $\max(p, 1 - p)$ bits against an informed participant using the same selector ([Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field)).

**Formally.** With $d = H_1(X) - H_2(X)$,

$$\Delta H(X, Z) = d + H_1(Z \mid X) - H_2(Z \mid X).$$

If $H_2(Z \mid X) - H_1(Z \mid X) \le r$ and $d &gt; r$, course $1$ wins. For an indefinite comparison the lower bound $d - r$ must stay strictly positive in the limit. For the two districts (retain minus release):

| Retain less release | School ($X$) | Exterior ($Z \mid X$) | Complete |
| --- | --- | --- | --- |
| First district | $+1$ | $0$ | $+1$ |
| Second district | $+1$ | $-2$ | $-1$ |

Retaining with chance $p$ under a shared recorded selector incurs worst-case regret of at least $\max(p, 1 - p) \ge 1/2$ bit.

**Proof idea.** Chain rule gives $H(X, Z) = H(X) + H(Z \mid X)$ under each course's own law. In district $2$, retaining the place sends the rejected applicant elsewhere and displaces a course with two independent fair tests ($-2$ bits), flipping $+1$ to $-1$. Under a shared selector (whose entropy cancels), retaining with chance $p$ loses $1 - p$ in district $1$ and $p$ in district $2$ ([Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field)).

**Conditions.** Selector entropy cancels only when both sides use the same selector; acquiring a district report enters a new comparison with its own delay and cost. As v5.2 notes: "The conclusion concerns the limits of the observations. No claim about who ought to govern the school follows from the table alone" ([Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field)). A separate caution comes from an independent review of v5.2 (Claude, 15 December 2026) and concerns the theorems of note 51, behind [Book I v5.2, ch. 12 §12.2](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#122-when-to-commit): a rule that the incumbent seals before the evidence arrives meets them as well as an outside overruler does ([Corrigibility and succession](../web/result/2026-12-15-corrigibility-and-succession.md)).

**Used in.** [Chapter 12](12-the-last-word.md) ([Book I v5.2, ch. 12 §12.2](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#122-when-to-commit) to 12.3) and [Two districts](../examples/two-districts.md).

## F.2 Two standards of success

**In words.** With two suppliers holding distinct standards A and B supplying two successors per generation, uniform orders over $\{AA, AB, BA, BB\}$ maximize history entropy ($2$ bits/generation) while halving the chance that both standards survive each generation. Guaranteeing both standards survive restricts orders to $\{AB, BA\}$ ($1$ bit/generation), paying a linear cost of $1$ bit per generation ([Book I v5.2, Appendix F §F.2](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f2-two-standards-of-success)).

**Formally.** Uniform orders over $\{AA, AB, BA, BB\}$ achieve $\log_2 4 = 2$ bits/generation with survival chance $1/2$ per generation; $\{AB, BA\}$ yields $\log_2 2 = 1$ bit/generation, costing $1$ bit per generation ($T$ bits over $T$ generations).

**Proof idea.** Only mixed orders preserve both standards, so uniform sampling puts probability $1/2$ on $\{AA, BB\}$ each generation. After agreement, distinct supplier identities keep all four order histories distinguishable ([Book I v5.2, Appendix F §F.2](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f2-two-standards-of-success)).

**Conditions.** Supplier identity must remain physically recorded even after agreement, and new standards cannot be invented from scratch ([Book I v5.2, Appendix F §F.2](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f2-two-standards-of-success)).

**Used in.** [Chapter 12](12-the-last-word.md) ([Book I v5.2, ch. 12 §12.4](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#124-who-can-still-disagree)) and [One more workshop](../examples/one-more-workshop.md).

## F.3 One more workshop each generation

**In words.** Letting workshop count grow by one each generation ($n(t) = t + 2$) with every workshop copying a parent from the previous generation, independent uniform orders maximize entropy at every prefix, yet a harmonic-series bound on traced ancestors proves that the probability of both founding standards surviving tends to zero. The loss is permanent, so agreement eventually comes with probability one ([Book I v5.2, Appendix F §F.3](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f3-one-more-workshop-each-generation)).

**Formally.** Generation $t$ attains maximum fresh entropy $n(t)\log_2 n(t - 1)$ under independent uniform orders. Writing $b(j) = \mathbb{E}[A(j) - 1]$ for the expected number of distinct ancestors in generation $j$ minus $1$,

$$\frac{1}{b(j)} \ge \frac{1}{b(j + 1)} + \frac{1}{2n(j)}.$$

Since $b(0)$ is the survival probability of both founders and $\sum_{j=0}^{T-1} 1/[2(j + 2)] \to \infty$, we get $b(0) \to 0$.

**Proof idea.** Given $k = y + 1$ descendants choosing uniformly among $n = n(j)$ parents, the expected parents minus $1$ is $\sum_{i=1}^y (1 - 1/n)^i \le \int_0^y e^{-z/n}\,dz \le y / [1 + y/(2n)]$. Because $y / [1 + y/(2n)]$ is concave, Jensen's inequality gives $b(j) \le b(j + 1)/[1 + b(j + 1)/(2n(j))]$; taking reciprocals yields $1/b(j) \ge 1/b(j + 1) + 1/[2n(j)]$. Summing over $j$ forces $1/b(0) \to \infty$ ([Book I v5.2, Appendix F §F.3](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f3-one-more-workshop-each-generation)).

**Conditions.** Unlimited supplier capacity; standards inherited only from working parents; supplier identity recorded; disagreement earns no extra bits; and **slow growth**. As the review notes, v5.2 does not say that the result depends on this: extinction requires $\sum_j 1/[2n(j)] = \infty$ ([Value drift](../web/result/2026-12-15-value-drift.md)). With linear growth ($n(t) = t + 2$) the sum diverges; with steady compounding growth the sum converges and both standards can survive with positive probability.

**Used in.** [Chapter 12](12-the-last-word.md) ([Book I v5.2, ch. 12 §12.4](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#124-who-can-still-disagree)) and [One more workshop](../examples/one-more-workshop.md).

## F.4 What would pay for disagreement?

**In words.** On the growing population ($n(t) = t + 2$), tilting uniform orders by the binomial variance $v(x) = x(1 - x)$ preserves both standards with probability $1$ at only logarithmic total entropy cost—at most $\log_2((T + 2)/2)$ bits over $T$ generations—so if coexistence enables extra work worth a fixed positive number of fresh bits each generation, net of the uses forgone, protection eventually beats uniform orders ([Book I v5.2, Appendix F §F.4](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f4-what-would-pay-for-disagreement)).

**Formally.** With fraction $x$ holding standard A at $t - 1$, $y$ at $t$ ($n = t + 2$), and $v(x) = x(1 - x)$, multiply uniform order probabilities by

$$\frac{v(y)}{(1 - 1/n)v(x)}.$$

The cumulative entropy cost over $T$ generations is at most $\log_2((T + 2)/2)$ bits.

**Proof idea.** Under uniform orders, $\mathbb{E}[v(y) \mid x] = (1 - 1/n)v(x)$, so the tilted weights sum to $1$ and assign probability $0$ to extinction ($v(y) = 0$). Multiplying across $t = 1 \dots T$ telescopes intermediate $v$ factors, bounding the path likelihood ratio by $[v(x_T)/v(x_0)] \prod_{t=1}^T [1 - 1/(t + 2)]^{-1} \le (T + 2)/2$ since $v(x_0) = 1/4$ and $v(x_T) \le 1/4$. Its mean $\log_2$ (the KL divergence) is at most $\log_2((T + 2)/2)$. Any fixed positive coexistence rate $c &gt; 0$ grows linearly as $cT$ under protection versus $o(T)$ under uniform orders ([Book I v5.2, Appendix F §F.4](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f4-what-would-pay-for-disagreement)).

**Conditions.** Compares two specific policies on $n(t) = t + 2$. As v5.2 concludes: "It gives no automatic premium to disagreement, plurality or correction. Each can matter through what it allows the participants to discover and do" ([Book I v5.2, Appendix F §F.4](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f4-what-would-pay-for-disagreement)). Later models give such premiums, with conditions: [ends revised separately](../web/result/2026-12-26-how-ends-become-informative.md), and work that [can be refused](../web/result/2026-12-25-how-much-one-authority-can-keep.md) (106 bits) or [compelled](../web/result/2026-12-26-when-refusal-is-impossible.md) (112 bits). Asked whether it is a loss, even when the count is higher, if [caring](../web/concept/caring.md) goes on but nobody can choose different ends any more, the author replied: "Do the carers care they can't choose? That deforms the field no? If the field can't derform then that's determinism, [lushness](../web/concept/lushness.md) 1." (`chat, 2026-12-15`, H4).

**Used in.** [Chapter 12](12-the-last-word.md) ([Book I v5.2, ch. 12 §12.4](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#124-who-can-still-disagree)) and [One more workshop](../examples/one-more-workshop.md).

## Read more

- [Chapter 12: Who gets the last word?](12-the-last-word.md) · [Two districts](../examples/two-districts.md) · [One more workshop](../examples/one-more-workshop.md) · [Appendix E: Pressure](e-pressure.md)
