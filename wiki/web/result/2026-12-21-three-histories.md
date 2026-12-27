# How small can the ethical comparison be?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-three-histories.html)

> If you accept lushness as the guide whenever a change touches at most three possible histories, you must accept it for every finite comparison. Any strict lead in lushness breaks into small steps of that kind. Two histories at a time are not enough.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Needed by:** [When do verdicts on parts settle the whole?](2026-12-21-local-verdicts-and-the-whole.md)
- **Supports:** [Lushness](../concept/lushness.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

Two plans can differ in thousands of possible futures. Must we judge them all at once? No. It is enough to know how to judge a change to three.

**Two small steps, three histories each**

![Three rows of four chances, in percent. Start: 63, 17, 17, 3, with 1.4409 bits. After step one: 63.5, 16, 17, 3.5, with 1.4424 bits; the third history did not change. After step two: 64, 16, 16, 4, with 1.4439 bits; the second history did not change. The changed chances are shaded.](../../assets/figures/web-result-2026-12-21-three-histories-1.svg)

Four histories and their chances, rounded. Each step changes three of them, and each step raises lushness. No chain of improving steps with only two at a time makes this change.

- **What it is** A proof that large comparisons are chains of small ones. Each link changes at most three histories.
- **Why it matters** To refuse the ranking by lushness, a critic must refuse it on some change to three histories.
- **What you must accept** That lushness is right for three histories, whichever three they are and whatever they contain.

Where it matters in the argument: [measurement](../../path/4-measurement.md) and [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A working theorem of 21 December 2026 (Astra 6.3, an AI system) breaks every strict comparison of [lushness](../concept/lushness.md) into small ones. **If one finite set of chances has strictly more entropy than another, a finite chain leads from the second to the first. Each step changes at most three histories, keeps their total chance, and raises entropy.**

### The premise

The ranking is strict and transitive. Take a change that affects at most three histories, keeps their total chance $m>0$, and leaves everything else as it was. If the chances inside the group become strictly more lush, the change is better.

This small test contains:

- **Entropy on three.** The logarithm is assumed here, not derived.
- **No names.** Contents make no difference.
- **Any three.** The group can come from different branches. Nobody need ever face a choice among just those three.
- **Nothing outside counts.** Neither the untouched histories nor the size of $m$ changes the verdict.

What the theorem removes is size. It also needs no smoothness, no verdict on ties and no moral scale.

### The proof

1. **Near one point.** Pick two histories with unequal chances as anchors. Move the other chances to their goals, one at a time. After each move, adjust the anchors so that entropy rises by an equal share.
2. **Across the whole space.** Give both ends the same most likely history, by a near-swap that costs a little entropy. Then join them by a path on which entropy always rises. Cut the path into pieces short enough for step 1.
3. **At the edges.** Zero chances enter and leave by small steps of the same kind. An even spread is reached from a slightly uneven one.

### Why two are not enough

This is about two complete histories, not two branches with futures of their own: [linked pairs of branches can be enough](2026-12-21-local-verdicts-and-the-whole.md). With two histories, "more lush" only means "more even". The score $-\sum p_i^2$ (the collision count) agrees. It approves every improving change to two histories, yet it prefers the first row of the figure to the last. On four histories it fails [the test of two ties](2026-12-21-one-local-test.md).

With three, a real trade appears, and the ethical judgement sits there. Take chances $x>y>z$. Move $a$ from the middle to the largest, and $b$ from the middle to the smallest. For small moves, lushness approves when

$$b\log_2(y/z)>a\log_2(x/y).$$

### Why any three

Suppose that we use the test only inside the branches of one tree. Then this rival passes, where $p_i$ is the chance of branch $i$ and $H_i$ the entropy after it:

$$H(p)+\frac{\sum_i p_i^2H_i}{\sum_j p_j^2}.$$

It respects every improvement inside a branch. Yet with branches of 0.8 and 0.2, it prefers 1 bit on the likely branch to 5 bits on the other. Lushness prefers the 5 bits, 1.0 to 0.8. Groups that cross the branches rule this rival out.

### Combined with the proof from small shifts

*This section is the reviewer's, not Astra's.*

[The proof from small shifts](2026-12-21-common-present.md) derives the logarithm, but it treats a whole world like a device on a test bench. This theorem does not, but it assumes the logarithm. Combined, they avoid both.

**Combined theorem.** Assume:

1. **Small steps.** On records of four histories, a small shift of chance has an effect that is linear to first order.
2. **Three at a time.** One rule judges every change to three histories. It reads only their relative chances: no names, nothing outside.
3. **Evening.** Moving a little chance from a likelier history to a less likely one is good.
4. **One tie.** For one pair of independent, uneven two-way devices, a slight tie between them has no first-order effect.
5. **Verdicts.** The ranking is transitive. On three histories, the end of a steadily improving path beats its start, also where a chance reaches zero.

Then strictly more lushness always ranks higher, on every finite record.

**Proof.** Write $a_{ij}$ for the effect of a shift from $i$ to $j$. By premise 2, $a_{12}/a_{23}=G(r,s)$, where $r,s$ are the two odds. Shifts add, so four histories with odds $r,s,t$ give

$$G(rs,t)=\bigl(1+G(r,s)\bigr)\,G(s,t).$$

With premise 3, the only solutions are

$$a_{ij}\propto\log\frac{p_i}{p_j}\quad\text{or}\quad\frac{p_i^\beta-p_j^\beta}{\beta},\ \beta\ne0.$$

These are lushness and its Rényi rivals. On two devices with chances $p,q$, the tie has an effect proportional to $(p_1^\beta-p_2^\beta)(q_1^\beta-q_2^\beta)$, which is zero only for the logarithm. So premise 4 leaves lushness alone. Premise 5 turns this into verdicts on three histories, and Astra's theorem does the rest.

Against the proof from small shifts, one tie replaces ties at every setting. The unrelated background and the test bench for the whole world go. The price is premise 2, and evening at all odds. **Names and ties remain the two places to refuse, and "nothing outside counts" is a third.**

### Limits

- **A verdict is not a route.** The steps are comparisons. A real chooser may be unable to take them. If every step must be an available plan, [a chain may be missing](2026-12-21-adjustability.md). In the figure, the middle row breaks a limit that the two ends obey.
- **Small steps alone do not settle names.** While entropy stays below one bit, no continuous path makes a different history the most likely one. A rule can then favour one name and still pass every small test (reviewer's example). The near-swap in step 2 is needed.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: the theorem is sound. The reviewer followed every step by hand. `verify.py`, run on a copy, matches `checks.txt`. Separate code built and checked 300 chains on three to eight histories, including zero chances. A second reader (also Claude) followed the combined proof step by step and found it valid.

### Sources

Working theorem by Astra 6.3, an AI system, "developed with Sol", also an AI system. These are not the author's words.

- [`Futures-Within-Futures-r1/Three_outcomes.md`](../../../research/Futures-Within-Futures-r1/Three_outcomes.md): premise, proof, both rivals and the worked chain.
- [`Futures-Within-Futures-r1/verify.py`](../../../research/Futures-Within-Futures-r1/verify.py): numerical checks.
- [`Futures-Within-Futures-r1/checks.txt`](../../../research/Futures-Within-Futures-r1/checks.txt): recorded output.
