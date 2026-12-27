# Why eight positions cannot cover three promises

*Companion to [the triangle study](Triangle.md) and [the power to refuse](../Withdrawal-r1/Fallback.md)*

**Three workshops together can produce eight trials. Any breakup produces at most seven. Yet every division of the eight leaves some pair able to improve its position by leaving.** The difficulty is making several promises about the same equipment credible at once.

## 1. What the partners can take with them

Each workshop brings a portable unit that runs one private trial on its own. Each pair has a dedicated bridge that enables four extra trials when the two units connect. Every unit has one plug, so at most one bridge can operate. The third unit can run separately or plug into the active bridge's auxiliary socket to enable one further trial. All connected units retain their base trials.

The equipment, deadline and supply of blank test positions are fixed. Each enabled position runs one fresh independent fair trial. The other positions stay blank. A workshop cares about the number of its own experiments completed. A connected group can load the positions with any division of its members' experiments. Routing a position to a different member changes who benefits, leaving the whole output unchanged.

Before anyone commits, the proposed allocation is set on the rack, visible and binding if the three proceed. Until the last connection each member can withdraw its unit. Any two can jointly set up their own bridge and division without the third's cooperation or permission. Both must assent before that bridge locks. There is time for one production run. No completed experiment can be reclaimed. The settings require only a finite register on each rack. Their use is deterministic and the same preparation budget is reserved under every arrangement.

Thus one member can secure one trial, two can secure six, and all three can secure eight. A pair leaving together takes its two units and leaves the third able to work alone. The pair has a real alternative even if the third would like to deny it.

## 2. The missing joint agreement

Call a division stable when no group can leave and give every departing member at least as much and one of them strictly more. This tests one proposed deviation at a time. It assumes that someone indifferent will join a departure that improves a partner's lot. It does not predict which group actually forms.

Let $x_A,x_B,x_C$ be the positions promised in the joint run. A credible offer must give everyone at least one. The three further requirements are

$$
x_A+x_B\ge6,\qquad x_B+x_C\ge6,\qquad x_C+x_A\ge6.
$$

If a pair's allocation falls short of six it can reproduce both members' promised counts and give the spare positions to either. If it receives six or more there is no room for such an improvement.

Any two requirements fit. For example $(2,4,2)$ covers $AB$ and $BC$ and gives everyone more than working alone. Yet $AC$ can offer $(3,3)$ instead of $(2,2)$. All three requirements together demand twice the available total to be at least eighteen. Twice eight is sixteen.

The three vertices of this hollow triangle are **claims on the proposed division**. The workshops themselves can work together. What they lack is a single division that survives all three possible departures. The maximum shortfall of a pair is at least $2/3$ of a trial by averaging. Equal division attains that bound with divisible rights. With integer positions the best maximum shortfall is one, attained by $(3,3,2)$.

This distinction matters for participation. At $(3,3,2)$ a departing pair can gain one trial between them. If both insist on a strict gain and positions are indivisible, no pair can do it. The instability claim then fails. With transferable divisible rights, any positive surplus can improve both positions strictly.

## 3. Two ways to close the triangle

**Enable one more position.** Suppose the third plug can enable two additional trials instead of one. Joint production reaches nine and the unique stable division is $(3,3,3)$. Each member strictly prefers it to working alone. Every pair can reproduce its allocation on departure but cannot improve it. This is weak stability. Staying on a tie is a possible response. Any work displaced to make the extra position available must be charged separately.

**Disable a backup.** Keep eight positions but disconnect the independent $AC$ bridge. The three can still use $AB$ with $C$ on the auxiliary socket. Without $B$, however, $A$ and $C$ can now secure only their two individual positions. The division $(2,4,2)$ is stable. Both can still decline. Their joint fallback has lost four trials.

The second change improves the stability test without adding a single position to the joint run. If $B$ later becomes unavailable the difference is visible in production. This is one reason to record how an institution secured agreement and what remains possible after refusal.

## 4. The general test

The established game-theoretic result is the [Bondareva–Shapley theorem](https://uwaterloo.ca/economics/sites/default/files/uploads/files/shapleybondavera5.pdf#page=3) on the core of a transferable-utility game. Here its inputs are production capacities secured on departure. The mechanism must establish those capacities before the theorem can be used.

For a finite set of at least two parties let $V$ be total joint production. Every nonempty proper group $S$ can independently secure $b(S)\ge0$ divisible units and freely divide them among its members. Assume these are the relevant alternatives, independent of the proposed division. A stable division exists exactly when

$$
\sum_S \lambda_S b(S)\le V
\quad\text{for every }\lambda_S\ge0
\text{ with }\sum_{S\ni i}\lambda_S=1\ \text{for every }i .
$$

For necessity, multiply each claim $\sum_{i\in S}x_i\ge b(S)$ by its weight and add. Every member's share is counted exactly once. Giving the three pairs weight $1/2$ each certifies the nine-position threshold. The weights are a proof device. The bridges never have to run simultaneously.

For sufficiency, minimise $\sum_i x_i$ over nonnegative shares satisfying the claims. This feasible, bounded-below linear programme has dual maximising $\sum_S\lambda_S b(S)$ with each member's total weight at most one. Any missing weight can be assigned to that member's singleton without lowering the objective. By linear programming duality the stated bound therefore permits a division costing at most $V$. Distribute any surplus.

Divisible expected output is appropriate if parties can commit before a feasible lottery resolves and care only about expected trial counts. Count any physical lottery in the whole history. A deterministic schedule over several runs can implement rational shares if parties commit for the full schedule. If departure remains available after the allocation is revealed, each realised division must separately withstand departure. For indivisible positions the fractional test remains necessary under the blocking rule in §2. Sufficiency requires an implementable allocation. The displayed nine-position solution is already integral.

This result tests the security of an agreement given the available alternatives. It supplies neither an entitlement to a particular fallback nor a general reason to make every agreement stable.
