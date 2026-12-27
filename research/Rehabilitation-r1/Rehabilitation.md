# What the returning operator stands to lose

*Gradient Ethics · 25 December 2026 · [Research programme](../Withdrawal-r1/Programme.md)*

**Restoring the power to cooperate can be worth restoring the power to offend. The possibility of earning wider access tomorrow can make limited authority safe today.** We give the operator the same preferences before and after an offence. A strict probation rule beats every policy operating a single on/off switch, even one that can reconsider after every outcome. The gain survives actual repeat offences. A large enough loss to bystanders reverses the conclusion.

The comparison starts **after the same established offence**, after any initial sentence and repair. Everyone knows the record. Exclusion leaves productive work available. The question is which future permissions to offer. We do not award a second chance any independent value.

## 1. The junction

There are three identical sections of a junction. On each shift the institution can release zero, one, two or three sections to the returning operator. Write $x$ for the released fraction. The sections share a single control. A customer can use the offered block or decline. The rest runs separately. The operator can refuse, serve the block or divert it. There is one switching operation, so a diversion affects the entire connected block.

* The customer's separate equipment runs **12** trials in total. Connected sections can instead run **36** at full scale if served and zero if diverted. Unconnected sections keep their private work. Each customer wants its own trials and participates for one shift only.
* The customer decides first. If the customer connects, the operator accepts or refuses before learning the size of the temptation. Acceptance commits it to serve or divert. Running a block routes $6x$ existing trial positions to the operator's work. Diverting can route another $6x$ or $48x$ to its own work. The larger opportunity occurs independently with probability $1/4$. Both diversions are detected. The evidence shows that the switch was diverted and does not reveal the size of the temptation in time to affect permissions.
* All the operator's positions come from an automatic line with 54 standing trials. Reassignment changes who gets to run experiments. The line produces 54 trials in every case. The operator wants the expected total of its own trials over its remaining shifts. Its personal gain from diversion adds **zero** to the whole count. An offence also destroys the connected customer's production.
* After each shift there is independently probability $1/2$ of another shift. Decisions are taken before that draw. The operator persists. The institution can bind itself to any rule for future releases based on the public record, including lotteries after an outcome. No fine, side payment, replacement operator, or other signal separates legitimate control from misuse. No rule can change the opportunity after the block is connected. A refusal can always be followed by exclusion.

Both the additional production and the temptation scale with the same physical control. At one section the customer puts four private trials at risk for twelve, and the largest diversion nets the operator sixteen. At all three it risks twelve for 36 and the largest diversion nets the operator 48.

**Accounting.** Each completed trial gives one independent fair bit. Opportunity, duration and any scheduling inputs are drawn and retained on the same terms even when idle. Actions are deterministic given the records and available tickets. Trial outcomes carry no additional information about later draws. Subtract the common input entropy and the production under permanent exclusion. The chain rule leaves the expected sum of additional trials before stopping, in bits of whole-history log lushness. A flow of one per shift contributes two in expectation. The stopping law supplies the weights. No preference for earlier outcomes is assumed.

## 2. Solve the operator's choice

Let $V_C$ and $V_D$ be the operator's expected remaining private trials from the start of the next shift if it occurs, after service and diversion respectively. Include every future response in these two values. A diverted shift forfeits an expected stake of

$$
S=\tfrac12(V_C-V_D).
$$

The operator diverts when the immediate gain exceeds $S$. At equality it can choose either action. A customer rejects if the operator would always divert. If only the larger temptation causes diversion, the customer expects $27x$ on the block instead of $12x$ and accepts strictly.

Unconditional full reinstatement with identical future permissions after either action gives $S=0$. Both opportunities would be taken. Customers decline. Having a key and being trusted with work are distinct.

Under a policy that restores full access until the next offence and then excludes permanently, the private value $V$ and the whole gain $H$ satisfy

$$
V=18+\tfrac38 V,\qquad H=15+\tfrac38 H.
$$

Here 18 is the operator's six plus a one-in-four gain of 48. The whole earns $36(3/4)-12=15$ per working shift. The factor $3/8$ is the chance of service and another shift. Thus $V=144/5$ and $H=24$. The private stake $72/5$ lies strictly between six and 48, confirming both responses.

## 3. A repeatable rule

Start with one section. After service release all three next time. After **any** diversion return to one section next time. A fresh diversion during probation is possible. It would keep the operator there. Refusal returns the equipment to separate operation and ends the offer.

Write $P$ for probation and $F$ for full access. Suppose the operator serves every probation job and takes only the high diversion on a full job. Then

$$
V_P=2+\tfrac12 V_F,\qquad
V_F=18+\tfrac38 V_F+\tfrac18 V_P.
$$

Solving gives $V_P=164/9$ and $V_F=292/9$. The stake in either position is

$$
\boxed{S=(V_F-V_P)/2=64/9.}
$$

**This would fail.** A diversion on probation can earn sixteen. Keeping the operator on probation after a fresh offence gives too little reason to serve. A policy that promises the same reset after every violation cannot use the more severe threat available against an offence on probation.

