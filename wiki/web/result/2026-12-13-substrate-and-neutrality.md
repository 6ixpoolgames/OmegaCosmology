# Which differences count, and when is lushness unique?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-13-substrate-and-neutrality.html)

> A weak probe tests which physical records can consistently be excluded. An extra fair draw tests which rules for ranking their breadth remain possible.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Supports:** [The substrate argument](../claim/substrate-argument.md), [Universal admission](../claim/universal-admission.md), [Lushness](../concept/lushness.md)

**In brief (paraphrase).** A machine can supply one fresh fair draw on a single history with probability one half, or on two histories with probability one quarter each. Its chance of operating is identical. If such placements always tie under matched conditions, a small set of further assumptions fixes the [lushness](../concept/lushness.md) ordering on finite histories. Deciding which histories enter the comparison comes first.

### The smallest complete record

Fix a present, a finite horizon and a physical description. Group two histories together whenever they agree in every admitted [consequence](../concept/consequence.md) for every participant. Include relations, the arrival of new participants and the loss of old ones. Call the resulting record $R$.

Every answer can be recovered from $R$. Any record that preserves all the answers must distinguish every pair of classes in $R$. This states the [substrate argument](../claim/substrate-argument.md) precisely. The proof shows only that the coarsest complete record exists and is unique up to relabelling.

To identify it with the full physical history $X$, every physical difference must change the course of some admitted participant or relation. This is a substantive premise. At a fixed horizon the accounting is exact.

$$H(X)=H(R)+H(X\mid R).$$

The last term measures how much physical breadth remains after all admitted consequences are specified. If it differs between options it can change their ranking. Even when it vanishes, greater breadth gives no guarantee to an individual interest. Moving from a 90% chance of recovery to 50% increases binary entropy.

### Can thermal noise count for zero?

Let a fair switch agree with a fair thermal fluctuation 51% of the time. Count the switch as an ordinary bit and give the fluctuation zero breadth under every distribution. Counting the switch first gives one bit. Counting the fluctuation first and then the conditional switch gives **0.999711442 bits**. The same joint record has received two totals.

The stronger [admission](../claim/universal-admission.md) result allows an arbitrary continuous breadth rule for the fluctuation, zero at certainty. Require the same marginal rule in every context, including conditional branches. Allow either division first, with mean conditional breadth for the remainder. On a compact family closed under the resulting conditional laws, suppose a calibrated binary probe is informative at every uncertain distribution. Then the fluctuation must receive its full Shannon breadth.

One correlation alone rules out a fixed zero. Extending the conclusion to all distributions needs the wider test family. If probes distinguish only classes, the calculation leaves differences within each class open. A critic interested only in the switch can consistently credit the fluctuation with the information it supplies about the switch. That credit varies with the coupling even at a fixed fluctuation distribution. The critic has declined context-independent admission.

### Three routes to the count

For a declared finite record, three separate arguments recover the Shannon ordering. Each makes a different demand.

* **A change confined to one history.** Take a count that is continuous, ignores labels and counts $m$ equal histories as $m$. Suppose splitting a history of probability $x$ into $m$ equally likely continuations changes the effective count by a factor depending only on $x$ and $m$. Splitting every history multiplies the count by $m$. Comparing the product of factors before and after grouping two histories forces the logarithm of the factor to be additive in $x$. Continuity gives $x\log_2 m$ bits. Refining rational probabilities to equal pieces then fixes the count at $2^H$.
* **Dependence.** At fixed marginal laws, require the independent pairing to be at least as broad as any dependent pairing. With a continuous, complete, transitive ordering on finite distributions, relabelling invariance, irrelevant impossible outcomes, cancellation of common independent backgrounds and a fair draw preferred to certainty, this fixes every Shannon comparison.
* **Equal chances.** Allow a fresh uniform draw on either of two equally probable events in the same tree. Keep old records, costs and further effects fixed. Require the placements to tie. On finite trees closed under the requisite products and refinements, also require continuity, a complete transitive order, cancellation of independent backgrounds and uniform trees ranked by their number of histories. This again fixes the ordering. Counting uniform outcomes literally and multiplying counts for independent repetitions fixes the scale.

### An anonymous rival

Start with probabilities $(1/2,1/4,1/4)$. The two placements in the opening example give different answers under the inverse probability that two independent draws coincide.

| Who gets the fair draw? | Final probabilities | Lushness | Inverse collision probability |
|---|---|---:|---:|
| The single history | Four quarters | 4 | 4 |
| Both smaller histories | One half and four eighths | 4 | 3.2 |

### How a placement tie fixes an order

Make three independent copies of a $(2/3,1/3)$ lottery. Keep a uniform index from 1 to 3. At each position, toss a fair coin if that copy took the more probable branch. The result has $3^3\times3=81$ equally likely histories. Now move each coin's trigger to the event that the index differs from its position. Every trigger still has probability $2/3$. Exactly two coins run, independently of the copies. Thus the three original lotteries with a uniform twelve-way background tie 81 uniform outcomes. The same construction works with a common denominator for any two rational laws. Continuity extends the comparison to real probabilities.

**Interpretation (compiler).** Both rules in the table ignore names. The extra premise is neutrality about where the opportunity lands. [The one-draw test](2026-12-13-one-draw.md) asks what rejecting that tie entails. For [rates and offsets](2026-12-13-rate-and-failure.md), passing from finite comparisons to an indefinite future also needs a rule for late horizons. Neither the record nor its measure supplies the ethical direction.

**Note, 14 Dec 2026 (compiler).** Research note 12 gives a fourth route to the Shannon count, through an observer premise, in [its own entry](2026-12-14-observer-and-grouping.md). It is not part of this result.

**Later work (15 Dec 2026, compiler).** [Research note 52](2026-12-15-replacement-and-reserve.md) reaches the Shannon ordering by another road: in large batches, four quarters and one half with four eighths can each do the other's job at vanishing cost per copy. One copy still needs half an outside choice on average.

**Later work (21 Dec 2026, compiler).** For a smooth rule, [much less than the dependence premise is enough](2026-12-21-common-present.md): a slight tie between two independent records earns nothing extra, to first order.

**Later work (26 Dec 2026, compiler).** The inverse collision count is order two, and orders differ in what they are for. [One note](2026-12-26-which-order-measures-lushness.md) separates a cost set by a second clock, whole-history lushness and the weight a limited record holds. [Another](2026-12-26-the-present-surface-and-the-count.md) shows that order one is the only order whose shares stay fixed whatever is recorded later. The routes above fix order one for whole histories judged from the present. A fixed final boundary in the question keeps the other orders open.

### Limits

The tests compare abstract trees, including auxiliary product worlds that no agent need be able to build. A ranking confined to a few real options can have many extensions. A rule that values the date of a fork can reject the uniform-history rule. Reversing the whole order keeps every tie, so the direction of preference is a separate claim.

### Sources

Research notes by Astra 6.3, written up by Sol and checked by Codex (all AI systems). These are not the author's words.

Research notes 4–7, 13 December 2026. *Universal admission from consistent counting* gives the probe test. *Is lushness unique?* gives the first two counting arguments. *The substrate of unrealised value* identifies the sufficient record. *Which futures get the extra possibility?* derives the placement result.
