# Can a lusher world lose the ability to value anything differently?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-value-drift.html)

> In a world that gains one workshop a generation, where each new workshop copies its answer to every conflict from a working one, the course with the most lushness at every horizon almost surely ends with one set of answers that nothing left can change, although a course that keeps every answer available for ever starts from the same present; any steady extra yield from disagreement reverses the verdict there.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Who can change what counts as success?](2026-12-14-revision-of-ends.md)
- **Needed by:** [Can ends that change separately create the information that makes them productive?](2026-12-26-how-ends-become-informative.md)
- **Supports:** [Proof, falsification, and open challenges](../concept/proof-and-falsification.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md)
- **Challenges:** [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**In brief (paraphrase).** Research note 50 (Astra 6.3, an AI system) asks whether the course with the most lushness can cost a world its ability to adopt different ends. Nobody in its model disapproves of an end or takes control. Each new workshop copies its standards from existing ones, and a free choice of teacher is fresh breadth. **If one workshop is added each generation, the course with the most lushness at every horizon almost surely ends with a single set of standards and no working source of any other. A course that keeps every standard available for ever starts from the same present, and trails by a number of bits that grows without bound, though slowly.** This needs standards that can only be copied from a working source, and disagreement that yields nothing of its own. It is not a refutation: the note gives no independent reason to prefer the smaller count.

**In the book (15 Dec 2026, compiler).** The version with two standards is in `manuscript (12_The_last_word)` §12.4 and `manuscript (18_Correction)` §F.2 to §F.4: one new workshop each generation, and one chance in 1,024 that both remain after ten rounds with two workshops.

Worked example: [One more workshop](../../examples/one-more-workshop.md).

### What is shown, and under what conditions

**Conditions.** A workshop holds an answer to each of $m$ conflicts: which of two incompatible results it protects. By [note 36](2026-12-14-revision-of-ends.md)'s test this is an operative end: the workshop keeps protecting that result when the routes to it are exchanged. Two founders disagree on every conflict. Generation $t$ has $n_t$ workshops, on a schedule and supplies common to every course. Each new workshop takes each answer from one existing workshop, by perfect copying; no answer can be written any other way: "Knowledge of the lost answer does not give a controller a fabrication port." The score is the Shannon entropy of the record of which workshop supplied each part, under the book's volume order (`manuscript (10_The_ethical_step)` §10.5, `manuscript (14_Counting)` §B.5).

- **One best course.** Choosing every source independently and evenly earns $m\,n_t\log_2 n_{t-1}$ bits in generation $t$, the most possible at every horizon. No other course ties it throughout.
- **When the alternatives go.** On that course, the chance $u_T$ that a conflict still has both answers lies between $Q_T=\prod_{t\le T}(1-1/n_t)$ and $2e^3Q_T$. So every conflict is settled, almost surely, exactly when $\sum 1/n_t$ diverges. With two workshops throughout, $u_T=2^{-T}$. With one more each generation, $Q_T=2/(T+2)$: the chance tends to zero while the fresh bits per generation keep growing. With numbers that double, both answers last for ever with positive chance (at least 0.5776).
- **The price of protection.** Keeping both answers for certain costs at least $-\log_2u_T$ bits a conflict, and one explicit course, which needs no deadline, pays at most $-\log_2Q_T$. That is exactly $T$ bits with two workshops, about $\log_2((T+2)/2)$ with one more each generation, and bounded for ever with doubling.
- **Nearly best is not safe.** Where that price grows without bound, every course whose shortfall stays small beside it loses the alternatives almost surely.
- **If disagreement earns something.** Let a live disagreement enable extra work. With two workshops, protection wins in the long run only if it earns more than one bit a generation. With one more workshop each generation, "any fixed positive net additional rate" eventually pays.
- **Copying errors.** A fixed error rate keeps bringing lost answers back. If copying improves fast enough (stipulated, not derived), a lost answer can return at any date, yet almost surely one answer is left alone in the end.

| Generations, one workshop added each | Bits so far, one conflict | Chance both answers remain | Bits given up to keep both for certain |
|---:|---:|---:|---:|
| 14 | 428.6 | 17.2% | 2.64 |
| 62 | 10,909.5 | 4.55% | 4.61 |
| 254 | 239,159.9 | 1.16% | 6.60 |

### Worked example: two workshops, ten conflicts

Workshops A and B disagree. Two successors each choose a teacher by a fair draw, so the record is AA, AB, BA or BB: two bits. After AA or BB the disagreement is over, yet two bits a generation go on, because it still matters physically which workshop did each job. Always copying one from each allows only AB or BA: one bit, and both answers survive. Over ten conflicts and ten generations the free course records 200 bits and, with chance 99.03%, leaves one complete set of answers. The protecting course records 100 bits and keeps all 1,024.

### Limits

**From the note.** The breadth of the record can stay at its maximum while the set of standards a later present can still install shrinks to one. The **write restriction** is "substantial": if mature workshops can revise their standards from scratch, "extinction of a template is no longer loss of a value option." If only the answers are recorded, and not who supplied them, agreement earns nothing and, with two workshops, protection wins. The second foundation "still has bearers"; their "ability to choose differently about what counts as success can be gone", and whether that has standing of its own is "precisely the disputed question". A reversal of the thesis would need an independent reason, which "Neither the inheritance calculation nor a dislike of the winning end can supply".

**Interpretation (compiler).** In [note 46](2026-12-15-when-play-ends.md) play itself could end; here it continues and grows, and what goes is the chance of wanting otherwise. Note 36 priced a centre's veto over ends; here no one holds a veto, so an objection cannot rest on domination. Nor is this a tie: unless numbers grow fast, the count prefers the course that loses the alternatives by an unbounded margin.

**What the book leaves out (compiler).** Book I v5.2 does not say that the result needs slow growth. Where the number of workshops doubles each generation, both answers can last for ever (see the conditions above and the review below).

The book makes this pressing. Its [second foundation](../claim/caring-that-caring-can-continue.md) "includes the appearance of new interests and new bearers" (`manuscript (02_Caring_can_continue)` §2.3). Here new bearers keep appearing; on these conflicts, new ends cannot. The book also names the rival view that would object. That view gives standing to "the last power to revise a purpose, whoever exercises it and whatever the purpose", and "Value uncertainty alone cannot dispose of it." (`manuscript (10_The_ethical_step)` §10.5) But the book gives no sufficient reason to prefer the smaller count. The [thesis](../claim/thesis-proposal.md) stays argued, and open on sufficiency.

The author's stated case for [plurality](../claim/plurality-over-monoculture.md) is not touched. It rests in part on what unlike things can open: "2 unique things has the potential to be better than 2 of the same thing" (14 December 2026, `chat, 2026-12-14`, F1). The model first sets that yield to zero; where numbers grow by one a generation, any steady yield is enough.

**Later model (26 Dec 2026, compiler).** In a model with a hidden, drifting coupling between two workshops, ends revised separately can build the match between them, and one controller can also reach the best rate ([how ends become informative](2026-12-26-how-ends-become-informative.md)).

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The reviewer recomputed the survival chances (in exact fractions, two ways), the protection costs, the known-deadline optimum and the copying-error bound; each derivation followed is valid.

- **The headline's world grows slowly.** Adding one workshop a generation sits near the borderline. Where numbers double, a conflict stays open for ever with chance about 0.787 on the best course, ten all together with chance 0.09 (reviewer's computation).
- **In the growing world the verdict is fragile.** With 0.1 bits a generation from live disagreement, the protecting course leads the free one from generation 54; with 0.01, from about 850.
- **The whole score is the draw of teachers.** If a choice's own randomness did not count as breadth, protection would cost nothing.

