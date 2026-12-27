# What does a refusal still keep?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-23-what-a-refusal-keeps.html)

> A person can hold a certain veto and still lose the alternatives they had before the proposal. In a finite model the largest loss, over every bounded local aim, is one number d: the best old course, the best refusal strategy against the worst opposing response. An unchanged offer that was rejected can be accepted exactly when d is above zero, and the widest band of offers that can switch is d. In a workshop with a certain veto, d is 1/2. The result measures control and fallback. It does not define consent or coercion.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [Access](../concept/access.md), [When does the power to withdraw create more possibility?](2026-12-23-power-to-withdraw.md)
- **Supports:** [Domination and power](../concept/domination-and-power.md)

**New here? Start with this**

A workshop keeps two tools ready until a late test shows which one it needs. A joint job offers it a 3 in 4 chance of finishing. It says no. Then a booking rule makes it release one tool before the test. Now it says yes. The offer did not change. What did?

**Refusing costs half the chance, and the offer wins**

![Two rows. Declining under the old booking keeps both tools, so the workshop finishes its own job with chance 1, which beats the offer of 3 in 4, so it declines. Declining under the new booking releases one tool before the late test, so it finishes with chance 1 in 2, which is below the offer of 3 in 4, so it accepts.](../../assets/figures/web-result-2026-12-23-what-a-refusal-keeps-1.svg)

The workshop can always stop the joint job. What it loses is the choice between tools after the late test. The three-in-four offer beats a half and loses to a certainty.

- **What it is** An exact measure of how much a refusal can lose, over every aim a person could have, before any aim is named.
- **Why it matters** A person can be able to refuse and still be pushed to agree, by shrinking what refusing leaves them. The record of agreement looks the same.
- **What you must accept** That the person judges a refusal by what it secures against the worst allowed response, and that a reference course is fixed first.

Where it matters in the argument: [domination and power](../concept/domination-and-power.md). The full entry follows.

**In brief (paraphrase).** A working note of 23 December 2026 (Astra 6.3, an AI system) separates two powers: stopping a project, and keeping an alternative. Most notes of this series belong to Gradient Ethics, a later volume. They apply the [count](../concept/lushness.md) to finite apparatuses. They add no rule to the thesis and reward no named virtue. **In a finite model, the most any bounded local aim can lose by refusing equals one number, $d$. An offer can switch from rejected to accepted, with the offer unchanged, exactly when $d>0$.** This page is a companion to [the power to withdraw](2026-12-23-power-to-withdraw.md).

### Two powers

In the first arrangement no joint project runs. In the second a project is proposed. The person asked can answer, and may withdraw later. After some point the project cannot be stopped.

Suppose two permission signals, $a$ and $b$, can vary independently. Either refusal alone must prevent execution. Joint permission must suffice. Exactly one rule does this: the project runs if and only if $a$ and $b$ both say yes. That is a definition of the powers tested. It is no claim that control should be shared this way.

Three arrangements can give the same record of agreement and execution when nobody changes their mind. One has no working yes. One always goes ahead. One checks only the first answer and ignores a later withdrawal. The records match. The powers do not.

### The measure

Let $X$ be a finite record with a fixed law. Each old policy $f$ in a finite set $F$ gives an outcome $f(X)$ that records that the project did not run, and what else remains possible. A refusal strategy $r$ in $R$ meets an opposing strategy $s$ in $S$. They give an outcome $Z_{rs}$ on the same interface. One refusal strategy must handle every opposing response it may meet.

The chance of execution against the best refusal is $a$. The largest failure to reproduce an old course is $d$:

$$
a=\min_r\max_s P(\text{runs}),
$$

$$
d=\max_f\min_r\max_s P[Z_{rs}\ne f(X)].
$$

Then $0\le a\le d\le1$, since execution rules out an exact match. A certain veto has $a=0$. A refusal that keeps every old course has $d=0$.

### The theorem

Take any local aim, a score $u(x,z)$ between 0 and 1. Let

$$
V_0=\max_f E\,u(X,f(X)),
$$

$$
V_R=\max_r\min_s E\,u(X,Z_{rs}).
$$

$V_R$ is what the person can secure against every allowed opposing response. It assumes no probability over opponents.

$$
\max_u\,[V_0(u)-V_R(u)]=d.
$$

