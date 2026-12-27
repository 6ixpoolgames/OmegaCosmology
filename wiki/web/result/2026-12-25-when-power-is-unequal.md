# What happens to cooperation when power is unequal?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-when-power-is-unequal.html)

> In a junction model, if proof of fewer than 4 in 11 diversions can reach a future decision, no voluntary work starts; below 32 in 33, no section can be made safe. An outside income above 10.5 positions defeats even perfect proof. A party that can compel the other gains 45 private trials while the whole loses 24. With no punishment at all, a centre still gains 3.1 trials by giving up a veto, when replacing the other party costs it more than 4.9 of 20 positions.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Domination and power](../concept/domination-and-power.md), [Stewardship under capability asymmetry](../concept/stewardship-and-asymmetry.md), [Singleton futures are structurally fragile (withdrawn)](../claim/singleton-futures-are-fragile.md), [When does a promise to repair beat punishment alone?](2026-12-25-promise-to-repair.md)
- **Needed by:** [Does a perfect copy that arrives late cost nothing?](2026-12-25-copy-that-arrives-late.md), [Can fresh choices come faster than separated sites can agree on them?](2026-12-25-faster-than-they-can-agree.md), [How much control of the ends can one authority keep?](2026-12-25-how-much-one-authority-can-keep.md), [Does a last word still need protecting when refusal is impossible?](2026-12-26-when-refusal-is-impossible.md)
- **Supports:** [Domination and power](../concept/domination-and-power.md), [Stewardship under capability asymmetry](../concept/stewardship-and-asymmetry.md)

**New here? Start with this**

A customer sends work through a switch that one operator controls. The operator can divert the work to its own use. How much of that diversion must leave proof, for anyone to start work at all?

**Two thresholds on the chance that proof survives**

![A bar from 0 to 1 for the chance that a diversion leaves proof. From 0 to 4/11 no voluntary work starts and the whole-field gain is 0. From 4/11 to 32/33 work starts and the best gain is 27.5 bits. From 32/33 to 1 one safe section backs full work and the best gain is 28.7 bits. Gains are in bits of whole-field lushness over permanent exclusion.](../../assets/figures/web-result-2026-12-25-when-power-is-unequal-1.svg)

The numbers are the best whole-field gain over exclusion, in bits of lushness. The common inputs and the production that exclusion leaves are subtracted first. The junction has three sections and a shift ends with chance one half.

- **What it is** Exact limits on how much proof a weaker enforcer needs, and a case where the stronger party needs no enforcer at all.
- **Why it matters** A gap in resources does not show who can be disciplined. What counts is what a ruling can still change for the party it rules on.
- **What you must accept** That the count is the test, and that the results hold in these finite models, with the conditions given below.

Where it matters in the argument: [domination and power](../concept/domination-and-power.md). The full entry follows.

**In brief (paraphrase).** Three working notes of 25 December 2026 (Astra 6.3, an AI system) apply the count to unequal power in finite models. **They show where a ruling stops binding, how much proof must survive for any work to start, and that a party nobody can punish can still gain by giving up a veto.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume. They add no rule to the thesis and reward no named virtue.

### When does a ruling bind?

Let $g$ be the operator's gain from a breach. Let $P_C$ and $P_D$ be the chances of each public record after cooperation and after a breach. Let $V$ be what the operator expects to keep under each record. Let $\delta$ be the chance of another shift. The operator cooperates exactly when

$$g\le\delta\sum_r(P_C-P_D)\,V.$$

This holds if every difference that matters to the operator runs through the record, and it is tested for each way to breach. The right side is at most $\delta\,\mathrm{TV}\,(V_{\max}-V_{\min})$. Here TV is the total variation between $P_C$ and $P_D$. Accountability fails in two ways. Proof can come too late for any decision. Or every fact can be public while the operator secures the same return under every ruling. Then the sum is zero, and no horizon helps.

### How much proof must survive?

The operator earns 6 trials for each full job. On three jobs in four, diverting adds 6; on one in four, it adds 48. A customer risks 12 and gains 36 if served. A shift follows with chance 1/2. The only tool is future access, offered in thirds of the junction. Proof of a diversion survives with chance $\eta$. Otherwise the record equals that of service.

| Chance of proof | What can be sustained | Best whole gain |
|---|---|---:|
| below 4/11 | No voluntary work | 0 |
| 4/11 up to 32/33 | Full work, with a quarter of jobs diverted | 55/2 |
| 32/33 up to 1 | One section deters both temptations and backs full work | 459/16 |

The gains are expected bits of whole-field lushness over permanent exclusion. The common inputs and the exclusion output are subtracted. The operator's private gain from diverting adds nothing, since those positions run either way.

The first threshold is general. With ordinary earnings $b$, gains $l<h$, and chance $p$ of the larger one,

$$\eta_\ast=\frac{l(1-\delta)}{\delta\,[b+p(h-l)]}.$$

Here it is $6/16.5=4/11$. Smaller grants do not lower it, because the stake shrinks with them. A stronger temptation can even help: at $\eta=1/2$, cutting 48 to 24 lifts $\eta_\ast$ to 4/7, and work stops. The second threshold comes from the smallest section. Its largest temptation is worth 16. The operator's stake at full proof is $33\eta/2$, which reaches 16 exactly at $\eta=32/33$. If each diversion also destroys $D$ trials elsewhere, a positive gain survives only for $D<60$ in the middle band and $D<28+512\eta/(8-\eta)$ above it, which is 708/7 at $\eta=1$.

