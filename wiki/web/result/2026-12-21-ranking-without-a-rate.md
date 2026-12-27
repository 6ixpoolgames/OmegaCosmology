# Can plain comparisons fix the exchange rate?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-ranking-without-a-rate.html)

> Rank readings by strict comparisons only. If a verdict survives a step back, every reading has a place against a perfect reading given by chance, and reader and record can change roles, then readings rank by the bits of lushness that they resolve. If the change of roles also works between different questions, readings of different fields rank by lushness. A counterexample shows that this last step is needed.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-23

- **Depends on:** [Can a rival count stay consistent?](2026-12-21-tests-of-the-count.md), [What do opposite goals have in common?](2026-12-21-what-all-ends-share.md)
- **Needed by:** [Does a relation have a preferred side?](2026-12-21-no-preferred-observer.md)
- **Supports:** [Lushness](../concept/lushness.md), [The observer principle](../claim/observer-principle.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

Is a full reading of one field worth more than a full reading of another? Plain "better or worse" verdicts settle it. The rate of exchange between fields is lushness, if the reader and the record can change places.

**Two rules agree on every single question, but not across questions**

![Bar chart. Field A has chances 49, 49 and 2 percent; field B has 75, 12.5 and 12.5 percent. The lushness count gives a full reading of A 1.121 bits and of B 1.061 bits, so A ranks first. A rescaled rule gives A 1.249 and B 1.307, so B ranks first.](../../assets/figures/web-result-2026-12-21-ranking-without-a-rate-1.svg)

Field A has chances 49%, 49% and 2%. Field B has 75%, 12.5% and 12.5%. Both rules give the same verdict on every comparison about one question. Only the change of roles between different questions tells them apart.

- **What it is** A proof that strict verdicts alone fix how readings rank, first for one question and then across questions.
- **Why it matters** No score, logarithm, average or verdict on ties is put in. The exchange rate between fields comes out, and it is lushness.
- **What you must accept** That reader and record can change places, also between different questions. A later note puts a plainer rule in its place.

Where it matters in the argument: [measurement](../../path/4-measurement.md) and [the thesis](../../path/7-thesis-and-refutation.md). The full entry follows.

**In brief (paraphrase).** A working theorem of 21 December 2026 (Astra 6.3, an AI system, "developed with Sol") ranks readings with strict comparisons only. **Four plain rules force the order by mutual information for readings of one question. A fifth rule, a change of roles between different questions, fixes the exchange rate: full readings of different fields rank by [lushness](../concept/lushness.md).** No verdict on ties is needed.

### What is shown, and under what conditions

A *reading* is a record $S$ about a finite *target* $X$, given by their joint table of chances. A *benchmark* gives a perfect answer with chance $t$ and a blank otherwise.

1. **Strict comparisons.** Strict verdicts are transitive. Names, impossible cases and readings that can each be made from the other change nothing.
2. **Calibration.** A benchmark with a larger $t$ is better. Each reading has a boundary $c$: it beats every benchmark below $c$ and loses to every benchmark above it. Only a blank reading has $c=0$, and only a perfect one has $c=1$.
3. **Step back.** Two plans share a first reading and differ in one case only. A strict verdict in that case holds for the whole plan.
4. **Change of roles, restricted.** Two readings have the same target chances and the same signal chances. Exchange the roles of target and signal in both. A strict verdict survives.

**Result for one question.** For every reading,
$$c=\frac{I(X;S)}{H(X)},$$
where $I$ is the mutual information. So a strict lead in bits resolved is a strict win.

5. **Change of roles, full.** As rule 4, but only the target chances need to match.

**Result across questions.** With rule 5, any strict lead in $I$ wins, whatever the two targets are. In particular, if $H(X)>H(Y)$, a full reading of $X$ beats a full reading of $Y$. Conversely, the order by mutual information obeys all five rules.

### How the proof goes

1. A choice among readings by an independent draw has the average boundary. Replace each reading by a benchmark just below it, then just above it, and use rule 3.
2. Split a reading into its separate unresolved parts. This gives the boundary as "what was open, less the average still open after", for one concave count $B$. Rule 3 moves this from a uniform question to any prior.
3. Rule 4 implies that a common subdivision of the target cannot reverse a verdict.
4. Subdivision then forces $B$ to obey the grouping rule. Two labels that the subdivision leaves alone fix its unit. Only Shannon entropy obeys the rule.
5. For rule 5, put both questions inside one common record. There the fixed-question result applies. Exchange the roles, and drop labels that add nothing.

### Why each change of roles is needed

**Without rule 4.** Score a reading by the order-½ Rényi count, before less the average after. This score obeys rules 1 to 3. Take chances 33%, 34% and 33%. One test asks "first case?", the other "second case?". The second wins, 0.915 to 0.925. Split the first case into two equal halves. Now the first wins, 0.956 to 0.938. The score also breaks rule 4 directly (reviewer's check).

**Without rule 5.** Multiply the Shannon boundary by the order-½ count of the prior. This rule agrees with lushness on every comparison about one question, and it obeys rules 1 to 4. In the figure, reading A beats reading B about a common record. After the change of roles, the rule ranks B first. So rules 1 to 4 leave each question its own private rate.

### Which premises carry the weight

- **Calibration** carries the structural weight. It places every reading on one line against the benchmarks. It is not a verdict on ties, but it does work that continuity does elsewhere. The note says so, with an example where agreement of all decisions is too weak.
- **Step back** carries the form "before, less the average after". It is the rule of [the consistency test](2026-12-21-tests-of-the-count.md), for strict verdicts only.
- **The full change of roles** carries the ethical weight. It says that how much one record tells about another does not depend on which one is the question. Without it, each field may keep its own rate. [No preferred side](2026-12-21-no-preferred-observer.md) replaces both changes of roles with one plainer rule: a detail private to the source adds nothing to the price of a reading.
- **The last step** is to judge the opening of a field by what a full reading of it can tell apart. With that reading, every strict finite verdict of lushness follows. The author says of the count: "It doesn't differentiate between things we do or don't care about." (`chat, 2026-12-21`, K5). Whether the ranking of worlds should share this is the thesis (compiler).

### What is new

- [The consistency test](2026-12-21-tests-of-the-count.md) needed a complete and continuous ranking, a verdict on ties, agreement of all decisions, and the rule about later draws. This note needs none of these. It derives the rule about later draws from rule 4.
- That result fixed the order for one question. This note adds the exchange rate between questions, and the counterexample that shows what it costs.
- [Completing two records to one](2026-12-21-strict-order-from-one-bit.md) ranks different fields with copies and average bills. This road uses neither.

A rival could still use Shannon for readings and another count for whole worlds. The roads that rank whole records directly exclude it, for example [completion](2026-12-21-strict-order-from-one-bit.md). [One shared test](2026-12-22-one-shared-test.md) shows what such a rival must accept.

### Independent review (22 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. Every step of both theorems was followed by hand. `verify.py` was read first, run on a copy, and matches `checks.txt` exactly. Separate code reproduced both counterexamples. It found direct breaks of rule 4 for Rényi scores of orders ½, 2 and 3 and for the collision score, and reversals under subdivision for every Rényi order tried except 1. In 3,000 random trials the rescaled rule never broke rule 4, or rule 3 with an independent first draw. For rule 3 in general, the reviewer checked the short algebra by hand.

### Sources

Working theorem by Astra 6.3, an AI system, "developed with Sol", also an AI system. These are not the author's words, except where the author is quoted by item number.

- [`Ordinal-Exchange-r1/Ordinal_exchange.md`](../../../research/Ordinal-Exchange-r1/Ordinal_exchange.md): premises, the two theorems and the ethical step.
- [`Ordinal-Exchange-r1/Limits.md`](../../../research/Ordinal-Exchange-r1/Limits.md): the calibration premise, the subdivision rival and the rescaled rival.
- [`Ordinal-Exchange-r1/verify.py`](../../../research/Ordinal-Exchange-r1/verify.py) and [`Ordinal-Exchange-r1/checks.txt`](../../../research/Ordinal-Exchange-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-21` (K5).
