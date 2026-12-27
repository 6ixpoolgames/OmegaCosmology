# What would it take to do the other workshop's job?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-replacement-and-reserve.html)

> In large batches, the average number of outside binary choices a supply needs to deliver everything a rival would, on time, equals the largest shortfall in its lushness profile; if they can be borrowed and repaid, what is left over is the difference in final log lushness, and one added judgement then ranks such supplies by final lushness, ties included.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Needed by:** [What if the customer can ask a second question?](2026-12-15-follow-up-questions.md), [What does a guarantee cost?](2026-12-21-price-of-a-guarantee.md), [Can one extra fair answer fix the whole order?](2026-12-21-strict-order-from-one-bit.md)
- **Supports:** [The thesis, second reading: the proposal](../claim/thesis-proposal.md), [The lushness profile, and volume](../concept/lushness-profile.md), [Lushness](../concept/lushness.md)

**In brief (paraphrase).** Research note 52 (Astra 6.3, an AI system) asks what one supply would need in order to deliver everything a rival would have delivered, each signal on time, to customers free to use the signals as they like. **In large batches, the help it needs from outside on average, in binary choices per copy, is the largest amount by which its lushness profile falls short of the rival's at any date. If that help can be borrowed at the start and repaid at the end, what is left over is the difference in final log lushness.** With one added ethical judgement, the note argues that such supplies should be ranked by final lushness, ties included. The judgement is stated openly, not proved, and it covers only what passes through the service.

**In the book (15 Dec 2026, compiler).** This is the main result of chapter 7 (`manuscript (07_Replacement)` §7.1–7.3), with the proof in `manuscript (15_Delivery)` §C.1 to §C.4. `manuscript (10_The_ethical_step)` §10.5 then uses it as one support for the thesis.

Worked example: [Two laboratories](../../examples/two-laboratories.md).

### What is shown, and under what conditions

**Conditions.** A finite calendar of $T$ dates and two finite processes $X$ and $Y$ with known laws, which customers cannot influence. The replacement must reproduce the rival's whole joint law exactly, released in order. A converter sees only the supplier's record so far. Storage, routing, computing and time are free; each outside binary choice, however biased, costs one operation. Many independent copies run side by side and may be pooled. $H_X(t)$ is the entropy, in bits, of the record through date $t$.

- **The shortfall theorem.** Let $D$ be the largest value of $H_Y(t)-H_X(t)$ over all dates, counting zero at the start. For $n$ copies the least expected number of outside choices lies between $nD$ and $nD+\sqrt n\,K+2T$, where $K$ depends only on the two laws. So the cost per copy tends to $D$. The delivered law is exact at every $n$; only the cost is a limit.
- **Borrowing and repaying.** Advance $r$ fair choices per copy, and require $s$ back at the end, independent of everything delivered. The further cost per copy tends to $\max\{0,\ D-r,\ s-r-\Delta\}$, where $\Delta=H_X(T)-H_Y(T)$. The best net return is exactly $\Delta$.
- **Two different orders.** With no advance, $X$ can stand in for $Y$ only if its profile is at least as high at every date, so when profiles cross neither can replace the other. With a repayable advance, the final total alone decides.
- **A fixed stock.** If the only help is a fixed stock of fair choices and a small error is allowed, the error can be driven to zero above $D$ and is forced to one below it.

### Worked example: the workshop closed for installation

An old workshop yields two bits a shift. Its replacement yields nothing for four shifts, then three a shift. (Book I v5.2 has the same figures for two laboratories, `manuscript (07_Replacement)` §7.1–7.2; the workshops are from an earlier draft, `manuscript (09_Every_horizon)` §9.1.) Let the new one owe the old one's entire sequence. With fixed numbers of fair choices the figures are exact for a single workshop.

| Last shift | New workshop supplies | Owed | Advance needed | Balance after repaying |
|---:|---:|---:|---:|---:|
| 4 | 0 | 8 | 8 | −8 |
| 10 | 18 | 20 | 8 | −2 |
| 12 | 24 | 24 | 8 | 0 |
| 24 | 60 | 48 | 8 | +12 |

Without the eight-bit advance the new workshop defaults on the first shift, however long the lease. "A period without the reserve can still cost the entire contract."

Now take a tie. Four equally likely signals, and five with chances one half and four eighths, both hold two bits. A single copy of either still needs half an outside choice, on average, to imitate the other. For 100 copies the cost is 0.0398 a copy, and for 1,000 it is 0.0126.

### The step to value

The note adds a judgement: "Where everything at stake in two supplies passes through the service they deliver, give at least equal standing to a supply that can honour every undertaking of the other on the agreed terms." Prefer it strictly if it can also support a further independent line of work at a positive rate. The agreed terms are exact delivery, free conversion, an interest-free advance and costs counted per copy.

Given the theorem, the judgement ranks every pair by final log lushness, and a tie means equal standing because each side can do the other's job. The note claims no more: "It leaves the universal claim in §13.1 as the book's thesis." (The number is v5.1's. In v5.2 the claim is in `manuscript (10_The_ethical_step)` §10.5.)

### Limits

**From the note.** "Producing a message with the law of a harvest does not grow wheat." A thing can matter through its record, through what it causes or through what it was to undergo it, and only the first is covered. A forecast that customers can check against the world cannot be replaced by a random source with the right frequencies. "No credit market has been supplied to the universe." "The batch argument does not turn a unique life, a single seed or a solitary universe into repeated trials."

**What the book leaves out (compiler).** Chapter 7 states most of the conditions. It does not say that the advance must cost no interest. `manuscript (10_The_ethical_step)` §10.5 says that the result "extends the argument to entire sequences of answers", and does not repeat that it holds per copy, in large batches. The book also cites none of the standard results that the proof rests on (see the review below).

