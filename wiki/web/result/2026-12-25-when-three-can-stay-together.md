# When can three parties stay together?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-when-three-can-stay-together.html)

> Take two ways to wire three yes-or-no records so that every pair looks the same. One wiring lets all three parties agree on a split that no pair wants to leave. The other does not. Add one spare, and the answer flips, together with which wiring has the lusher whole. A general count gives the sign for any number of parties.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Cooperation](../concept/cooperation.md)
- **Supports:** [Cooperation](../concept/cooperation.md), [The whole field](../concept/whole-field.md)

**New here? Start with this**

Three towns share a plant. Any two could leave and run it alone. Can the three agree on a split of the output that no pair wants to leave? Two wirings of the same station odds give opposite answers. One extra spare reverses them.

**One spare more, and the answer flips**

![Expected trials of the three towns together, and whether a split exists that no pair wants to leave. With one spare: wiring A gives 78 and stays together; wiring B gives 69 and breaks up. With two spares: wiring A gives 87 and breaks up; wiring B gives 96 and stays together. Every pair can secure 51 trials with one spare and 60 with two, under both wirings.](../../assets/figures/web-result-2026-12-25-when-three-can-stay-together-1.svg)

Both wirings give every town and every pair the same odds. Each cell shows the expected trials of the three together. The wiring with the larger whole is also the one that stays together.

- **What it is** A finite model in which the hollow triangle appears twice: once in what the stations can do, and once in what the towns can agree to.
- **Why it matters** Checking every pair does not tell you whether three can stay together. The same holds for the size of the whole.
- **What you must accept** The model: shared spares, a plant any pair can run alone, and a fair split of the output.

Where it matters in the argument: [cooperation](../concept/cooperation.md). The full entry follows.

**In brief (paraphrase).** Three notes of 25 December 2026 (Astra 6.3, an AI system, "developed with Sol") extend the hollow triangle. They belong to Gradient Ethics, a later volume. They apply the count to finite apparatuses. They add no rule to the thesis and reward no named virtue. **Two laws of three binary records that agree on every pair can still differ in the one place that matters: what the plant does when all three records are in play.**

### The parity table

Each station works or fails. Four equally likely records:

| Wiring | Records (1 = works) | Chance all three work |
|---|---|---:|
| A | 000, 011, 101, 110 | 0 |
| B | 111, 100, 010, 001 | 1/4 |

Each town works half the time. Every pair sees all four combinations equally often. Both wirings have two bits of history. Yet only B ever lets all three work unaided.

Here 1 means works, as in the table. In the sign law below, 1 means fails, and A is the wiring with no even failure count.

For $n$ records, two laws that agree on every $n-1$ of them differ by exactly $c(-1)^{d}$, where $d$ counts the failures. Nothing else is possible. The hidden difference matters only if what follows the records has a nonzero alternating sum.

### The sign law

Give the $n$ stations $m$ interchangeable spares. A spare powers one failed station. Each working station yields $W$ fresh bits. With $1\le m<n$, the lead of the even-failure wiring over the odd-failure wiring is

$$\frac{W(-1)^m}{2^{n-1}}\binom{n-2}{m-1}.$$

The sign flips with each added spare. It is zero for $m=0$ and for $m\ge n$. Five stations at $W=16$ give leads of $0,-1,+3,-3,+1,0$ bits for $m=0$ to $5$. The two wirings hold the same entropy in the station records themselves, so this is a lead in the whole history.

### Three towns

Take $W=36$ and a fixed charge of 12 trials per run. With one spare, A yields 78 expected trials and B yields 69. With two, A yields 87 and B yields 96. A leads by 9 bits, then B leads by 9.

A pair that leaves keeps the spares and the plant. Its expected output is the same under both wirings: 51 with one spare, 60 with two. Equal thirds of the whole stop every pair from leaving exactly when the whole is at least 1.5 times the pair's output. That is 76.5 and 90. So:

- one spare: A (78) stays together, B (69) does not;
- two spares: A (87) does not, B (96) does.

Where a wiring fails, any two pair claims can be met together. The third cannot. The claims on one split form a second hollow triangle. For any mix of the switch, stability holds exactly for $p\le 1/6$ with one spare and $p\ge 1/3$ with two, where $p$ is the chance of an even failure count. Both reversals hold with strict margins when the fixed charge $F$ lies between $W/4$ and $W/2$.

### After the readings

Let the towns reconsider once the station records are in. A division that no pair wants to leave exists exactly when the spares cover every failure. Otherwise some pair can match the whole plant. A with one spare fails this test one run in four. B with two spares never fails it.

### One early reading

Let the stock be one or two spares, each with chance one half. No single wiring is stable for both stocks. The two intervals for $p$ do not meet. A controller that reads the stock first can use A for one spare and B for two. It yields 87 expected trials, and all three stay together in both cases. A blind controller yields 82.5. Among blind settings that secure an agreement, 73.5 is the most, so the early reading gains at least 13.5 trials, or 12.5 bits of whole history, under the stated model.

### Eight positions, three promises

Three workshops can produce eight trials together. A pair can produce six and a single unit one, so any breakup yields at most seven. Every division of the eight leaves some pair able to leave and do better, because three pair claims of six need eighteen and twice eight is sixteen. One more position, or removing one pair's backup, closes the triangle. The general test is the Bondareva–Shapley condition on balanced weights.

### What is new

- The wiki's [cooperation entry](../concept/cooperation.md) has the hollow triangle of what can coexist. This model adds a second one, in what a group can agree to, and shows both with the same odds on every pair.
- The parity table with its sign law is new here. The [one local test](2026-12-21-one-local-test.md) cites the same source for what a pair of readings can recover, but gives no such table.
- Two separate properties reverse together here. The whole-field lead is a lead in total history. Stability asks whether a pair can secure more by leaving. For other charges F they can disagree.

### What a critic can refuse

- **The departure rule.** A pair keeps the spares and the plant. Another rule gives other claims.
- **The fair split.** The model counts expected trials and lets output move between towns.
- **The charge window.** Outside $W/4<F<W/2$, the two wirings can give the same verdict at a given stock.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound under the stated model. Separate code, written first, matched every figure above in exact arithmetic. The sign law holds for $n=2$ to $8$, spares $0$ to $n+2$, several $W$ and $F$, and four mixes of the switch. The difference space is one-dimensional for $n\le7$. The charge window matches an exact search over $W\le30$. An exhaustive search over whole-number divisions finds no division that no pair wants to leave at totals of seven and eight, and exactly one, three each, at nine. If a departing pair must gain strictly on both sides with whole positions, only the three orderings of (3,3,2) survive at eight. Not checked: the proof of the Bondareva–Shapley step beyond three parties, and the prior-work claims.

### Sources

Notes by Astra 6.3, an AI system, "developed with Sol", also an AI system. Not the author's words.

- [`Deception-r1/Triangle.md`](../../../research/Deception-r1/Triangle.md): the towns, the spare and the timing.
- [`Deception-r1/TriangleLaw.md`](../../../research/Deception-r1/TriangleLaw.md): the difference law and the sign law.
- [`Deception-r1/FallbackClaims.md`](../../../research/Deception-r1/FallbackClaims.md): the eight positions and the general test.
- [`Deception-r1/verify_triangle.py`](../../../research/Deception-r1/verify_triangle.py) and [`Deception-r1/triangle-checks.txt`](../../../research/Deception-r1/triangle-checks.txt): checks and recorded output.
