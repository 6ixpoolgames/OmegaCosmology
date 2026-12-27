# The observer principle

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/claim/observer-principle.html)

> A proposed premise: if an observer already knows when a question is live, learning more without gaining any information about its answer cannot raise the breadth still needed to resolve it; under stated assumptions, accepting it fixes the Shannon grouping rule.

*Entry (generated):* **claim** · status **open** · standing **proposed** · updated 2026-12-26

- **Depends on:** [Lushness](../concept/lushness.md)
- **Needed by:** [Does the present surface choose the order of the count?](../result/2026-12-26-the-present-surface-and-the-count.md), [Which order should measure lushness?](../result/2026-12-26-which-order-measures-lushness.md)
- **Supported by:** [Can observer relativity explain the grouping rule?](../result/2026-12-14-observer-and-grouping.md), [Can plain comparisons fix the exchange rate?](../result/2026-12-21-ranking-without-a-rate.md), [What do opposite goals have in common?](../result/2026-12-21-what-all-ends-share.md)

**In brief (paraphrase).** A machine is off or about to make one fresh fair draw, and every observer knows which. Further facts that say nothing about the draw, such as an independent ticket, should not raise the breadth still missing for the question "what does the machine produce?" The principle ties two meanings of breadth together: the gap between the sizes of two records, and the uncertainty left about one question.

**Whose work this is.** Research note 12 by Astra 6.3 (an AI system). Not the author's position. Whether it is accepted is open. Book I v5.2, which Astra 6.3 also wrote, now derives its measure from it: the principle is in `manuscript (06_Lushness)` §6.3, the argument in §6.4, and the proof in Appendix B (`manuscript (14_Counting)` §B.2 to §B.4).

### The principle

> If an observer already knows when the question is live, learning more without gaining any further information about its answer cannot increase the breadth still required to resolve it.

The book's wording: "Once a record tells us when a question is live, adding details that leave its fresh uniform answer just as uncertain cannot increase what remains to be learned about the answer." (`manuscript (06_Lushness)` §6.3)

"Observer" here means the information in a record. It involves no consciousness, no intervention and no change of physical present. **Interpretation (compiler):** this is not the [frame](../concept/frame.md), which fixes a present hypersurface, nor a [valuer](../concept/valuer.md). The principle is one-sided and covers questions about the answer only.

### What follows if it is accepted

With a breadth $F$ that is continuous, unchanged by renaming and by adding impossible cases, and calibrated so that $n$ equally likely histories give $\log_2 n$:

- An independent uniform draw adds exactly its own $\log_2 m$.
- A gated draw adds $p\log_2 m$ for a gate that is on with chance $p$.
- The full grouping rule follows: $F(X,Y)=F(X)+\sum_ip_iF(Y\mid X=i)$, so the Shannon count on finite records.

The [worked case](../result/2026-12-14-observer-and-grouping.md) has three observers with the same answer probabilities. The rival inverse collision count gives increments 0.415, 0.585 and 0.415, so it raises its increment when a finer record is given. It breaks the principle.

### Limits

From the note's own scope. The principle is only a candidate:

- The step from "increment of whole-record breadth" to "what remains unresolved about this question" is the substantive one. The note does not prove it.
- Requiring agreement only under invertible redescription would keep the collision count.
- It does not say that breadth exhausts value, or that causal structure may be dropped.
- It is separate from the [placement tie](placement-tie.md) and the [one-draw test](one-draw-test.md). The notes derive neither from it.
- The principle needs the calibration $\log_2 n$ to exclude rivals. Without it, the collision score $1-\sum p_i^2$ passes (reviewer, 21 Dec 2026).
- A separate question asks which end of a relation is the observer. [No preferred side](../result/2026-12-21-no-preferred-observer.md) answers it: neither, under its premise.
- The 26 Dec 2026 road from equal credit for commuting spacelike events shares the additivity step of this principle, so the two are not independent evidence for that step ([result](../result/2026-12-26-the-present-surface-and-the-count.md)).

**Note, 14 Dec 2026 (compiler).** Part V of research note 20 by Astra 6.3 (an AI system) takes the principle's setting into the quantum case ([result](../result/2026-12-14-when-branches-meet.md)). For a classical question $X$ and quantum registers $A,B$ it defines the unresolved amount $U(X|A)=H(X)-\chi(X:A)$ and shows $U(X|A)-U(X|AB)=I(X:B|A)\ge0$ by strong subadditivity, so adding information never raises it. Since $U$ is defined through the Holevo quantity, that is the monotone direction built into the definition. It does not prove the claim's bridge between the two senses of breadth, which stays open. The same part's parity example, two independent fair bits whose parity is the question, shows the comparison needs no entanglement. Part I of the note ([result](../result/2026-12-14-quantum-resolution-and-carried-bits.md)) derives the Holevo quantity from a refinement premise that extends the one used for the classical grouping rule.

