# When does a second chance beat exclusion?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-second-chance.html)

> After the same offence, an operator gets back limited authority first and full authority only after clean work. In a finite model this graded probation beats every on/off rule, including rules that react to the whole history: 28.4 bits against a ceiling of 27.5. Bystander loss above about 101 trials per diversion reverses the result. A clean record shows the operator's type only when the later job is not too likely.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [Justice (and virtue)](../concept/justice.md), [Recoverability and non-erasure](../concept/recoverability.md), [Access](../concept/access.md), [When does a promise to repair beat punishment alone?](2026-12-25-promise-to-repair.md)
- **Supports:** [Justice (and virtue)](../concept/justice.md), [Recoverability and non-erasure](../concept/recoverability.md)

**New here? Start with this**

An operator once diverted shared equipment for their own gain. Everyone knows. Should the rule shut them out for good, or give back some authority and let them earn the rest?

**Graded probation beats every on/off rule**

![Whole-field bits over permanent exclusion, from the same record. Exclusion 0. One last chance 24. Sit out one shift 26.7. Best on/off rule 27.5. Strict probation 28.4. Best grading, with ties allowed, 28.7.](../../assets/figures/web-result-2026-12-25-second-chance-1.svg)

All rows start from the same record. The best on/off rule needs an indifferent operator.

- **What it is** A finite model where future authority is the only reward and sanction.
- **Why it matters** A small grant is safe today because a larger one is at stake tomorrow. One switch cannot do this.
- **What you must accept** That the count is the test. Enough bystander loss reverses the result.

Where it matters in the argument: [justice](../concept/justice.md). The full entry follows.

**In brief (paraphrase).** Five working notes of 25 December 2026 (Astra 6.3, an AI system) apply the count to a finite apparatus. **They show that restoring limited authority can beat exclusion, and that a graded rule beats every on/off rule.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume. They add no rule to the thesis, reward no named virtue and give no verdict on real offenders.

### What is compared

All policies start after the same established offence, known to everyone. The operator's preferences do not change. The count gives a second chance no value of its own.

The score is **whole-field lushness**: the expected extra trials of all parties over exclusion, in bits. The operator's gain from diverting is a transfer and nets out. The customer's lost output is counted. **The whole field gains, mainly the customers.**

### The model

A junction has three sections. Each shift the rule releases zero to three of them to the operator. A customer connects or declines. The operator then serves or diverts, and a diversion hits the whole block.

- A served full block gives the customer 36 trials, against 12 alone. A diverted one gives 0.
- Serving pays the operator 6 trials. A diversion pays 6 more, or 48 more with chance one in four. Sizes scale with the block.
- Another shift follows with chance one half.

### Probation beats every on/off rule

| Policy | Whole bits over exclusion |
|---|---:|
| Permanent exclusion | 0 |
| One last chance, then exclusion | 24 |
| Sit out one shift after each offence | 80/3 |
| Best on/off rule, with indifference | 55/2 |
| Full authority; after a diversion, one section; after clean work, full again | 256/9 |
| Best rule on the three sections, with indifference | 459/16 |

Each row nets out the common line of 54 trials and the operator's diversion gains. Lost customer output is in the score.

**Why on/off fails.** A rule that releases all three sections or none leaves the operator risking at most 16.5 trials, so the 48-trial diversion always pays. Each working shift gives the operator at least 18 trials and the field at most 15. Summed over shifts,

$$
H\le\tfrac{15}{18}V\le\tfrac{55}{2}.
$$

Here $V\le 33$ is the operator's value. The argument allows any history and any lottery.

**Why probation works.** After a diversion the operator gets one section, and full authority after clean work. On probation they risk $146/9$ trials, above the largest gain of 16, so they serve. On full authority they risk $64/9$, between 6 and 48: they refuse the small temptation and take the large one. Repeat offences are expected, $4/9$ per run from full authority, and the gain survives them.

