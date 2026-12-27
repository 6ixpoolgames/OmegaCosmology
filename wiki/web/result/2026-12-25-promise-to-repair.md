# When does a promise to repair beat punishment alone?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-promise-to-repair.html)

> In a three-station model, repair costs more than it restores, so after every offence the whole field loses by repairing. Yet a credible promise to repair can lift the average by 3 bits a shift, because it makes a third party connect. The promise holds only if the authority faces a long enough future that others can see. A claimant who must pay to report adds a second case.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [Justice (and virtue)](../concept/justice.md), [Recoverability and non-erasure](../concept/recoverability.md), [Access](../concept/access.md)
- **Needed by:** [When does a second chance beat exclusion?](2026-12-25-second-chance.md), [What happens to cooperation when power is unequal?](2026-12-25-when-power-is-unequal.md), [Is there one balance behind the ethics results?](2026-12-26-one-balance-for-ethics.md)
- **Supports:** [Justice (and virtue)](../concept/justice.md), [Recoverability and non-erasure](../concept/recoverability.md)

**New here? Start with this**

Someone shuts down a shared machine for their own gain. Repairing it costs more work than it brings back. Should the rule still promise repair?

**Repair loses on a damaged shift and wins on the average**

![Bars of whole-field trials per shift, net of a common 110. On a clean shift, forfeit gives 10 and repair gives 24. On a damaged shift, forfeit gives 6 and repair gives minus 2. On the average, forfeit gives 8 and repair gives 11.](../../assets/figures/web-result-2026-12-25-promise-to-repair-1.svg)

Each rule is shown with the stations it attracts. Forfeit draws in one station and repair draws in three. Repair costs 26 trials and restores 24.

- **What it is** Two comparisons that must stay apart: after an offence, repair loses; before anyone acts, the promise can win.
- **Why it matters** A rule is judged by what it changes in what people build, not only by what it does once harm has happened.
- **What you must accept** That the count is the test: desert, compensation and a kept promise matter through what they change.

Where it matters in the argument: [justice](../concept/justice.md). The full entry follows.

**In brief (paraphrase).** Three working notes of 25 December 2026 (Astra 6.3, an AI system) apply the count to a finite apparatus. **They show that a promise to repair can raise whole-field lushness although every repair lowers it.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume. They add no rule to the thesis and reward no named virtue.

### What is compared

In this note, **punishment alone** means forfeiture for a proven offence, with the forfeited work used elsewhere. **Repair** means spending part of the forfeit to restore the damaged equipment. This isolates one obligation. It is not a verdict on retributive or restorative justice in general. The count adds no separate score for desert, compensation or a promise. Whatever these change in what follows is counted.

Two comparisons appear. **After an offence**, the stations that connected are fixed, and repair can only lower the total. **Before anyone acts**, the rule changes who connects, and the total can rise. Both compare the whole field. The stations themselves choose by their own expected trials.

### The model

An operator runs a junction. Three stations, A, B and C, join in turn. B needs A, and C needs both. Joining commits the station's only input. The table gives each station's trials alone and when powered.

| Station | Alone | Powered |
|---|---:|---:|
| A | 1 | 4 |
| B | 4 | 6 |
| C | 2 | 14 |

The operator can divert work for a gain of 10 or 60 trials, equally likely. Any diversion trips the junction and is proved. The operator stakes 50 positions. The sanction cannot deter a gain of 60, so half of the shifts with a connected junction are damaged. A repair costs 26 trials and restores at most 24.

### After an offence, repair loses

For any fixed set of connected stations, repair gives fewer trials than putting the forfeit to use. On the full line, repair gives $24-26=-2$ and forfeit gives 0. Repair changes neither how often the operator diverts nor the burden on the operator.

### Before anyone acts, the promise can win

Without repair, power reaches a station at most half the time. B needs two thirds, so only A joins. Forfeiture then yields **8** per shift. This is a ceiling for every punishment-only rule on this apparatus. Roster-based, random or smaller sanctions cannot raise it.