### Waiting on the author

1. **Answered in part (15 December 2026).** *Caring goes on and grows and nobody has taken control, but no end other than the inherited one can be adopted any more. Is something lost that caring that caring can continue protects?* The author: "Do the carers care they can't choose? That deforms the field no? If the field can't derform then that's determinism, lushness 1." (`chat, 2026-12-15`, H4). The compiler's reading:
    - *If the carers mind.* If they act on it, the field changes, and the count includes that. It need not take their side. In the growing world it does if live disagreement then adds any steady extra yield.
    - *If the field cannot change.* One possible history has lushness 1, which is zero bits. That is right, but this model is not that case. It stays full of fresh differences while the ends settle.
    - *If nobody minds.* That is this model: nobody in it disapproves of an end. The wheat of 1900 in an earlier draft is a parallel (`manuscript (01_Value_requires_valuers)` §1.1). Nobody wanted it, and the loss was still real, because the difference could still matter somewhere. The reply that fits the thesis is that such a loss is real, is already counted as closed histories, and can be outweighed.

    **Still open:** the second foundation includes "new interests and new bearers" (`manuscript (02_Caring_can_continue)` §2.3). Those who never come to be cannot mind. Is the loss of their ends more than the histories that it closes? If that is reason enough to prefer the smaller count, note 50 is a strict reversal and the thesis is false. If not, the thesis protects a variety of ends only for what the variety yields.
2. **Settled (15 December 2026).** *Once the sources agree, does it still count as breadth which of them supplied a part?* Yes: it is a recorded draw, and each one adds its bit. The author: "Consequence is a primitive for a reason. It opens no further future. It adds its bit and that's that." (H5). So the verdict stands as the note gives it (compiler).

### Sources

Research note 50 (Astra 6.3, an AI system). These are not the author's words.

- [`Value-Drift-r1/Value_drift.md`](../../../research/Value-Drift-r1/Value_drift.md): the inheritance model, the best course, the price of protection, the yield of disagreement, copying errors and the scope.
- [`Value-Drift-r1/checks.txt`](../../../research/Value-Drift-r1/checks.txt): the finite checks.
- `chat, 2026-12-15`: the author's answers of 15 December 2026, quoted above.
