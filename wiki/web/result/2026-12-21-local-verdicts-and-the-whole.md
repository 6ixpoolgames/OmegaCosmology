# When do verdicts on parts settle the whole?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-local-verdicts-and-the-whole.html)

> Suppose the future splits into several arms, and you can judge two arms at a time. If the pairs link up all the arms, and small trades between linked arms are possible, those verdicts settle every strict comparison of the whole. If one link is missing, they do not.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [How small can the ethical comparison be?](2026-12-21-three-histories.md)
- **Needed by:** [How many settings must a chooser have?](2026-12-21-adjustability.md)
- **Supports:** [Lushness](../concept/lushness.md), [The whole field](../concept/whole-field.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

One branch of the future loses, and another gains more. Is the whole better? You may never compare those two directly. A branch that you can compare with each of them is enough.

**The middle arm carries the trade**

![Three equally likely arms. Start: 6, 3 and 3 bits; lushness 48. After trading between arms 1 and 2: 3, 7.5 and 3 bits; lushness about 68. After trading between arms 2 and 3: 3, 3 and 9 bits; lushness 96.](../../assets/figures/web-result-2026-12-21-local-verdicts-and-the-whole-1.svg)

Three equally likely arms. A bar shows the bits still open in that arm. Each step changes two arms (solid) and makes that pair more lush.

- **What it is** A proof that verdicts on linked pairs of arms fix the verdict on the whole.
- **Why it matters** You need not judge the whole at once. But nobody can keep a private exchange rate between arms once a link joins them.
- **What you must accept** That lushness is the right guide for two arms, with the others held fixed.

Where it matters in the argument: [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** The overlap note (Astra 6.3, an AI system, "developed with Sol") cuts the future into $n$ arms. Two arms are *linked* if they can be judged together, as one conditional future, while the others stay fixed. **If the links join all the arms, and small trades along them are possible, then a strict gain in the [lushness](../concept/lushness.md) of the whole is always a strict improvement.**

### The premises

1. **The pair rule.** If the future inside two linked arms becomes strictly more lush, and their total chance and every other arm stay the same, the whole is better. This premise carries the ethical weight.
2. **Links.** The links connect all the arms. These comparisons must be real subdecisions. The note says: "Being able to write a union of events on paper does not make it an available subdecision."
3. **Room.** Every arm has a positive chance. Around the straight path between the two settings, each arm's chance and later entropy can be adjusted a little, independently, apart from the chances adding to 1. This is enough, and [more than is needed](2026-12-21-adjustability.md).
4. **Transitivity.** If X beats Y and Y beats Z, X beats Z.

No verdict on ties is needed.

### The proof

Let arm $i$ have chance $p_i$ and later entropy $H_i$. Put

$$z_i=-p_i\log_2 p_i+p_iH_i.$$

The log lushness of the whole is the sum of the $z_i$. For a linked pair with fixed total chance, the pair becomes more lush exactly when $z_i+z_j$ rises.

1. Let the total gain be $S>0$. Choose $n-1$ links that join all arms without a loop.
2. Give each link an equal share of the gain, $S/(n-1)$.
3. What remains adds up to zero. So transfers along the links can supply it, starting from the outer arms. Do the same for the chances.
4. Each link now has one move, and that move is a strict gain for its pair.
5. If a move is too large, divide all moves by a large whole number and repeat the list. The path then stays where there is room.

Every step is better by the pair rule. Transitivity gives the verdict on the whole.

### If a link is missing

Then the rule fails. In the figure, remove the link between arms 1 and 2. Let a rival count arm 1 three times. It agrees with lushness on every change inside arm 1 and on every trade between arms 2 and 3. Yet it rejects the full change, in which lushness doubles: its score is $3\times6+3+3=24$ before and $3\times3+3+9=21$ after.

Judging only inside each branch of a tree has this gap. It sets no exchange rate across the first fork.

### Does this conflict with "two are not enough"?

[Another result](2026-12-21-three-histories.md) says that judging two histories at a time does not fix the order. Both are true, because an arm is not a history.

- **Two histories** have one thing to adjust: how evenly they share their chance. "More lush" only means "more even". A rival such as the collision count, $-\sum p_i^2$, passes every such test.
- **Two arms** can hold many histories. Suppose that a pair holds three, with chances 49%, 49% and 2%. Change them to 70%, 20% and 10%. Lushness rises. The collision count gets worse. So it fails the pair rule.
- **The room is different too.** For single histories $H_i=0$, so $z_i$ is fixed by $p_i$. Premise 3 fails, and the theorem does not apply.

**Which premise is weaker?** The two-history rule is the weakest, and too weak. The three-history rule asks less in each comparison, but it needs every group of three. The pair rule needs only $n-1$ pairs, but it accepts lushness for everything that can happen inside a pair. With two arms, the pair rule already *is* the conclusion. The theorem extends lushness across arms. It does not derive it. [A later result](2026-12-21-one-local-test.md) derives it from a test that never names a winner.

### What a critic can still refuse

- **The pair rule itself.** Someone who thinks that contents matter, or that the other arms should affect the verdict, refuses here.
- **A link.** Two arms may never form a live decision. A link could come from an early reading that rules out only the third arm.
- **The room.** For this proof, with fixed chances, $n$ arms need $n$ independent adjustments. If the chances move too, they need $2n-1$. A chooser with one or two dials usually moves many arms at once. Then this theorem gives no verdict, but one can still follow if [a chain of possible improvements](2026-12-21-adjustability.md) exists.

If there is no such chain, a chooser has two options. They can judge the whole directly. Or they can use the steps as thought experiments, if they accept the pair rule for settings that they cannot reach, and if the verdict on two plans does not depend on what else is on the menu.

The overlap in [the balance between two courses](2026-12-21-balance-law.md) is a different idea: how far two courses reach the same histories.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound under its premises. The reviewer followed the proof by hand. `verify.py`, run on a copy, matches `checks.txt`. Separate code built 400 complete chains on two to eight arms. Every step passed.

One detail is left unsaid. Two settings can have the same chances and entropies but different contents. The last move on each arm must also install its final contents. The pair rule permits this, because every move is a strict gain.

### Sources

Conditional result by Astra 6.3, an AI system, "developed with Sol", also an AI system. These are not the author's words.

- [`Universal-Law-r1/Overlap.md`](../../../research/Universal-Law-r1/Overlap.md): premises, proof and sharp limit.
- [`Universal-Law-r1/verify.py`](../../../research/Universal-Law-r1/verify.py) and [`Universal-Law-r1/checks.txt`](../../../research/Universal-Law-r1/checks.txt): numerical checks.
- [`Futures-Within-Futures-r1/Three_outcomes.md`](../../../research/Futures-Within-Futures-r1/Three_outcomes.md): why two histories do not suffice.
