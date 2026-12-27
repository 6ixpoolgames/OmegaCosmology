# What do opposite goals have in common?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-what-all-ends-share.html)

> Two people can want opposite things and still both gain from the same sign, if each is free to ignore it. No goal of a fixed kind loses by it. If one scale must credit every such sign by what it can be used for, and add up in stages, that scale is lushness in bits.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Needed by:** [Can plain comparisons fix the exchange rate?](2026-12-21-ranking-without-a-rate.md), [Can a rival count stay consistent?](2026-12-21-tests-of-the-count.md)
- **Supports:** [Lushness](../concept/lushness.md), [The observer principle](../claim/observer-principle.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

Two travellers reach a fork on different days. One wants to be at the festival. The other wants to be anywhere else. The same signpost helps both.

**One signpost, two opposite goals**

![Four bars show the chance that each traveller gets what they want. Without the signpost, both the traveller who wants the festival and the traveller who wants to avoid it succeed 1 time in 2. With the signpost, both succeed every time.](../../assets/figures/web-result-2026-12-21-what-all-ends-share-1.svg)

How often each gets what they want. One follows the sign, the other takes the other road.

- **What it is** A proof about all goals at once. A free sign that you may ignore never makes your best choice worse.
- **Why it matters** What one goal gains from a change of outcome, its opposite loses. The power to tell and respond does not cancel.
- **What you must accept** For lushness to follow, one scale must measure what is at stake for all goals, and add up in stages.

Where it matters in the argument: [measurement](../../path/4-measurement.md) and [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A working theorem of 21 December 2026 (Astra 6.3, an AI system) asks what is good for every end and its opposite. **No change of outcome is. An optional signal is: no fixed end loses, and some end gains. If one scale credits signals by their uses and adds up in stages, it is [lushness](../concept/lushness.md) in bits.**

### Outcomes cancel

Score every consequence from 0 to 1. Each score has an opposite, and what raises one lowers the other equally. So if every score weakly prefers one course, the two courses have identical chances.

### The power to respond does not cancel

Let $V(p)$ be the best expected score when the chances are $p$. A fair signal moves the chances from the average $m$ to $p$ or to $q$. Then

$$\tfrac12V(p)+\tfrac12V(q)-V(m)\ge0.$$

The old response is still there, so nothing is lost. If $p\ne q$, some end gains.

*Optional* must include all of this:

- The signal is free, comes before the choice, and can be ignored.
- Every old response stays, with the same consequences.
- Nobody else acts differently because of the signal.
- The user knows what the signal means and responds as well as possible.
- The end is a fixed score of what happens, averaged by chance. A wish not to know is excluded.

With two responses, an end and its opposite gain *exactly* the same amount (reviewer's observation). With three they may not. If the second traveller could stay at the fork, the sign would give them nothing.

### From use to lushness

Let the signal be about $X$. Add a later draw that depends on $X$ and has no other link to the signal. Every decision about the longer record then reduces to one about $X$, with the same gain. So the signal's uses are unchanged.

Now ask for one continuous scale $F$ of what is open in a record. Names and impossible cases change nothing. Certainty is zero, and a fair choice is one bit. Then two requirements:

1. **Stages.** The credit of a fair signal is $F$ before, less the average $F$ after.
2. **Equivalence of use.** A signal with the same uses gets the same credit.

Together they force

$$F(Kp)=F(p)+\sum_i p_iF(r_i),$$

where $r_i$ is the draw after case $i$, and $Kp$ the longer record. Only Shannon entropy fits.

A signal says "left" or "right". On the left, a fresh fair draw follows. The record grows from 1 bit to 1.5. The signal still earns 1.

| Rival | What it breaks |
|---|---|
| Collision score $1-\sum p_i^2$ | Use: the credit falls from 1/2 to 3/8 |
| The other Tsallis scores, and the Rényi family, credited in stages | Use |
| [A symmetric Rényi score for signals](2026-12-21-tests-of-the-count.md) | Stages |
| The effective number itself, not in bits | Use, with the same ranking |
| Credit by how far the signal moves the chances | Stages |

**A concrete form (reviewer's).** Take an end that may pay $c$ for a prize of 1 if history $i$ happens. A perfect reading is worth $b_c(p_i)$ to it, the smaller of $p_i(1-c)$ and $c(1-p_i)$. Then

$$H(p)=\sum_i\int_0^1\frac{b_c(p_i)}{c\ln2}\,dc.$$

So lushness in bits is a weighted sum of what such ends have at stake. The collision score weighs all the stakes equally. Equivalence of use picks the weights.

### If all ends agree

Suppose that one signal is at least as good as another for *every* decision about $X$. Then it removes at least as many bits, and strictly more if some decision is strictly better. The key step is [Blackwell's comparison of experiments](../outside/value-of-information.md) (from memory). The collision score passes too. The converse fails: more bits need not serve everyone better.

### Beside the other roads

[The observer principle](../claim/observer-principle.md) says that facts with no bearing on a question cannot raise what is left to learn. With the other conditions here, equivalence of use implies it and is stronger (reviewer's finding). It derives that $n$ equal cases count $\log_2 n$, which the observer road assumes. Without it, the collision score passes.

The unsettled step moves, but it stays a premise: that *one* scale can speak for all these uses. [A later result](2026-12-21-tests-of-the-count.md) needs only one *ranking*, with a plain consistency test in place of the scale. [Ranking without a rate](2026-12-21-ranking-without-a-rate.md) needs only strict verdicts, with no verdict on ties and no continuity.

Other roads use [slight ties](2026-12-21-common-present.md), [three histories](2026-12-21-three-histories.md), [many copies](2026-12-21-strict-order-from-one-bit.md) or [one local test](2026-12-21-one-local-test.md). The last needs no verdict on ties, and its companion proof needs no continuity.

### What it adds for the ethics

It proves a small part of [caring that caring can continue](../claim/caring-that-caring-can-continue.md): no fixed end has a reason to give up its *own* free power to respond. Caring about everyone's is still the commitment. Between rivals, a sign for one can harm the other.

It gives [value uncertainty](../concept/value-uncertainty-principle.md) a clear case: a free sign is welcome before you know which end will matter.

It does not show that a lusher world is better for every end. By the first section, nothing could. If you know the right switch, you need no sign. Make it random, and a sign becomes vital, but your best result does not improve. That more to tell apart is *better* remains the ethical claim.

**The author's words (compiler's reading).** On opposed ends: "People caring is a signal about their own part of the field. The field gets deformed either way." (11 November 2026; Claude export, 2026-10-10, U1878). On the count: "It doesn't differentiate between things we do or don't care about." (`chat, 2026-12-21`, K5). The theorem fits this: it speaks for all ends because it favours none.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound. Every proof was followed by hand. `verify.py`, run on a copy, matches `checks.txt`. Separate code tested the rivals and additions.

### Sources

By Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Relative-Betterments-r1/All_relative_betterments.md`](../../../research/Relative-Betterments-r1/All_relative_betterments.md): theorems and proofs.
- [`Relative-Betterments-r1/verify.py`](../../../research/Relative-Betterments-r1/verify.py): checks.
- [`Relative-Betterments-r1/checks.txt`](../../../research/Relative-Betterments-r1/checks.txt): recorded output.
