# How much evidence must survive?

*Companion to [asymmetric power](Asymmetry.md) and [the returning operator](../Rehabilitation-r1/Rehabilitation.md)*

**If fewer than four in eleven diversions can affect future permissions, no schedule of voluntary work can get the junction running.** At that threshold customers can already use the full installation, knowing that a quarter of their jobs will be diverted. Making even a single section safe requires evidence of at least 32 diversions in 33.

These thresholds concern the chance that a diversion leaves usable evidence. Neither describes the fraction of operators who deserve readmission.

## 1. Who can act on the record?

Keep the [three-section apparatus](../Rehabilitation-r1/Bounds.md). Start after the same established offence. On each shift the institution can offer a fraction $x$ equal to zero, one third, two thirds or one. A fresh customer and the returning operator both decide whether to accept before the opportunity to divert is drawn.

* On the offered block the customer gives up $12x$ private trials. Service enables $36x$, diversion zero. The customer needs at least a one-third chance of service.
* The operator receives $6x$ trials for working. It then privately learns whether diverting would add $6x$ or $48x$, with probabilities $3/4$ and $1/4$. All its positions come from an automatic line that runs the same 54 trials anyway. The operator values its own trials. The whole field counts every trial once.
* Another shift follows independently with probability $1/2$. The institution can commit to any schedule of future offers using the entire public history and fresh lotteries. The operator earns zero during exclusion. No other reward, sanction or restraint is available.

Change one channel. Service always leaves an ordinary public record. A diversion leaves proof with independent probability $\eta$ and otherwise leaves **exactly the ordinary record**. The operator knows $\eta$ but cannot see the draw before acting. Neither the size of the temptation nor the lost output can separately reach a future decision maker. The operator can remember its own conduct. Past private facts confer no hidden rights, change no future odds and give no further information about the institution's decisions.

The lost work remains a physical loss. Count every fresh independent fair trial and retain the opportunity, evidence, stopping and scheduling inputs on the same terms under every rule, even when idle. Subtract the common inputs and production under permanent exclusion. Let $H$ be the expected remaining whole gain in bits and $V$ the operator's expected remaining trials. Both count the current shift. We compare outcomes attainable in sequentially rational public equilibria, allowing either action at indifference.

## 2. The limit on leverage

Write $V_0,V_1$ for the private continuation values at the next shift, if reached, after an ordinary record and after proof. Include all subsequent selections and responses in these expectations. The stake lost by diverting is

$$
S=\tfrac12\eta(V_0-V_1).
$$

The missed diversion and service give the same continuation opportunity. Remembering which occurred cannot improve the best attainable continuation from that public record.

Let $m$ be the supremum of block sizes actually worked, ignoring events of probability zero, and $M$ the corresponding supremum of private values from the start of a shift. If a customer agrees to a positive block, some service must be optimal. Hence $S\ge6x$. Otherwise both temptations strictly favour diversion. At an accepted block, just before the opportunity draw,

$$
V=6x+\tfrac12V_0+\tfrac14[48x-S]_+
\le \tfrac{33}{2}x+\tfrac12M .
$$

The small temptation contributes no excess even at a tie. The ordinary record has positive probability on a worked job, so its continuation is covered by $M$. Idle shifts earn at most $M/2$. Taking suprema gives $M\le33m$. Because $V_1\ge0$,

$$
6x\le S\le\tfrac{33}{2}\eta m .
$$

Taking the supremum over worked sizes shows that **any positive work requires $\eta\ge4/11$**. Shrinking every grant cannot evade this condition. It shrinks the largest credible future reward at the same time.

To see sharpness, offer full work until the first proved diversion and then exclude permanently. Suppose the operator serves the low temptation only. A shift earns it eighteen trials on average and preserves eligibility with probability $1-\eta/4$. Thus

$$
V=\frac{144}{4+\eta},\qquad S=\frac{72\eta}{4+\eta}.
$$

For $\eta\ge4/11$ the stake lies between six and 48. Service on the low opportunity is strict above the threshold. The customer strictly prefers to participate. Refusal can end eligibility here and in all the constructions below.

The general threshold for ordinary earnings $b$, extra gains $l<h$, high probability $p$ and continuation probability $\delta$ is

$$
\boxed{\eta_*=\frac{l(1-\delta)}{\delta[b+p(h-l)]}.}
$$

Assume positive earnings and temptations, $0<p,\delta<1$, proportional grants, and a customer willing to work at service probability $1-p$. The same proof gives $M\le m[b+p(h-l)]/(1-\delta)$. For $\eta\ge\eta_*$, exclude on a proved diversion with probability $\eta_*/\eta$ and otherwise continue full work. The resulting stake is exactly $l$. If $\eta_*>1$, the stated control cannot sustain trade.

Increasing the larger private gain alone can make cooperation easier to sustain. At $\eta=1/2$, replacing 48 by 24 raises the required visibility from $4/11$ to $4/7$ and closes the junction. Access to future profitable misuse was part of what the operator stood to lose. This calculation establishes the possibility of trade. It does not establish its desirability.

## 3. The best whole gain

Assume the indicated scheduling probabilities are available after the public record arrives. The exact maximum over the three sections and exclusion is

| Chance of proof | Maximum $H$ | What the institution can achieve |
|---|---:|---|
| $0\le\eta<4/11$ | $0$ | No voluntary work |
| $4/11\le\eta<32/33$ | $55/2$ | Work with exposure to every high temptation |
| $32/33\le\eta\le1$ | $459/16$ | A safe probation job backed by riskier full work |

