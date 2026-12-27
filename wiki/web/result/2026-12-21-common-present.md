# What does it cost to move a chance?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-common-present.html)

> A proof that starts from small shifts of chance. If only the chances of a history count, and tying two unrelated records together earns nothing extra, then every strict verdict of lushness follows. It needs no repeated copies of the world.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Needed by:** [Can one local test settle the whole order?](2026-12-21-one-local-test.md)
- **Supports:** [Lushness](../concept/lushness.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

Move a little chance from a likely future to an unlikely one. How much more can follow? If the rules below hold, there is only one answer, and it gives lushness.

**Two different results, one chance**

![A two by two table for two independent devices. Each gives a likely result with chance two thirds and an unlikely one with chance one third. Both likely: 4 in 9. Both unlikely: 1 in 9. The two mixed results, one of each kind, each have chance 2 in 9 and are highlighted.](../../assets/figures/web-result-2026-12-21-common-present-1.svg)

A small shift from one shaded result to the other makes one device more even and the other less even. If the shift has no effect, the two changes cancel. So odds of 2 to 1 count the same on both devices.

- **What it is** A proof that starts from small shifts of chance. Odds multiply and effects add, and only a logarithm does both.
- **Why it matters** It needs one extra device, and no repeated copies of the world. A life or a planet happens once.
- **What you must accept** Only the chances count, not what a future contains. And tying two things together earns nothing extra of its own.

Where it matters in the argument: [measurement](../../path/4-measurement.md) and [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A working derivation of 21 December 2026 (Astra 6.3, an AI system) starts from the effect of a small shift of probability. **Under the premises below, a move from a history of chance $p_i$ to one of chance $p_j$ has an effect proportional to $\log_2(p_i/p_j)$. That is the slope of Shannon entropy. It follows that a record with strictly more [lushness](../concept/lushness.md) ranks strictly higher.** The logarithm is a conclusion. No score, no tie verdict and no repeated copies are assumed.

### The premises

1. **Smooth.** Small shifts of chance have a direction, better or worse, that changes smoothly.
2. **Anonymous.** A shift between two complete histories of equal chance has no first-order effect, whatever the histories contain.
3. **Independent background.** An unrelated second record does not change whether a shift in the first is good or bad.
4. **Direction.** A shift from a history to one half as likely is good, in at least one case.
5. **Relation.** Take two independent records. Tie them together slightly, without changing either one's own chances. The two opposite ways to do this rank alike to first order.
6. **Test range.** The rule covers a four-outcome record beside a three-outcome record, at all positive odds. It must also cover the complete record as if it were one of these.
7. **Paths.** The ranking is transitive, and a change of names never changes it. If each small step of a continuous path is an improvement, the end beats the start.

### The proof in four steps

1. Set the two records to equal odds, as in the figure. Two mixed results then have equal chances. By premise 2, a shift between them does nothing. By premises 3 and 5, its effect is the first record's effect less the second's, each on its own positive scale. So the two match.
2. The scales depend on the settings, but not on which cells are compared. A ratio of two effects removes them. So the ratio depends on the odds alone.
3. Moving chance from A to B and then to C is one move from A to C. So $F(rs)=F(r)+F(s)$. With smoothness, only a logarithm fits.
4. Any two finite records can be joined by a path on which entropy always rises, after a change of names. Premise 7 turns the small steps into a verdict.

### Why accept the relation premise?

The note proves a supporting fact. Someone sees one record and uses it to choose an action whose payoff depends on the other. For any fixed list of actions, a slight tie between the records helps them equally in either direction. So no fixed use of this kind can explain a taste for one direction.

The fact covers the simplest tie, which touches two results on each side. With three equally likely results each and the task "guess the other", a tie towards matching helps twice as much as an equal tie against it (reviewer's example). The proof is not affected, because premise 1 builds each larger tie from simple ones.

### What a critic can still refuse

| Rival rule | Premise that it breaks |
|---|---|
| The Rényi and Tsallis families, with the collision count (other orders; each suits its own job, see [which order measures lushness](2026-12-26-which-order-measures-lushness.md)) | Relation |
| [Lushness plus a small share of the collision count](https://omegacosmology.fyi/web/result/2026-12-22-one-shared-test.html#a-rival-with-a-very-small-premium) (one rare common coin reverses its verdict) | Relation |
| Lushness plus a value for what each history contains | Anonymous |
| Lushness that counts one record twice | Anonymous |
| A rule that changes with an unrelated record | Independent background |
| Less lushness is better | Direction |
| Lushness plus a bonus for each possible outcome, however unlikely | Paths, at zero chance |

So two ethical questions remain, and not only one. The note names the first: can an arrangement carry a premium of its own, after all its effects are counted? A critic who says that the content of a history matters needs no such premium. They refuse premise 2, which the note itself calls "a commitment" for histories with different causal roles.

A worked case: setting A gives chances (0.70, 0.10, 0.10, 0.10), and setting B gives (0.49, 0.49, 0.01, 0.01). Lushness prefers A, 1.357 bits to 1.141. The collision count prefers B, 1.058 to 0.943.

**The author's words (compiler's reading).** The author has not been asked about these premises one by one.

- On content, about the count: "It doesn't differentiate between things we do or don't care about." (`chat, 2026-12-21`, K5). This is premise 2 as a property of the count. Whether the *ranking* should share it is the thesis.
- On the arrangement: "If the arrangement wins by rate then that arrangement is infinitely more lush given infinite time no?" (`chat, 2026-12-21`, K12). A lasting effect of an arrangement is already in the count. Also, a fixed bonus must in the end lose to a steady lead in lushness. So the critic needs a bonus that grows without limit. K12 does not choose between counts ([a sharper case](https://omegacosmology.fyi/web/result/2026-12-21-tests-of-the-count.html#where-the-count-still-matters)). Repeat the worked case on every tick: A leads by rate in lushness, and B leads by rate in the collision count.

### A chooser with few controls

[Local agreement is not always enough](2026-12-21-adjustability.md). The note gives a device with one dial. Lushness is highest in the middle. A rival rule agrees with lushness on every small turn of the dial, yet it reverses some verdicts between the two sides. The only route from side to side goes up and then down.

On such a dial, small steps settle any two settings on the same side, and they show that the middle is best. The two sides can be compared directly, by their lushness. To *derive* that verdict from small steps, the same rule must also hold for laws that the dial cannot reach. That is a demand on the rule. It gives the chooser no new power.

### How it relates to the earlier roads

- [Note 5](2026-12-13-substrate-and-neutrality.md) requires that independence is never less broad than dependence. For a smooth rule that implies premise 5, and premise 5 asks for less.
- [The observer principle](../claim/observer-principle.md), [the placement tie](../claim/placement-tie.md) and [the one-draw test](../claim/one-draw-test.md) are different premises. Each reaches the same order with its own companions.
- [A later proof the same day](2026-12-21-three-histories.md) needs a verdict only on changes to three histories at a time. Combined with this one, it uses the relation premise at a single setting.
- [Note 52](2026-12-15-replacement-and-reserve.md) and the general form of [the exchange argument](2026-12-21-strict-order-from-one-bit.md) use many copies. This road uses none.
- [A later note](2026-12-21-one-local-test.md) weakens premise 5. Opposite ties need not rank alike to first order. Their verdicts need only not split, and only near even odds. The note also gives a proof with no score.

The note also splits lushness, in bits, in two exact ways: by the room in each branch, and by the loss at every fork. Both are identities, and neither carries ethical weight.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: the theorem is sound, with caveats on its reading. The reviewer followed each step of the proof by hand. `verify.py` was read first, run on a copy, and matches `checks.txt`. Separate code confirmed the rivals in the table, the paths from hard endpoints, the dial and both identities.

### Sources

Working derivation by Astra 6.3, an AI system. The dial example is credited there to Sol, also an AI system. These are not the author's words, except where the author is quoted by item number.

- [`Common-Present-r1/Universal_law.md`](../../../research/Common-Present-r1/Universal_law.md): premises, proof, dial, identities and the worked case.
- [`Common-Present-r1/verify.py`](../../../research/Common-Present-r1/verify.py): exact and numerical checks.
- [`Common-Present-r1/checks.txt`](../../../research/Common-Present-r1/checks.txt): recorded output.
- `chat, 2026-12-21` (K5) and `chat, 2026-12-21` (K12).
