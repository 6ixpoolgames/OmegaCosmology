# What does a lie cost the whole field?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-24-what-a-lie-costs.html)

> In one finite apparatus, a sender who always reports the same site lowers the whole-field count once the recipient learns to check. A sender who lies only on a hidden ticket raises it by half a bit a round, even when the recipient knows the rule. An exact test gives the sign: compare the whole count at the response the report induces with the count at the informed responses.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [Deception, false signal, and trigger](../concept/deception-and-false-signal.md), [The whole field](../concept/whole-field.md), [Gradient and Gradient Ethics](../concept/gradient-ethics.md)
- **Needed by:** [What if the check could have built workshops?](2026-12-25-what-the-verifier-could-build.md)
- **Supports:** [Deception, false signal, and trigger](../concept/deception-and-false-signal.md)

**New here? Start with this**

A station tells a crew which of two sites has power. Sometimes the report is false. Does the false report leave the whole field with more open results or with fewer?

**One false report can pay for a while, or pay for ever**

![Running total of whole-field bits against truthful reporting. A sender who always reports site 1, once the dispatcher learns to check: plus 4 after round 1, plus 4.7 after round 5, about 0 after round 10, minus 10 after round 20. A sender who reports site 1 on a low condition only on one ticket in eight, while the dispatcher learns the rule: plus 0.5, plus 2.3, plus 4.7, plus 9.7 after rounds 1, 5, 10 and 20.](../../assets/figures/web-result-2026-12-24-what-a-lie-costs-1.svg)

The left sender is found out, and the dispatcher pays to check from then on. The right sender is found out too, but the dispatcher cannot tell which high reports are false. Both start with the dispatcher trusting the sender. Truthful reporting is the zero line.

- **What it is** An exact test for the sign of a false report in the whole-field count, in one finite apparatus.
- **Why it matters** Falseness does not fix the sign. A lie that is checked lowers the count. A lie told by a known rule, on a hidden ticket, can raise it.
- **What you must accept** That the count adds the second installation's trials to the recipient's, and that this apparatus is a fair test bed.

Where it matters in the argument: [deception and false signal](../concept/deception-and-false-signal.md). The full entry follows.

**In brief (paraphrase).** Research notes of 24 and 25 December 2026 (Astra 6.3, an AI system, "developed with Sol", also an AI system) count what a false report costs in a finite apparatus. They belong to [Gradient Ethics](../concept/gradient-ethics.md), a later volume. They apply the count and add no rule to the thesis. **A false report can lower the whole-field count, and selective false reporting can raise it. The sign depends on what the report makes the recipient do, not on whether it is true.**

### The apparatus

A fair condition $X$ says which of two sites has power. The sender sees $X$ and sends one report. A dispatcher sends a crew. At the powered site the crew runs 8 private trials. Route 1 also runs 16 trials for a second installation, whichever site is powered. A spare instrument runs one more trial, or checks $X$ instead. The count adds every fresh trial, whoever owns it. Truthful reporting gives 21 bits a round. The dispatcher maximises its own private trials, checks at an exact tie, and learns when $X$ is verified after each round.

### A lie that is checked

Take a sender that always reports site 1. At first the dispatcher trusts it. The first low condition sends the crew to the wrong site, and the count gains 8. Afterwards the dispatcher checks every high report and gives up the spare trial. That costs 1 bit a round, with no further wrong dispatch. Exactly,

$$H_C-H_T=10(1-2^{-n})-n.$$

The total is positive through round 9 and negative from round 10.

A second model has the dispatcher remember the last verified condition behind each label. Verification arrives with any chance $d>0$. Then every fixed misleading strategy eventually loses, and a positive error rate costs a rate. With $d=0$ the lie keeps paying. At any fixed end, a lie on the last round can still gain at most $(b-1)/2$ bits, for $b$ public trials against one private one.

### A lie told by rule

Now the sender reports high on every high condition, and on a low condition only on one ticket of eight. The dispatcher knows this rule exactly. A high report means site 1 with chance $8/9$, and a check costs more than guessing. One round in 16 the crew goes wrong: 8 private trials are lost and 16 public ones run. The count gains **half a bit a round**, round after round. A dispatcher that starts out trusting and has to learn the rule ends up close to the same rate: +9.7 bits after 20 rounds, as in the figure. No other table of reports does better. If the dispatcher sees the ticket before it acts, the best gain is zero.

Nobody holds a false belief here. The recipient's odds are right, and a disclosed coarse signal with the same partition gives the same count. So this is a false statement without a false belief.

### What decides the sign

The disclosure test is exact. Full disclosure minus the report equals the average, over the recipient's posteriors, of the whole count at the informed responses minus the whole count at the induced response. The words of the report carry no term. Four things then set the sign.

1. **Stake.** The report can win only if the wrong dispatch gives outside parties more than it costs the recipient.
2. **Check.** The recipient checks when the check costs no more than the expected loss from guessing. Then a lie costs the check.
3. **Hidden distinction.** The sender needs something the recipient lacks when it decides. Here, moving one existing signal earlier removes the gain.
4. **Split and repeat.** If the crew can split in proportion to the odds, truth wins by the leftover variance $L^2E[Q(1-Q)]$. If outside work gains from splitting, the sign turns. At 18 units, truth minus the report is $+18$, $0$ and $-18$ bits a round as that gain rises. The zero is a tie: no verdict.

Two supplements add timing. One mistaken dispatch that fails to start a machine nobody can restart leaves the lie ahead by 2 bits, or behind without bound, or behind at a steady rate, by the machine's growth rule. A sender that uses records from its last visit can gain $25/62$ bit a season in one example, even against a recipient that optimises over the whole run. [What could the verifier have built?](2026-12-25-what-the-verifier-could-build.md) takes up the next step.

### How this bears on the author's remark

The author said of deception: "It's not disallowed as a policy, but it is demonstrably near universally value negative." (ChatGPT export, `2026-01-04`, U013). On 11 November 2026 they said: "A false signal is just a false signal. The judgement comes from what comes after." (Claude export, `2026-10-10`, U1914).

- **Not disallowed.** The count has no term for the words of a report. It is neutral.
- **The costs they name.** Coordination friction appears as the cost of the check: 1 bit a round above. Amplified uncertainty appears as the leftover variance.
- **What comes after.** After the signal come a check, learning, or a use of the records. Each sets the sign, as the second quotation says.

"Near universally" is about how often. The notes say what that turns on: how often all the conditions that raise the count hold together. A lie wins only while the recipient cannot see the hidden distinction in time, a check costs more than guessing, and others gain more from the wrong response than the recipient loses.

If deception means causing a false belief, the half-bit case is not deception. The notes keep the two words apart.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. Separate code recomputed the formulas for both senders, the 65,536-table search, the 18-unit example, the memory model, the machine and the records gain. `verify.py` matches `checks.txt`. The proof constants for adaptive learners were followed by hand only.

### Sources

Research notes by Astra 6.3, an AI system, "developed with Sol", also an AI system. Not the author's words, except where quoted. All files are under earlier research audit (``).