### Waiting on the author

1. Accept or reject the bridge between the two senses of breadth. If accepted, the grouping rule follows; if rejected, this road no longer excludes a concentration measure. [Other roads](https://omegacosmology.fyi/web/concept/lushness.html#why-this-count-and-not-another) still do, each by its own premise. No statement by the author on this is on file.

### History

| When | How the claim stood | Source |
|---|---|---|
| 14 Dec 2026 | Posed by research note 12 as the premise that derives the grouping weights; derivation conditional on the stated calibration and regularity | [observer and grouping](../result/2026-12-14-observer-and-grouping.md) |
| 15 Dec 2026 | Book I v5.2 states the principle, says that the reading behind it "is a premise", and gives the full proof in Appendix B | `manuscript (06_Lushness)` §6.3, §6.4 |
| 21 Dec 2026 | Further roads reach the same count without the bridge: one from a change of roles between reader and record, one from a single local test | [ranking without a rate](../result/2026-12-21-ranking-without-a-rate.md); [one local test](../result/2026-12-21-one-local-test.md) |
| 26 Dec 2026 | A second road to the same count: equal credit for each of two commuting spacelike events, in either bookkeeping order. It uses the same additivity step; the requirement is a condition on bookkeeping, not on signalling | [the present surface and the count](../result/2026-12-26-the-present-surface-and-the-count.md) |

### Questions

#### Does the growth of a record show what is left to learn?

This is the step that the whole derivation rests on, and it is not proved. The book says so: "The decision to measure a residual question by the increase in the breadth of a record is a premise." (`manuscript (06_Lushness)` §6.4). Add the answer to an observer's record, and the count of the record grows. The principle reads that growth as the amount the observer still had to learn.

The best reason to accept it is that an observer with the shorter record loses nothing. They can toss a coin of their own in place of the missing facts, and then copy any guess that the longer record allows (§6.3). So the extra facts give no help with the answer, and they should not raise what is left to learn. The collision count says that they sometimes do.

A critic can still refuse, and the book grants it: without this reading, "the collision advocate is free to keep the entire right-hand column" (§6.3). The collision count measures how concentrated a record is, and it does that job correctly. It is order two of a family of counts, and other orders suit other jobs, such as a cost of transport or the capacity of a record ([which order measures lushness](../result/2026-12-26-which-order-measures-lushness.md)). Someone who only wants that measure never agreed to read its growth as a question left open.

**What is unsettled.** Whether to accept the step. The author has not said. The count itself no longer depends on it, because several roads reach the same count without it (compiler). [Research note 52](../result/2026-12-15-replacement-and-reserve.md) is one: in large batches, the count is the number of fair yes-or-no choices that a supply can deliver. The book has this result too (`manuscript (07_Replacement)` §7.3), but does not use it as a road to the count. It brings a condition of its own, many independent copies side by side. Since 21 December 2026 there is also [a road that needs no copies](../result/2026-12-21-common-present.md); it asks instead that a slight tie between two unrelated records earns nothing extra of its own. A third road [starts from what a signal can be used for](../result/2026-12-21-what-all-ends-share.md). It implies this principle and derives the count of equal cases, which this road assumes. It has a premise of its own: one scale speaks for all uses. [A consistency test](../result/2026-12-21-tests-of-the-count.md) replaces that scale with one ranking. [Ranking without a rate](../result/2026-12-21-ranking-without-a-rate.md) derives the grouping rule from a change of roles between reader and record, not from the bridge. [One local test](../result/2026-12-21-one-local-test.md) derives the count from one verdict about two nearly fair records. Whoever rejects the step still meets [one shared test](../result/2026-12-22-one-shared-test.md), which does not use it.

### Sources

Research note 12 and Book I v5.2, both by Astra 6.3 (an AI system). These are not the author's words.

- `manuscript (06_Lushness)` §6.3, §6.4; `manuscript (14_Counting)` §B.1 to §B.4 (Book I v5.2, LLM-written draft) — the book's statement, its premise and its proof.
- [`Observer-Relativity-r1/Observer_relativity.md`](../../../research/Observer-Relativity-r1/Observer_relativity.md) — the principle, its derivation and its limits.
- [`Observer-Relativity-r1/checks.txt`](../../../research/Observer-Relativity-r1/checks.txt) — the three-observer numbers and the exact-check counts.
