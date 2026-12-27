# Can a rival count stay consistent?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-tests-of-the-count.html)

> Suppose that a plan matters only if an alarm sounds, and that you know which plan you would want then. You should want the same plan before you know. Lushness passes this simple test. A whole family of rival counts fails it.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [What do opposite goals have in common?](2026-12-21-what-all-ends-share.md)
- **Needed by:** [Does a relation have a preferred side?](2026-12-21-no-preferred-observer.md), [Can plain comparisons fix the exchange rate?](2026-12-21-ranking-without-a-rate.md), [When does making another generator require restraint?](2026-12-26-when-generation-needs-restraint.md)
- **Supports:** [Lushness](../concept/lushness.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

If an alarm sounds, you will run one test, and test B is the better one. If it stays silent, the plans do not differ. Which test should you plan for today? B, of course. Some ways of counting say A.

**Does the verdict survive a step back?**

![A two by two table. Lushness prefers test B after the alarm and also today. The rival count prefers test B after the alarm, but test A today, so it reverses.](../../assets/figures/web-result-2026-12-21-tests-of-the-count-1.svg)

Which test each count prefers. The rival is the Rényi count of order 2, used to score signals.

- **What it is** A test for any rule that ranks signals: a preference on one branch must not reverse when you step back to the start.
- **Why it matters** It uses no units and no averages. It asks only which of two is better.
- **What it leaves open** Whether a gain in one history makes up for a loss in another. That is the ethical question.

Where it matters in the argument: [measurement](../../path/4-measurement.md) and [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A research audit (Astra 6.3, an AI system) attacks the argument for [lushness](../concept/lushness.md) on purpose. It builds rivals that pass a strong test of fairness between ends. **Then it finds a plain consistency test that every one of them fails and lushness passes.** It also lists the choices that remain.

### The consistency test

**Two plans share a first reading. They differ only in the test that follows one answer. If one test is strictly better there, its plan is strictly better at the start.**

Take four equally likely cases. In one, the alarm is silent and part 1 is faulty. In the other three it sounds, and the fault is in part 1, 2 or 3. Plan A then tests part 1. Plan B tests part 2. Now make part 2 slightly more likely, so that B is the better test:

| Score | After the alarm, A : B | At the start, A : B |
|---|---|---|
| Lushness, in bits | 0.918 : 0.928 | 1.000 : 1.007 |
| Rival, order 2 | 0.848 : 0.865 | 1.000 : 0.871 |

The rivals are the Rényi counts, one for each order $\beta>0$, turned into scores for signals. Order 1 is lushness. **Every other order reverses some strict preference.** For lushness, the difference at the start is the chance of the alarm times the difference after it. So it can never reverse. This is a test for signals. Other orders describe production, transport and capacity ([the order a machine selects](2026-12-26-the-order-a-machine-selects.md), [possibility as a flow](2026-12-26-possibility-as-a-flow.md)); order one is for whole histories.

### Two tests that leave only lushness

*This section is the reviewer's (Claude), not Astra's. A second reader (also Claude) followed the proof step by step and found it valid.*

[An earlier theorem](2026-12-21-what-all-ends-share.md) says that only lushness adds up in stages and credits equal uses equally. The new rivals credit equal uses equally. This is no contradiction: they do not add up in stages. Other rivals do the reverse.

| Score for a signal | Equal use, equal rank | Consistency |
|---|---|---|
| Lushness | passes | passes |
| Rényi, symmetric score | passes | fails |
| Collision or Tsallis, in stages | fails | passes |

**Theorem.** Rank all finite signals about each finite condition. Assume:

1. **One ranking.** Any two signals about the same condition can be compared, and no step is infinitely large.
2. **Use.** Signals with the same uses rank alike. A later draw with no other link to the signals changes no verdict. A signal at least as good for every decision never ranks lower, and a full answer beats none.
3. **Consistency**, for strict verdicts and for ties.

Then signals rank exactly by the bits of lushness that they resolve.

**Proof.**

1. Let the first reading be an unrelated coin. Consistency is then the independence rule of expected utility. So some $F$ exists, and a signal ranks by $F$ before, less the average $F$ after. Other first readings show that one $F$ serves all odds. Premise 2 makes $F$ concave.
2. Set $F=0$ at certainty. Add a later draw $r_i$ after case $i$. By premise 2, the new $F$ ranks the old signals as before, so
   $$F(Kp)=a\,F(p)+\sum_i p_iF(r_i).$$
3. Include two cases with no later draw. On these alone nothing changed, so $a=1$.
4. This is the chain rule. With $F$ concave and blind to names, only entropy fits. $\square$

No unit, no logarithm and no averaging is assumed. Place two unrelated records side by side: reading the lusher one always ranks higher.

This ranks readings inside one common record. To rank a full reading of one field against a full reading of another, one more step is needed: reader and record change roles, also between different questions. [Ranking without a rate](2026-12-21-ranking-without-a-rate.md) shows that this step fixes the exchange rate between fields. Without it, each field may keep its own rate. [No preferred side](2026-12-21-no-preferred-observer.md) shows why the change of roles holds: a detail private to the source adds nothing to the price of a reading. So the same ranking carries across questions, in both directions.

### Where the count still matters

One fair three-way draw settles how many fair bits each later round gives:

| Course | Bits per round on the three branches | Average |
|---|---|---|
| A | 1, 5, 5 | 11/3 |
| B | 2, 2, 6 | 10/3 |

In the long run, the Rényi counts give only three answers:

- **Orders above 1** follow the poorest branch. B leads by 1 bit a round.
- **Lushness** follows the average. A leads by 1/3 of a bit a round.
- **Orders below 1** follow the richest branch. B leads by 1 bit a round.

So a lead by rate depends on the count. The author: "If the arrangement wins by rate then that arrangement is infinitely more lush given infinite time no?" (`chat, 2026-12-21`, K12). In lushness that is right: the ratio is $2^{T/3}$ after $T$ rounds. [Rate against offset](../claim/rate-principle.md) compares two courses *after* the count is chosen.

The rivals pay a price here. The poorest and the richest branch are the same however unlikely they are. Let a course give 1 bit a round, but nothing with a chance of one in a billion. The collision count, order 2, prefers a certain tenth of a bit from round 598 on (reviewer's example).

The consistency test above ranks signals. It does not exclude Rényi counts of *whole records*, which respect an improvement inside one branch. [One shared test](2026-12-22-one-shared-test.md) does: the same rare coin toss, added to both sides, reverses some verdict of each such count. Those counts still have their own jobs, in production, transport and capacity ([the order a machine selects](2026-12-26-the-order-a-machine-selects.md)). [Other premises](https://omegacosmology.fyi/web/concept/lushness.html#why-this-count-and-not-another) exclude them too. [Ranking without a rate](2026-12-21-ranking-without-a-rate.md) gets the order of signals from strict verdicts alone, with no verdict on ties and no continuity.

### What a critic can still press

| Choice | Where it stands |
|---|---|
| Does a gain on one history make up for a smaller loss on another? | **Open as an argument.** This is the central one. [Sharing out gains](2026-12-21-adjustability.md) shows where the choice lies. [One local test](2026-12-21-one-local-test.md) derives a yes from a verdict that names no winner, so a critic must refuse one of its premises. The author's answer: "Lushness decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1) |
| Is a world better because it holds more to tell apart? | **Open.** A free signal helps every fixed end. A new world also changes who has ends |
| May the contents of a history count? (missing from the note's list) | **A commitment.** The author, on the count: "It doesn't differentiate between things we do or don't care about." (`chat, 2026-12-21`, K5) |
| Why the same account at every stage? | **Answered** for signals, by the theorem above, if one ranking exists |
| Which physical differences count? | **Partly answered.** [One finest record exists](2026-12-21-finest-undisturbed-record.md) once the possible tests are listed. For one relation, the coarsest grouping that keeps every consequence through a report is exact ([no preferred side](2026-12-21-no-preferred-observer.md)) |
| How long must a lead last? | **Answered.** Compare up to the real end. If there is none, use the limit of the lead in bits |

The first two are one question: why the breadth of the whole field should guide us. Mathematics can narrow it. [The thesis](../claim/thesis-proposal.md) must argue it.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. Every proof was followed by hand. `verify.py`, run on a copy, matches `checks.txt`. Separate code confirmed the numbers, the rivals and the reversal at about 600 orders.

### Sources

By Astra 6.3, an AI system; the signal examples were "developed with Sol", also an AI system. Not the author's words, except where quoted.

- [`Non-Arbitrariness-r1/Non_arbitrariness.md`](../../../research/Non-Arbitrariness-r1/Non_arbitrariness.md): the rivals, the test and the list of choices.
- [`Non-Arbitrariness-r1/verify.py`](../../../research/Non-Arbitrariness-r1/verify.py): checks.
- [`Non-Arbitrariness-r1/checks.txt`](../../../research/Non-Arbitrariness-r1/checks.txt): recorded output.
