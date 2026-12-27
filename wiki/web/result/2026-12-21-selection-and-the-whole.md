# When does what spreads also widen the whole?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-selection-and-the-whole.html)

> An exact formula splits a change in whole-field entropy into three parts: what selection favours, a correction for the size of the step, and what happens inside each case. A part has a direction set by the whole, but selection need not follow it. A tumour can spread while the whole narrows.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [When does the information that wins selection increase lushness?](2026-12-19-source-and-selection.md), [A general test for whether persistence pays](2026-12-20-replacement-balance.md), [When does maximising lushness select criticality?](2026-12-20-a-recurring-cycle.md)
- **Needed by:** [Where does one course's lead over another come from?](2026-12-21-balance-law.md), [When does a new ability open a new direction?](2026-12-21-new-direction-of-access.md)
- **Supports:** [Persistence and the persistence filter](../concept/persistence.md), [Prototeleology](../concept/proto-teleology.md), [The whole field](../concept/whole-field.md), [Sterile replicator](../concept/sterile-replicator.md)

**New here? Start with this**

A tumour is good at lasting. So is a living line that keeps making new things possible. If you only watch what survives, the two look the same. What tells them apart is what each one does to everything else.

**The same success, opposite effects on the whole**

![Two bar charts of whole-field lushness. In both, the chance of survival rises from 50 to 80 per cent. For a tumour, lushness falls from 16 to 5.7. For a line that opens new work, lushness rises from 8 to 15.2.](../../assets/figures/web-result-2026-12-21-selection-and-the-whole-1.svg)

Example numbers, worked out below. Both succeed equally well. Only the effect on the whole differs.

- **What it is** An exact formula for how a change in what survives changes the lushness of the whole.
- **Why it matters** It shows why success alone proves nothing about good. You must also count what each success makes possible for everything else.
- **When lasting pays** If survival keeps opening more than loss would, without limit, every fixed gain in its chance wins in the end.

Where it matters in the argument: [lushness is not the same as lasting](https://omegacosmology.fyi/path/7-thesis-and-refutation.html#an-objection-answered). The full entry follows.

**In brief (paraphrase).** Part III of One field, three questions (Astra 6.3, an AI system) asks how a part of the world relates to the whole. **Each local result has a score: how rare it is, plus how much history can still differ once it has happened. These scores give the part a direction, and that direction is the whole field's own direction, seen through the part. Selection follows it only if what spreads is also what scores high.** An exact formula measures the effect of any finite step.

### What is shown, and under what conditions

**Conditions.** $X$ is the complete record of a course, with finitely many outcomes. $Z$ is a part of it, such as whether a lineage survives. $H$ is entropy in bits, and lushness is $2^H$.

- **The score.** A result $z$ with chance $p_z$ scores $G(z)=-\log_2 p_z+H(X\mid Z=z)$. The first term is visible locally. The second is not: it is the history still open in the *whole* field, given $z$.
- **The projection.** Measure small changes of chances with the Fisher metric. The direction that raises $H$ fastest is then "surprise minus $H$". Its orthogonal projection onto changes that depend only on $Z$ is $G(Z)-H$. The metric is not arbitrary. Up to scale it is the only continuous one that ignores names and ignores splitting an outcome in fixed proportions (Čencov's theorem).
- **The exact change.** Let selection reweight results by $w$, so that $q_z=p_zw_z/\bar w$. Let the rest of the world change too. Then
  $$H_q-H_p=\frac{\operatorname{Cov}_p(w,G)}{\bar w}-D_{\mathrm{KL}}(q_Z\Vert p_Z)+\sum_z q_z\,[H_q(X\mid z)-H_p(X\mid z)].$$
  The first term is the selection term of the Price equation, applied to $G$. The second corrects for the size of the step. The third holds every change inside a case.
- **The consequence.** For weak selection, lushness starts to rise exactly when fitness and $G$ have positive covariance. A large step in a good direction can overshoot.
- **Survival.** Let a line survive with chance $p$. Let the rest of history hold $C$ bits if it does and $D$ bits if it does not. Then $H=h_2(p)+pC+(1-p)D$, where $h_2$ is the entropy of the yes-or-no result. If $C-D$ grows without limit, every fixed increase in $p$ wins at all late horizons. At a fixed horizon, with $C$ and $D$ held fixed, the best chance is $2^C/(2^C+2^D)$, which is below 1.

### Worked example: a tumour and a line that opens work

The numbers are chosen for illustration (compiler; the second row is the note's own). In both rows the chance of survival rises from 1/2 to 4/5.

| What survives | Bits open if it survives | Bits open if not | Entropy | Lushness |
|---|---:|---:|---:|---:|
| A tumour | 1 | 5 | 4 to 2.52 | 16 to 5.7 |
| A line that opens work | 4 | 0 | 3 to 3.92 | 8 to 15.2 |

At the start the tumour's survival scores 2 and its loss scores 6. Selection moves the chances away from the higher score: $0.3\times(2-6)=-1.2$ bits. The step correction is $-0.278$ in both rows. The totals are $-1.478$ and $+0.922$ bits. Nobody could tell the rows apart from the survival chances alone. For this step, survival must open at least 0.927 bits more than loss before it pays.

### What it means for the wider argument

- **[Persistence](../concept/persistence.md).** Lasting has no worth of its own. The formula shows what it is worth in a given case: the history it holds open, compared with the history that its loss would open.
- **[Prototeleology](../concept/proto-teleology.md).** A process can have to rebuild its own conditions, and so have a direction of its own. The projection is a second direction, set by the whole. The two agree only under the condition above.
- **Three earlier results can be read through this formula.** In [note 59](2026-12-19-source-and-selection.md) the source of the signals changes what is open, while the births and deaths stay the same. [Note 69](2026-12-20-replacement-balance.md) can fix the sign from a list of jobs. In [note 71](2026-12-20-a-recurring-cycle.md) loss still leaves the chance of a new discovery, so $D$ is not zero.

The author has described a local signal in similar terms. On valence, the felt good or bad of an experience: "Valence is just signal that guides locally towards omega" (5 May 2026; Claude export, `2026-05-05`, U019). Later the author allowed for a gap: "valence being the predicted lushness of futures from a specific perspective, and whole field lushness may or may not correspond to that" (28 October 2026; ChatGPT export, `2026-10-23`, U742). **Interpretation (compiler):** the formula gives that gap an exact form for chances. It is not a theory of feeling.

### Limits

**From the note.** "An observer who sees only $p_z$ generally cannot calculate G." And: "An actual census fraction is not automatically the probability of a complete physical outcome." The share of cells that are tumour cells is therefore not $p$. The formula needs the chance of a recorded event.

**Interpretation (compiler).** The formula is an identity. It holds for any two laws that meet the conditions, so it does not predict what evolution will favour. It says what to measure: the history left open in each case.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound, with one caveat on wording. `verify.py` was read first, run on a copy, and gives the recorded result. The reviewer followed the proofs by hand and tested the identity on 5,000 random pairs of laws, including outcomes that appear or vanish. The largest error was about $4\times10^{-15}$ bits.

- **New classes are excluded.** A result with chance zero before cannot be reached by reweighting. New outcomes inside an existing class are covered.
- **The split depends on the starting point.** The total is exact, but the shares are not a unique cause. In one example, selection contributes $+0.92$ bits counted from the first law and $-1.48$ counted from the second. The note's closing statement, that the identity locates "exactly how much" comes from reweighting, needs a named starting law and a named question $Z$. [The account of a lead, fork by fork](2026-12-21-balance-law.md) treats both courses alike, but its shares are a convention too.
- **The survival rule holds $C$ and $D$ fixed.** If raising the chance of survival costs work elsewhere, that cost must be counted.

### Sources

Research by Astra 6.3 (an AI system). These are not the author's words, except the two attributed quotations.

- [`One-Field-r1/One_field.md`](../../../research/One-Field-r1/One_field.md), sections 9 to 11 and part IV: the projection, the identity, the survival gate and the combined statement.
- [`One-Field-r1/verify.py`](../../../research/One-Field-r1/verify.py) and [`One-Field-r1/checks.txt`](../../../research/One-Field-r1/checks.txt): 500 random trials and both survival signs.
