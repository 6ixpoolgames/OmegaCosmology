# Can one local test settle the whole order?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-one-local-test.html)

> Take two nearly fair yes-or-no records with fixed odds. Tie them weakly, toward agreement or toward disagreement. Suppose that two such ties can never split the verdict, one a gain and the other a loss. Then, with a smooth ranking, every strict lead in lushness ranks higher. One judgement sets the direction: a fair choice beats certainty.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Does a relation have a preferred side?](2026-12-21-no-preferred-observer.md), [What does it cost to move a chance?](2026-12-21-common-present.md)
- **Supports:** [Lushness](../concept/lushness.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

Two records can be linked in two ways: they tend to agree, or they tend to differ. Can the kind of link alone turn a gain for the whole into a loss? If it cannot, the whole order by lushness follows.

**Two ties of equal strength, one verdict**

![Three two-by-two tables of chances for two yes-or-no records, each 55 to 45. Left, tied toward difference: 0.300, 0.250, 0.250, 0.200. Middle, independent: 0.3025, 0.2475, 0.2475, 0.2025. Right, tied toward agreement: 0.3050, 0.2450, 0.2450, 0.2050. Both ties share the same information. Lushness falls by the same amount on both sides. The collision count rises on the left and falls on the right.](../../assets/figures/web-result-2026-12-21-one-local-test-1.svg)

Each record says yes with chance 0.55. Both ties share the same information, 73.6 millionths of a bit. Lushness gives the same verdict on both sides. The collision count, a rival, calls one tie a gain and the other a loss. The test forbids that split.

- **What it is** A proof that one small test, about two nearly fair records, fixes every strict comparison of finite futures.
- **Why it matters** The test names no winner. It only says that the kind of link cannot by itself split the verdict. Lushness is then the only smooth ranking left.
- **What you must accept** That test, a ranking that reads only the chances of the histories, and that a fair choice beats certainty.

Where it matters in the argument: [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A working theorem of 21 December 2026 (Astra 6.3, an AI system, "developed with Sol") asks how little a local judgement must say. **Suppose that a weak tie toward agreement and an equally informative tie toward difference can never get opposite strict verdicts. With a smooth ranking, every strict lead in [lushness](../concept/lushness.md) then ranks higher.** A companion proof drops the smooth ranking.

### The test

Take four complete histories. Hold their total chance and everything else fixed. Inside the four, write

$$P(t)=\begin{pmatrix}a^2+t & ab-t\\ ab-t & b^2+t\end{pmatrix}$$

Here $a+b=1$. Each record keeps the odds $a:b$. At $t=0$ they are independent. Positive $t$ ties them toward agreement, negative $t$ toward difference. The shared information $I(t)$ has slope

$$I'(t)=\log_2\frac{(a^2+t)(b^2+t)}{(ab-t)^2},$$

and the numerator less the denominator is exactly $t$. So each side reaches every small amount of shared information exactly once.

**The test.** For $a$ near one half, and for weak enough ties, one side cannot be strictly better for the whole while the other is strictly worse. Both may gain, both may lose, or the verdict may stay open. The test applies to any four histories, whichever they are.

### The other premises

1. **Chances only.** The ranking reads the chances of the histories. Names and impossible histories make no difference.
2. **Common background.** Adding the same independent record to both sides keeps a strict verdict. This applies to records on paper too, not only to ones that a policy can make.
3. **Smooth ranking.** On each finite set of histories, a continuous score represents the ranking. Away from the even spread, it has a nonzero slope that changes smoothly.
4. **Direction.** A fair yes-or-no choice beats certainty.

**Theorem.** Under these premises and the test, $H(q)>H(p)$ implies $q\succ p$, for all finite laws. Reverse premise 4, and the whole order reverses.

### The proof in four steps

1. **No slope at independence.** If the score had a slope along the tie, a small tie on one side would gain and on the other would lose. The test forbids this.
2. **The logarithm appears.** Add a background whose chances form a ladder of equal ratios. Then four cells with chances in the ratio $1:r:r:r^2$ form an independent table. Step 1 makes the score's slope a straight-line function of the log chance.
3. **The background goes.** The score's slope on the original law must point the same way as the slope of entropy. Otherwise premise 2 fails for a small step.
4. **From slopes to verdicts.** A path joins any two laws, along which entropy rises at a constant rate. Premise 4 fixes the sign. Edge cases follow by continuity.

### A rival that fails only the test

The collision count, $-\log_2\sum_i p_i^2$, meets premises 1 to 4. On the table above, its change is exactly $2t(a-b)^2+4t^2$. So for any bias, however slight, it splits the verdict, as in the figure. Every Rényi count except Shannon's splits it too (reviewer's check). So the test is a requirement on the ranking of whole histories. Other orders keep other jobs, such as cost, production and capacity ([which order measures lushness](2026-12-26-which-order-measures-lushness.md)).

The two ties are not the same in use. Read the row, then bet on the column. Only the tie toward difference makes a bet on the first column better than a sure 0.555 on some row. Only the tie toward agreement does this for the second column, against a sure 0.455. So the test is an ethical premise, not a fact about information.

### With no score at all

The companion proof uses only a strict, transitive ranking. It strengthens the test: on four nearly equal cells, every move toward independence has one common strict direction. With a large ladder background, any small entropy-raising change is then a finite chain of such moves. So on a fixed number of positive histories, the order is lushness or its reverse. Two premises finish the proof. A fair choice beats certainty. A strict verdict survives a tiny chance of new outcomes on either side. Without the second premise, a score that adds a bonus for every possible outcome passes all the other tests. No verdict on ties is needed.

### What is new

- [Verdicts on parts](2026-12-21-local-verdicts-and-the-whole.md) assumes lushness inside each linked pair and carries it across. It does not derive the count. This note derives it, from a test that never names a winner.
- [Moving a small chance](2026-12-21-common-present.md) asks that opposite ties rank alike to first order. Here the verdict on opposite ties need only not split, and only near even odds. A smooth score and continuity replace the premise about paths.
- [Three histories at a time](2026-12-21-three-histories.md) assumes the logarithm on three histories. Here it is derived.
- [A later note](2026-12-22-one-shared-test.md) uses the same rare coin toss on both sides. It needs a complete and continuous ranking, but no smooth one.

### What a critic can refuse

- **The test.** Someone who holds that common outcomes should reinforce one another, apart from all effects, refuses here. The note calls this "a sharper question than whether the field ought to maximise lushness."
- **Chances only.** A rule that reads causal structure beyond the chances of the histories needs its own argument.
- **Paper records.** Premise 2 and the test cover descriptions that no policy can make. No policy gains a control from this.

Exact ties get no verdict here.

### Independent review (22 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound under its premises. The reviewer followed both proofs by hand. `verify.py`, read first and run on a copy, matches `checks.txt`. Separate code confirmed the slope formula, the matched tie, the bet chances and the collision change. A linear program confirmed the chain claim of the companion proof on samples, including that the background must be large enough. No counterexample was found.

### Sources

Working theorem by Astra 6.3, an AI system, "developed with Sol", also an AI system. These are not the author's words.

- [`Local-to-Whole-r1/Local_to_whole.md`](../../../research/Local-to-Whole-r1/Local_to_whole.md): the test, the theorem, the proof and the collision rival.
- [`Local-to-Whole-r1/Ordinal.md`](../../../research/Local-to-Whole-r1/Ordinal.md): the proof with no score.
- [`Local-to-Whole-r1/Readings.md`](../../../research/Local-to-Whole-r1/Readings.md): what readers of single questions can recover.
- [`Local-to-Whole-r1/verify.py`](../../../research/Local-to-Whole-r1/verify.py) and [`Local-to-Whole-r1/checks.txt`](../../../research/Local-to-Whole-r1/checks.txt): checks and recorded output.
