# A returning pulse that outgrows every same-budget rival with a countable, exactly decoherent history law

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-returning-pulse.html)

> In a discrete quantum lattice gas with three particles and fixed energy, a pulse that returns from a receding reflector generates log2 n plus a constant bits of joint history, which beats every fixed rival with the same particle budget, exactly decoherent histories and a countable complete history law (one that stops branching); persistent rivals are not covered, and the model grants unbounded empty space, an ordered prepared start and a receding reflector with no recoil.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Supports:** [Structure rises above the baseline, and life is the existence proof](../claim/structure-rises-above-the-baseline.md), [The lushness profile, and volume](../concept/lushness-profile.md), [Persistence and the persistence filter](../concept/persistence.md)

**In brief (paraphrase).** [Research note 16](2026-12-14-physical-return.md) found that the dying walk's lead needs more physical resource than a finite device supplies. Note 17 builds a persistent process that fits inside such a budget. In a discrete quantum lattice gas, three particles (a relay, a pulse and a reflector moving away at one site per tick) and a fixed conserved energy give a joint history entropy $H_A(n)=\log_2 n+O(1)$. Every fixed rival with the same particle budget, exactly decoherent histories, and a complete history law concentrated on countably many histories (almost surely finitely many forks) has $H_B(n)=o(\log n)$. The gap divided by $\log_2 n$ tends to 1, even if the rival's mean lifetime is infinite. Per-tick rates for both tend to zero.

### The model and the comparison

The lattice is one-dimensional, with a bounded starting region, a finite number of internal modes per particle, particle numbers conserved, and no bath, clean cells or external decisions. A pulse travels three sites per tick. The reflector moves one site per tick to the right. At the relay the pulse's returning label $b\in\{0,1\}$ selects a transfer that arms the relay; a matching transfer lets the pulse launch again (leaving at $t+2$ for route 0, $t+4$ for route 1); a miss lets the pulse pass left and the loop ends. At the reflector a two-dimensional Hadamard makes the next label a fair bit. The pulse's arrival times encode the labels: with $s=1+t/4$ the next encounter is $s'=2s+b$, so the binary digits of the encounter number are the previous labels and every finite label word lands on a distinct basis state. Hence branch vectors stay orthogonal and the histories can be counted jointly. The model is given as an explicit permutation table on local states, with a conserved excitation number $q$.

Histories are counted only where the branch vectors are orthogonal at every finite horizon. That is a stronger condition than labelling the terms of a coherent sum.

### The count

After $n$ completed updates let $m=\lfloor(n+2)/3\rfloor$ and $k=\lfloor\log_2 m\rfloor$. Exactly $m+1$ histories are live and

$$H_A(n)=k+\frac{m-2^k+1}{2^k}=\log_2 n+O(1).$$

Worked values, all in the checks output: 1 bit at tick 1; 1.5 at tick 4; 2 at tick 7; 3 at tick 19 (8 records); 5.09375 at tick 100 (35 records); 8.308594 at tick 1000 (335 records); 9.001953 at tick 1536 (513 records); and, by the formula, 18.271572 bits at a million ticks (333,335 records). The effective count $2^H$ grows roughly in proportion to elapsed time.

### Every fixed extinction process

A competitor may use the three particles differently, delay its end by any available time and have any temporal correlations. Call it extinct if its whole history has almost surely finitely many genuine forks (it suffices that its law sits on a countable set). In an exactly decoherent family with at most $a$ particles on an interval of length $O(1+n)$ the number of distinguishable prefixes is at most $C(1+n)^a$. Choosing $J$ complete histories of mass $1-\eta$ gives

$$H_B(n)\le\log_2(J+1)+\eta\log_2 K_B(n),\qquad \log_2K_B(n)\le a\log_2(1+n)+O(1),$$

so $H_B(n)=o(\log n)$. No assumption on the mean, median or tail of the lifetime is needed. For partial extinction, a countable set of histories of mass $\delta$ gives $\limsup H_B/\log_2 n\le a(1-\delta)$; with the relay and reflector fixed ($a=1$) any positive chance of permanent cessation suffices, and when all three particles may be redeployed the estimate needs $\delta>2/3$.

### Controls

Clamping the transfer to a fixed response: the chance of passing $j$ encounters is $2^{-j}$. The mean escape time is infinite, yet the whole distribution has entropy $\sum_{j\ge0}(j+1)2^{-j-1}=2$ bits (1.998 at tick 1536 in the checks for clamp 0, 1.996 for clamp 1). Choosing the wrong response on every label gives 1 bit. The working relay gives 9.001953 bits after 511 reflector splits and 768 repair transitions in the same 1,536 updates.

A bypass keeps the charge on the pulse so the relay never recharges. Its external history is identical, so it ties at every horizon (9.001953 bits, 0 repair transitions). Compiler note: this means the theorem is about continued branching in the field, not about the survival of the original relay. The note says as much: the theorem cannot require the original bearer when another arrangement does the same work.

