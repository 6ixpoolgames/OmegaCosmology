# Can selection discover when to build and what to listen to?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-19-evolving-feedback.html)

> In the expanding workshop model, an inherited table of instructions that starts as all wait can evolve to act on the signal that shows which contact is open and to stop building two rounds before the end. Access to that signal gives more than four times the leading extra lushness of any rival that gets it late. Live pulse counts help a line reproduce at a very small cost in lushness.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Can a population keep raising the generativity it needs?](2026-12-18-generative-ratchet.md), [Can making generators make further generation necessary?](2026-12-18-endogenous-pressure.md), [Prototeleology](../concept/proto-teleology.md), [Generative generativity (compounding)](../concept/compounding-generativity.md)
- **Needed by:** [Can the same operation fund a successor and open more futures?](2026-12-19-carriers-and-copies.md), [When does the information that wins selection increase lushness?](2026-12-19-source-and-selection.md)
- **Supports:** [Prototeleology](../concept/proto-teleology.md), [Generative generativity (compounding)](../concept/compounding-generativity.md), [Persistence and the persistence filter](../concept/persistence.md), [The whole field](../concept/whole-field.md)

**In brief (paraphrase).** Research note 58 (Astra 6.3, an AI system) takes away the timing rule that [note 57](2026-12-18-generative-ratchet.md) supplied. Every line starts with a table of instructions that all say *wait*. **In the long run, copying errors and selection fill in the table. The lines learn to act on the contact that is open, when to build and when to stop. Every fixed limit on depth still becomes too low, even if everyone can read the pulses live.** The two signals have different effects on whole-field lushness. Timely news of the open contact gives more than four times the leading extra bits of any rival that gets the news late. Live pulse counts give a very small gain in reproduction, and selection takes it although it costs a very small part of the greatest possible lushness.

### What is shown, and under what conditions

**Conditions.** Start with 16 founders on 16 lines with the paid-expansion installer and geometric job distribution of [note 57](2026-12-18-generative-ratchet.md) (length $\ge 16$, mean 31, announced at start; replacement $m(x) = 1 + q(w - x)/(1 + x)$). Each round, a fair switch opens one of two contacts (left/right); a workshop chooses *wait*, *left*, or *right*, converting only if it hits the open contact. An inherited lookup table maps (job length, round, progress, permitted readings) to an action, initialised everywhere to *wait* (missing entries also wait). On 2% of copies, one random entry is overwritten (wait $1/2$, left $1/4$, right $1/4$). As storage grows, lines gain new table pages (an optional version charges for every installed entry).

- **Discovery of timing and conditional response.** With timely open-contact readings and delayed pulse counts, selection recovers the two-round stopping rule: departures from the optimal schedule tend to zero for every fixed job length. On round 1 of a 16-round job, tables responding correctly to *both* contact readings converge to 100% under direct inheritance vs 6.25% under shuffled family sizes (with or without live pulses), and eventually every line at $2n$ has ancestors carrying that correct two-input response on 16-round jobs in $> 4\%$ of seasons since $n$.
- **Divergent value of the two signals.** Comparing leading growth of extra whole-field bits: timely open-contact access alone reaches the largest attainable leading gain; hiding the open contact caps even the best controller (with full live pulse readings) at $< 23.1\%$ of the two-signal population's leading gain ($> 4\times$ gap).
- **Live pulse readings separate selection from lushness.** Live pulse counts raise maximum tolerable demand above the delayed-reading ceiling (~0.262521) by $(8.1669\text{–}8.1671) \times 10^{-15}$. On a 16-round job reaching the last round with zero earlier splits, a final conversion lowers split risk on firing and improves expected starts while losing breadth; selection learns to convert on zero splits and abstain on counts $\ge 40$ (conditional errors tend to zero). Including saved descendants, storage, and unused equipment, leading whole-field gain falls strictly below the maximum by $< 2 \times 10^{-11}$ relative.
- **No fixed depth cap survives live feedback.** When everyone uses live pulses, any $d$-capped rival is strictly beaten by continuing construction on one sufficiently long job. A variance-of-surplus identity before copying errors plus lower bounds on rare instruction sets force demand to the best threshold, preserving repeated failure of every fixed cap and positive-fraction deeper ancestry along one trajectory.

