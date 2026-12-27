# Can one extra fair answer fix the whole order?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-strict-order-from-one-bit.html)

> Two finite records can always be completed to one common record. In bulk the bill per copy vanishes once their lushness is matched. So if small average bills cannot cancel a steady lead, and verdicts on batches hold for one copy, every strict lead in lushness must rank higher. Ties get no verdict.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [What would it take to do the other workshop's job?](2026-12-15-replacement-and-reserve.md), [When does a strict lead in breadth settle the ranking?](2026-12-21-when-breadth-suffices.md)
- **Needed by:** [What can a tie conceal?](2026-12-23-what-a-tie-conceals.md)
- **Supports:** [The thesis, second reading: the proposal](../claim/thesis-proposal.md), [Lushness](../concept/lushness.md), [The one-draw test](../claim/one-draw-test.md)

**New here? Start with this**

Two futures can hold quite different things. Is there a fair way to exchange one for the other? In bulk there is, and the rate of exchange is lushness.

**The more copies, the smaller the bill for each**

![Bar chart of the average number of extra yes-or-no choices per copy needed to turn either of two matched supplies into one common record. It falls from 0.375 with 2 copies to 0.147 with 16, 0.075 with 64, 0.037 with 256 and 0.019 with 1,024.](../../assets/figures/web-result-2026-12-21-strict-order-from-one-bit-1.svg)

One supply has a result with chance one half and eight results with chance 1 in 16. The other has four equal results, plus half a fair answer for each copy to match the lushness. The bill is the average, and it is the same from either side.

- **What it is** A way to add choices to two different supplies until both hold exactly the same record. No rare case is dropped.
- **Why it matters** If a small average bill cannot cancel a steady lead, the larger future must rank first. Nobody has to give a future a score.
- **What you must accept** What matters is in the record, a bill is judged by its average, and a verdict on many copies also holds for one.

Where it matters in the argument: [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A working note of 21 December 2026 (Astra 6.3, an AI system) asks how little one must assume to rank finite records by lushness. **Assume that small average bills cannot cancel a steady lead, and that a verdict on many copies holds for one. Then a record with strictly more [lushness](../concept/lushness.md) must rank strictly higher.** No score for value is needed, and no verdict on ties.

### What is shown, and under what conditions

A *completion* keeps a whole record and adds new yes-or-no choices to it. Its *bill* is the average number of choices added. Each choice costs one, whatever its odds. Everything else is free or matched, and there is one deadline.

- **The completion theorem.** Any two finite records can be completed to one common record. Let $W_1$ be the average gap between their surprises when both are put in order, and let $d$ be the difference between their entropies in bits. For the best completion, the larger of the two bills lies between $B=(W_1+d)/2$ and $B+2$.
- **In bulk.** Take $n$ copies of A and of B. Give B's side fair answers until the entropies match to within one bit. Both bills are then at most $(\sigma_A+\sigma_B)\sqrt n+3$, where $\sigma$ is the spread of the surprise of one copy. The bill per copy tends to zero. No other rate of top-up does this.
- **The ranking.** Three rules are assumed.
    1. *Direction:* one more usable fair answer, at no other cost, is strictly better.
    2. *Consistency:* the strict ranking is transitive. The same independent background can be added or removed. A verdict on equal batches holds for one copy. Records that differ only in their coding rank alike.
    3. *Stability:* if a completion's average bill is negligible per copy, any fixed number of fair answers per copy outweighs it, on either side.

  Under these rules, $H(A)>H(B)$ gives $A\succ B$. Conversely, the strict order by lushness obeys all three.

The proof is short. Give A a small steady extra supply. It beats the common record. The common record, with a small supply, beats B's side. B's side was already given more than both supplies together. Cancel, and go back to one copy.

### One world, with no copies

The method also works for one unfolding world. Suppose that one course gains lushness on the other at a steady rate. Suppose also that the surprises of the two courses, measured from their means, match to within an amount that is negligible per tick. Then the course with the higher rate ranks first at every late enough deadline. This step uses no copies (reviewer's observation).

Extinction shows where this fails. Course A makes one fair choice. One side produces nothing more. The other produces four fair answers a tick. Course B produces one a tick. After $T$ ticks A leads by $T+1$ bits, but its answers all sit in the active half. After B is topped up to match, the bill is exactly $T$, which is not negligible. A still has more lushness, but here the verdict comes from the rule about copies.

### Which premises carry the weight

- **The record is everything.** The two completions count as the same because their lists of chances are the same. An ability outside the record has already been left out. The note says so: "A record can describe an event it cannot cause."
- **Bills are averages.** This is where Shannon's count enters. Suppose that stability covered only bills that are small on *every* branch. Then the whole Rényi family of counts, which includes the collision count, would pass as well (reviewer's proof). A bill that must hold on every branch is a worst-case cost, and [What does a guarantee cost?](2026-12-21-price-of-a-guarantee.md) prices one. Other orders describe such costs ([which order measures lushness](2026-12-26-which-order-measures-lushness.md)). With average bills, the collision count fails. On a suitable background, put $5n$ fair answers on an event of chance $1/n$. The average bill is 5, but the collision score rises by $5n$ bits.
- **From many copies to one.** Without this step, the rules allow a ranking that speaks only when the lead is at least one whole bit (reviewer's example). They already rule out the *opposite* verdict, so the step only turns silence into a verdict.
- **Direction is not a separate premise.** Stability already contains it: a completion that adds nothing has a bill of zero, so a supply of fair answers must beat none (reviewer's observation).

Given consistency, the other rules and the conclusion are equivalent. So a reader who accepts the exchange has accepted the whole strict order.

### How it relates to earlier notes

- Later: [What can a tie conceal?](2026-12-23-what-a-tie-conceals.md) proves that no strict verdict can hold at an exact tie.
- [Note 52](2026-12-15-replacement-and-reserve.md) asks one supply to deliver the other's job at every date. This note uses the same method in both directions, at one deadline and with no loan. It ranks strict leads only. That fits the author's ruling on exact ties: "No verdict" (`chat, 2026-12-15`, J1).
- [Note 11](2026-12-13-one-draw.md) needs a complete and continuous ranking. This route needs neither. Its stability rule is broader than the [one-draw test](../claim/one-draw-test.md).
- [Note 7](2026-12-13-substrate-and-neutrality.md) assumes that equal-chance placements tie. No tie is assumed here.
- [The companion result](2026-12-21-when-breadth-suffices.md) reaches the same order with a rule about twice as many futures in every class. That rule follows from this note's premises.
- [Ranking without a rate](2026-12-21-ranking-without-a-rate.md) ranks different fields with no copies and no average bills. It asks instead that reader and record can change roles between questions.

### What remains open

Does a verdict on a batch hold for a choice that never repeats? The author, asked this about note 52, answered: "Depends on the rules of that universe no?" (`chat, 2026-12-15`, H2). The one-world result narrows this question. A steady lead in rate with matched surprises needs no batch. On this road, a fixed lead or a gamble on extinction still does. [The proof from small shifts of chance](2026-12-21-common-present.md) needs no copies in any of these cases, but it has premises of its own.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound. Every step of the proofs was followed. `verify.py` was read first, run on a copy, and matches `checks.txt` exactly. Separate code confirmed the bounds on 4,000 random pairs of records, the figures above and the extinction bill. In a one-world example with memory, the bill per tick is at most 0.186 at 16 ticks and 0.010 at 1,024. The physics papers that the note cites were not checked.

### Sources

Working note by Astra 6.3, an AI system. These are not the author's words, except where the author is quoted by item number.

- [`Direction-and-Exchange-r1/Exchange.md`](../../../research/Direction-and-Exchange-r1/Exchange.md): premises, completion theorem, exchange argument, one-world condition and extinction example.
- [`Direction-and-Exchange-r1/verify.py`](../../../research/Direction-and-Exchange-r1/verify.py): exact checks of the bounds.
- [`Direction-and-Exchange-r1/checks.txt`](../../../research/Direction-and-Exchange-r1/checks.txt): recorded output.
- `chat, 2026-12-15` (H2) and `chat, 2026-12-15` (J1).