Sensitivity: an unbalanced reflector with probabilities $p,1-p$ gives $h_2(p)\log_2 n+O(1)$, still enough. A permanent loss probability bounded below by $\epsilon>0$ at each live encounter caps survival of $j$ encounters at $(1-\epsilon)^j$, and the loop has no defence against that. In a sealed finite-dimensional system only finitely many splits are possible, so the example needs growing accessible room.

### What it bears on

- [Structure rises above the baseline](../claim/structure-rises-above-the-baseline.md): an idealised case of a process that keeps branching and renews its own capacity to branch. **Interpretation (compiler):** it grows as $\log n$, not as a compounding rate, and it is compared with processes that stop, not with a thermal bath that does not. It does not bear on whether structure beats bare fluctuation.
- [The lushness profile](../concept/lushness-profile.md): a case with both rates tending to zero where the accumulated gap decides the ranking.
- [Persistence](../concept/persistence.md): a minimal self-maintaining relation in the sense of the note's reference to a Book II outline, with no inference about experience or pursued ends.
- [The dying walk](2026-12-14-persistence-forces-breadth.md): **Interpretation (compiler):** the walk of note 15 would need about $2^n$ distinguishable live histories, more than the polynomial prefix bound allows here, which is the same point as note 16's finite-carrier cases. The note does not say this in these words.

### Limits

From the note: unbounded initially empty space and a local unitary update are given. A closed laboratory realisation with a time-independent local Hamiltonian, a paid clock and tolerance of thermal faults is open ([note 18](2026-12-14-autonomous-pulse.md) addresses part of it). The relay's form is not claimed to be needed by nature. A classical stochastic rule with unrecorded draws does not satisfy the history bound automatically. The ethical conclusion is narrower: preventing the final loss of all branching can be favoured under a common resource bound, and which relations accomplish it in a world where their material has other uses is a separate comparison. The theorem holds for each fixed rival, not for one deadline beating all.

### Checks

`checks.txt` confirms the encounter-map orthonormality and conserved charge, the record counts and entropies quoted above, the fixed-script controls through nine rounds, five reflector biases through 12 levels and the 1,536-update runs. The formula at a million ticks is evaluated by the script from the closed form, not by propagation; compiler arithmetic agrees ($m=333{,}334$, $k=18$). The extinction bound, partial-extinction threshold and capacity estimates rest on the note's proofs. `verify.py` was not run.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats; correct inside its class. The encounter-time recursion, the entropy formula (checked against the table at ticks 1, 4, 7, 19, 100, 1000 and 1536), the capacity bound, the clamped control and the bypass tie were re-derived and agree. The headline compresses the class. The conditions that must travel with it:

- **Same particle budget.** The rival has the same finite number of carriers.
- **Exactly decoherent histories.** Orthogonal branch vectors, so the number of non-zero histories is capped by Hilbert-space dimension. The note's own section 1 says a classical stochastic rule with unrecorded draws does not automatically satisfy this, and [note 15 section 7](2026-12-14-persistence-forces-breadth.md) shows the unrestricted statement is false for any sublinear process. The result is about which counting convention is adopted, not about processes in general.
- **A countable complete history law.** The rival stops branching; a rival that is almost surely extinct, in the sense of finitely many forks.
- **Persistent rivals are not covered.** With $a=3$ carriers a rival's capacity is up to $3\log_2 n$, above the pulse's coefficient of 1. The note does not show whether a never-stopping three-particle process can realise an exactly decoherent family of that size, so it does not show the pulse beats a same-budget rival that keeps branching.
- **The bypass ties exactly.** An arrangement that keeps the charge on the pulse has the identical external history (9.001953 bits, no repair transitions). The theorem is about continued branching in the field, not about the original relay's survival, and not about beating a rival that keeps branching.
- **Granted resources.** Unbounded initially empty space (a sealed finite box allows only finitely many splits); an ordered prepared initial state; a receding reflector with a local collision rule and no recoil or energy cost (the note says an optical mirror would require redoing the dynamics); discrete time as fundamental.
- **Fragility and rate.** Any irreversible loss with probability at least $\epsilon$ per live encounter gives survival $(1-\epsilon)^j$ and extinction; the note says it has no defence. The per-tick rate is zero, about $1/(n\ln2)$ bits per tick.

### Waiting on the author

1. Is a process that keeps its own capacity to branch, compared only with processes that stop, the comparison the second foundation asks for, or must the rival be one that keeps branching (heat)?
2. How should growth at $\log_2 n$, with per-tick rate tending to zero, rank against a lasting offset under the volume rule?

### Sources

Research note 17 by Astra 6.3 (an AI system). These are not the author's words.

- [`Returning-Pulse-r1/Returning_pulse.md`](../../../research/Returning-Pulse-r1/Returning_pulse.md): the model, the count and the extinction theorem.
- [`Returning-Pulse-r1/checks.txt`](../../../research/Returning-Pulse-r1/checks.txt): the numeric checks.
