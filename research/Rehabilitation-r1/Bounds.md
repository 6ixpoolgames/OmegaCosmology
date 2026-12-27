# How much can a promise of future access buy?

*Proofs for [the returning operator](Rehabilitation.md)*

**Withholding all authority until a later date and granting limited authority now have different possibilities.** A limited grant can do work today while keeping the gain from misconduct below the value of tomorrow's promotion. A complete suspension leaves today's work undone.

## 1. What may the institution do?

Use the junction, trials and independent half chance of another shift in the [main study](Rehabilitation.md). The institution may commit to any public rule for releasing blocks and drawing new schedules after service, diversion or refusal. It can condition on the whole available record. Release and entry are decided before the independent private opportunity. The institution observes diversion, never its size. Private tickets do not provide extra signals about future opportunities. Comparisons include the same ticket sources in all histories.

The only reward and sanction available to the institution is the opportunity to work in future shifts. People are free to decline. The operator accepts an assignment before learning the size of the temptation and must then serve or divert. An operator indifferent between these actions may do either. At any information state let $V$ be its optimal expected remaining private work and $H$ the expected remaining whole gain over exclusion. Both include the present shift when measured before its decisions. Both are bounded by finite per-shift output and geometric stopping.

## 2. No risk at all

Suppose the institution guarantees that diversion never occurs. Allow every fractional release in $[0,1]$. Let $m$ be the supremum of sizes actually worked, ignoring events of probability zero. Only ordinary service can earn the operator anything on these histories. Its remaining work at the start of a shift is therefore at most $6m/(1-1/2)=12m$.

Even losing every future position would then cost at most $6m$ at today's choice. The largest temptation pays $48x$ and occurs with positive probability on any worked block. For service to be optimal we must have $48x\le6m$. Taking the supremum gives $m\le m/8$, hence $m=0$.

The same proof with survival $\delta$, ordinary work $b$ and highest temptation $h$ rules out every positive zero-offence programme when

$$
\boxed{h>\frac{\delta b}{1-\delta}.}
$$

It requires the same proportional control over productive use and misuse at every scale, fresh independent opportunities and no other collateral. If the inequality is strictly reversed, permanent full access conditional on service, with exclusion after diversion, deters even the highest temptation when the customer wants full service. At equality the operator can be indifferent. Thus a change in the size of the future alone can remove the need for risk.

## 3. A bound on all possible incentives

Write $M$ for the supremum of the operator's value over fresh shifts, public histories and permissible continuation plans. Let $V_C,V_D$ include the effect of any lotteries conditional on service or diversion. At a worked block $x>0$ the stake is $S=(V_C-V_D)/2$.

Any customer receiving a positive probability of service needs $S\ge6x$. Otherwise the operator diverts on both opportunities and the customer would prefer its private equipment. After acceptance the operator's value is

$$
6x+\tfrac12 V_C+\tfrac34[6x-S]_++\tfrac14[48x-S]_+
\ \le\ 16.5x+\tfrac12 M .
$$

The positive parts express the private gain from the better of service and diversion on each opportunity. A shift without a job earns at most $M/2$. Taking the supremum gives **$M\le33$**. No release rule can put more than 16.5 positions at stake today. The 48-position temptation therefore always wins on a full block. Even two of the three sections are too large to protect entirely. Only one section can deter both temptations.

More generally let ordinary work be $b$, the two diversion gains $l<h$ and the chance of the larger one $p$. The same reasoning gives

$$
V\le M_*=\frac{b+p(h-l)}{1-\delta},\qquad
x\le\frac{\delta M_*}{h}\quad\text{if both temptations are deterred}.
$$

With linear scaling the size of a job that can be entrusted safely is bounded by the value of what a breach can actually cost. The upper bound here is $11/32$. A third fits narrowly. It is important that the operator's future earnings include the possibility of future diversion. Dropping those earnings would give an incorrect bound.

## 4. One final chance

Consider every rule requiring permanent exclusion on the next diversion. This class can use all three settings and change them after any clean work. Let $L$ be the supremum of whole gain in this class.

* At two or three sections the high opportunity always causes diversion. Whole production gains at most fifteen today and continuation is possible with probability at most $3/8$. This gives $15+3L/8$.
* At one section even perfect service adds at most eight, with continuation at most $L/2$.
* A shift without work gives at most $L/2$.

Thus $L\le\max(15+3L/8,8+L/2)$, so $L\le24$. Returning full authority until the next offence attains 24. The strict repeatable rule in the [main study](Rehabilitation.md) beats every last-chance rule on this menu.

## 5. The best on/off policy

With only full or zero permission, every worked shift brings the operator at least eighteen trials in expectation. Its whole gain is at most fifteen. A low diversion can only increase the first and reduce the second. Summing over the random duration gives $H\le(15/18)V\le55/2$.

After service grant immediate full return. After diversion, return immediately next shift on three of eleven equally likely tickets. Otherwise skip one shift and then return. Tickets are drawn after the action. At an active shift $V_C=33$ and $V_D=(3/11+4/11)33=21$. This gives $S=6$. If the operator serves on the low opportunity, $V=18+3V_C/8+V_D/8=33$ and $H=55/2$. The bound is attained. A slightly smaller chance of immediate return gives strict service on the low opportunity and approaches the bound as the draw becomes finer.

## 6. The best policy on the three sections

Let $v$ denote the operator's expected current trials and $w$ the expected current whole gain from a job, before its private opportunity. For every possible setting,

$$
\boxed{w-\tfrac7{16}v\le\tfrac{57}{8}.}
$$

At two or three sections the high opportunity is always taken. Thus $w\le15x$ and $v\ge18x$, giving the bound at $x=1$. At one section, $w\le8$ and $v\ge2$, giving the same bound. A shift without work earns zero on both counts. The coefficient $7/16$ is the solution to $15-18k=8-2k$. It is a device for proving an upper bound. The objective remains the whole production alone.

Sum over the expected two shifts and use $V\le33$.

$$
\boxed{H\le \tfrac{57}{4}+\tfrac7{16}(33)=\tfrac{459}{16}.}
$$

To attain the bound, begin at full authority. Every service leads to full authority next time. A diversion on one section ends eligibility. After a full diversion, issue another full job next time with probability $5/29$ and a one-section job otherwise. A refusal ends eligibility. The scheduling draw occurs after the choice.

At full authority take $V_F=33$. The value of a probation job is $V_P=2+33/2=18.5$. Diversion on a full job leads to

$$
V_D=\tfrac5{29}(33)+\tfrac{24}{29}(18.5)=21.
$$

The full-job stake is six. The probation stake is 16.5. The operator serves on the small full-job temptation at equality and strictly serves on both probation temptations. The customers strictly prefer entry. These responses reproduce both values and saturate the production bound on every shift.

The [strict rule](Rehabilitation.md) uses no random selection at all and earns $256/9>55/2$. Its advantage over all on/off policies therefore survives removing every favourable tie from that rule. The exact sharper ceiling assumes the stated lotteries are available. One common uniform draw over $11\times29$ positions suffices for both attaining policies.

The location of the optimum on the participation boundary makes small errors in the incentives consequential. The strict rule gives up $35/144$ of a bit in expected output to move away from that boundary. Its smallest private margin is $146/9-16=2/9$ of a trial.

[Collateral exposure](Exposure.md) · [Verification](verify.py) · [Results](checks.txt)
