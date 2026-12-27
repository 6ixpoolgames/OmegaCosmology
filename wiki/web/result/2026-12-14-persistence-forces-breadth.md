# When does a persistent relation force greater lushness?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-persistence-forces-breadth.html)

> A relation that can continue only by answering fresh differences forces breadth on the histories that sustain it, and under pure deletion of alternatives the lead is unbounded; but a rival that stops branching can still stay ahead at every late horizon while dying with probability one.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Supports:** [Persistence and the persistence filter](../concept/persistence.md), [Lushness](../concept/lushness.md), [The rate principle (conditional): a guaranteed rate beats every finite head start](../claim/rate-principle.md)

**In brief (paraphrase).** A relation that carries one distinction for ever can sit at lushness one. A relation that can go on only by responding to fresh differences is stronger, and the note shows that its persistence puts a lower bound on the breadth of the history behind it. If a rival is the same process with its alternatives deleted, the persistent side's lead grows without bound. If the rival has dynamics of its own, a walk that is certain to stop can still hold more accumulated breadth than the persistent circuit at every late date. The note calls the second case a counterexample inside the discrete framework.

### The setting: a filter before any preference

A contact closes on side $a$ and a pulse gets through only if $a$ equals a fair physical difference $x$. Two fair settings at assembly fix the whole table $f$ (four tables, equally likely). Nothing scores a reward and nothing changes after assembly. After $m\ge1$ encounters the chance a device still transmits is $(1+2^{1-m})/4$, and among survivors the fraction with $f(x)=x$ is $1/(1+2^{1-m})$: $512/513$ at $m=10$. Survival is rare and the survivors are nearly all one form. No device changed. The note reads this as a modest sense of *filter* and as a possible interpretation of the minimal direction in [proto-teleology](../concept/proto-teleology.md), with the warning that a structure known only to exist may have been imposed or may be transient.

### Whole-field count

Compare A (contact as assembled) with B (the contact always given input 0), both counting every attempt, failed ones included. With $m$ ticks the difference in joint history entropy is $m/4-3/4+2^{-m}$ bits. It is zero at ticks 1 and 2, positive from tick 3 and approaches a quarter bit per tick. If the source keeps drawing after disconnection, the sign depends on how fast: at $d=0$, $1$ and $2$ fresh bits per inactive tick the gap at tick 10 is $+1.750977$, $0$ and $-1.750977$. Judging a field by its survivors alone would give the wrong rate.

### A test for fresh dependence

Let $S_n$ be that a checkable physical condition has been kept through tick $n$, $p_n=\Pr(S_n)$, and $b_n$ the best chance any single preassigned response script has. Then, under a consistency requirement for replay,

$$H_A(n)\ \ge\ p_n\log_2(1/b_n).$$

If the chance of going on for ever is $p>0$ and $b_n\to0$, breadth must grow without bound. The test is sufficient only: a script may work in some conditions despite fresh variation elsewhere.

### The theorem and its conditions

Suppose A can continue indefinitely with probability $p>0$ and every fixed script has zero chance of doing so. Let B be a deterministic image of A's histories through each horizon that keeps the probabilities of grouped histories, with only countably many possible complete histories up to a null set (A stopped by a rule on its observed history, with a deterministic continuation, is an example). Then $H_A(n)-H_B(n)\to+\infty$, and the gap divided by $\log_2(1/b_n)$ has lower limit at least $p$. No bound on B's mean stopping time is needed. The cost of making B is the term $H(Y_n\mid X_n)$ in the exact gap $H(X_n\mid Y_n)-H(Y_n\mid X_n)$; the result survives if that term grows more slowly than $\log_2(1/b_n)$.

A finite autonomous version needs no map between histories: a time-homogeneous chain on $M$ states with $p>0$ and $b_n\to0$ has $H_A(n)\ge p\,h_\ast\lfloor n/M\rfloor$, a positive rate. A rival with at most $d$ next records per tick that almost surely makes a last random choice has $H_B(n)=o(n)$.

### Worked example: the persistent circuit against the dying walk

A answers a fresh fair difference at ticks $1,4,9,16,\dots$ and always passes. Then $p_n=1$, $b_n=2^{-\lfloor\sqrt n\rfloor}$ and $H_A(n)=\lfloor\sqrt n\rfloor$. B walks fairly left or right from zero until its first return, then stops. Its return time $T$ has $\Pr(T>2k)=\binom{2k}{k}4^{-k}$, so B closes with probability one, yet $H_B(2m)=\mathbb E\min(T,2m)=4m\binom{2m}{m}4^{-m}\sim\sqrt{8n/\pi}$. The checks output gives:

