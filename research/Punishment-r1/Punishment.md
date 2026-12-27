# When the promise to repair changes what gets built

*Gradient Ethics · 25 December 2026 · [Research programme](../Withdrawal-r1/Programme.md)*

**Restoring a damaged installation can reduce whole-field lushness after every offence and still be the better rule before anyone acts.** The promise to restore it can make people willing to connect equipment that others need. Much of the gain then occurs on the shifts when nobody does anything wrong.

We can put both institutions under the same resource limit, give them the same power to penalise the offender and let the punitive institution put every confiscated unit to productive use. The sign depends on what the injured parties can do in response, what the repair displaces and whether the institution can credibly promise it.

## 1. What is being compared?

An institution can impose a loss on a proven offender, restore the injured party's capacity, do both or do neither. A motive such as desert cannot be read off identical physical actions. Here **punishment alone** means forfeiture for a proven offence, with the proceeds used elsewhere. **Restoration** means using some of the forfeiture to put the injured equipment back into service. This isolates a repair obligation. It covers only one part of what people mean by restorative or retributive justice. The comparison follows the treatment of justice as governing interference in Gradient Ethics, §8.2.

The [previous study](../Justice-r1/Justice.md) tested agreements against the option to leave. Here a violation actually occurs under both rules. We first solve the response of the operator, the parties at risk and a downstream user. Then we [let the authority reconsider after the damage](Credibility.md). A [second game](Reporting.md) lets the injured party decide whether anyone obtains the evidence needed to impose a penalty.

## 2. Three installations in series

An operator runs a junction. A, B and C decide in that order whether to connect their installations. Each observes the earlier connections. B needs A. C needs both. An installation that stays out can run its own private work. Connecting commits its only input for the shift. If the junction fails and is still down at the deadline, connected installations run nothing.

| Installation | Trials if separate | Trials if connected and powered |
|---|---:|---:|
| A, the first station | 1 | 4 |
| B, the relay | 4 | 6 |
| C, the final station | 2 | 14 |

Each station chooses the larger expected number of its own trials. Its equipment can only run its own experiments. The stations have no other means to pledge work to each other. Section 6 changes that constraint. All can decline, including A. Declining leaves one's private trials secure.

After the connections lock, an opportunity appears to divert work. A separate line has 60 trials scheduled. The operator learns whether the diversion can relabel 10 or 60 of those trials for the operator's own experiments, with equal probability. Only a working junction permits diversion. It trips the junction regardless of the amount. A physical record proves the act. The original and substituted trials produce the same number of fresh results. Every diversion therefore transfers work and also causes damage. The personal gain is counted only once.

The operator maximises the expected number of its own trials. It has 50 further trial positions at stake. These are all the positions the institution controls. With no diversion they run for the operator. A proven diversion can cost the operator up to 50. There is no advance restraint, side contract or access to the 60 positions already run. Start with full forfeiture.

* **Punishment alone** assigns all 50 positions to unrelated work. Nothing is wasted.
* **Restoration** can spend $c$ of the 50 pulses resetting the junction before the deadline. The remaining $50-c$ run unrelated trials. The reset is indivisible and produces no independent trial result. Take $c=26$ initially.

The institution can commit to repairing a fraction $f$ of proven diversions. Any selection draw is made after the act and before the repair deadline. The same independent input is retained under all policies. An ordinary and a repaired junction have the same remaining run time. A shift allows no second diversion.

### Accounting

Every completed trial writes one independent fair bit. Blank positions are deterministic. Retain all opportunity draws and scheduling inputs under every rule. Choices are deterministic given the inputs available at their deadlines. Whole-history log lushness is the entropy of the inputs plus the expected number of completed trials. In the tables subtract the common input entropy and 110 scheduled trials. The reset charge is taken out of that baseline whenever it occurs. Negative net production is possible. No value is assigned to a promise, an offence, suffering, compensation or agreement in itself.

## 3. Solve the responses in reverse order

**The operator.** Forfeiting 50 to obtain 10 is unprofitable. Obtaining 60 is profitable. Diversion occurs on half the shifts with a connected junction. The eventual destination of the 50 cannot change the operator's return. Punishment has real deterrent force. With no penalty both opportunities would be taken.

**C.** Conditional on being able to join, its chance of power is at least one half. Even without repair it can expect seven trials instead of two. It connects whenever it can.

**B.** The chance of power, given that B joins and C follows, is

$$
z=\tfrac12+\tfrac12 f.
$$

B connects if $6z>4$, declines if $6z<4$ and is indifferent at equality. Hence any $f>1/3$ secures participation strictly. At exactly $1/3$ both choices are possible.

**A.** Even when nobody repairs, it expects two trials by connecting and one by staying out. It connects.

Under punishment alone the line stops at A. With reliable enough repair all three enter. Every party giving up private work for the full repair rule strictly prefers doing so. No one is asked to maximise the whole.

## 4. The reversal

The full repair costs 26 trials and can recover at most 24. **For any fixed set of connected stations, on every damaged shift, repair produces fewer trials than productive confiscation.** The following table lets the stations respond to the rule. Entries are net of the same 110 trials. The last column averages over the two opportunities and any repair draw.

| Rule | Active stations | No offence | Offence, mean | Whole bits per shift, net |
|---|---|---:|---:|---:|
| No intervention | None | 7 | No active junction | 7 |
| Punishment alone | A | 10 | 6 | **8** |
| Repair one quarter | A | 10 | 0.5 | 5.25 |
| Repair one half | A, B, C | 24 | −1 | **11.5** |
| Repair every time | A, B, C | 24 | −2 | **11** |