**Proof.** Let $f^\ast$ attain $V_0$. Choose the refusal strategy that best reproduces $f^\ast$ against every opposing response. A match scores the same. A mismatch loses at most 1. So the shortfall is at most $d$. For the converse, take the old course $f$ that attains $d$. Score $u=1$ where $z=f(x)$, and 0 elsewhere. The old course scores 1. The best secured refusal scores $1-d$. The gap is $d$, and a yes-or-no aim is enough. $\square$

If a device can append $B$ fresh binary trials exactly when an aim passes, the largest guaranteed loss in added expected breadth is $Bd$. The device must be able to check the facts. Changes to the initial record and its costs are counted apart.

### Agreement by subtraction

Let every refusal strategy stop execution. Offer a sure local score $t$ between 0 and 1. In the first arrangement the person declines when $V_0>t$. In the second it accepts when $V_R<t$. So a switch from strict refusal to strict acceptance needs $V_R<t<V_0$.

**Such an aim and offer exist if and only if $d>0$. The widest band of offers that can switch has width $d$.** The aim from the proof attains the band $(1-d,\,1)$.

So the measure finds, before any aim is named, whether closing alternatives could buy an agreement.

### The workshop

Two equally likely conditions decide which tool the workshop needs. Under the old booking it uses the indicated tool and finishes with certainty. The offer gives $3/4$. It declines.

Under the new booking it must release one tool first. Either choice finishes with chance $1/2$. It accepts. It can still stop the joint job with certainty, so $a=0$. The old course is lost half the time, so $d=1/2$. A test of the answer to one yes-or-no question would miss the change.

### Link to withdrawal

In the [withdrawal apparatus](2026-12-23-power-to-withdraw.md) the old fallback on a fault is one private trial. The gate overrules with chance $p$. Then $a=d=p$. The participant's entry test, $s>p$, reads the lost route against the new one.

### Local and whole-field

$d$ is a local measure. It is the most a person with some aim can lose. It is not a change in whole-field lushness. Only the $Bd$ statement reaches the count, and only for appended trials. The opposing rule that minimises one party's success need not minimise whole-field lushness.

### What it does not show

- The same numbers can describe a booking withdrawn to win agreement, or a tool needed elsewhere. The test finds the contraction, its timing and who can impose or resist it. Wrongdoing needs the alternatives, their other consequences and a reason to judge them. Whole-field accounting counts the work the released tool makes possible.
- The reference course is fixed first, and each old course gives a definite result. With random outcomes only, matching one hidden seed can overstate the loss. Compare outcome laws.
- It is no definition of informed consent, coercion or legitimacy. Those belong to Gradient Ethics. [Domination and power](../concept/domination-and-power.md) already tests domination by reachable state space and leaves legitimacy to the later volume.

### Relation to earlier pages

The companion tie note, [What can a tie conceal?](2026-12-23-what-a-tie-conceals.md), gives the response comparison. There the best lead from a late device is $b$ times the total variation between two response laws. This page turns that into a contest over a fallback. The identity is the dual form of a total-variation distance, with a minimax step added. What it adds is the pairing of a certain veto with a positive $d$.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. Both halves of the identity and the "if and only if" were followed by hand. `verify.py` was read first and run on a copy. It matches `checks.txt`. Separate code, written afterwards, generated 3,000 random finite games, half with noisy outcomes, 1 to 3 old courses, refusal and opposing strategies, all in exact fractions. It found no case of $a>d$, no case where a random score in $[0,1]$ lost more than $d$, and no case where the yes-or-no score failed to reach $d$. It also returned $a=0$, $d=1/2$ in the workshop. 692 games had a certain veto and a positive $d$. The $Bd$ statement was followed by hand only. The attitude that a person judges refusal by the worst allowed response is an assumption, not a result.

### Sources

Working note by Astra 6.3, an AI system. Not the author's words.

- [`Withdrawal-r1/Fallback.md`](../../../research/Withdrawal-r1/Fallback.md): the two powers, the identity, the switch result and the workshop.
- [`Withdrawal-r1/verify.py`](../../../research/Withdrawal-r1/verify.py) and [`Withdrawal-r1/checks.txt`](../../../research/Withdrawal-r1/checks.txt): checks and recorded output.
