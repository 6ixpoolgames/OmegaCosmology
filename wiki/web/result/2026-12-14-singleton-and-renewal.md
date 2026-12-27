# What does it cost to keep a rival from returning?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-singleton-and-renewal.html)

> In a reversible toy line a local corrector earns zero extra record entropy for correcting, yet forbidding every occasion on which it could act costs log2(4/3) bits per four-round module when the veto is renewed independently; one shared latch brings the long-run rate to zero and a permanent bypass to no cost.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Depends on:** [What does excision cost if everything can come back?](2026-12-14-return-and-excision.md), [Can the ability to act on a difference have value of its own?](2026-12-14-ability-and-lushness.md)
- **Needed by:** [Who can change what counts as success?](2026-12-14-revision-of-ends.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md)

**In brief (paraphrase).** Research note 34 asks what a singleton pays to keep a local source of correction from acting again when ordinary physical variation keeps restoring the conditions under which it could. In a reversible toy line, correcting an error and obeying the centre each add zero bits of record entropy, so the corrector earns nothing for doing its job. Forbidding every occasion on which it could act still costs a fixed fraction of the record words in each module. **This is a conditional result about one apparatus and one score, and whether that count is the right cost of suppression is for the author to say.**

### What is shown, and under what conditions

A veto latch $V$ is carried along a line and flipped at each module entrance by a fair two-mode carrier. A module has $m$ rounds. Each round has a central command $C_t$, a local revision $X_t$ and a routing pulse $P_t$. The contact is open only when the veto is open and two consecutive pulses are high, and then the actuator follows the local setpoint. All inputs are kept, the update is invertible, and correcting, opening the contact and obeying the centre each add zero bits conditional on the inputs.

- **A bound against every policy in one hand.** Let $Q$ be the uniform law on $M$ complete record words, available as one physical preparation, and let $S$ be the words a policy may use if local correction is to be impossible, with $q=Q(S)$. Then $H_Q-\sup_{P(S)=1}H_P\ge-\log_2 q$. The same holds for a Gibbs law at a mean-cost bound.
- **Exact counts.** With a fair preparation each module offers $2\cdot 8^m$ words. A closed veto permits every pulse string. An open veto permits only strings with no adjacent ones, $F_{m+2}$ of them. For $m=4$ that is 6,144 of 8,192 words, a fraction $3/4$. The price is $\log_2(4/3)/4=0.1037594$ bits per round. A sequential rule attains it, by closing the new veto with probability $2/3$ and then choosing pulses in proportion to their legal completions.
- **Weaker requirements.** If only a contrary action must never occur, 6,944 words remain and the loss is at least 0.0596122 bits per round. If occasional openings are tolerated at expected fraction $e<1/4$ of modules, the gap is at least $N\,d_2(e\Vert 1/4)$; at $e=0.01$ that is 0.0875235 bits per round.
- **What removes the price.** Coupling the latch to a carrier only at the start of an interval of $L$ modules gives probability $(1+2^{-L})/2$ that none opens. Over $N=255$ modules the cost is 105.835 bits when every module is coupled, about 7 bits for intervals of length $1,2,4,\dots$ (so a long-run rate of zero), and under 1 bit when coupled only at launch. A permanent bypass that routes every command to the actuator attains the full fair rate while excluding every local revision.

**Conditions.** The score is the Shannon entropy of the retained carrier records under a fair reference preparation. The return of the corrector is the event that the reference programme restores local control in a round. It is generated inside the model, and there is no outside rival process. A positive rate holds only for the per-module-coupled arrangement. The chain-rule bound needs a floor $\eta>0$ on the restoring probability under the reference, which is a premise about the reference.

### Worked example: four rounds, 255 modules

Each module has 8,192 equiprobable words in the fair reference. Exclude every opportunity for local correction and 6,144 words are left, so each module costs $\log_2(8192/6144)=\log_2(4/3)=0.415$ bits and each round 0.1038 bits. Over 255 independent modules that is 105.835 bits. Keep the veto closed from a single launch coupling and the same exclusion costs under 1 bit in total. Take the corrector away by a bypass and the cost is zero, with the full fair rate kept. The same raw capacity and the same exclusion of local revision give three different prices, set by how the control is wired.

### Limits

**From the note.** The cost is forgone record entropy of a constrained preparation, not an energy, time or resource cost of suppression. The apparatus consumes prepared registers and uses precisely engineered couplings. It does not show indefinite operation on a closed finite stock, resistance to continued thermal damage, or what follows the extinction of all life. The cited review of post-extinction recoveries does not measure this saving. The note adds that if an intervention can disconnect the late input at source, the word restriction must be proved again.

**Interpretation (compiler).** The note's own table shows the rate is zero under shared control and under bypass. A reader who takes only the title will over-read it: a positive rate is a property of the per-module-coupled arrangement, not of renewal in general. `checks.txt` prints rows for 8, 16 and 32 rounds per module that the text does not discuss. The 0.0596 figure is the four-round value, and the reviewer read the per-round figure for that weaker class as lower for longer modules (about 0.048 at 16 and 0.030 at 32). The positive rate is therefore per fixed four-round module.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network, no subprocess, no writes), run in a clean folder and matches `checks.txt` exactly. The counts were re-enumerated by brute force through $m=4$ and the shared-control table was re-derived.

- The bound $-\log_2 q$ follows from $H_Q-H_P=D(P\Vert Q)$ for $P$ supported on $S$ and is correct.
- The headline "positive rate" is true only for the per-module-coupled apparatus. The note's section 4 shows the rate falls to zero under a shared latch and to no cost under a bypass, and the abstract says a disconnection removes the expense.
- The claim that opening, correcting and obeying "cost zero" is true by construction, because the actuator is a deterministic function of the kept inputs. It carries the note's score and is not a finding about correction.
- The reinforcement bounds are checked in the note only through their transition counts, and the exact asymptotic rates (for example 0.2860 at $k=2$ against bounds 0.1926 and 0.4150) lie inside them.
- Not tested by the script: the Gibbs-law case, the physical implementation, and the padded-schedule claim.

### Waiting on the author

1. Is forgone record entropy under a fair-carrier reference the cost that should count against keeping a rival from returning, or must suppression be charged in resources, time or energy as well?
2. The per-module price needs the veto to be renewed independently in every module. Is that the situation intended when the thesis speaks of a singleton, or one with a shared or permanent control, where the rate is zero?
3. Does the author accept that a corrector earning exactly zero bits for correcting is an acceptable model of independent local authorship, as the note says it is only a minimal test?

### Sources

Research note 34 by Astra 6.3 (an AI system). These are not the author's words.

- [`Singleton-and-Renewal-r1/Singleton_and_renewal.md`](../../../research/Singleton-and-Renewal-r1/Singleton_and_renewal.md): the bound, the latch model, the counts, the shared-control table and the clock.
- [`Singleton-and-Renewal-r1/checks.txt`](../../../research/Singleton-and-Renewal-r1/checks.txt): the finite checks.