The full rule earns fourteen more on a clean shift and loses eight on a damaged one. Its expected advantage is three bits. It changes neither the incidence of diversion nor the burden imposed on the offender. The largest change is what people build before the operator knows whether diversion will pay.

**Eight is the ceiling for every punishment-only response using this apparatus.** Even forfeiting all 50 cannot deter a gain of 60. Any connected station can therefore receive power at most half the time without repair. B can never obtain four in expectation from six and C cannot bypass B. A can earn at most two. All the work on both other lines already counts. Making the sanction conditional on the roster, randomising it, burning any part or lowering it cannot raise this bound. If A stays out, the three stations produce seven. This proof also allows a different public rule on every prior history, with fresh parties and no additional punishments across shifts.

## 5. How much repair is worth promising?

With full forfeiture and repair probability $f$, the two possible output schedules are

$$
H_A=8+\tfrac12 f(4-c),\qquad
H_{ABC}=12+\tfrac12 f(24-c).
$$

The first applies below the entry threshold. The second applies above it. At the threshold the relay's choice matters. When $c>24$, output declines as repair becomes more frequent on either side of the threshold. It jumps up when B connects.

For $c>24$ the best possible full-line gain over punishment alone has supremum

$$
\boxed{G=4-\frac{c-24}{6}.}
$$

It is attained if B will join at equality and a one-in-three draw is available. With strict participation and arbitrarily fine draws, probabilities approaching one third from above approach the bound. With just four equally likely tickets, the best active repair at $c=26$ uses two of them.

**Why arbitrary sanctions and selective repairs cannot improve this ceiling.** At a decision where B connects, write $p$ for the subsequent probability of diversion and $y$ for the probability of both diversion and repair, averaging over C's response. We have $p\ge1/2$ and $z=1-p+y$. B's participation requires $z\ge2/3$, so $y\ge1/6$. When C always follows, net output is at most

$$
24(1-p)+(24-c)y \le 12-(c-24)/6 .
$$

The bound also survives a response by C that depends on a lottery. Add $(c-24)$ to output on each reset for this calculation only. Conditional on C entering, the adjusted expectation is at most twelve because the clean chance is at most one half and a reset then breaks even. Conditional on C staying out, two connected stations have at most ten trials together and C has two alone. The adjusted expectation is at most $10/2+2=7$ because a reset then loses fourteen. The opportunity draw is independent of all entry decisions. Average over both cases and subtract $(c-24)y$ to recover the same ceiling. If B stays out, A alone with B and C separate yields at most eight. For public mixtures apply the calculation after each observed setting. The resulting bound across all policies is $\max(8,8+G)$.

| Reset cost $c$ | Repair every diversion | Repair half | Punishment alone | Can any repair rule beat eight with sufficiently fine draws? |
|---:|---:|---:|---:|---|
| 26 | 11 | 11.5 | 8 | Yes |
| 36 | 6 | 9 | 8 | Yes |
| 48 | 0 | 6 | 8 | No. A one-third rule can tie if B joins. |
| 50 | −1 | 5.5 | 8 | No |

Full restoration loses above $c=32$. Some repair rule can still win up to $c<48$. These figures are properties of the apparatus. The formula gives a target for capacity and credibility, with no claim that a lottery is the fairest way to allocate scarce repair.

## 6. Remove the obstruction

Give C the power to bind three of its fourteen positions to B's work whenever the full line runs. Under punishment alone B can now expect $9/2>4$ and C can expect $11/2>2$. C prefers this to remaining separate. The promise must be available before B commits. All three connect. Punishment alone now obtains twelve, above even the previous best possible repair rule at $c=26$. A credible cross-subsidy has solved the participation problem without ever resetting the junction.

The distinction is substantive. B bears a risk that prevents C from using a highly productive installation. Where C can compensate B directly, the case for this particular costly repair obligation disappears. The relevant question is what the damaged connection enables and which other routes can secure that work.

## 7. The general condition

Write $a_i,b_i$ for outside and powered work at stations $i=0,1,2$. Under the same deterrence assume a failure probability $p\in(0,1)$ and put $s=1-p$. Suppose

$$
a_0<sb_0,\qquad s<t=a_1/b_1<1,\qquad a_2<sb_2 .
$$

The first station enters without repair. The last would enter if connected. The middle one needs a higher probability of service. Let $B=b_0+b_1+b_2$, let $\ell=c-B>0$ be the loss per reset on a full line and define

$$
X=s(b_1+b_2)-a_1-a_2,\qquad d=t-s.
$$

If $y$ is the joint probability of a failure and a reset, entry requires $y\ge d$. Subtracting the result of punishment alone from full-line output gives

$$
\boxed{\Delta H=X-\ell y .}
$$

Here $X$ is what the two added installations contribute on undamaged shifts after charging both outside jobs on every shift. Each actual reset costs $\ell$ net. With the same deterrence a repair rule strictly attracts the relay and strictly beats punishment alone exactly when the apparatus permits some

$$
d<y<X/\ell,\qquad y\le p .
$$

With arbitrarily fine draws the condition reduces to **$X>\ell d$**. Full repair wins exactly when $X>\ell p$. Resolution matters. At $c=47$ in the numerical example, $1/6<y<4/23$ would work. A single four-way scheduling draw after the diversion only gives multiples of $1/8$ for $y$, none in that interval.

With no downstream user, $X=sb_1-a_1<0$. This mechanism then cannot produce a restorative advantage. A later use of someone else's exposed capacity is doing indispensable work in the proof. The result persists on an open range of costs, production and risk.

This calculation assumes commitment up to the repair deadline. [Credibility](Credibility.md) derives the price of losing it. [Reporting](Reporting.md) removes automatic detection and gives another reason to connect a sanction to the injured party.

[Verification](verify.py) · [Results](checks.txt)
