# Does a relation have a preferred side?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-no-preferred-observer.html)

> A report about a source and the source itself share one amount of information, the same from either side. If a reading is judged by the differences it can make through that relation, a private detail of the source cannot change its price. The ranking of readings is then the same in both directions, with no need for a cause to run backwards.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-22

- **Depends on:** [Can plain comparisons fix the exchange rate?](2026-12-21-ranking-without-a-rate.md), [Can a rival count stay consistent?](2026-12-21-tests-of-the-count.md)
- **Needed by:** [Can one local test settle the whole order?](2026-12-21-one-local-test.md)
- **Supports:** [Lushness](../concept/lushness.md), [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**New here? Start with this**

A thermometer reads the temperature, but it cannot change it. Is the information they share the same from both sides? Yes, and no backward cause is needed to show it.

**A private detail changes nothing that the report can do**

![Left: a source with two equally likely states, yes and no, and a report that names the state. Right: the same, but the yes state now has two private sub-cases of one quarter each. Both sub-cases give the report yes. The report still carries 1 bit on both sides. A rival count raises its price from 1 to 1.029.](../../assets/figures/web-result-2026-12-21-no-preferred-observer-1.svg)

The report can do exactly the same things before and after the split. The shared information stays at 1 bit. A rival count that scales by the size of the source raises its price, although nothing that the report can do has changed.

- **What it is** A proof that the shared information between a source and a report ranks the same from either end.
- **Why it matters** An earlier proof assumed this symmetry. Here it follows from one plain rule about what a reading is worth.
- **What you must accept** A reading is judged by the differences it can make through the relation. A detail private to the source adds nothing to its price.

Where it matters in the argument: [measurement](../../path/4-measurement.md). The full entry follows.

**In brief (paraphrase).** A working note of 21 December 2026 (Astra 6.3, an AI system, with Sol, also an AI system) asks whether the source or the report is the preferred observer of a relation. **Neither is. If a private detail of the source cannot change the price of a reading, every strict comparison of unequal amounts of shared information survives when the two ends change places.** This holds across different questions, and for a sensor that cannot act on what it reads.

### What is shown, and under what conditions

A *relation* is a finite joint table of chances for a source $X$ and a report $S$.

- **Which differences the report can carry.** Two states of the source make the same difference through the report exactly when they give the same chances to each report. Group the states by this rule. No response that uses only the report can tell the states in a group apart. A test of one report value separates any two groups. So this grouping is the coarsest one that keeps every such consequence.
- **The shared core.** Group the reports by the same rule from the other side. Then the table factors exactly: $P(x,s)=M(a,b)\,P(x\mid a)\,P(s\mid b)$, where $a$ and $b$ are the groups. The core table $M$ is the same object from both ends. Exchanging the ends only transposes it.
- **A picture of every yes-or-no question.** Each question about the source gives a point: its chance of a yes together with each report. All such points form one shape. Splitting a state into private sub-cases leaves the shape unchanged. The shape gives back the grouped rows exactly.
- **The premise.** If a source detail changes no response that the report allows, it gives no reason to change the price of the reading.
- **The theorem.** Keep the premises of the ordinal proof: transitive strict verdicts, a scale set by occasional perfect readings, and the consistency test of [stepping back](2026-12-21-tests-of-the-count.md). Use the premise above in place of any rule that exchanges the two ends. Then readings rank strictly by the shared information
  $$I=\sum_{x,s}P(x,s)\log_2\frac{P(x,s)}{P(x)P(s)},$$
  for the same question and across different questions. This sum is unchanged when the table is transposed. So the ranking is the same in both directions. Exact ties get no verdict.

The step across questions is short. Put $X$ and another source $Y$ side by side as one source. To the reading of $X$, $Y$ is a private detail, so its price stays the same. Within the one source, the ranking by shared information is already known.

### A second route

The note gives a second proof (by Sol) that keeps the ranking for one question and adds two rules instead:

1. Some chance of a perfect answer beats a report that says nothing, even about another question.
2. Adding the same independent experiment to both sides keeps a strict verdict. Removing the same empty report from both sides keeps one too.

A short chain of three comparisons then gives the strict order across questions.

### Which premises carry the weight

- **The price of a reading comes only from the relation.** This is the decisive premise. Without it, a rival passes every other test: shared information multiplied by a factor that depends on the source. In the picture above, that rival raises its price from 1 to 1.029. In a second case, one common unread fair coin, added to two perfect readings, reverses the rival's verdict (1.249 against 1.307 before; 1.189 against 1.188 after).
- **The value of a world is the value of its full distinctions.** This turns the order of readings into the order by [lushness](../concept/lushness.md), since a perfect reading of a record scores its entropy. The note states this as a proposal about value.
- **Sharing is not control.** The ranking is about one table of chances. A sensor can share one bit with the temperature and still have no power to change it. The note makes no claim that causes run both ways.

The premise does not erase a fact. A private coin that changes the world still counts in the full history. It only adds nothing to the price of this report.

### How it relates to earlier notes

- The ordinal proof of the same date assumed a symmetry between the two ends. That proof notes this alternative, for an independent extra source only. This note gives the reason for that alternative: the shape of all yes-or-no questions does not change.
- [Consistent from the start](2026-12-21-tests-of-the-count.md) ranks readings of one question. This note carries that ranking across questions.
- [The observer principle](../claim/observer-principle.md) is a different premise. It concerns what is left to learn about one question. This note concerns which end of a relation is the observer.

### Independent review (22 Dec 2026)

Reviewer's assessment, not Astra's: sound, given the premises. The grouping, the factorisation, the shape of all questions and both routes across questions were followed by hand. `verify.py` was read first, run on a copy, and matches `checks.txt` exactly. Separate code checked the factorisation on 400 tables, recovered the grouped rows from the shape alone, and reproduced every number above. The ranking for one question rests on [the ordinal proof](2026-12-21-ranking-without-a-rate.md), which a separate review also found sound.

### Sources

Working note by Astra 6.3, an AI system, with Sol, also an AI system. These are not the author's words.

- [`Relation-and-Observer-r1/Relation_and_observer.md`](../../../research/Relation-and-Observer-r1/Relation_and_observer.md): grouping, factorisation, the shape of all questions, the premise and the theorem.
- [`Relation-and-Observer-r1/Boundaries.md`](../../../research/Relation-and-Observer-r1/Boundaries.md): the second route, the rival and its two failures.
- [`Relation-and-Observer-r1/verify.py`](../../../research/Relation-and-Observer-r1/verify.py) and `checks.txt`: checks and recorded output.
- [`Ordinal-Exchange-r1/Ordinal_exchange.md`](../../../research/Ordinal-Exchange-r1/Ordinal_exchange.md) and `Limits.md`: the ordinal proof this note builds on.