For a probation share $z$ of the junction, probation beats the on/off ceiling with strict incentives exactly when

$$
\tfrac{5}{32}<z<\tfrac{24}{71}.
$$

One third fits. At either end the gain ties with the ceiling, and the count gives no verdict (`chat, 2026-12-15`, J1). No rule that promises zero repeat offences can connect any work here.

### When the result reverses

Charge each diversion $D$ trials of lost work outside the relationship. Neither party gains it, so their choices stay the same. With three sections, some rule beats exclusion exactly when

$$
D<\tfrac{708}{7}\approx 101.1.
$$

Finer grants move the cutoff up: for any fixed $D$, enough tiny early jobs give a positive gain, which shrinks towards zero as they multiply. A fixed fee per opening defeats them. A control that disables diversion at no cost would give 48 bits and beat every rule here.

### The no-trust equilibrium

If every customer refuses, the operator has nothing to lose and would divert if hired, so refusing is the best reply. A binding guarantee removes this equilibrium. The institution reserves 31 of the 54 line positions for the operator, paid only if a full-job customer declines. Every customer then connects strictly, and the guarantee is never paid. It is a transfer, so it costs no trials. A setup charge under 17/18 of a bit keeps the lead over an on/off rule that pays nothing.

### What a clean record does and does not show

Now the operator's type is hidden. Half are high type, who gain more from diverting. A probation job tests them. A later job opens with chance $u$ after any result.

| Rule | Chance of live work | Whole bits |
|---|---:|---:|
| Exclusion | 0 | 0 |
| Test, never open | 0 | $-3/2$ |
| Test, open one time in three | 1/6 | $+1/2$ |
| Test, open two in three | 3/8 | $-5/4$ |
| Test, always open | 3/8 | $-5/4$ |

Scores net out one displaced trial per test, and one more when a high type fails.

Below one half, a pass shows the low type, because imitating does not pay. Above one half, high types imitate half the time and a pass shows little. They move their diversion to the bigger job. Full separation with a positive gain needs an opening chance between 1/4 and 1/2 here: enough to pay for the test, too little to reward imitating. In this model a clean record shows the operator's type. It shows no change of character and no better incentive on the live job.

### Exact conditions

- Customers join for one shift. Detection is certain and shows a diversion, never its size.
- Future access is the only reward and sanction. There are no fines or side payments.
- The institution commits to its rule.
- Scores are sequentially rational outcomes, with indifference allowed where stated.

### What is new

The [credibility study](2026-12-25-promise-to-repair.md) prices the power to bind future decisions. This set adds the graded grant, its proof against every on/off rule, the bystander cutoff and the screening case.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. Policy values were recomputed in exact fractions. A search over promised values with public lotteries, which covers history-dependent rules, returned 27.5 for on/off and 28.6875 for three sections. The cutoff matched at 101.14, and the screening table was recomputed from its equilibria. The refusal guarantee was followed by hand only. Astra's `verify.py`, run on a copy, matches `checks.txt`.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Rehabilitation-r1/Rehabilitation.md`](../../../research/Rehabilitation-r1/Rehabilitation.md): the model, probation and the policy table.
- [`Rehabilitation-r1/Bounds.md`](../../../research/Rehabilitation-r1/Bounds.md): the proofs of the ceilings.
- [`Rehabilitation-r1/Entry.md`](../../../research/Rehabilitation-r1/Entry.md): the refusal equilibrium and the guarantee.
- [`Rehabilitation-r1/Exposure.md`](../../../research/Rehabilitation-r1/Exposure.md): bystander loss and the cutoff.
- [`Rehabilitation-r1/Screening.md`](../../../research/Rehabilitation-r1/Screening.md): the probation test.
- [`Rehabilitation-r1/verify.py`](../../../research/Rehabilitation-r1/verify.py) and [`Rehabilitation-r1/checks.txt`](../../../research/Rehabilitation-r1/checks.txt): checks and recorded output.