Use the following rule instead.

| Current authority | After service | After diversion |
|---|---|---|
| One section, probation | Full authority | Exclusion |
| All three, full authority | Full authority | One section, probation |

The values just computed are unchanged on the proposed path. The two stakes now differ.

* On probation the operator risks $V_F/2=146/9>16$. Even the largest possible diversion is refused.
* On full authority it risks $64/9$, between six and 48. The smaller diversion is refused and the larger one is taken.

Customers strictly prefer to connect in both states. The operator strictly prefers to work. The whole gains satisfy

$$
H_P=8+\tfrac12 H_F,\qquad
H_F=15+\tfrac38 H_F+\tfrac18 H_P.
$$

Hence $H_P=200/9$ and $H_F=256/9$. Starting directly at full authority and using probation after the next offence yields **$256/9$ bits**, with positive repeat offending. Starting the same rule on probation yields **$200/9$**. The initial choice matters. In this known-operator example there is no informational reason to put the returning operator through a preliminary test.

## 4. Compare policies from the same record

The institution starts free to choose its first grant after the past offence. All the following policies face the same future opportunities. Except where stated, an offered shift starts at full authority. The scores are attainable with mutually optimal responses after each history. A policy can support more than one such outcome.

| Policy | Expected additional whole bits until stopping |
|---|---:|
| Permanent exclusion | 0 |
| Unconditional reinstatement, no consequences for diversion | 0 |
| One last chance, then permanent exclusion | 24 |
| Sit out one shift after each offence, then return | $80/3$ |
| Best possible full-or-off policy, allowing indifference | $55/2$ |
| Full, then one-section probation after a diversion, strict incentives | **$256/9$** |
| Best policy with the three sections, allowing indifference | **$459/16$** |

For one shift out, the operator values a full offer at $18/(1-3/8-1/16)=32$ and risks eight. Whole output is $15/(1-3/8-1/16)$. In the strict probation rule the expected number of repeat offences from full access solves $N_F=1/4+(3/8)N_F+(1/8)N_P$ and $N_P=N_F/2$, giving $N_F=4/9$. Repeat offences are part of the comparison.

The [proof of the two ceilings](Bounds.md) allows arbitrary public histories and randomised schedules. Even returning full authority after an ingeniously chosen sequence of complete suspensions cannot match this simple partial grant. The same proof shows that **no policy guaranteeing zero repeat offences can obtain any connected work** in this apparatus, even with arbitrarily small grants. It also bounds policies that must exclude forever after the next offence.

## 5. How much authority is enough?

Allow a probation fraction $z$ in place of one third. Keep the same two transitions after a breach. Under the proposed responses the operator's full-job value becomes $32+4z/3$. Its stake on probation is $16+2z/3$, which must exceed $48z$. Its stake on a full job is $8-8z/3$, which must exceed six. Whole gain from the full start is $(15+3z)16/9$, which must exceed the on/off ceiling $55/2$.

These conditions give an open interval for this rule,

$$
\boxed{5/32<z<24/71.}
$$

Below the lower boundary the limited assignment does too little work to beat the best suspension policy. Above the upper boundary the risk of losing a promotion no longer deters the largest diversion. One third falls inside by a small margin. The two boundaries arise from different decisions. The first concerns production across the whole field. The second concerns the operator's private incentives.

## 6. Who connects first?

In the original game a customer may expect everyone else to refuse. If nobody will ever connect, the operator has nothing to lose. Everyone refusing is then self-consistent. A strictly productive equilibrium does not guarantee its own adoption.

[The entry calculation](Entry.md) adds a binding guarantee of private work for the operator if a full-job customer refuses. This is an extra control available to all institutions in that comparison. It eliminates the refusal equilibrium for the simple rule. Every customer now strictly wants to enter, the guarantee is never paid, and the ceiling on full-or-off policies still holds. The proof charges any cost of installing the guarantee separately.

## 7. Where the advantage ends

The [bystander calculation](Exposure.md) charges each diversion for work destroyed outside the relationship. Neither the operator nor the customer receives that work, so their incentives are unchanged. With the three sections a sufficiently high charge defeats every policy for reinstatement. The minimum size of a grant matters to that conclusion.

Another escape is technical. If a control can costlessly disable diversion while preserving all ordinary routing, full safe operation earns $24$ per shift or $48$ in expectation. That exceeds the optimum with the shared switch. The mathematical obstruction comes from the coupling of legitimate and illegitimate use. The example gives no reason to preserve the ability to harm where the two uses can be separated without loss.

The result establishes an incentive for **reintegrating** an operator whose motives do not change. It gives no evidence of an internal change of character, no entitlement to impose exposure on others and no prediction about actual rates of reoffending. The [screening study](Screening.md) asks what a probation record tells a partner when the operator's incentives are initially unknown. The earlier [credibility study](../Punishment-r1/Credibility.md) explains why the power to bind future decisions matters.

[Policy bounds](Bounds.md) · [Entry](Entry.md) · [Exposure](Exposure.md) · [Screening](Screening.md) · [Verification](verify.py) · [Results](checks.txt)