**Interpretation (compiler).** This is a positive argument for the ordering itself, on a stated domain. It bears on three rungs.

- **The count (`manuscript (06_Lushness)` §6.4).** Breadth in bits becomes the number of fair choices a supply can deliver, per copy in large batches. The two laws in the tie above are the ones [note 7](2026-12-13-substrate-and-neutrality.md) uses. Their collision counts differ (4 and 3.2), yet in bulk each can replace the other. This road to the Shannon count does not use [the observer premise](2026-12-14-observer-and-grouping.md).
- **Volume (`manuscript (10_The_ethical_step)` §10.5).** Volume is the right comparison when early shortfalls can be covered by an interest-free advance. Without one, the test is a profile at least as high at every date. Where the volume rule gives a verdict over an indefinite future, the winner's temporary shortfall is bounded, so one fixed advance per copy serves every horizon, each taken separately, with an average further cost per copy that vanishes in large batches.
- **Ties.** The equality clause of an earlier draft, v5.1, said that courses which tie keep equal value (`manuscript (13_Thesis)` §13.1). Book I v5.2 has dropped it. [Note 31](2026-12-14-ability-and-lushness.md) had to assume that comparisons at a tie are complete. Here a tie means mutual replacement, which gives a reason to say equal and not merely silent. That now goes further than the thesis, which does not need it: the author has ruled that an exact tie gets "No verdict" (`chat, 2026-12-15`, J1). The support for the strict ranking does not change. The note also grants free routing, and routing is exactly what note 31's shut line and the v5.1 draft's cut channel lack (`manuscript (14_Reversal)` §14.3). The argument does not reach those cases, nor the authorship at stake in the productive singleton (§14.4 there). The two settings in [note 29](2026-12-14-finite-pressure.md) that guarantee four and six months of service also tie here, because months of service are not a signal.

**Later work (15 Dec 2026, compiler).** [Note 53](2026-12-15-follow-up-questions.md) lets customers ask questions that depend on earlier answers. Equal profiles then no longer imply mutual replacement.

**Later work (21 Dec 2026, compiler).** [What does a guarantee cost?](2026-12-21-price-of-a-guarantee.md) separates the average bill from the reserve that covers every run. In its example the average bill of the richer supply vanishes while the reserve grows with the batch. [One extra fair answer](2026-12-21-strict-order-from-one-bit.md) uses the same method in both directions and ranks strict leads with no loan and no verdict on ties.

**Later work (25 Dec 2026, compiler).** [What can a tie conceal?](2026-12-23-what-a-tie-conceals.md) shows that two records with equal totals can still differ in what they arrange across dates, once a shared continuation follows an early signal. It also proves that no strict verdict can hold at an exact tie, and it does not support the words "equally good": silence is not equality.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. Every step of the proof was followed and holds. A separately written converter in exact fractions confirmed both bounds on 1,240 further runs with two to four dates, and the loan rule on 150. The workshop table and the tie were recomputed.

- **The components are standard information theory**, though the note cites none: entropy as the rate at which fair bits can be drawn from a source, exact generation of a law from coin tosses (Knuth and Yao) and the interval method for converting sources (Han and Hoshi); the names are from memory. The deadlines and the reserve are a modest extension. The ethical use is the new part.
- **One copy is different, and a loan does not help.** In the tie above a single copy needs half an outside choice however large the advance, if it is repaid in full. A lead of a quarter bit can also fail for one copy. For a single copy, two supplies can replace each other at no cost only if they have the same list of probabilities. The thesis compares two courses from one present, so letting one choice inherit a batch's verdict is a premise, carried here by "cost per copy".
- **The judgement does the ethical work.** Once its terms are granted it fixes every pair directly; the corollary's appeal to transitivity is not needed.
- **Pooling creates a shared weak point.** One converter serving every copy is the kind of shared weakness that the book warns about (`manuscript (10_The_ethical_step)` §10.1). The contract assumes it never fails.

### Waiting on the author

1. **Open.** Is the quoted judgement acceptable, with its terms? Without the interest-free advance it supports only profiles at least as high at every date.
2. **Answered in part (15 December 2026).** *Should a single, unrepeatable choice inherit the verdict that holds for a large batch of independent copies of it?* The author: "Depends on the rules of that universe no?" (`chat, 2026-12-15`, H2). The compiler's reading: that makes it a matter of physics. A choice can inherit the verdict where there are many like it to pool with, and where the rules allow an advance and its repayment. The pool does the work, since a loan alone does not help one copy (see the review above). So this note supports the thesis in universes with such rules. It is not the thesis's foundation. Elsewhere the thesis must stand on [steps 1 to 6 of the ladder](https://omegacosmology.fyi/path/index.html#the-ladder). Where the rules allow no pooling, this note's argument stops. Since 21 December 2026 [another proof](2026-12-21-common-present.md) reaches the strict ranking with no copies at all, from premises of its own (compiler).

### Sources

Research note 52 (Astra 6.3, an AI system). These are not the author's words.

- [`Replacement-and-Reserve-r1/Replacement_and_reserve.md`](../../../research/Replacement-and-Reserve-r1/Replacement_and_reserve.md): the theorem and its proof, the reserve, the tie, the judgement and its scope.
- [`Replacement-and-Reserve-r1/checks.txt`](../../../research/Replacement-and-Reserve-r1/checks.txt): the finite checks.
- `chat, 2026-12-15` (H2) and `chat, 2026-12-15` (J1): the author's answers of 15 December 2026, quoted above.
