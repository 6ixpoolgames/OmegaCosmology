# Who will pay to establish what happened?

*Companion to [the punishment study](Punishment.md)*

**A sanction can be large enough to deter and still have no effect because nobody will pay to establish the offence.** Using the same forfeited work to restore the damaged equipment can make a complaint worthwhile. It can also lead to more investigations than the whole field benefits from.

## 1. A shutdown with two possible causes

An operator can divert power for an extra run. It knows how many of its own trials the diversion will enable. The gain is two trials on an ordinary job and eight on a high-return job. The latter occurs with probability $x$. A diversion shuts down eight trials belonging to another workshop, the claimant. Independently, a fault with probability $1/4$ causes the same shutdown. If both happen the loss is still eight.

The claimant alone sees the shutdown in time. It can spend two of its other trial positions on a reading that establishes whether power was diverted, even when a fault also occurred. It cannot distinguish the causes more cheaply. The reading activates a binding switch on seven of the operator's reserved trial positions if and only if diversion is proved. Compare two settings.

* **Forfeit.** Disable the seven positions. The claimant's eight remain shut.
* **Restore.** Use the seven positions to power a restart. Restarting also requires two more of the claimant's positions. All eight shut positions then work. The claimant willingly supplies its two once the seven are available.

The plant requires the full restart cycle. With no shutdown or diversion the claimant has twelve positions, eight on the line and four on the equipment available for reading and restart. The operator has seven reserved positions. Neither workshop can bypass the switch or trade positions separately. Both maximise their own expected completed trials in this single encounter. The settings and probability laws are common knowledge. Filing is voluntary after the shutdown. The claimant cannot promise in advance to file. There is no independent reward for reporting, detecting a violation or imposing a loss.

All completed trials give independent fresh fair results. Unused positions stay blank. Use an eight-way uniform ticket to determine the job class, with $8x$ high values in the examples. The operator sees the class before deciding. An independent nine-way private ticket is available for that decision. The fault is then drawn. After the action, a three-way scheduling ticket controls access to the reader in §4, and a seven-way private ticket is available to the claimant. All tickets are uniform and independent, and all are drawn and retained even when unused. The operator cannot see the later draws. The claimant sees only the shutdown, reader availability and its own ticket before choosing. The remaining evidence becomes public too late to change the outcome.

Thus a reading makes an existing fact usable in time. It supplies no additional bit to the complete history. The retained tickets and fault supply the same entropy under both policies. The other contributions are the expected numbers of enabled trials, including those used up in investigation and repair.

## 2. The credibility threshold

First make the reader available on every shutdown. Under forfeiture alone even a claimant certain of diversion would lose two trials by reporting. Nobody files. Both job classes divert. Sending the seven forfeited positions to an unrelated productive line instead of disabling them changes nothing here. They are never forfeited.

Under restoration a proved diversion gives the claimant eight positions back at a further cost of two. If its probability of proving diversion is $\pi$, the expected private gain from filing is $6\pi-2$. Write $z$ for the probability the operator diverts. Bayes' rule gives

$$
\pi=\frac{z}{z+(1-z)/4},\qquad
6\pi>2\quad\Longleftrightarrow\quad z>1/9.
$$

The high-return operator always diverts. Even certain forfeiture costs seven to earn eight. Consequently, when $x>1/9$, the claimant strictly prefers to report every shutdown whatever the ordinary operator does. Knowing this, the ordinary operator gives up its extra run. These responses are forced by the incentives and $z=x$.

### What if every job can be deterred?

At $x=0$, perfect deterrence would make every observed shutdown an accident. Nobody would investigate, so diversion would pay. Universal diversion would bring certain investigation and make compliance preferable. There is no equilibrium with deterministic behaviour independent of the tickets.

The only equilibrium frequencies with full access are diversion on $1/9$ of jobs and investigation on $2/7$ of shutdowns. The first makes the claimant indifferent. The second makes the expected forfeiture equal the two-trial gain. Either strict preference would force a pure response and contradict the other party's best choice. The operator can divert on one of its nine ticket values and the claimant can file on two of its seven. The fault keeps shutdowns possible even when nobody diverts, so beliefs after a shutdown cannot be chosen arbitrarily to sustain a threat.

## 3. When deterrence earns the cost of repair

Let $D,F,R$ indicate diversion, shutdown and a filed report respectively. Relative to full ordinary operation with every reserved position productive, the change in trial count under restoration is

$$
gD-8F-2R+(8-2-7)RD
=gD-8F-2R-RD,
$$

where $g$ is the operator's extra run. **After diversion, a completed intervention loses three more whole bits than leaving the damage in place.** Reading costs two. Repair spends nine positions to restore eight. Any whole advantage has to come from behaviour changed in advance.

For $x>1/9$, compare full access to restoration with the unreported forfeiture rule.

* On ordinary jobs deterrence saves eight positions on the three quarters of jobs without an independent fault. It gives up the operator's two and pays for a reading on the remaining quarter. The net gain is $8(3/4)-2-2(1/4)=7/2$.
* On high-return jobs both operators divert. The intervention loses three.

The resulting difference in whole-history bits is

$$
\boxed{\Delta H=\tfrac72(1-x)-3x=\tfrac12(7-13x).}
$$

At $x=1/4$ restoration gains $15/8$ bits. At $x=3/4$ it loses $11/8$. It deters every ordinary diversion in both cases. At $x=0$ use the mixed frequencies instead. The avoided diversions gain $4(8/9)$ before intervention costs. The shutdown probability is $1/3$, so the net gain is $4(8/9)-(2/7)(2/3+1/9)=10/3$ bits.

## 4. A challenge from the institution's own controls

Open the reader on a fraction $y\in\{0,1/3,2/3,1\}$ of shutdowns using the existing scheduling ticket. Its timing matters. The operator cannot wait for the result. The claimant sees whether it may file, and the opening supplies no information about the cause.

For $x>1/9$ the claimant files whenever able. Every positive setting still deters ordinary diversion because $7/3>2$. Relative to no reporting, the advantage at a positive setting is

$$
\Delta H_y=4(1-x)-y\left[2\left(x+\frac{1-x}{4}\right)+x\right]
=4(1-x)-y\frac{1+5x}{2}.
$$

The smallest positive setting wins among active rules. At $x=3/4$ it turns the full-access loss into a gain of $5/24$ bit. At $x=7/8$ even this setting loses $19/48$ bit. Keeping the reader closed wins on this menu. The incentive to file gives the claimant no reason to account for all the work consumed elsewhere.

One more change removes the distinctive advantage over forfeiture. Suppose the shutdown signal can reach a compulsory reader independently of the claimant. At frequency $1/3$ it spends the same two claimant positions per reading and deters the same ordinary jobs. Destroying the seven forfeited positions now gives $(23-41x)/6$ bits over no reporting. If an unrelated line can instead use all seven productively, the result rises to $(23-27x)/6$, beating restoration at the same frequency for every $x>1/9$. These comparisons assume the independent connection is available at no further cost. Any installation cost must also be charged.

The original advantage therefore depends on who can supply evidence, who must sacrifice work to obtain it and who can act on it before the deadline. A different route to that evidence can support the same deterrence without compensation. The calculation does not decide whether a claim should be heard or which losses anyone is entitled to impose.

[The authority's choice](Credibility.md) · [Verification](verify.py) · [Results](checks.txt)