If the rule repairs a fraction $f$ of damaged shifts, B joins when $f>1/3$. Then all three join. At $f=1/2$ the average is 11.5. At $f=1$ it is 11. The clean shifts gain 14 and the damaged shifts lose 8.

For reset cost $c$ between 24 and 48, the best gain over punishment alone is

$$
G=4-\tfrac{c-24}{6}.
$$

At $c=26$ this is $11/3$. At $c=48$ it is 0, and the two rules tie. The count gives no verdict at an exact tie (`chat, 2026-12-15`, J1). Full repair stops paying above $c=32$. Some partial repair still pays up to $c=48$, if the draws are fine enough.

In general, the gain is $X-\ell y$. Here $X$ is what the two extra stations add on undamaged shifts, $\ell$ is the net loss per reset and $y$ is the chance of damage and repair together. Without a third party who uses the connection, $X<0$ and repair cannot win.

If station C can pledge three of its positions to B, B joins without any repair. Punishment alone then reaches 12. A direct payment can replace the costly repair.

### What makes the promise credible

Suppose the authority chooses repair or reuse after it sees the damage. On a known last shift it never repairs. By backward induction, no known finite run of shifts supports repair.

With an uncertain end, a shift follows with chance $\delta$. A later group sees the authority's choice with chance $\eta$. The authority keeps a repair promise exactly when

$$
\ell\le\frac{\delta\eta}{1-\delta}\,G.
$$

At $c=26$ and full visibility, the one-in-three rule needs $\delta\ge 6/17$. At $\delta=1/2$ it needs $\eta\ge 6/11$. With $\eta=0$, repair disappears. A long future does not replace a record that reaches someone who can act on it. Never repairing remains an equilibrium above the threshold.

### What reporting adds

Now nobody detects the offence for free. The injured party must pay two trials to establish it. Under forfeit, it never does, and the sanction deters nothing. If the forfeit pays for the repair, reporting is worth it once the operator diverts on more than $1/9$ of jobs. The extra gain over no reporting is

$$
\Delta H=\tfrac12(7-13x).
$$

Here $x$ is the share of high-return jobs. At $x=1/4$ it is $15/8$. At $x=3/4$ it is $-11/8$. Once a diversion has happened, reading and repair together lose 3 bits. The gain comes from the diversions that the promise prevents.

A reader that spends the same two trials without the claimant's consent beats repair at the same frequency for every $x>1/9$ when the forfeit is reused. So repair adds one thing: it makes reporting worth the claimant's cost. If another route supplies the evidence, repair is not needed for that.

### What a critic can refuse

- **Commitment.** The first result assumes the promise binds until the repair deadline. The second result prices its loss.
- **The apparatus.** All numbers come from one finite model with one operator and fixed costs.

### What is new

[When better recovery earns fewer bits](2026-12-14-recovery-and-policy.md) showed that recovery can lower the count. This note adds a price for repair, a ceiling on forfeit alone and a threshold for keeping the promise.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. The one-shift game was recomputed from scratch with exact fractions over all fines and draws up to 24 tickets and both tie rules. It gave $\max(8,\,12-(c-24)/6)$ at every reset cost from 25 to 50 tested. The reporting game was recomputed over every ticket combination for the stated strategies, with a check that neither side gains by deviating, and it matches. The authority's threshold was followed by hand, and the infinite-horizon argument was not recomputed. Astra's `verify.py`, run on a copy, matches `checks.txt`.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Punishment-r1/Punishment.md`](../../../research/Punishment-r1/Punishment.md): the model, the ceiling, the gain $G$ and the general condition.
- [`Punishment-r1/Credibility.md`](../../../research/Punishment-r1/Credibility.md): the authority's choice and the threshold.
- [`Punishment-r1/Reporting.md`](../../../research/Punishment-r1/Reporting.md): the claimant who must pay to report.
- [`Punishment-r1/verify.py`](../../../research/Punishment-r1/verify.py) and [`Punishment-r1/checks.txt`](../../../research/Punishment-r1/checks.txt): checks and recorded output.
