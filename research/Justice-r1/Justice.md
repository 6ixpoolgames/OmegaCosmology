# Justice and the cost of securing cooperation

*Gradient Ethics · 25 December 2026 · [Research programme](../Withdrawal-r1/Programme.md)*

**An institution can make an agreement stable by improving the offer or by making refusal less productive. The second method can destroy work even when nobody ever breaks the agreement.** The physical means of leaving a partnership can also be the means of working when a partner is unavailable. We can calculate how much useful capacity even the most selective restriction must sacrifice, then compare it with the full cost of improving the offer.

The [general theorem](Price.md) gives an exact test for divisible claims and linear costs. The experiment below derives both costs from one apparatus, allows indivisible decisions, and gives the restricting institution the choice of whom to restrict. A [second experiment](Investment.md) removes the need for anyone to be absent. Keeping an unused alternative changes what a partner is willing to build.

## 1. The problem with eight

In the [three workshops](../Deception-r1/FallbackClaims.md), one town working alone can run one trial, any two can run six, and all three together can run eight. Splitting up produces at most seven. But every division of eight gives some pair less than six. The three pair claims add to eighteen. Each town's share appears twice, so eight positions cover only sixteen.

The towns can cover the shortfall by adding one joint position or by removing at least two positions from the combined alternatives. Neither calculation tells us which repair produces more across the whole field. We need to know what the extra position displaces and what else the removed positions do.

## 2. One apparatus and one deadline

Multiply the equipment in that calculation by four to allow partial repairs. Each shift begins with the same installed equipment. Some towns have a job ready for the shift. A town without a job cannot supply a working unit.

* Each active town has a unit with four positions. Each pair has a direct bridge that adds sixteen positions. Each unit has one plug, so only one bridge can operate. A pair can run 24 trials. The third town can do four alone, or connect to the bridge's auxiliary socket and contribute its four plus four more. All three together can run 32.
* There are two additional modules. Each normally runs three independent trials on a separate automatic line. The line cannot run the towns' experiments. With all three connected, a module can instead spend one pulse on conversion and run two trials for the towns. This adds two assignable positions and costs **one whole bit** after counting the lost work elsewhere. The modules cannot feed a pair. No other positions or payments are available.
* Before a reliable roster can reach the bridge controls, the institution can disable any number $d_e$ of the sixteen extra positions on each bridge $e$. The settings are visible and fixed for the shift. Applying a limit costs nothing in itself. A bridge used at reduced capacity also contributes less to a joint run. The towns are free to use the least restricted bridge.
* The towns learn who has work **before** they accept an offer. The institution controls the automatic line and can release zero, one or two modules for a three-town run. The towns choose the bridge and divide the positions, including all those released. They have no way to appropriate further modules. A division binds once accepted. A departing pair can take its two units and choose its own division without the third town's permission. There is time for one run. Unused modules do their ordinary work.

The essential physical restriction is easy to state. **Whatever A and C can do together when B is absent, they can also do by leaving B.** The bridge sees the same two plugs in both cases. Even a more elaborate rule has this problem if A and C can reproduce every input to the bridge. A timely independent record of B's presence can break that equivalence. Section 6 gives the price of such a record.

Each town wants to run its own experiments. All available positions in a connected group can be assigned freely among its members. None of the towns benefits from the automatic line. Its work still counts in full. This separation matters. If the towns controlled both modules, they would use both whenever they worked together. There would be no such choice for the institution.

Every completed trial writes a fresh independent fair bit. Idle positions stay blank. The roster and any signal inputs are retained, the policies are deterministic given the records, and the apparatus adds no other differing randomness. By the chain rule, whole-history log lushness in bits is the entropy of the inputs plus the expected number of completed trials. The same physical random seed, if needed, can be recorded in all policies and conditioned on. There is no term for fairness, agreement, an unused exit or the number of available policies.

## 3. The cheapest way to restrict the alternatives

Let $k$ be the number of modules diverted on a three-town shift. An offer $x$ is stable if no departing group can give all its members at least as much and one of them more. With transferable integer positions, an offer that fits the selected equipment survives individual and pair departures exactly when it satisfies

$$
x_i\ge4,\qquad x_i+x_j\ge24-d_{ij}.
$$

Use every available joint position. Even granting the full 32 before conversion, $\sum_i x_i\le32+2k$. Adding the three pair requirements gives

$$
72-\sum_e d_e\le 2\sum_i x_i\le64+4k
\quad\Longrightarrow\quad
\boxed{\sum_e d_e\ge 8-4k.}
$$

Every extra position in the agreement helps meet two pair claims. One module therefore saves four positions on the bridges. This factor of four comes from the pattern of overlapping departures and the module's two usable pulses.

The lower bound is attainable on **any one** of the bridges. Suppose the institution chooses AC. Run the joint project on AB with C on the auxiliary socket. The table deducts the six ordinary trials of the two modules as a common baseline. The full count in the last column is six higher.

| Repair | Modules diverted | Positions blocked on AC | Division for A, B, C | Whole trials on a full shift, net |
|---|---:|---:|---:|---:|
| Expand only | 2 | 0 | 12, 12, 12 | 30 |
| Combine the two | 1 | 4 | 10, 14, 10 | 31 |
| Restrict only | 0 | 8 | 8, 16, 8 | 32 |
| Accept a breakup with all bridges open | 0 | 0 | At best a pair and a single | 28 |

The best joint run in whole bits on a three-town shift uses restriction. It saves both conversions. Both interventions beat the upper bound for breakup on that shift. Stability tests whether the offer can withstand an improving departure. It permits staying on a tie and makes no prediction about how negotiators find an offer. Section 5 strengthens the test.

