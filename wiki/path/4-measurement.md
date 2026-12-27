# 4. Measurement: how many futures?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/path/4-measurement.html)

> More outcomes do not always mean more open futures. This page shows how to count what an option leaves open, and why we use this count and not another.

**[Lushness](../web/concept/lushness.md) measures how much can follow: it is the effective number of different histories that an option leaves open.**

Compiler's tag:  Derived under stated assumptions

*Book I v5.2, chapter 6 and [§0.3](https://omegacosmology.fyi/book-one-v52/00-overview.html#03-a-first-measurement), with Appendices A and B · rung [5](https://omegacosmology.fyi/path/index.html#rung-5) of [the ladder](index.md). Book I v5.2 is a draft by Astra 6.3, an AI system; the author's words appear only where quoted and dated.*

**Seventeen outcomes can count for less than sixteen**

![Two bars; the full width of each is all mornings. The punctual train has sixteen equal slices, and its effective number is 16. The late train has one slice, cancelled, that fills half the bar, and sixteen thin slices in the other half. Its effective number is 8.](../assets/figures/path-4-measurement-1.svg)

The full width of a bar is every morning; each slice is one outcome, as wide as its chance. The dots show how many equally likely outcomes would give the same spread.

## Why it matters

"Keep more futures open" is only a slogan until we can count them, and a poor
count misleads. A technician takes the morning train to run an experiment. One
service is always on time. The other is late half the time, and then the
experiment is cancelled. A list of outcomes calls the late train richer, because
it adds one: "cancelled". With a good count, two people who want different things
can compare the same two options and get the same number.

## The argument

Stay with the trains. The experiment has sixteen equally likely results.

1. **Chances must count.** The punctual train gives sixteen histories. The late
   one gives seventeen, but one of them, "cancelled", takes half of all mornings.
2. **Find the equal match.** How many equally likely histories would give the same
   spread? That is the *effective number*. The punctual train has sixteen. The
   late one has far fewer: eight, by the count that we choose below.
3. **A copy of the same record adds nothing.** Print the record a thousand times. Every sheet gives
   the same answer, so the number must stay the same.
4. **Many counts pass these tests, one for each *order*.** Two are the
   examples here. The *collision count* (order two) asks how often two random
   mornings match. The other count (order one) averages how surprising each
   morning is. They can put two options in opposite orders, so we need another
   test. Other orders have other jobs, such as the cost of transport or the
   capacity of a record
   ([which order measures lushness?](../web/result/2026-12-26-which-order-measures-lushness.md)).
5. **An irrelevant fact must not make a question bigger.** A machine runs on half
   of all days, and then it makes one of two products. Which one? One inspector
   knows only if the machine runs. Another also sees the colour of a ticket on
   the idle days. The colour says nothing about the product. Yet by the collision
   count, the second inspector has more left to learn. By average surprise, both
   have the same.
6. **So use average surprise.** Apply it to everything that can follow from an
   option. The effective number of histories is its **[lushness](../web/concept/lushness.md)**.

Here the punctual train opens more, because the experiment always runs. Punctual
is not always better: a train that is late one morning in seventeen gives
seventeen equal histories, and beats it. A full count also includes what the
technician does on a cancelled day.

## Best result

**Plain verdicts are enough.** Use no score, only verdicts: this reading is better than
that one. A verdict must still hold before you know if its question will come up. Reader
and record must be able to change places, also between two questions:
[a relation has no preferred side](../web/result/2026-12-21-no-preferred-observer.md), if a
detail that only the source has adds nothing to a reading. With a few plain rules like these,
[only one rate of exchange between questions is left, and it is lushness](../web/result/2026-12-21-ranking-without-a-rate.md).

**One small test settles the whole order.** Two records can tend to agree, or tend to
differ. Suppose that this alone never makes one better for the whole and the other worse.
Suppose also that only the chances count, and that a fair choice beats a certain outcome. With a few
technical conditions, [every strict lead in lushness then ranks higher](../web/result/2026-12-21-one-local-test.md).
The test itself names no winner.

Book I takes the road of step 5. [Accept that rule, and the same count follows](../web/result/2026-12-14-observer-and-grouping.md),
if what is left to learn is measured by how much the answer adds to the record.
[Yet another proof](../web/result/2026-12-21-what-all-ends-share.md) starts from what a signal is
worth to every goal, also to opposite ones.

## An objection, answered

**The count gives no extra points for the things we care about. A harvest that we love and
a pile of leaves count by the same rule.**

**Answer.** That is why it can be the count. A measure that took sides could not judge
between people who want different things. And nothing is missed. The author: "The count
doesn't miss what we care about. That's literally why it's the count. It doesn't
differentiate between things we do or don't care about." (21 December 2026; `chat, 2026-12-21`, K5).

What we care about makes a difference, and every difference is in the count. A harvest
counts through the people it feeds, the seed it gives and the work it starts. Suppose
that two options really lead to equally much. Then the count does not invent a winner, and
[the thesis](7-thesis-and-refutation.md) gives no verdict.

## Go further

- [Why this count and not another?](https://omegacosmology.fyi/web/concept/lushness.html#why-this-count-and-not-another)
- [What does the count forget?](https://omegacosmology.fyi/web/concept/lushness.html#what-does-the-count-forget)
- [Does a larger count mean more value?](https://omegacosmology.fyi/web/concept/lushness.html#does-a-larger-count-mean-more-value)
- [Does the growth of a record show what is left to learn?](https://omegacosmology.fyi/web/claim/observer-principle.html#does-the-growth-of-a-record-show-what-is-left-to-learn)
- [Does a random choice open the most futures?](../web/result/2026-12-20-saturation-and-discovery.md)
- When are two histories different? [Distinction](../web/concept/distinction.md)

All results for this movement: [the ledger](https://omegacosmology.fyi/path/evidence.html#movement-4-measurement).
Full chapters: [chapter 6](../argument-v52/06-lushness.md), [appendix B](../argument-v52/b-counting.md).

## In the author's words

> "It's the shape and volume of the world tree of possibility." (10 November 2026; Claude export, 2026-10-10, U1749)
>
> "The smallest projection capable of reflecting changes in valuation hence as a comparative tool. It isn't value itself" (10 November 2026; Claude export, 2026-10-10, U1724)

## Where to go next

- Previous: [3. Access](3-access.md). Next: [5. Time](5-time.md), how to compare across every horizon.
- Back to [the ladder](index.md).
- In the book: [Book I v5.2, Overview §0.3](https://omegacosmology.fyi/book-one-v52/00-overview.html#03-a-first-measurement), [Book I v5.2, ch. 6 §6.3](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#63-what-the-observer-has-left-to-learn) and [Book I v5.2, Appendix B §B.2](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b2-an-observer-condition). The harvest example is from an earlier draft (v5.1), [Book I v5.1, ch. 8 §8.5](https://omegacosmology.fyi/book-one-v51/08-what-the-observer-still-has-to-learn.html#85-what-the-count-forgets).
