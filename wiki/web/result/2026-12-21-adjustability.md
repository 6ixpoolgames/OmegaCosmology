# How many settings must a chooser have?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-adjustability.html)

> Small verdicts can add up to a verdict on two whole plans. They do so exactly when a chain of better and better plans, all of them possible, leads from one to the other. Three simple switches can miss such a chain. One extra setting can repair it.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [When do verdicts on parts settle the whole?](2026-12-21-local-verdicts-and-the-whole.md)
- **Supports:** [Lushness](../concept/lushness.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

You can judge small changes. Two plans differ in a large way. If a chain of small improvements joins them, your small verdicts settle the large one. If not, they do not.

**One extra setting completes the chain**

![Three equally likely arms. Plan B: 0, 0 and 3 bits; lushness 6. Stepping stone, which needs an extra setting on arm 3: 2, 0 and 1.5 bits; lushness about 6.7. Plan A: 2, 2 and 0 bits; lushness about 7.6. Each step changes two arms.](../../assets/figures/web-result-2026-12-21-adjustability-1.svg)

Bits still open in three equally likely arms. B to A changes all three arms; each step here changes two.

- **What it is** The exact condition under which verdicts on parts force a verdict on the whole.
- **Why it matters** It shows how much control you need to build a large verdict from small ones.
- **What it leaves alone** Comparing the lushness of two plans directly needs no chain.

Where it matters in the argument: [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A working note (Astra 6.3, an AI system) sharpens [the result on linked arms](2026-12-21-local-verdicts-and-the-whole.md), which asks for room to adjust every arm. **Small verdicts force "Y beats X" exactly when a chain of accepted improvements leads from X to Y.**

### The exact condition

Fix one present, one end and the courses that are possible. Draw an arrow from X to Y if an accepted test says that Y improves a part of the future, while the chance to reach that part and everything outside it stay the same. Every arrow raises [lushness](../concept/lushness.md), so no chain of arrows returns to its start.

- **A chain from X to Y forces the verdict**, because "better" is transitive.
- **No chain, no forced verdict.** Add the opposite arrow, from Y to X. It closes no loop, so a consistent ranking exists that accepts every small test and puts X first.

On a finite menu, list the levels of lushness in order. The small tests settle every strict comparison exactly when each plan has a direct arrow to every plan on the next level up. Nothing lies between neighbouring levels, so no chain can go round.

The chain lists comparisons. It is not a route.

### Three switches

Each arm has one switch. Off gives 0 bits; on gives 2, 2 and 3 bits. The eight plans make 26 strict comparisons. Accept every verdict on one or two arms.

**These verdicts settle 25 of the 26.** The one that escapes is A over B, in the figure. A leads by a third of a bit, but all three arms change and no plan lies between.

A rival rule counts the possible histories: 10 for B and 9 for A. On this menu it agrees with every small test, yet it prefers B. These tests cannot rule it out. That is no reason to adopt it.

**One extra setting on arm 3 repairs this** if, and only if, it gives strictly between 1 and 2 bits ("only if" is the reviewer's). At 1.5 bits the rival fails a small test: the first step takes it from 10 to 8.

### One adjustable arm can be enough

Suppose that arm $a$ can be judged together with each of $k$ other arms that change. The arms' chances are fixed. The others need only their first and last settings, in every combination. Measure each arm by its chance times its bits. Let $S>0$ be the total lead and $d_i$ the change in arm $i$. A chain exists if:

1. **Range.** Arm $a$ can move over a span of at least $\max d_i-\min d_i$, which includes its own first and last settings.
2. **Resolution.** The largest gap $\gamma$ between its neighbouring settings obeys

$$S\ge k\gamma.$$

**Proof.** Change the other arms one at a time, and let arm $a$ make up the difference, so that each step gains $S/k$. If moves up and down both remain and neither fits, together they exceed the span, which range forbids. If only one kind remains, each fits. Now round each setting of $a$ down to an available one. A step loses less than $\gamma$, so its gain stays above zero, even when $S=k\gamma$. $\square$

If $k=1$, one direct test is enough. The conditions are sufficient, not necessary. In the figure $S=1/3$ and $k\gamma=1$, yet the chain exists.

### A shorter way: share out the gains

A clarification the same day shows that the missing setting need never exist. Look only at the gap between A and B. In shares of the whole, A gains 2/3 of a bit on arm 1 and 2/3 on arm 2, and loses 1 bit on arm 3. Split the loss into two halves:

- gain 2/3, lose 1/2: ahead by 1/6;
- gain 2/3, lose 1/2: ahead by 1/6.

Each part is a clear win, and every gain and loss is used once. This works for every strict lead. Let the gains be $g_i$, in total $G$, and the losses $l_j$, in total $D<G$. Give the pair $(i,j)$ the gain $g_il_j/D$ and the loss $l_jg_i/G$. Every pair then wins.

**What it asks.** You must accept that a gain outweighs a smaller loss wherever each one falls, and that sharing them out changes nothing. The note says openly that these premises "carry the substance of strict lushness priority". So it shows where the ethical choice lies. It does not remove the choice.

### What this changes for the thesis

**The direct claim is untouched.** "The course with more lushness is better" needs no chain.

**The derived claim has an exact price.** To get that ranking from small verdicts, you need the chain or another premise, such as the sharing above. One candidate (reviewer's) is that a verdict on two plans does not depend on what else is on the menu. Then a setting that you lack can still serve as a stepping stone, if you accept the small tests there too. A critic can refuse either part.

**For a chooser with few controls**, the question is "Is there a chain between these two plans?" One finely adjustable arm and plain switches elsewhere can do. A dial that moves all arms at once may not: [on one such dial](https://omegacosmology.fyi/web/result/2026-12-21-common-present.html#a-chooser-with-few-controls), no chain of small turns crosses the peak.

[The result on three histories](2026-12-21-three-histories.md) always has a chain, because it allows every set of chances. On a restricted menu it may need an extra premise too.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. The reviewer followed each proof by hand. `verify.py`, run on a copy, matches `checks.txt`. Separate code agrees on the 26 comparisons, 4,000 random menus and 31,721 chains. The section on sharing came later. It was checked by hand and on 5,000 random cases.

### Sources

By Astra 6.3, an AI system. The section on one adjustable arm was "developed with Sol", also an AI system. These are not the author's words.

- [`Physical-Adjustability-r1/Adjustability.md`](../../../research/Physical-Adjustability-r1/Adjustability.md): the proofs.
- [`Physical-Adjustability-r1/Geometry.md`](../../../research/Physical-Adjustability-r1/Geometry.md): the clarification on sharing out gains and losses.
- [`Physical-Adjustability-r1/verify.py`](../../../research/Physical-Adjustability-r1/verify.py) and [`Physical-Adjustability-r1/checks.txt`](../../../research/Physical-Adjustability-r1/checks.txt): the checks.
