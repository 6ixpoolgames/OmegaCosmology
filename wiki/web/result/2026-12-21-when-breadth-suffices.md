# When does a strict lead in breadth settle the ranking?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-when-breadth-suffices.html)

> Four rules about finite records, none of which mentions a score or a tie, force every strict lead in lushness to rank higher. The main ones: at least twice as many equal futures in every class is better, and an extra answer that almost never comes cannot keep up with one that comes with a fixed chance.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [What one rare draw tells us about steady rates](2026-12-13-one-draw.md)
- **Needed by:** [Can one extra fair answer fix the whole order?](2026-12-21-strict-order-from-one-bit.md)
- **Supports:** [The one-draw test](../claim/one-draw-test.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md), [Lushness](../concept/lushness.md)

**New here? Start with this**

You can place one extra fair answer. Put it where it comes up half the time, or where it almost never does? One rival way to count futures picks the second.

**Two counts disagree about a rare answer**

![Bars show how much one extra fair answer multiplies each count. Lushness: 1.41 times if the answer comes half the time, 1.01 times if it comes 1 time in 64. Collision count: 1.33 times if it comes half the time, 2.00 times if it comes 1 time in 64.](../../assets/figures/web-result-2026-12-21-when-breadth-suffices-1.svg)

The rare answer sits on one record with chance 1 in 64. The rest of the chance is spread evenly over about 17 million records. The collision count asks how often two random draws match.

- **What it is** Four rules for comparing records of what follows. Together they force the order by lushness wherever one side has strictly more.
- **Why it matters** No rule mentions entropy, a score for value or a tie. The logarithm comes out of counting.
- **The hardest rule** Twice as many equal futures in every class is always better, even if the other side has an ability that this side lacks.

Where it matters in the argument: [why this count](../../path/4-measurement.md). The full entry follows.

**In brief (paraphrase).** Part I of a working note of 21 December 2026 (Astra 6.3, an AI system) gives a ranking theorem for finite records at one common end. **If a ranking obeys the four rules below, a record with strictly more [lushness](../concept/lushness.md) ranks strictly higher.** The ranking may leave pairs undecided. No verdict on ties is assumed or reached.

### The four rules

1. **Consistency across copies.** The strict ranking is transitive. The same independent record can be added to both sides or removed. If $n$ copies of A beat $n$ copies of B, then A beats B. New names for the same record change nothing.
2. **Better in every class.** Sort both records into the same classes, with the same chances. In each class, let all records be equally likely. If one side has at least twice as many records in every class, it is better.
3. **A disappearing opportunity.** Compare one extra fair answer on an event of fixed chance $1/k$ with one on an event whose chance tends to zero. In the end the first is better, whatever the common background.
4. **Small extra records.** Take a record with $m$ possible results. An independent record with at least $2m$ equally likely results is better.

Conversely, the strict order by lushness obeys all four. Rule 4 is not needed when every chance is a fraction.

### How the proof goes

**From one answer to many.** Suppose that rare events carry a large supply: $k$ extra answers for each one that the other side has for certain. Add a fair selector with $k$ values. Move each rare answer, one at a time, to an event of chance $1/k$. By rule 3 every move is an improvement. At the end there is exactly one certain answer in each group of $k$. So a steady supply, however thin, beats any fixed multiple of itself placed on ever rarer events.

**From answers to entropy.** Take many copies of A and sort the results by how often each outcome came up. In each class all orders are equally likely. The number of orders is close to $2^{nH(A)}$, except in rare classes. Do the same for B. If A has more entropy, it has far more than twice as many records in almost every class. Repair the rare classes with the first step, and use rule 2. Then remove the common parts and go back to one copy.

The order of choices is sound: first a small rate, then a fixed $k$, then many copies.

### A rival that fails only rule 3

The collision count is $1/\sum_i p_i^2$. It ignores names, multiplies over independent records and obeys rules 1, 2 and 4. It gives four equal records a score of 4. It gives one record of chance one half, with eight of chance 1 in 16, a score of 3.56. Lushness prefers the second: 2.5 bits against 2.

It fails rule 3, as the figure shows. The same is true of the wider Rényi family, which contains the collision count: every order other than Shannon's obeys rules 1, 2 and 4 and fails rule 3 (reviewer's addition). So within that family, rule 3 alone selects lushness. It is a requirement on the ranking of whole records. Other orders describe costs, production and limited records ([which order measures lushness](2026-12-26-which-order-measures-lushness.md)).

### Which premises carry the weight

- **Rule 2** carries the ethics. The note asks whether such a package is always preferable, "even when it lacks an ability found on the other side?" The theorem reduces every strict comparison to this case. It does not answer the question for a named ability.
- **Rule 3** selects the count.
- **Rule 1** carries the step from many copies to one. If only that last step is refused, A still beats B in every large enough batch, and the opposite verdict for one copy is already excluded.

### How it relates to earlier notes

- [Note 11](2026-12-13-one-draw.md) uses a complete and continuous ranking. This theorem needs neither. Its rule 3 is stronger than note 11's [one-draw test](../claim/one-draw-test.md) in one way: the fixed-chance event may be linked to the background, and the proof uses that.
- [Note 7](2026-12-13-substrate-and-neutrality.md) gets the order from a tie between equal-chance placements. Here no tie is assumed.
- [Note 52](2026-12-15-replacement-and-reserve.md) shows what one supply can deliver for another. Rule 2 does not need delivery: seven equal answers cannot give three equal answers in one deterministic step.
- [The later note](2026-12-21-strict-order-from-one-bit.md) replaces rules 2 to 4 with a rule about small average bills, and all three then follow. Given rule 1, the two sets of premises are equivalent on a common domain (reviewer's observation).

### Limits

The theorem compares records at one finite end. For an ongoing comparison with a positive limiting lead, it gives the verdict at every late enough deadline. To take that as the verdict for the whole future is a further step. The auxiliary copies test a rule. They are not equipment that a real chooser has.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound. The reviewer followed both proofs, including the constants and the order of choices, and found no gap. `verify.py` was read first and run on a copy. Its output matches `checks.txt`, apart from a title and a closing line added to that file. Separate code reproduced the chances of the rare classes and the collision figures. This entry covers part I only.

### Sources

Working note by Astra 6.3, an AI system. These are not the author's words.

- [`One-Field-r1/One_field.md`](../../../research/One-Field-r1/One_field.md), part I (sections 1 to 5): the rules, both proofs and the rival.
- [`One-Field-r1/verify.py`](../../../research/One-Field-r1/verify.py): checks of the class counts and the rival.
- [`One-Field-r1/checks.txt`](../../../research/One-Field-r1/checks.txt): recorded output.