| Tick | B still moving | A bits | B bits |
|---:|---:|---:|---:|
| 100 | 0.079589 | 10 | 15.917847 |
| 10,000 | 0.007979 | 100 | 159.572923 |
| 1,000,000 | 0.000798 | 1,000 | 1,595.768723 |

On almost every single B history A eventually has more accumulated breadth. Yet at every late date the rare B histories still moving carry enough to put B's mean ahead, by about $(\sqrt{8/\pi}-1)\sqrt n$. Both per-tick rates tend to zero. The note adds that under the book's volume rule the accumulated gap decides the ranking. (In Book I v5.2 that rule is in `manuscript (10_The_ethical_step)` §10.5 and `manuscript (14_Counting)` §B.5.)

### Which rivals can be beaten for certain

For rivals with finite expected time to stop branching, A wins against all of them exactly when $H_A(n)\to\infty$. For almost surely extinct rivals with no bound on the mean (at most $d$ outcomes per tick, finite initial entropy, arbitrary schedule) the exact criterion is $\liminf H_A(n)/n>0$. If it fails, the note builds, from checkpoints, a fixed extinction process that leads by unbounded amounts at arbitrarily late dates. So a logarithmic gain can beat every fixed offset but not every process that stops. Put the other way: a guarantee against every almost surely extinct rival holds if and only if $\liminf H_A(n)/n>0$, so no sublinear process, the returning pulse of [note 17](2026-12-14-returning-pulse.md) included, beats all stopping rivals unless the rival's capacity is capped (as notes 16 and 17 do).

### What it bears on

- [Persistence](../concept/persistence.md): the filter is shown without a preference, and the note stresses that persistence alone gives no mandate to preserve other structures.
- [Lushness](../concept/lushness.md): fresh dependence forces breadth in the persistent relation, a sufficient condition. Whether to favour that relation over a wider rival is the ethical step.
- [The rate principle](../claim/rate-principle.md): a rate versus offset ranking, with the dying walk showing that "eventually ahead" depends on whether means or accumulated gaps rule.
- [Persistence and lushness](2026-12-14-persistence-and-lushness.md): the same pressure-filter family; this note's §3 test is the replay test that note 17 uses.
- [The furnace and the forest](../tension/furnace-and-forest.md): compiler note there.

### Checks

`checks.txt` confirms the tick-10 assembly figures (513/2048 and 1/1024 live, $512/513$, gaps $\pm1.750977$ and 0), replay and stopping by enumeration through 8 ternary stimuli and 256 scripts, the finite-chain bound on 42 chains through 100 transitions, the first-return table above, and the checkpoint lead through 1,048,575 ticks. Compiler arithmetic: the A–B gap formula gives $0,0,0.125$ at ticks 1 to 3. The general theorems (the unbounded gap in §4, the $o(n)$ rival rate in §5, the exact criterion in §7) rest on the note's proofs. The script checks them only on finite instances.

### Limits

From the note: the model is discrete and the stopping rule is fixed. The counterexample needs an unbounded counter in A, unbounded displacement in B and a law that supplies fair transitions only when enabled. It does not show a real gas loses all consequential relations. The necessity half of §7 uses a schedule that may need unbounded memory. Physical content is [note 16's](2026-12-14-physical-return.md) question.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. The reviewer re-derived §§1, 2, 6 and the checkpoint construction of §7 and found them correct, and found the proofs of §§3 to 5 valid given the consistency requirement.

- Everything in §§3 to 5 rests on the consistency requirement for replay (a clamp that reproduces the actual responses leaves the process unchanged on that history). The note itself flags it as needing an independent check. A thermal environment can break it, because installing a clamp changes the physics.
- The §4 theorem needs B to be a deterministic image of A. Any summary that says "A beats rivals that stop" without that condition is over-strong, and §7 shows it false in general.
- The §6 counterexample is a rival that stops and still beats a circuit with $\sqrt n$ breadth. Because §7 is an if-and-only-if, the same reversal is available against any sublinear A unless the rival's capacity is bounded. That is why notes 16 and 17 exist.
- The note says this is a counterexample inside the discrete framework and draws nothing about an actual gas.

### Waiting on the author

1. Is "best fixed script" the right test of responding to a fresh difference, and may a persistent relation be required to pass it before it counts?
2. When a persistent relation is ahead on accumulated breadth on nearly every history but behind in mean at every late date, which ranking does the framework adopt?

### Sources

Research note 15 by Astra 6.3 (an AI system). These are not the author's words.

- [`Consequential-Persistence-r1/Consequential_persistence.md`](../../../research/Consequential-Persistence-r1/Consequential_persistence.md): the setting, theorems and counterexample.
- [`Consequential-Persistence-r1/checks.txt`](../../../research/Consequential-Persistence-r1/checks.txt): the numbers checked above. `verify.py` was not run for this entry.
