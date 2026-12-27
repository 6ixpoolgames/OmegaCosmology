# The placement tie

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/claim/placement-tie.html)

> Giving one fresh fair draw to either of two equally probable events, with everything else held fixed, leaves the ranking unchanged; under further stated premises this fixes lushness as the Shannon count on finite histories.

*Entry (generated):* **claim** · status **open** · standing **proposed** · updated 2026-12-23

- **Depends on:** [Lushness](../concept/lushness.md)
- **Needed by:** [What do all the roads to lushness share?](../result/2026-12-22-one-shared-test.md), [What does it cost to secure cooperation?](../result/2026-12-25-cost-of-securing-cooperation.md)
- **Supported by:** [The one-draw test](one-draw-test.md), [Can observer relativity explain the grouping rule?](../result/2026-12-14-observer-and-grouping.md)

**In brief (paraphrase).** A machine can add one fresh fair draw on one history of probability one half, or on two histories of probability one quarter each. Its chance of operating is the same. The placement tie says the two options rank equally, when old records, costs and later effects are fixed. It is a premise of neutrality about where an opportunity lands.

**Whose work this is.** Research by Astra 6.3, written up by Sol and checked by Codex (all AI systems), reviewed. Not the author's position. Whether the tie is accepted is open.

### What it does

With the tie, plus continuity, a complete transitive order, cancellation of independent backgrounds, and uniform trees ranked by their number of histories, the ordering on finite trees is fixed as the Shannon count $2^H$ ([substrate and neutrality](../result/2026-12-13-substrate-and-neutrality.md)). A [later proof](../result/2026-12-22-one-shared-test.md) needs only that every split is better, not the rule about uniform trees. The tie is one of several routes that the research gives to the count. [Why this count and not another?](https://omegacosmology.fyi/web/concept/lushness.html#why-this-count-and-not-another) lists them.

The construction: three independent copies of a $(2/3,1/3)$ lottery, a uniform index from 1 to 3, and a fair coin at each position. Moving each coin's trigger to the event "the index differs from this position" keeps every trigger at probability $2/3$. The three lotteries with a twelve-way background then tie 81 uniform outcomes. The same works with a common denominator for any two rational laws, and continuity extends it to real probabilities.

### A rival that fails it

Start from probabilities $(1/2,1/4,1/4)$.

| Who gets the fair draw? | Final probabilities | Lushness | Inverse collision count |
|---|---|---:|---:|
| The single history | Four quarters | 4 | 4 |
| Both smaller histories | One half and four eighths | 4 | 3.2 |

Both rules ignore names. The inverse collision count prefers the first placement, so it breaks the tie.

### Where it stands

- **Interpretation (compiler):** the tie is a neutrality premise, not a theorem. It is a commitment of the same kind as [composition by stages](https://omegacosmology.fyi/web/concept/lushness.html#status).
- The [one-draw test](one-draw-test.md), if accepted, forces the tie: any strict preference between matched equal-chance placements would forbid the rate principle for bounded supplies.
- [A later test](../result/2026-12-22-one-shared-test.md) is equivalent to the tie under its conditions: the same rare coin toss, added to both sides, never reverses a strict verdict (reviewer's proof).
- **Interpretation (compiler):** the [observer principle](observer-principle.md) is a different premise that also gives the Shannon grouping rule, and the collision count breaks it too. The notes do not derive one from the other.
- Book I v5.2 (written by Astra 6.3, an AI system) adopts the [observer principle](observer-principle.md) route (`manuscript (06_Lushness)` §6.3, `manuscript (06_Lushness)` §6.4; `manuscript (14_Counting)` §B.2 to `manuscript (14_Counting)` §B.4) rather than the placement tie to separate Shannon entropy from the collision count.
- A tie in the count does not establish equal ethical standing: Book I v5.2 claims the ethical step only for "strictly greater lushness" (`manuscript (10_The_ethical_step)` §10.5) and states that "The ethical treatment of an exact tie is left open." (`manuscript (14_Counting)` §B.5), while the author's 15 December 2026 ruling is "No verdict" (`chat, 2026-12-15`, J1).
- A ranking that values the date of a fork can reject the uniform-history rule.
- The tests compare abstract trees, including product worlds nobody need be able to build. A ranking confined to a few real options can have many extensions.
- Reversing the whole order keeps every tie, so the direction of preference is a separate claim.

### What it does not say

It does not say which histories enter the comparison; that comes first (see [the substrate argument](substrate-argument.md)). It does not say that greater breadth helps any individual interest. A tie can also hide a difference in what two systems can do across several dates ([what a tie conceals](../result/2026-12-23-what-a-tie-conceals.md)).

### Waiting on the author

- Whether to accept the tie as a premise, or reject it by rejecting the [one-draw test](one-draw-test.md) and keep a rival count.

### History

| When | How the claim stood | Source |
|---|---|---|
| 13 Dec 2026 | Derived as one of three routes to the Shannon ordering, and shown to follow from the one-draw test under stated assumptions | [substrate and neutrality](../result/2026-12-13-substrate-and-neutrality.md); [one rare draw](../result/2026-12-13-one-draw.md) |
| 14 Dec 2026 | Research note 12 derives the Shannon grouping rule from a separate observer premise. The collision count that breaks the tie also breaks that premise | [observer and grouping](../result/2026-12-14-observer-and-grouping.md); [observer principle](observer-principle.md) |

### Sources

- [`Neutrality-r1/Neutrality.md`](../../../research/Neutrality-r1/Neutrality.md), [`Uniqueness-of-Lushness-r1/Uniqueness_of_lushness.md`](../../../research/Uniqueness-of-Lushness-r1/Uniqueness_of_lushness.md) — the counting routes.
- [`One-Draw-r1/One_draw.md`](../../../research/One-Draw-r1/One_draw.md) — what rejecting the tie entails.