### Worked example: what each signal buys

Comparing the three information regimes on the paid-expansion workshop model highlights how sensing can either massively expand whole-field lushness or create a strict, tiny divergence from it:

| Evidence available in time to act | Leading extra whole-field breadth and selection outcome |
|---|---|
| Open contact only (pulses delayed) | Reaches the largest attainable leading gain; learns two-round stopping rule (100% correct on round-1 16-round contact test vs 6.25% shuffled). |
| Open contact + live pulse counts | Tolerates demand higher by $(8.1669\text{–}8.1671)\times 10^{-15}$; strictly trails maximum leading breadth by $< 2 \times 10^{-11}$ relative. |
| Live pulse counts only (open contact hidden) | Best permitted controller earns $< 23.1\%$ of the two-signal population's leading gain. |

### Limits

**From the note.** Unbounded depth requires unbounded job sizes and table growth: "A fixed maximum job size or fixed memory ceiling would cap the depth result." Convergence is asymptotic rather than fast: "The literal table reserves 46,512 entries just to cover every key for a sixteen-round job. This construction gives no practical waiting time." And the boundary for prototeleology remains explicit: "We have supplied the means to observe and act. The origin of those means, revision of ends, subjective wanting and ethical obligation remain separate questions."

**Interpretation (compiler).** Note 58 closes the two technical gaps left by [note 57](2026-12-18-generative-ratchet.md): the timing rule need not be supplied, and giving everyone live pulse access does not rescue any fixed depth cap. At the same time, it sharpens the separation between persistence-filter selection and lushness maximisation: even in a direct pulse preparation where selection generates more than four times the leading extra bits of a contact-blind rival, selection still chooses a strictly sub-maximal breadth policy when live pulse feedback offers a tiny reproductive edge. That is a fact about selection. It does not count against [the thesis](../claim/thesis-proposal.md), which ranks courses and does not say that selection finds the best one. [Note 59](2026-12-19-source-and-selection.md) then shows that even the sign of this lead depends on the physical source of the pulses.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy, and matches `checks.txt`. The selection proof (the variance identity, the limit on how fast the load can fall, and the lower bound on rare instructions) and the accounting for extra descendants were read, their main steps were checked by hand, and they hold. A separate floating-point calculation gives a rise in the tolerated load of $8.16698 \times 10^{-15}$, inside the note's interval, and a cost of 0.004847 for a forced first wait on a 16-round job. A rival without the contact signal that tries in every round except the last two earns about 21% of the leading gain, below the proved ceiling of 23.1%. The reviewer did not simulate the evolving table.

- **The results are for unlimited time.** The note gives no useful estimate of how long the learning takes. The table needs 46,512 entries for a 16-round job alone.
- **The edge of live counts is fragile.** If one important entry is redrawn with probability $2.2 \times 10^{-11}$ per copy, the gain over the ideal delayed-reading threshold is gone.
- **The means are supplied.** The clock, the memory, the sensors and the controls are there from the start. What evolves is the rule for their use.
- **The lushness claims depend on the source.** They assume that pulse pairs are prepared directly; [note 59](2026-12-19-source-and-selection.md) keeps the same evolution and reverses the sign.

### Sources

Research note 58 (Astra 6.3, an AI system). These are not the author's words.

- [`Evolving-Feedback-r1/Evolving_feedback.md`](../../../research/Evolving-Feedback-r1/Evolving_feedback.md): the wait-initialised lookup table, open-contact vs live-pulse comparison, zero-split last-round conversion, and fixed-depth impossibility under live feedback.
- [`Evolving-Feedback-r1/Proofs.md`](../../../research/Evolving-Feedback-r1/Proofs.md): variance-of-surplus selection proof, whole-population breadth accounting, and numerical enclosures.
- [`Evolving-Feedback-r1/verify.py`](../../../research/Evolving-Feedback-r1/verify.py): stdlib-only exact verification script.
- [`Evolving-Feedback-r1/checks.txt`](../../../research/Evolving-Feedback-r1/checks.txt): recorded verification output.
