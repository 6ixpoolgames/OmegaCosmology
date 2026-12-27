# Who makes the authority keep its promise?

*Repeated version of [the junction experiment](Punishment.md)*

**An authority can prefer a repair rule when people are deciding whether to connect and prefer to break it once they have connected.** The same objective gives both decisions. By the time the damage is done, the additional installations are already in place.

How much of a future must the authority face, and how much of its conduct must reach the next group, for voluntary repair to be possible?

## 1. Make the last choice discretionary

Keep the 50-position forfeiture automatic after every verified diversion. This fixes deterrence. The authority now controls where the 50 go *after* it sees the damage. It can run unrelated work or spend $c$ on the reset. There is no earlier commitment device. The authority maximises expected whole-history log lushness. This is a test of a decision maker already using Omega's proposed ranking.

Each shift has fresh stations and a fresh operator with the interests in the [main study](Punishment.md). Only the authority persists. Equipment and input laws reset. A public scheduling draw after each diversion can distinguish occasions on which a reset is expected. Retain the same draw on every shift even if unused. The authority can ignore it.

After the choice, an independent channel with probability $\eta$ makes the relevant circumstances and the response verifiable to future participants. Otherwise it transmits only an erasure, identical after either action. The authority does not know whether the record will pass before deciding. No other signal of its decision reaches later participants. Local results still enter the whole physical history. A fact can remain in that history while being inaccessible to the next decision maker.

After each shift, operations continue independently with probability $0\le\delta<1$. Count every trial up to the stopping time. The chance of another shift is a physical input, common to both histories. It makes an expected stream of one extra bit per shift worth $1/(1-\delta)$ bits from the beginning. No extra time preference is used.

Consider strategies based on the common record between shifts, with every participant choosing optimally at every decision given the continuation strategies. The authority has no private type. There are no additional cross-shift transfers or enforcement powers.

## 2. A known last shift

Take $c>24$. The most a reset can restore is 24. On a full line the authority gives up $\ell=c-24>0$ bits by repairing. On a shorter line it gives up more.

On a known final shift the authority strictly prefers unrelated work. B anticipates this and stays out. A connects. The net score is eight. The last shift has this value after every earlier public history. The same argument now applies to the preceding shift. By backward induction, **no known finite number of identical shifts supports discretionary repair in this game**. A physical commitment to future repair changes that result.

## 3. Exact threshold with an uncertain end

Take $24<c<48$. The best one-shift advantage with commitment, allowing B to enter when indifferent, is

$$
G=4-\frac{c-24}{6}>0 .
$$

Assume a public one-in-three schedule is available. **There exists a sequentially rational public equilibrium improving on punishment alone exactly when**

$$
\boxed{\ell\le\frac{\delta\eta}{1-\delta}G.}
$$

For a strict inequality we can use a slightly more frequent schedule to make B strictly prefer connecting, given sufficiently fine public draws. At equality the bound can require both B and the authority to act on indifference.

### Necessity

From any fresh shift, the authority can guarantee at least eight per shift in expectation by always assigning the forfeiture to unrelated work. A connects under every rational expectation of repair. C always connects when B does. If B stays out, that policy yields eight. If B connects, it yields twelve on average for that shift. Future groups cannot drive the guarantee lower.

At every fresh public history, no equilibrium can exceed $8+G$ per shift in conditional expectation. The commitment calculation already allowed every repair probability consistent with entry. For the full line B needs at least one reset per six shifts in joint probability conditional on that line being chosen. The shorter line earns at most eight. Taking expectations over later histories preserves the bound.

Hence the largest possible gap between continuation values at the start of any two fresh shifts is $G/(1-\delta)$. If a reset is expected, the authority can gain at least $\ell$ immediately by refusing it. Only if the decision is visible **and** another shift occurs can the change in the public record matter. Even the largest possible expected future loss is therefore at most $\delta\eta G/(1-\delta)$. Below the stated threshold no reset can be optimal. This argument covers nonstationary public strategies as well as a fixed reputational rule.

### Sufficiency

Start with a record of compliance. On a full line reset on one of three equally likely tickets after a diversion. On other tickets and on shorter lines run unrelated work. A verified failure to perform a scheduled full-line reset switches all subsequent shifts to punishment alone. An erasure leaves the record unchanged.

With a compliant record, B's chance of power is $2/3$ and B can choose to enter at equality. A and C strictly want to connect. The operator takes only the high opportunity. The authority earns $8+G$ in expectation. With a broken record B stays out, the authority never repairs and it earns eight. No single participant can restore the former agreement unilaterally. In the latter state a reset would consume extra work without changing future participation.

When a reset is due, the authority compares a certain current loss $\ell$ with the possible loss of the entire future difference. The comparison is exactly the boxed inequality. On unscheduled shifts and shorter lines it has no incentive to waste work on a reset. These choices are optimal after every public history. They give one equilibrium. Always assigning the forfeiture to unrelated work remains another, even above the threshold.

## 4. Numbers and the meaning of visibility

At $c=26$ each full-line reset gives up two bits. With one repair in three, $G=11/3$. With complete visibility, the threshold for some improvement is therefore

$$
\delta\ge 6/17.
$$

For the same response to a verified breach, a policy that resets on half the diversions gives B a strict reason to join. Its advantage is $7/2$ and with perfect visibility it is credible at $\delta\ge4/11$. Always resetting gives a gain of three and requires $\delta\ge2/5$ under that same response. For example, $\delta=3/8$ supports the half rule while the simple always-reset rule fails its incentive test.

At $\delta=1/2$ the exact minimum visibility for some improvement is $\eta=6/11$. A perfect record delivered only after the next participants have irreversibly decided would need a different timing calculation. With no route from the response to **any** later decision, $\eta=0$ and discretionary repair disappears.

In the general notation of the [main study](Punishment.md), replace $G$ by $X-\ell d$ for a common deterrence level, the same serial entry decisions and an available schedule attaining the entry threshold. The guarantee is the first station's expected output plus the two outside jobs. For $G>0$ the survival threshold becomes

$$
\delta\ge \frac{\ell}{\ell+\eta G}.
$$

## 5. What sustains the response?

After a breach, later participants need no preference for punishing the authority. When they expect it to keep the resources elsewhere, the relay's private calculation changes and it declines to participate. Without the additional work at stake the authority has no incentive to restore the equipment. The loss of confidence is self-consistent.

This is an existence and impossibility result for the public strategies and information channels specified here. It does not select the cooperative equilibrium, explain how it is established or prove that a permanent loss of confidence survives collective renegotiation. A binding repair fund, lasting relationships among the stations, private signals or a later opportunity to rebuild the agreement can change the threshold. A future that merely lasts a long time cannot perform the work of a record that reaches someone able to act on it.

[Verification](verify.py) · [Results](checks.txt)
