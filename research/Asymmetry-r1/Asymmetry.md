# When the person being sanctioned can ignore the ruling

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · [The returning operator](../Rehabilitation-r1/Rehabilitation.md)*

**A loss of leverage can destroy cooperation before it changes what cooperation would produce.** A larger difference in power can also give the stronger party a reason to put some of its own decisions beyond recall. Both effects come from asking which future each party can still change for the other.

Gradient Ethics §3.4 concerns control over one's future. Section 9 asks whether a dominant agent has a reason to preserve other agents even when they cannot punish it. That last condition matters. A result obtained by threatening the dominant agent with exclusion has yet to reach the hardest case.

## 1. Whose power changes?

In the junction experiment the institution controls future permission, the customer controls entry, and the operator alone controls the switch after entry. The most powerful party changes with the deadline. A larger outside income, a way to defeat a ruling, the power to compel a customer and the ability to replace that customer's contribution are different changes to the experiment.

For a given response rule let $g$ be the operator's immediate private gain from a breach after all current consequences. Let $P_C$ and $P_D$ be the laws of the records that can actually influence its continuation after cooperation and diversion. Let $V(r)$ be its private continuation value under a record $r$. Suppose all remaining differences relevant to the operator run through that record. Include any persistent private state that also matters. With probability $\delta$ of another shift, cooperation is optimal exactly when

$$
g\le \delta\sum_r(P_C(r)-P_D(r))V(r).
$$

If the operator can choose among several ways to breach, the test must hold separately for each. A record proving misconduct to a powerless observer need have no effect on the operator's continuation. A consequence that follows directly from damage to the operator's own plant can matter even if nobody witnessed the act.

For bounded $V$ the right side is at most

$$
\boxed{\delta\,\underbrace{\tfrac12\sum_r|P_C(r)-P_D(r)|}_{\text{total variation}}
\,\underbrace{(\max_r V(r)-\min_r V(r))}_{\text{range of consequences}}.}
$$

Subtract the minimum of $V$ inside the sum. Only the positive differences can raise the result, and they sum to the total variation. The bound is sharp for an unconstrained assignment of the two extreme continuation values to the positive and negative differences. In a real institution the best and worst promises may be unavailable or mutually incompatible.

This yields two distinct failures of accountability. Evidence can arrive too late to affect a decision. Alternatively, every fact can be public while the operator can secure the same return under every ruling. When every available response has zero leverage and $g>0$, future sanctions cannot induce cooperation. Simply extending the horizon changes nothing about an exact zero.

## 2. What survives of the rehabilitation result?

In the [enforcement experiment](Enforcement.md), the sole record capable of changing future access marks a diversion with probability $\eta$ and never marks service. Each operator has a one-half chance of another shift. At a worked fraction $x$ it earns $6x$ for the job. On three quarters of jobs a diversion earns an extra $6x$, and on one quarter an extra $48x$. A connection gives the customer $36x$ if served, zero if diverted, compared with $12x$ separately. Private diversions relabel other work. They do not create extra trials.

The best attainable whole gain in a productive equilibrium has two thresholds. These are expected bits of whole-history log lushness over exclusion on the three-section apparatus, without extra bystander damage. The thresholds include favourable responses at indifference and sufficiently fine scheduling draws.

| Effective record probability | What can be sustained | Best attainable gain |
|---|---|---:|
| $0\le\eta<4/11$ | No voluntary work | $0$ |
| $4/11\le\eta<32/33$ | Customers will accept some risk. Even the smallest section cannot be made completely safe. | $55/2$ |
| $32/33\le\eta\le1$ | One section can deter both temptations. Graduated access can beat full-or-off control. | $459/16$ |

The original upper advantage of graduated access disappears if the record fails on more than one diversion in 33. The permission was already close to the largest safe size. Smaller permissions can move this threshold. The lower threshold survives even arbitrarily fine grants because the gain from a breach and the maximum remaining stake shrink together. Failure to mark an offence means that it leaves the same operative record as service. An identifiable gap in a record would be a different signal.

This is a result about attainable equilibria. Refusal can also be self-consistent. The [previous guarantee on refusal](../Rehabilitation-r1/Entry.md) introduced a further private award. It is outside this calculation.

## 3. Power through an independent alternative

