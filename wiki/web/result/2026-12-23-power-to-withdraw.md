# When does the power to withdraw create more possibility?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-23-power-to-withdraw.html)

> In one finite apparatus a gate that may override a withdrawal leads by 0.087 bits after one round, since an override yields two public trials against one private one. From round two a binding guarantee of withdrawal beats every positive override chance, because the low-return participants it would overrule never join, and each missed start costs 1/8 bit a round. Give the gate alone a rare signal and exact protection loses again, by 1/64 bit at every horizon. Make the signal public before entry and protection wins again.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Lushness](../concept/lushness.md), [When does restraint earn its keep?](2026-12-14-when-control-pays.md), [When the applicants know the rule](2026-12-15-rulings-and-adaptation.md)
- **Needed by:** [What does a refusal still keep?](2026-12-23-what-a-refusal-keeps.md), [How much control of the ends can one authority keep?](2026-12-25-how-much-one-authority-can-keep.md)
- **Supports:** [Domination and power](../concept/domination-and-power.md), [Access](../concept/access.md)

**New here? Start with this**

You lend equipment to a project. If a fault appears, you may ask for it back. Should the project's gate be able to overrule you? Does a promise never to overrule ever pay for the whole field?

**Protecting withdrawal wins, then loses, then wins again**

![Table of three set-ups and two horizons. Lead of the best override rule over exact protection, in bits. If nobody reads an extra signal early: round 1, override leads by 0.087; round 2 or later, protection leads. If only the gate reads the signal: override leads by 0.091 at round 1 and by 0.016 at round 2 or later. If participants also read the signal before entry: override leads by 0.087 at round 1, and protection leads from round 2.](../../assets/figures/web-result-2026-12-23-power-to-withdraw-1.svg)

The same apparatus each time. Only who can read one rare signal, and when, changes. Bits are whole-field lushness against exact protection of every withdrawal.

- **What it is** A finite apparatus that prices a right to withdraw in bits of whole-field history, counting the people who never join.
- **Why it matters** A guarantee can win by what it brings in before anyone uses it. A cheap exception can beat it if only the gate sees the trigger.
- **What you must accept** That the count weighs private and public trials alike, and that the participant values only its own completed trials.

Where it matters in the argument: [domination and power](../concept/domination-and-power.md). The full entry follows.

**In brief (paraphrase).** A working note of 23 December 2026 (Astra 6.3, an AI system, "Developed with Sol", also an AI system) prices a right to withdraw in one finite apparatus. Most notes of this series belong to Gradient Ethics, a later volume. They apply the [count](../concept/lushness.md) to finite apparatuses. They add no rule to the thesis and reward no named virtue. **Exact protection of withdrawal has two sides, and both hold in one apparatus. Without an extra signal, a binding guarantee beats every override chance from round two. If the gate alone reads one rare signal, exact protection loses again, at every round.**

### The apparatus

A project needs a participant's equipment. The participant has a private chance $s$ of a personal return. One in four participants is low-return ($s=1/16$). The rest are high-return ($s=3/4$). The participant joins or stays outside. A fair coin then decides whether a fault appears. On a fault the committed participant asks to withdraw. The gate overrules with chance $p$. It announces $p$ before anyone joins and cannot change it.

| Case | Private trials | Public trials to round $T$ |
|---|---:|---:|
| Outside, no fault | 0 | 0 |
| Outside, fault | 1 | 0 |
| Joined, no fault | 1 with chance $s$ | $T$ |
| Joined, fault, honoured | 1 | 0 |
| Joined, fault, overruled | 0 | 2 |

Each trial is a fresh fair bit. The gate rules by running one adjustable binary trial and reading its result. The ruling is a function of that result, so it counts once.

### Two tests, kept apart

**The participant's test.** It counts only its own trials. It expects $1/2$ outside and $(s+1-p)/2$ inside. So it joins exactly when $s>p$. This is a local test.

**The whole-field test.** The count is the entropy of the complete history. To overrule at chance $p$, the gate must bias its trial. The trial then holds $h_2(p)$ bits, not one. Here $h_2$ is binary entropy. On a fault, the net gain over honouring is

$$
g(p)=p+h_2(p)-1.
$$

It peaks at $p=2/3$, where $g=\log_2 3-1\approx0.585$. A rule with $1/16<p<3/4$ admits only high-return participants. In the no-fault half, each low-return participant it turns away costs $T+s$ trials. The apparatus loses the whole line that participant would have started. With one in four low-return, the lead of the best such rule over the guarantee is

$$
\tfrac12\left[\tfrac34G-\tfrac14\left(T+\tfrac1{16}\right)\right].
$$

Here $G=\log_2 3-1$. Hence a fixed gain of 0.2115 bits and a loss of 1/8 bit a round.

| End | Lead of $p=2/3$ (bits) | Best rule |
|---|---:|---|
| Round 1 | +0.0865 | Overrule with chance 2/3 |
| Round 2 | −0.0385 | Honour every withdrawal |
| Round 10 | −1.0385 | Honour every withdrawal |