Even one section offers a high gain of sixteen. Resisting it requires $33\eta/2\ge16$. Below $32/33$ every worked job therefore suffers diversion at least one quarter of the time. Its expected current whole gain $w$ is at most $15x$ and the operator's current earnings $v$ are at least $18x$. Summing gives $H\le(15/18)V\le55/2$.

For the middle row offer full work after every ordinary record. Exclude permanently on a fraction $4/(11\eta)$ of proved diversions, otherwise continue full work. This gives $V=33$, $S=6$ and $H=55/2$ when the operator serves on the low opportunity.

At higher visibility the upper bound for two or three sections is unchanged job by job. On one section even perfect service earns only $w=8$ and the operator receives at least $v=2$. The two bounds meet at

$$
w-\tfrac7{16}v\le\tfrac{57}{8}.
$$

There are two shifts in expectation. Hence $H\le57/4+(7/16)33=459/16$.

For $\eta\ge32/33$ begin at full access. Every ordinary record leads to full access. Proof on a full job leads to one section with probability $24/(29\eta)$ and full access otherwise. Proof on that one section ends eligibility. The probability of probation conditional on an actual full diversion is now $24/29$. The private values and stakes are

$$
V_F=33,\qquad V_P=2+33/2=37/2,\qquad
S_F=\tfrac12\tfrac{24}{29}(33-37/2)=6,\qquad
S_P=33\eta/2 .
$$

These values reproduce themselves with low-only service on full work and complete service on probation. Both jobs attain the displayed bound. This gives the same maximum as [perfect detection](../Rehabilitation-r1/Bounds.md). The institution can offset some lost evidence by responding more often to the evidence it still receives.

## 4. When others bear the risk

As in [the exposure calculation](../Rehabilitation-r1/Exposure.md), let every actual diversion destroy $Dx$ other trials in expectation, whether proved or missed. The loss supplies no further signal. Use a common retained draw for fractional losses. Neither party bears that cost. With $D\ge0$ a strictly positive whole gain is attainable exactly in the following cases.

| Chance of proof | Condition for positive gain |
|---|---|
| Below $4/11$ | Never |
| From $4/11$ to below $32/33$ | $D<60$ |
| From $32/33$ through one | $D<28+512\eta/(8-\eta)$ |

In the middle region every high temptation is taken. Full work with only high diversions earns $15-D/4$ per active shift, and smaller grants scale that gain.

For the top region set $\alpha=8\eta/(8-\eta)$ and take $D=28+64\alpha$. On a full job with only high diversions,

$$
w+\alpha v=15-D/4+18\alpha=8+2\alpha.
$$

Perfect service on a third gives the same result. Two sections give two thirds of the full result. Any additional diversion lowers the expression since $36+D>48\alpha$. Thus $H+\alpha V\le16+4\alpha$ from any fresh shift or accepted job before the opportunity draw.

At a job where the operator sometimes resists the high temptation, the block must be a third and $S\ge16$. Service alone then secures $V\ge2+16/\eta$. Substitution gives $H\le0$ from that decision. Before the first such job every shift has nonpositive expected gain. Splitting at that decision, before the temptation is drawn, bounds the entire programme by zero. The same holds if no such job arrives or if the damage increases.

To attain a positive gain below this cutoff, begin with a third. Proof ends eligibility. After an ordinary record continue with the high-visibility programme of §3, starting full with probability

$$
q=\frac{64/\eta-37}{29}
$$

and on probation otherwise. This lies in $[27/29,1]$. The next private value is $32/\eta$, making the initial stake sixteen. Serve at equality. The continuation gains satisfy $H_P=8+H_F/2$ and $H_F=459/16-29D/64$, since the expected number of full diversions from full access is $29/64$. Indeed that count solves $N_F=1/4+(1/2)[(1-6/29)N_F+(6/29)N_F/2]$. The initial gain is

$$
8+\tfrac12[qH_F+(1-q)H_P]
=\frac{28+64\alpha-D}{4\alpha}.
$$

At perfect visibility this recovers the cutoff $708/7$. The jump at $32/33$ depends on the smallest available block and on accepting service at indifference.

## 5. What this does and does not secure

The bounds allow arbitrary public histories. Exact attainment uses the stated probabilities and tie choices. A coarser scheduling device can lower the attainable maxima. With three sections, at $4/11$ some low service must be sustained at indifference for any work to occur. At $32/33$ resisting even one high opportunity requires indifference.

Away from the two boundaries the positive maxima can be approached with strict incentives and sufficiently fine draws. In the middle region slightly raise the probability of exclusion after proof. Above $32/33$ slightly raise the probability of probation after proof on a full job. If $t$ is then the probability of probation given an actual full diversion, solving the same continuation equations gives $V_F=(288+4t)/(8+t)$ and $S_F=64t/(8+t)$. The full stake increases and the probation stake stays strictly above sixteen for a sufficiently small change. In §4 the initial service can also be made strict by increasing $q$ slightly before making this change.

There is also an equilibrium in which every future customer declines. Future access then earns nothing, both temptations would be taken on any accepted job, and each customer strictly prefers to stay out. The institution can commit to its release schedule. It cannot commit future customers to turning up. The positive results establish what can be sustained once participation is expected.

Finally, loss of evidence is only one way an operator can gain power. A proof that nobody can act on, a sanction that can be reversed by its target, and an outside source of work independent of the junction require their own continuation calculations.
