# When must a decision remain open to correction?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-corrigibility-and-succession.html)

> In a finite model where a facility is settled once and for good, every course whose shortfall per season vanishes as the term grows must let a fallible trial decide who does almost all the work, if the better operator's work settles fresh questions; an institution with the same visible conduct only loses breadth if those questions are settled anyway; and an outside check earns its keep only if its evidence would reverse some awards.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Which discoveries have to reach the decision?](2026-12-14-geometry-of-revision.md)
- **Supports:** [Gradient and Gradient Ethics](../concept/gradient-ethics.md), [Persistence and the persistence filter](../concept/persistence.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** Research note 51 (Astra 6.3, an AI system) asks when an institution seeking the most breadth must let evidence overrule it, even out of existence. A seed bank runs a facility and settles once, for good, whether a rival takes over; a fallible trial reports which of them suits the land. **If the better operator's work settles fresh questions, any bank that comes close to the best over a long term must let the report decide who does almost all the work. In a second installation, where those questions are settled anyway, the same conduct only loses breadth, and nothing the bank ordinarily sees tells the two apart. An outside check earns its keep only if its evidence would reverse some awards and nothing cheaper inside could supply it.** A rule sealed in advance can follow the evidence too, so whether ends must stay open to revision is left open.

**In the book (15 Dec 2026, compiler).** `manuscript (12_The_last_word)` §12.2 uses two points. A finding that cannot change the decision buys nothing. A promise of the title can leave almost all the work where it was.

### What is shown, and under what conditions

**Conditions.** One facility, $T$ seasons. The incumbent runs it until a single final settlement: confirm, or hand over, which dissolves the incumbent. A hidden fair flag, fixed for the whole term, decides whose equipment fits. A trial kept open for $d$ seasons reports it with accuracy $r$. A season under the fitting operator adds $g$ bits, so following the report gains $\lambda=(2r-1)g$ a season on average. Waiting costs $k$ bits a season, a handover $c$. The settlement may be a recorded lottery, whose entropy counts. The score is the entropy of the complete record, compared with confirming at once. Numbers use $T=12$, $d=2$, $r=0.9$, $g=2.5$, $k=c=1$.

- **The work must follow the evidence (proved).** Let $b$ be the successor's share of the term after a favourable report, less its share after an unfavourable one. Holding $b$ to at most $u\le1$ costs $\lambda(1-u)/2$ bits a season in the limit of long terms. So a bank whose shortfall per season vanishes has $b\to1$, though one report in ten is wrong. This needs $g>0$, a trial short beside the term, and one lasting settlement.
- **The title need not (proved).** Fixing the chance of a handover whatever the trial finds costs only $\min(k,\lambda)/2$ a season. "The promise determines who eventually gets the land. The date of transfer determines who gets to use it." In the twelve-season hand, removing all response of the title costs 5.295 bits and of the work 6.523, from a best of 8.108.
- **One conduct, two signs (proved by a pair).** In the second installation every source bit is drawn and recorded each season, used or not, so $g=0$. Receipts, awards and every audit confined to used sources have the same law in both. One look at an idle source tells them apart.
- **What selection teaches (proved; figures are a worked example).** Twenty schools learn their rule from banks with teaching places to offer; a matching harvest supports a place with chance $\alpha$. With occasional newcomers, holding hearings ends up the commoner rule exactly when $\alpha>5/8$, and adds breadth exactly when $g>5/8$. Nothing ties the two.
- **When the check must come from outside (proved).** Acting on evidence $X$, the best rate above confirming is $\frac g2D_X$, where $D_X$ is the total variation distance between the laws of $X$ under the two fits. An outside record $Y$ costing $a$ bits a season raises it exactly when $\frac g2(D_{X,Y}-D_X)>a$. Evidence that only confirms an award adds nothing at this order. If the office loses one report in four, restoring them is worth up to 0.25 bits a season.

| Holding hearings against confirming at once | Draws made on use | Draws always made |
|---|---:|---:|
| Bits gained by one bank | +7.5 | −2.5 |
| What the bank ordinarily sees | same | same |
| Schools holding hearings, $\alpha=1$ | 72.6% | 72.6% |
| Extra bits per bank at that share | +5.45 | −1.82 |

**Also in the note.** If the facility is reassigned every season at no fee, the best rule follows the report only 80% of the time, since each yearly choice is itself counted (proved). A 32-trial design to tell four possible ends apart is a proposal, with no behaviour observed.

### Worked example: a promise that changes little

The formula is the note's, the arithmetic the compiler's. After a favourable report the bank hands over in season 2: the rival's ten seasons gain $10\times2=20$ bits, less 2 for the wait and 1 for the transfer, 17. After an unfavourable one it confirms, down 2. The average is 7.5. Now let it promise the rival the land whatever the trial finds. After an unfavourable report it delays to the last season: 11 bits of waiting, 1 for the transfer, 2 for a season of poorer work, so −14, and an average of 1.5. The rival always gets the title, yet works ten seasons of twelve on one report and one on the other. Were waiting free, the promise would trail by 1.5 bits however long the term.

### Limits

**From the note.** "If the two installations are only different descriptions of the same underlying records, the proposed sign reversal disappears." "An information advantage by itself creates no standing to govern." Of three things that can be corrected (conduct, the account of what makes a difference, and ends), "A sealed policy can pass the first two tests. This third claim remains open."

**What the book leaves out (compiler).** The summary of `manuscript (12_The_last_word)` says: "An objective standard can give us a reason to let someone else overrule us." It does not add that a rule sealed in advance does as well. A rule that the incumbent seals before the facts are known meets everything proved here.

**Interpretation (compiler).** The January 2026 *Gradient Ethics* paper called corrigibility "a structural requirement for long-horizon stability" (`a source file` §11.2). Note 51 proves a conditional version for conduct, gives an exact condition for the outside part, and proves none for ends. As with [note 41](2026-12-14-succession-and-the-margin.md)'s charter and [note 43](2026-12-14-geometry-of-revision.md)'s conditional rule, the count ties a sealed rule with an outside corrector who applies it at the same cost. An outside route pays for the evidence it carries, not for its independence, so the choice [note 40](2026-12-14-last-independent-route.md) leaves the author stands.

In [notes 44](2026-12-14-when-control-pays.md) and [45](2026-12-15-rulings-and-adaptation.md) the verdict turned on whether a ruling's own randomness counts; one lasting settlement can add at most $\log_2(2T)$ bits, so here both costs per season hold either way. A rule can pass [a persistence filter](../concept/persistence.md) with the same visible history whether it widens the field or narrows it. The note gives no reason beyond the count: the [thesis](../claim/thesis-proposal.md) stays argued and open on sufficiency.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first, run in a clean folder, and matches `checks.txt` exactly. The reviewer rebuilt the score from complete records in a two-season hand and recomputed the optima, both limits, the stationary shares and the outside-evidence criterion. Nothing disagreed.

- **The headline leans on one fact, learned early, that holds for the whole term.** If the fit changed often, one report would gain a bounded amount and force nothing.
- **It is a long-term result.** The note's finite bound gives only $b\ge0.24$ at twelve seasons, and needs 125 to give $b\ge0.9$. The actual best at twelve has $b=0.81$.
- **The selection result shows possibility, not frequency:** $\alpha$ and $g$ are set separately by design.
- **"Necessary" is conditional:** every inside mechanism must be confined to $X$, and enforcement is left unpriced.

### Waiting on the author

1. **Open.** Does *Gradient Ethics* need more than conduct that follows the evidence? A rule sealed by the incumbent, which hears the trial and dissolves its own office, meets everything proved here. If that is not enough, what reason, consistent with the two foundations, asks that ends stay open to others' revision? (Compare note 43's second question.) The author's reply on other ends (H4, quoted under [note 50](https://omegacosmology.fyi/web/result/2026-12-15-value-drift.html#waiting-on-the-author)) bears on this and does not settle it (compiler).
2. **Settled (15 December 2026).** *Should a recorded choice's own randomness count as breadth?* Yes, once for each choice. The author: "Consequence is a primitive for a reason. It opens no further future. It adds its bit and that's that." (`chat, 2026-12-15`, H5). For one lasting settlement the long-run result is the same either way. With yearly reassignment, the best institution then follows its report four years in five, not always (compiler).

### Sources

Research note 51 (Astra 6.3, an AI system). These are not the author's words.

- [`Corrigibility-and-Succession-r1/Corrigibility_and_succession.md`](../../../research/Corrigibility-and-Succession-r1/Corrigibility_and_succession.md): the seed bank, the two installations, the limits, the filter, the outside-evidence criterion and the scope.
- [`Corrigibility-and-Succession-r1/checks.txt`](../../../research/Corrigibility-and-Succession-r1/checks.txt): the finite checks.
- `a source file` §11.2, read through earlier record `mirror`.
- `chat, 2026-12-15`: the author's answers of 15 December 2026, quoted above.