The lead is positive for $T<1.692$. Offset against rate decides it: the gain is paid once, and the lost start recurs every round.

From round two the guarantee beats every positive chance. If $p\le1/16$, everyone joins and $g(p)<0$. If $1/16<p<3/4$, the rule trails the guarantee. If $p\ge3/4$, nobody joins.

### A signal only the gate reads

Take a rare signal $W$ with chance $1/32$. Count it in every comparison. First, no one reads it early. Now let the gate read it when it rules. Participants know the chances but not the value of $W$ when they decide.

Take the rule "overrule when $W$ occurs, honour otherwise". The overall chance is $1/32$, below $1/16$. So both types still join. The ruling comes from $W$, so the gate's trial stays fair and costs nothing. The rule gains two public trials against one private one on the rare faults. It leads exact protection by $1/64$ bit at every horizon. No override rule can beat it among those that keep both types.

| Who reads $W$ | Best rule, round 1 | Best rule, round 2 or later |
|---|---|---|
| Nobody before the decisions | Overrule with chance 2/3 | Honour every withdrawal |
| The gate only | Overrule on $W$; chance 2/3 otherwise | Overrule on $W$; honour otherwise |
| Participants before entry, and the gate | Overrule with chance 2/3 | Honour every withdrawal |

If participants see $W$ before they join, the problem splits by the value of $W$. Each part is the first apparatus. A participant who sees certain override stays out. So protection wins again from round two. The result needs no deception: the rule is announced and its risk is known.

### What decides the sign

- **Who controls the equipment after a change of mind.** At $p=0$ a withdrawal is effective. At $p>0$ it has an exception, even on runs with no fault.
- **What can still start once the rule is known.** A turned-away participant removes a whole line of later work. The loss arises before anyone uses the power.
- **How much that route yields across the whole field.** A long enough run repays the immediate gain. A route that stays full despite a cheap exception removes the case for absolute protection.

The count does not say that guarantees always win or always lose. It says what decides the sign.

### The premises, in plain words

1. The gate announces its rule before entry and cannot revise it.
2. **The participant values only its own completed trials.** It places no value on authority, trust or being respected.
3. **A private trial and a public trial weigh the same.** An overrule yields two public trials against one private one.
4. The gate has one adjustable binary source and no other randomness. Copies and choices add no fresh entropy.
5. The type of the participant is private. A fault is a fair coin.
6. Budgets match. There is no change in waste, enforcement or reputation.

Premises 2 and 3 carry the ethical weight. Premise 1 carries the credibility.

### What a critic can refuse

- **Premise 2.** A participant who also values being respected joins less readily under a gate that may overrule. Entry then changes, and so can the sign.
- **Free entry.** The result needs that a participant can stay out. In a larger apparatus the same split appears. When people can refuse, the best plan gives up part of the last word (106 bits, [how much one authority can keep](2026-12-25-how-much-one-authority-can-keep.md)). When work is compelled, central command wins (112 bits, [when refusal is impossible](2026-12-26-when-refusal-is-impossible.md)).
- **The gate's limits.** A gate that can read a participant's type, pay for lost participation, add randomness or revise its rule needs a new calculation.

At the crossing, $T\approx1.692$, the two rules would have equal entropy. No whole round lies there. The author's ruling on an exact tie is "No verdict" (`chat, 2026-12-15`, J1).

### Relation to earlier pages

- [When does restraint earn its keep?](2026-12-14-when-control-pays.md) already counts a ruling's own randomness as breadth. Here the gate's biased trial costs entropy in the same way.
- [When the applicants know the rule](2026-12-15-rulings-and-adaptation.md) lets participants respond to an announced rule. Here the response is entry.
- [Domination and power](../concept/domination-and-power.md) says control has no fixed sign. Here the sign of one right turns on the horizon and on who can read a signal.
- [What a refusal keeps](2026-12-23-what-a-refusal-keeps.md) measures the same lost route from the participant's side. With one old fallback, the chance of being overruled equals the chance of losing it.

What is new is the pairing: a right to withdraw priced by what it starts, with exact crossovers and the reversal by one signal.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound, in the model as stated. The entry test, the gain $g$ and the lead formula were derived by hand. `verify.py` was read first and run on a copy. It matches `checks.txt`. Separate code, written afterwards, enumerated every complete record in exact fractions and matched all numbers above. A grid of 961 by 961 rules found the same best rules in each set-up. A test on 948 random parameter sets found no case where the sign test failed. The public-signal case was followed by hand as a weighted average of two copies of the first apparatus, and was also checked on the grid.

### Sources

Working note by Astra 6.3, an AI system, "Developed with Sol", also an AI system. Not the author's words, except where quoted.

- [`Withdrawal-r1/Withdrawal.md`](../../../research/Withdrawal-r1/Withdrawal.md): the apparatus, the gain, the crossover and the signal.
- [`Withdrawal-r1/verify.py`](../../../research/Withdrawal-r1/verify.py) and [`Withdrawal-r1/checks.txt`](../../../research/Withdrawal-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-15`: the author's ruling on an exact tie, J1.
