# Two districts

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/two-districts.html)

> Worked example from Book I v5.2 Chapter 12 (section 12.3, Appendix F.1): two districts produce identical school records (+1 bit locally for retaining a place) yet opposite complete signs (+1 in district 1, -1 in district 2), forcing worst-case regret at least max(p, 1-p) &gt;= 1/2 bit on any uninformed rule.

This example separates an objective ethical direction from what a participant inside the field can establish, appearing in Book I v5.2 (written by Astra 6.3, an AI system) in [Book I v5.2, ch. 12 §12.3](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#123-a-limit-on-authority) with the exact table and regret bound in [Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field). It accompanies the epistemic limits discussed in [A correct forecast and a wrong decision](../web/result/2026-12-15-correct-forecast-wrong-decision.md) and [When must a decision remain open to correction?](../web/result/2026-12-15-corrigibility-and-succession.md).

## The story

A head teacher must decide whether to **retain** a reserved chemistry place or **release** it. The head has complete, exact school records of every lesson, every hour, and every enrolled pupil. Retaining the place lets the school run one new fair binary test ($+1$ bit locally); releasing it gives a fixed local result ($0$ bits).

Consider two districts that produce **identical** school records under either action:

- **First district:** a pupil turned away from chemistry moves next door to an otherwise empty bench. Nothing outside the school changes ($0$ bits). Retaining wins overall by $+1$ bit.
- **Second district:** the rejected applicant takes a place elsewhere and displaces an electronics course that would have run two independent fair tests under release ($-2$ bits outside the school). Releasing wins overall by $+1$ bit (retain less release is $-1$ bit).

Because the school's records are identical in both districts, no amount of calculation on those records can tell the head which district she is in.

## Set-up

| Retain less release (bits) | School sees ($X$) | Rest given school ($Z \mid X$) | Complete ($X, Z$) | Optimal action |
| --- | --- | --- | --- | --- |
| First district | $+1$ | $0$ | $+1$ | Retain |
| Second district | $+1$ | $-2$ | $-1$ | Release |

**Conditions** ([Book I v5.2, ch. 12 §12.3](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#123-a-limit-on-authority), [Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field)): the participant observes $X$ while the rest of the record is $Z$; all other conditional contributions are held equal within each district; and when comparing a randomized uninformed rule against an informed participant, both use the same independent recorded selector so that the selector record cancels.

All numbers below were checked by a script (exact fractions, with the chain-rule entropies computed from the tests themselves).

## Calculation

### 1. Chain-rule decomposition from inside the field

At a fixed horizon, let $d$ be the bit difference between two courses on the observed record $X$. By the chain rule ([Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field)), the complete difference on $(X, Z)$ is:

$$d + H(Z \mid X, \text{first course}) - H(Z \mid X, \text{second course}),$$

where each conditional entropy uses its own course's probabilities. Here $d = +1$ in both districts, while the conditional exterior difference is $0$ in district 1 and $-2$ in district 2, giving complete differences of $+1$ and $-1$.

### 2. Worst-case regret of any uninformed rule

Measure each action relative to release ($0$ bits). An informed participant chooses **retain** in district 1 ($+1$) and **release** in district 2 ($0$).

Suppose an uninformed head retains with probability $p \in [0, 1]$ using an independent recorded selector shared with the informed benchmark (so the selector's own entropy cancels). The expected score relative to release is $p(+1) = p$ in district 1 and $p(-1) = -p$ in district 2. The regret—how far the uninformed rule falls short of the informed optimum—is:

- **District 1:** $1 - p$ bits.
- **District 2:** $0 - (-p) = p$ bits.

Therefore the worst-case regret across the two districts is:

$$\text{regret}(p) = \max(p, 1 - p) \ge \frac{1}{2}\text{ bit}.$$

| Uninformed rule ($p = \Pr(\text{retain})$) | Regret in district 1 | Regret in district 2 | Worst-case regret |
| --- | --- | --- | --- |
| Always release ($p = 0$) | $1$ bit | $0$ bits | $1$ bit |
| Retain with $p = 1/4$ | $3/4$ bit | $1/4$ bit | $3/4$ bit |
| Fair coin ($p = 1/2$) | $1/2$ bit | $1/2$ bit | $1/2$ bit (minimax) |
| Retain with $p = 3/4$ | $1/4$ bit | $3/4$ bit | $3/4$ bit |
| Always retain ($p = 1$) | $0$ bits | $1$ bit | $1$ bit |

Any deterministic rule sacrifices a full $1$ bit in one of the two districts. Even the best randomized rule ($p = 1/2$) still suffers $1/2$ bit of regret in both districts.

## What it shows

- **Computation cannot substitute for missing exterior facts.** As [Book I v5.2, ch. 12 §12.3](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#123-a-limit-on-authority) puts it, "More computation on the records cannot supply the missing fact."
- **Objective direction and local authority are distinct.** The complete comparison has a definite sign in each district ($+1$ in district 1, $-1$ in district 2), yet a participant restricted to $X$ cannot determine that sign without an exterior report or an upper bound on what could be omitted.
- **Why the selector stipulation matters.** The $\max(p, 1 - p) \ge 1/2$ bound holds because both sides share the same recorded selector; counting a fresh lottery only on the uninformed side would change the comparison.

## What it does not show

- **That local comparisons are always impossible.** As [Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field) notes, whenever the largest possible omitted loss $r$ is strictly smaller than the observed gain $d$, the sign of the complete comparison is already known without observing all of $Z$.
- **Who should govern the school.** The table establishes an epistemic limit on what the school's records can settle; it does not by itself assign governance authority.

## Try changing it

1. **Buy a district report before deciding.** A report that reveals the district with certainty removes the $1/2$-bit minimax regret, but its own acquisition and any delay must enter a new comparison ([Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field)). Suppose, as an illustration (compiler), that the whole cost is $0.4$ bits in the same units: the net gain over $p = 1/2$ is $+0.10$ bits. If it costs $0.6$ bits, it fails to repay the regret ($-0.10$ bits).
2. **Reduce the displaced electronics course in district 2 to one fair test ($-1$ bit instead of $-2$).** The complete difference in district 2 becomes $+1 - 1 = 0$, an exact tie. The rule in [Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field) needs the largest possible omitted loss $r$ to be strictly below the gain $d$, and here $r = d = 1$, so it does not apply. The author's ruling J1 is that an exact tie gets no verdict, so the regret table above does not carry over to this case.
3. **Make the displaced course worth at most $1/2$ bit.** Now $r = 1/2 &lt; d = 1$, so the complete difference is at least $+1/2$ in both districts, retaining wins in both, and always retaining ($p = 1$) has $0$ regret.

## Links

- Book I v5.2: [Book I v5.2, ch. 12 §12.3](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#123-a-limit-on-authority), [Book I v5.2, Appendix F §F.1](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html#f1-a-comparison-from-inside-the-field)
- Full chapter walkthrough: [Chapter 12: The last word](../argument-v52/12-the-last-word.md) · [Appendix F: Correction](../argument-v52/f-correction.md)
- Research note entries: [A correct forecast and a wrong decision](../web/result/2026-12-15-correct-forecast-wrong-decision.md) · [When must a decision remain open to correction?](../web/result/2026-12-15-corrigibility-and-succession.md) (note 51)
- Next example: [One more workshop](one-more-workshop.md)
