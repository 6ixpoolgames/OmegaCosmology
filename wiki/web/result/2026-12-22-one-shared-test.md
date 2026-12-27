# What do all the roads to lushness share?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-22-one-shared-test.html)

> Give two options the same extra coin toss, on the same rare event, where neither can use it. Lushness never changes its verdict. In a broad class of rankings, every rule that disagrees with a strict lead in lushness must reverse a verdict somewhere. So one plain question covers every road that ranks whole futures.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [What one rare draw tells us about steady rates](2026-12-13-one-draw.md), [The placement tie](../claim/placement-tie.md)
- **Needed by:** [What can a tie conceal?](2026-12-23-what-a-tie-conceals.md), [When can a fixed stock of trips make a partner reliable?](2026-12-25-making-a-partner-reliable.md)
- **Supports:** [Lushness](../concept/lushness.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

You choose between two plans for a workshop. Next door, a neighbour tosses a coin on rainy days and writes down the result. Your plan cannot affect the coin, and nobody uses it. Can the coin change which plan is better?

**The same coin for both plans, and one verdict turns round**

![Two plans, on rainy and dry days, which are equally likely. Plan A gives 1 open yes-or-no result on a rainy day and 4 on a dry day. Plan B gives 2 on either day. Then the neighbour's coin adds one result on rainy days to both plans. Lushness in bits is 3.5 for A and 3 for B without the coin, and 4 and 3.5 with it, so A leads both times. The collision count is 7.1 for A and 8 for B without the coin, and 12.8 and 10.7 with it, so its verdict turns from B to A.](../../assets/figures/web-result-2026-12-22-one-shared-test-1.svg)

Rain and dry are equally likely. The weather itself is 1 bit of each total. The neighbour's coin adds the same square to both plans. Lushness keeps its verdict. The collision count, a rival, turns round.

- **What it is** One question that every road to ranking whole futures by lushness answers in the same way: no, the coin cannot turn the verdict round.
- **Why it matters** In a broad class of rankings, a rule that rejects any strict lead in lushness must let such a coin reverse some verdict.
- **What you must accept** That no such coin reverses a verdict, that names earn nothing, and that one more open result is better.

Where it matters in the argument: [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A research audit of 22 December 2026 (Astra 6.3, an AI system, "With Sol") asks what the many roads to [lushness](https://omegacosmology.fyi/web/concept/lushness.html#why-this-count-and-not-another) have in common. **It finds one small test. In a broad class of rankings, a rule passes the test exactly when it prefers every strict lead in lushness.** So a critic of the ranking can be asked one question.

### The test

> Suppose that an extra coin toss comes with the same chance under both options, and that neither option can affect it or use it. May it turn the better option into the worse one?

The answer "never" is the judgement. The coin is tossed only when a recorded event happens. That event has the same chance under both options, and the chance can be as small as you like. Every result stays on record.

For lushness the answer is a sum. If the event has chance $r$, the coin adds exactly $r$ bits to each side. The lead does not move.

### The theorem

Take a complete, transitive ranking of finite records that reads only their chances. Suppose also:

1. **Names.** New labels and impossible results make no difference.
2. **Background.** The same independent record, added to both sides, keeps a strict verdict.
3. **Direction.** To split one result into two is strictly better.
4. **Continuity.** Small changes of chance do not make a verdict jump.

**Then these two statements are equivalent, however rare the event must be:**

- The coin never reverses a strict verdict.
- Every strict lead in lushness ranks higher.

The reversal need not show on the pair where a rule disagrees with lushness. The proof builds another pair, which can be very large.

### Why it is true

**A strict verdict cannot even be lost.** If the coin turned "A is better" into a tie, first split one result of B very slightly. A is still better. After the coin, B would now lead, which is a reversal.

**So the place of a coin cannot matter** (reviewer's step). Take one record and two separate events of equal chance. Suppose that a coin on the first ranked above a coin on the second. Now give each side the coin that it lacks. Both sides become the same record, and a strict verdict is lost. So the two places tie. This is [the placement tie](../claim/placement-tie.md) for rare events.

**Then the coins can be matched up.** Take many independent copies of two records. Add the same rare coins to both sides. In the end every case on the lusher side is a finer version of a case on the other, and direction decides. The last step, by Sol, handles sizes that do not divide each other.

### How the fifteen roads relate to it

| What the road does | Roads | If you answer "yes, it may" |
|---|---|---|
| Ranks whole records | placement tie, one-draw test, the other's job, moving a small chance, completing two records, better in every class, three histories, two linked arms, one local test | You reject the conclusion, and so at least one premise of each |
| Fixes the count | composition by stages, observer principle | You can keep the count, but not rank whole futures by it |
| Ranks readings | what every end can use, consistent from the start, ranking without a rate, no preferred side | You can keep the ranking of readings, but not carry it to whole futures |

The first row needs no theorem. A lead in lushness is the same before and after the coin, so one of two opposite verdicts goes against it.

**The test is a shared consequence, not a shared premise.** It follows in a few lines from the placement tie, and so from the one-draw test. Stages and the observer principle give it directly for the count. The other roads that rank whole records reach it through their conclusion. So it is one place to check them all, not a sixteenth road.

### A rival with a very small premium

Keep lushness for every reading, but give whole records a mixed score:

$$V=(1-\lambda)H+\lambda H_2$$

$H$ is lushness in bits, and $H_2$ is the collision count in bits. This rule meets all four conditions. Take 100 equally likely cases and 10 rounds, with $\lambda=0.03$. Each round, A gives 1 bit in the first case, 4 in the second and 2 in the rest. B always gives 2.

| | Mixed lead of A |
|---|---:|
| Without the coin | $-0.0076$ |
| One coin, in the first case only | $+0.0185$ |

One coin with a chance of 1 in 100 reverses the verdict. For any smaller premium above zero, a rarer event does the same to the *rate*, with one coin a round. Lushness gives A the same lead throughout.

### Count and use

The note also asks how much of a record can be *used*. A gives 5 bits and B gives 4. All use must go through one port, chosen before a fair signal arrives. Through that port, A gives 3.5 bits on average and B gives 4. If the choice can wait for the signal, A gives 5.

So a wider future does not promise more to a user who must commit early. This is a fact about [access](../concept/access.md) through one channel. It does not change the count of the whole. A later note gives [the exact law](2026-12-23-what-a-tie-conceals.md).

### What a critic can refuse

- **The test.** Someone may care how chances are spread over the whole field, and accept the reversal. The note calls this "a coherent concern about the joint field." The test is the requirement that picks order one for whole histories judged from the present: [only there does a later record leave a branch's share fixed](2026-12-26-the-present-surface-and-the-count.md). Where a fixed final boundary is part of the question, other orders survive ([which order measures lushness](2026-12-26-which-order-measures-lushness.md)).
- **Names.** A rule that adds a bonus for favoured results passes the test (reviewer's example). Condition 1 excludes it, not the coin.
- **Chances only.** A rule that also reads causes can treat the paired events as different.
- **A complete ranking.** "Better only if both counts are higher" never reverses, because it is often silent. A second version of the theorem needs no complete ranking and no verdict on ties, but asks that a verdict after the coin also holds before it.

The author has not ruled on the test. Two remarks are near it. On a recorded draw that nothing responds to: "It adds its bit and that's that." (`chat, 2026-12-15`, H5). On extra value for an arrangement: "If the arrangement wins by rate then that arrangement is infinitely more lush given infinite time no?" (`chat, 2026-12-21`, K12). An exact tie still gets "No verdict" (`chat, 2026-12-15`, J1).

### What is new

[The sealed room](https://omegacosmology.fyi/web/result/2026-12-13-one-draw.html#what-a-sealed-room-can-change) of 13 December asked the same question with a larger room. Forbidding its reversals already gave the placement tie. The new proof needs only one coin, on an event as rare as you like. It also drops the rule that more equal results rank higher. Splitting is enough.

[One local test](2026-12-21-one-local-test.md) needs a smooth score, or a stronger test. This one needs a complete and continuous ranking, but no smoothness.

### Independent review (23 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. Both directions, the matching and Sol's last step were followed by hand. `verify.py`, read first and run on a copy, matches `checks.txt`. Separate code confirmed the numbers above and the last step on 16 complete examples. No counterexample was found.

### Sources

Research audit and proof by Astra 6.3, an AI system, "With Sol", also an AI system. Not the author's words, except where quoted.

- [`Common-Surface-r1/Common_surface.md`](../../../research/Common-Surface-r1/Common_surface.md): the roads, the example, the mixed rival and the port.
- [`Common-Surface-r1/One_bit.md`](../../../research/Common-Surface-r1/One_bit.md): the theorem and its proof.
- [`Common-Surface-r1/verify.py`](../../../research/Common-Surface-r1/verify.py) and [`Common-Surface-r1/checks.txt`](../../../research/Common-Surface-r1/checks.txt): checks and recorded output.
- [`Value-Uncertainty-r1/Value_uncertainty.md`](../../../research/Value-Uncertainty-r1/Value_uncertainty.md): the earlier sealed room.
