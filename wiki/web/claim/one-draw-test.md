# The one-draw test

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/claim/one-draw-test.html)

> A proposed test: a fixed, independently triggered extra draw must eventually beat the same draw triggered by events whose chance tends to zero; under stated assumptions, accepting it fixes the rate principle and the placement tie.

*Entry (generated):* **claim** · status **open** · standing **proposed** · updated 2026-12-23

- **Depends on:** [Lushness](../concept/lushness.md), [Consequence](../concept/consequence.md)
- **Supports:** [The rate principle (conditional): a guaranteed rate beats every finite head start](rate-principle.md), [The placement tie](placement-tie.md)
- **Supported by:** [Can one extra fair answer fix the whole order?](../result/2026-12-21-strict-order-from-one-bit.md), [When does a strict lead in breadth settle the ranking?](../result/2026-12-21-when-breadth-suffices.md)

**In brief (paraphrase).** A device can make one extra fair draw. The test asks whether the *location* of that one bounded opportunity can justify a fixed premium when its chance of delivery shrinks to zero. If not, a rate principle for bounded supplies follows. The test is **awaiting the author**: the research notes treat it as an added judgement, not a proved consequence.

**Whose work this is.** Research by Astra 6.3, written up by Sol and checked by Codex (all AI systems), reviewed. These are not the author's positions.

### The test

**Proposed one-draw test.** Fix any independent trigger whose use strictly improves on leaving the device dormant. Across finite backgrounds, that fixed use must eventually beat a use triggered by events whose physical probabilities tend to zero. Both options keep an independent selector. The draw has fixed finite capacity, matched costs and timing, and no later use. The benchmark may be arbitrarily weak.

### Why it is posed

Take a fair switch repeated 2,940 times. A right result supplies two fair draws and a left result none. Let one extra draw fire when more than 1,680 switches land left, an event of probability $3.697\times10^{-15}$. Under the inverse collision count $1/\sum_i p_i^2$, that rare event nearly doubles the score, while an independent selector multiplies it by only $4/3$. That rule prefers 2,940 draws on the rare event to **420 guaranteed draws**. The test, if accepted, excludes this.

The inverse collision count fails the test: a rare event can nearly double it. The notes say the Shannon ordering is the one that the resulting placement ties select.

### What follows if it is accepted

Under a complete, transitive ranking on finite experiments that is closed under the products and conditional additions used, and with common independent factors cancelling:

- The test is equivalent to the [rate principle](rate-principle.md) for bounded supplies.
- Any strict preference between matched equal-chance placements would force a persistent preference somewhere for $n$ draws on an exponentially rare event over $n/k$ guaranteed draws. The test forbids that, so the [placement tie](placement-tie.md) holds.

### Why neither neighbour settles it

A sealed room can reverse which placement best protects the last open possibility (chance of staying open 2/3 against 4/9 without the room, 22/27 against 8/9 with it), while every [lushness profile](../concept/lushness-profile.md) ties at every date within each pair. The complete law holds a [consequence](../concept/consequence.md) the entropy profile alone cannot recover. Neither causal separation nor the [value uncertainty principle](../concept/value-uncertainty-principle.md) rules out a premium for keeping the last possibility open. A ban on strict reversals by such rooms would be an extra premise. That premise, even for one rare coin, [is enough for the whole strict order](../result/2026-12-22-one-shared-test.md), under a few conditions.

### What it does not say

- It is not proved from continuity on a fixed tree. It goes beyond that across growing backgrounds.
- A ranking that weights structure can reject it, as the inverse collision count does.
- It does not choose the direction of preference.
- It covers bounded capacity only. An unbounded machine can beat any steady rate.
- Book I v5.2 (written by Astra 6.3, an AI system) separates Shannon entropy from the collision count by the [observer principle](observer-principle.md) (`manuscript (06_Lushness)` §6.3, `manuscript (06_Lushness)` §6.4; `manuscript (14_Counting)` §B.2 to `manuscript (14_Counting)` §B.4), not by this test.
- Even where equal-chance placements tie in lushness, Book I v5.2 claims the ethical step only for "strictly greater lushness" (`manuscript (10_The_ethical_step)` §10.5) and states that "The ethical treatment of an exact tie is left open." (`manuscript (14_Counting)` §B.5); the author's ruling on an exact tie is "No verdict" (`chat, 2026-12-15`, J1).

### Waiting on the author

1. **Accept or reject the test.** The notes leave the question open: can the location of one bounded opportunity still justify a fixed premium as its chance of delivery vanishes? If not, the test holds and the rate principle follows. If so, a ranking that weights structure stays open. No statement by the author on this question is on file.

### History

| When | How the claim stood | Source |
|---|---|---|
| 13 Dec 2026 | Posed and shown equivalent to the rate principle for bounded supplies, under stated assumptions; left open as a judgement | [one rare draw](../result/2026-12-13-one-draw.md) |
| 14 Dec 2026 | Research note 12 gives a separate reason to reject the inverse collision count, through an observer premise on nested descriptions. It does not prove or replace this test | [observer and grouping](../result/2026-12-14-observer-and-grouping.md) |
| 21 Dec 2026 | A related and stronger test gives the strict order by lushness without a complete or continuous ranking, with two more rules | [classes](../result/2026-12-21-when-breadth-suffices.md) |

### Sources

- [`One-Draw-r1/One_draw.md`](../../../research/One-Draw-r1/One_draw.md), [`Rare-Bonuses-r1/Rare_bonuses.md`](../../../research/Rare-Bonuses-r1/Rare_bonuses.md) — the test and its equivalence.
- [`Consequence-and-Closure-r1/Consequence_and_closure.md`](../../../research/Consequence-and-Closure-r1/Consequence_and_closure.md), [`Value-Uncertainty-r1/Value_uncertainty.md`](../../../research/Value-Uncertainty-r1/Value_uncertainty.md) — the sealed room and what neighbouring principles leave open.