An actor can be too independent to discipline even when every diversion is public. Give the operator access to $a$ positions of its own per full shift on a separate line when it does not work the junction. A fraction $x$ of junction work occupies the same fraction of its input, so it forgoes $ax$ of its private alternative. The alternative line keeps running for others if released. There is enough capacity for both lines in this version. Assignment changes no whole trial counts.

Subtract the private return the operator can secure whatever the institution does. Its ordinary increment is now $(b-a)x$ rather than $bx$. Let $l,h$ be the low and high private gains per full diversion, $p$ the chance of the high one and $\delta$ the chance of another shift. Suppose $0<l<h$, $0<p,\delta<1$ and customers strictly want service at success probability $1-p$ but reject certain diversion.

Any positive volume of work is possible in equilibrium exactly when

$$
\boxed{\delta\eta\,[b-a+p(h-l)]\ge (1-\delta)l.}
$$

For necessity write $m$ for the supremum of worked sizes and $M$ for the supremum of continuation values above the independent alternative. They are bounded. A worked job must deter at least the smaller temptation weakly. Its private value is at most $(b-a+p(h-l))x+\delta M$ because only the gain above the stake remains valuable. Inactive shifts add no private increment. A nonpositive bracket precludes any positive stake. Otherwise $M\le m[b-a+p(h-l)]/(1-\delta)$. Deterring the low temptation up to size $m$ requires $lm\le\delta\eta M$. Cancel $m>0$.

For sufficiency, promise full work until a detected diversion triggers permanent exclusion with probability

$$
\frac{(1-\delta)l}{\delta\eta[b-a+p(h-l)]}.
$$

This probability is conditional on detection. With the low temptation refused and the high one taken, the private value above the alternative is $[b-a+p(h-l)]/(1-\delta)$. The stake is exactly $l$, confirming the chosen responses. The operator strictly prefers entry to its independent return. A slightly larger trigger probability makes low service strict when there is slack and suitable randomisation. No independent job is forfeited in an excluded shift.

At the junction the condition becomes $\eta(16.5-a)\ge6$. Even perfect evidence fails above $a=10.5$. At $\eta=1/2$ the limit falls to $4.5$. By contrast, an independent benefit received equally whether the operator works or diverts, participates or leaves, cancels from every incentive inequality. Gross resources are a poor measure of dependence.

## 4. When the customer cannot refuse

Hold the original junction's production law fixed and remove all effective consequences for diversion. If the customer can decline, it refuses to connect. Now let the operator compel use of the whole junction and keep all private gains. There is no loss of permission and the same opportunities occur on every shift.

The operator takes both kinds of diversion. It privately gains $6+(3/4)6+(1/4)48=22.5$ trials per shift from reassigned work. The customer loses twelve. The reassigned positions run under either policy. The whole therefore loses twelve bits per shift, or 24 in expectation. The operator gains 45 private trials in expectation. Both comparisons use the same empowered present in which leaving the customer's separate equipment alone is still available.

This is the distinction between a weak institution and domination. The first can fail to open an advantageous relationship. The second can also impose a relationship that benefits one participant while making the whole poorer. Giving the operator the extra option cannot lower the best whole outcome if the old choices remain. It changes who chooses among them.

## 5. What is left when reciprocity vanishes?

In [the stewardship experiment](Stewardship.md) the stronger actor can appropriate every unsecured result. There is no next encounter and the returning party cannot retaliate. Nevertheless the stronger actor can strictly prefer to place some final decisions beyond its own recall. The weaker party can still create something that costs more to replace than to obtain voluntarily. That is a productive dependence even in the absence of any power to punish.

The calculation distinguishes three claims.

1. A whole-field comparison can favour giving others effective control. This uses the proposed ranking.
2. A privately motivated dominant agent can have its own reason to arrange that transfer. This requires a consequence for something it values.
3. Every dominant agent must preserve independent valuers. This does not follow. The same apparatus admits a cheap substitute, and a private objective can disregard losses it does not bear.

The original §9 conclusion is stronger than what these mechanisms warrant. Earlier [control results](../Control-and-Adapters-r1/Control_and_adapters.md) already allowed a centre to reproduce some kinds of local function. The new question is whether it can reproduce the contribution **after everyone adapts to who retains the last word**. A controller that can duplicate every relevant continuation at no greater cost, including those induced by the expectations of other agents, has removed this particular instrumental argument for independence. The ethical question remains for a controller that values the whole field.

[Enforcement](Enforcement.md) · [Stewardship](Stewardship.md) · [Verification](verify.py) · [Results](checks.txt)