### What can an outside income do?

Give the operator $a$ positions on a separate line, which each job forgoes in proportion. Work is sustainable exactly when

$$\delta\eta\,[b-a+p(h-l)]\ge(1-\delta)l.$$

At the junction this is $\eta(16.5-a)\ge6$. With perfect proof it fails above $a=10.5$. At $\eta=1/2$ it fails above $4.5$. An income that arrives whether the operator works or not cancels out of every inequality. The line keeps running for others when released, so the whole count does not change.

### What if the customer cannot refuse?

Remove every consequence for diversion and let the operator compel use. It takes both temptations: $6+\tfrac34\cdot6+\tfrac14\cdot48=22.5$ trials a shift, 45 in expectation. The customer loses 12 a shift. The whole loses 12 a shift, 24 in expectation, net of the reassigned positions, which run either way. One party gains and the whole loses. A weak institution only fails to open a good relationship. Compulsion can impose a bad one. It can also gain for the whole, when the compelled work serves the count. In the plurality model, forced work earns 112 bits ([when refusal is impossible](2026-12-26-when-refusal-is-impossible.md)), against 106 for the best design where people can refuse ([how much one authority can keep](2026-12-25-how-much-one-authority-can-keep.md)).

### Does a party nobody can punish keep the other?

A centre owns a plant of 20 positions. It can calibrate the plant itself, which uses 8 positions and leaves it 12 trials. An operator can calibrate it instead, giving up 3.5 trials of its own work. The operator then learns which of eight projects it needs. There is one encounter and no retaliation. The centre can fix positions to a project in advance, or hand over a switch the operator routes after it knows. With chance 1/4 a fault lets the operator misuse a switch.

| Plan | Operator | Centre | Whole |
|---|---:|---:|---:|
| Separate work | 3.5 | 12 | 15.5 |
| Two switches, nine fixed | 3.625 | 7.5 | 19 |
| Three switches | 3.75 | 14.75 | 18.5 |
| Best for the centre, by lottery | 3.5 | 15.1 | 18.6 |
| Best for the whole, by lottery | 3.5 | 3 | 58/3 |

Each plan is scored in trials, counted once. The separate row is the baseline.

**The centre gains by delegating.** Fixed promises cannot buy the work. Even 20 fixed positions give the operator at most 2.5, against 3.5 needed, since the need is learned late. At least 4/3 switches are needed on average. The centre's best lottery uses 14/5 switches and no fixed positions. It gives the centre 15.1 against 12, and the whole gains the same 3.1. All of it goes to the centre, since the operator stays at its separate value. If the centre may cancel after calibration, the operator declines and the centre is back at 12. Locking the grant is what pays.

**The conditions.** The operator's calibration cannot be compelled, and its separate work cannot be taken. Its need is learned after the grant. Delegation pays the centre exactly when its own calibration costs more than 4.9 positions, here 8. It improves some whole-field plan exactly above 25/6. At 4.5 the two rankings disagree. At exactly 4.9 the centre ties, and the count gives no verdict (`chat, 2026-12-15`, J1). The whole-field best plan leaves the centre at 3, so the centre will not choose it.

**What this answers.** A dominant party can have a reason to hand over a decision with no threat against it. The reason is a dependence on a contribution it cannot compel. This is an existence proof in one apparatus. It concerns handing over a decision; the model has no option that removes the operator. A cheap substitute removes the reason.

### What is new

[When does restraint earn its keep?](2026-12-14-when-control-pays.md) assumes a ruling is carried out. This note asks when it is. [When does a promise to repair beat punishment alone?](2026-12-25-promise-to-repair.md) has a threshold of the same shape. The January 2026 claim that a dominant agent must keep other agents was [withdrawn as a necessity](../claim/singleton-futures-are-fragile.md). This note gives one finite case where a dominant party gains by keeping a veto-holder.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. The thresholds, stakes and gains were recomputed with exact fractions. A numerical search over every public history and randomised schedule gave gains of 0, 27.5 and 28.6875 either side of 4/11 and 32/33. It also matched the cutoffs for outside income and collateral damage, to a small tolerance. The plant tables and lotteries were rebuilt from the description and agree. Astra's `verify.py`, run on a copy, matches `checks.txt`.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Asymmetry-r1/Asymmetry.md`](../../../research/Asymmetry-r1/Asymmetry.md): the leverage test, the outside income, compulsion and the three-claim summary.
- [`Asymmetry-r1/Enforcement.md`](../../../research/Asymmetry-r1/Enforcement.md): the evidence thresholds, the best gains and the collateral cutoffs.
- [`Asymmetry-r1/Stewardship.md`](../../../research/Asymmetry-r1/Stewardship.md): the plant with no retaliation.
- [`Asymmetry-r1/verify.py`](../../../research/Asymmetry-r1/verify.py) and [`Asymmetry-r1/checks.txt`](../../../research/Asymmetry-r1/checks.txt): checks and recorded output.