## 4. The whole comparison

Let $q>0$ be the probability that all three have work, $r_e$ the probability that **exactly** the two towns on bridge $e$ have work, and $r=\min_e r_e$. No independence assumption is needed. The bridge settings must be chosen before the roster is known.

For any stable policy using $k$ modules when all three work, the expected loss on two-town shifts is at least

$$
\sum_e r_e d_e\ \ge\ r\sum_e d_e\ \ge\ 4r(2-k).
$$

The events are disjoint, so no lost trial is counted twice. Put the entire required reduction on the least frequently needed bridge. The table attains the bound, including the optimistic ceiling on three-town production. Compared with expansion this saves $(2-k)q$ whole bits in expectation from the automatic line. All other shifts agree. Write $H$ for whole-history log lushness and $H_k^*$ for its highest value among stable repairs releasing $k$ modules. Then

$$
\boxed{H_{\rm expand}-H_k^*=(2-k)(4r-q).}
$$

* When $4r>q$, expansion wins against every repair using fewer modules. Any extra reduction with both modules still in use also loses if that bridge has positive use.
* When $4r<q$, the least costly restriction wins. The mixed repair lies between the two.
* At equality all three efficient repairs have the same score. Doing nothing and accepting breakup is worse than expanding whenever $q>0$.

The bound covers every division, every combination of caps and every mixture of publicly resolved settings on the same inputs. It also covers rejecting the joint run where the offer would fail. Such a run produces at most 28 and gains nothing over expansion on any other roster. Cross-shift obligations or additional transfer instruments would change the alternatives.

If each town has work independently with probability $u$, then $q=u^3$ and $r=u^2(1-u)$. The full expansion advantage over pure restriction is

$$
2u^2(4-5u).
$$

At $u=1/2$ the three full history entropies are 23.25, 22.875 and 22.5 bits per shift in table order. Even leaving the bridges open and accepting breakup can obtain at most 23 bits. At $u=0.9$ pure restriction beats expansion by 0.81 bits. The crossover is $u=4/5$ for this equipment. For independent repetitions with fresh stock per shift and no binding promises across shifts, the expected log advantage multiplies by the number of shifts. Conditioning on earlier records cannot improve the one-shift optimum.

## 5. A positive margin for every group

Require every single and every pair to receive at least four positions more than it can secure on departure. Double the base apparatus to eight per town, 48 per pair and 64 together. Supply seven modules of the original kind and the same 32-position bridge capacity for each pair under either institution.

The pair claims now sum to $3(48+4)-\sum_e d_e$. Thus $\sum_e d_e\ge28-4k$. Cut $28-4k$ on AC and assign

$$
(12+2k,\ 40-2k,\ 12+2k),\qquad 0\le k\le7.
$$

All three pair margins are four and every individual margin is at least four. Full expansion earns 57 net on a full shift, above the breakup ceiling of 56. Against the best repair with $k$ modules its advantage is $(7-k)(4r-q)$. The same threshold holds with positive slack on every departure. This compares institutions required to deliver the same margin.

## 6. What can the institution tell in time?

Give the controls an early signal $Y$ while leaving the full roster available later to the negotiators. Use **joint** probabilities $q_y=P(ABC,Y=y)$ and $r_y=\min_e P(\text{exactly pair }e,Y=y)$. The institution can choose a different bridge and a different repair on every signal. When $q_y=0$, leave all bridges open. Otherwise apply the bound separately and choose the better endpoint. The best score $H_Y^*$ satisfies

$$
\boxed{H_Y^*-H_{\rm expand}
=2\sum_y [q_y-4r_y]_+,\qquad [z]_+=\max(0,z).}
$$

Here expansion is always used on full shifts by the reference policy. Both policies record the signal. To price early delivery itself, subtract the blind controller's gain $2[q-4r]_+$ as well as any work displaced by the faster channel.

A single trustworthy bit about B suffices. Limit AC only when B is present. AC loses its power to defeat the offered division then, yet keeps all its production whenever it is the only pair. The institution saves $2q$ bits against expansion. No roster with exactly two towns pays for that saving.

At $u=1/2$, let the early reading of B be wrong independently with probability $\epsilon\in[0,1/2]$. For “present” we have $q_y=(1-\epsilon)/8$ and $r_y=\epsilon/8$ on AC. For “absent” both $q_y$ and the least pair probability equal $\epsilon/8$. The optimal gain over expansion is

$$
\frac{[1-5\epsilon]_+}{4}.
$$

With error below one in five the institution gains by restricting only on the positive reading, before delivery costs. With a perfect reading the maximum gain is a quarter bit per shift. A report controlled by the departing pair would need its own incentive analysis.

## 7. What this establishes for Gradient Ethics

The original discussion of justice, §8.2 treats stable coordination and the protection of joint future reachability as a problem of governing interference. The two objectives can come apart even with identical rates of agreement. The most important fact about a rule may be which other uses of the same capability it can distinguish before it takes effect.

The calculation gives no intrinsic premium to preserving even an effective right of refusal. A narrowly targeted restriction can win. The [investment experiment](Investment.md) then shows why checking only the work done on actual departures would also be inadequate. The credibility of departure can change production inside the partnership itself. A different commitment can sometimes recover that benefit.

This is a finite classical result about the consequences of institutions in a specified menu. It leaves open which causal couplings dominate in actual institutions, which fallbacks anyone is entitled to, and whether whole-field lushness is ethically sufficient.

[General test](Price.md) · [Investment](Investment.md) · [Verification code](verify.py) · [Results](checks.txt)
