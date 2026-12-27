# When can the three towns stay together?

*Gradient Ethics · The hollow triangle · 25 December 2026 · With Sol*

**Two arrangements can agree on the full operating odds of every town and every pair, and even on the initial lushness of the whole. One admits a stable three-town agreement and the other does not. Adding a second shared spare reverses both the agreement and the whole-field ranking.**

[Proof for any number of sites](TriangleLaw.md) · [What makes a claim credible](FallbackClaims.md) · [Exact checks](triangle-checks.txt) · [Code](verify_triangle.py)

## 1. Recover the original triangle

Earlier examples outside this edition motivate the comparison. The Lean witness establishes that admitting every pair need not admit the triple. Transition witness 7 lets every pair persist and sends the triple to the empty state. The three towns on one river in an earlier draft (§6.1) distinguish what can happen at all from what one policy can secure across circumstances.

The [earlier parity example](../Local-to-Whole-r1/Readings.md) concerned the evidence available from parts of a record. There is a direct connection to coexistence. Interpret each bit as a town's readiness to work. A one means the station works without help.

| Policy | Four equally likely readiness records | Probability all three work unaided |
|---|---|---:|
| A | 000, 011, 101, 110 | 0 |
| B | 111, 100, 010, 001 | 1/4 |

Each town is ready half the time. Every pair sees 00, 01, 10 and 11 equally often. In A every pair can work together unaided, but the triple never can. In B the triple can. B is the earlier rule where the third result indicates agreement of the first two. A reverses that last switch.

Both policies have four equally likely whole outcomes and two bits of history entropy. Even their equal total breadth leaves open **which requirements the same future can meet**. A pair told the wiring can infer the missing bit. Its own readings alone cannot identify the wiring.

## 2. Give the towns equipment and a decision

There are three stations and a common plant that two or three towns can operate. Two signatures give a pair the right to use it without the third town. Test each possible withdrawal against the proposed three-town agreement separately. An agreed departure locks the plant for the run. This is a test of whether any group can improve by leaving, with no prediction of which pair would move first.

Before the stations start, select one of two physical settings on a common controller. Two fresh fair bits determine the first two stations. The switch determines whether the third takes their parity or its complement. All three station conditions are produced and retained even if one town stays out. A hidden supply of three independent readiness bits later discarded would be a different physical model. The plant sees these conditions in time to dispatch its spares. They reveal nothing early enough to affect the initial contract.

* A group of two or three owns the use of the same $m$ spare units when it controls the plant. A spare powers one failed member's station for the shift. Normal and replacement power give identical service. A spare has no second use during that shift.
* Each working station has capacity for 36 fresh independent fair trials. Starting the plant occupies 12 of the available positions once per run, whatever the group size. At least one spare is available, so these positions always exist. Equivalently use any combination of station yield and setup cost in §4.
* Each town keeps its ordinary work in every arrangement. Count all further production above that common baseline. A town on its own cannot run the plant. All settings share the same clock, register space and provision for routing. For each comparison the stock is fixed on both sides.
* The towns care about the expected number of trials devoted to their own experiments. Any available position can serve any member. Allocation does not change the production law. The agreement sets how to divide the actual output. There is no separate reward for solidarity or penalty for departure.

For a group of size $s$ with $d$ failures the best number of trials is

$$
36\,[s-(d-m)_+]-12 .
$$

Each failed station beyond the spares loses one station's work. Running every available station attains the capacity bound. There is no special device that rewards three simultaneous successes. Production adds across the working stations.

## 3. The spare changes the sign

A has either zero or two ready stations. One spare raises this to one or three, with mean 2.5. B has either three or one. The same spare raises this to three or two, with mean 2.25. A can always use the first spare. B can sometimes leave it idle.

Now supply two spares. A still falls short on 000. B can always operate all three stations. The second spare benefits B more.

| Spares | A, expected trials | B, expected trials | Best output of any pair, either policy | Minimum joint output to meet all pair claims |
|---:|---:|---:|---:|---:|
| 1 | **78** | 69 | 51 | 76.5 |
| 2 | 87 | **96** | 60 | 90 |

These are potential outputs of the indicated groups. For a pair and one spare, both stations work except on 00, when one works. That gives $36(7/4)-12=51$. With two spares they always produce 60. **The pair's entire production law under its own operation is the same under A and B.** Observing a pair's receipts after it has joined the larger plant can reveal the effect of the third town.

For the whole comparison with the three participating, add two initial bits under either setting. Subsequent equipment movements are determined by the readings and the fixed plan. The chain rule gives an A-minus-B difference of $+9$ bits with one spare and $-9$ with two. These compare physical production plans. Whether those plans can be secured by voluntary agreements is the next calculation.

## 4. Which arrangement can the towns agree to?

Write $V$ for expected joint production, $b$ for the output any pair can secure by leaving, and $x_i$ for each town's expected share. With divisible claims a division survives every pair's alternative exactly when

$$
x_A+x_B\ge b,\quad x_B+x_C\ge b,\quad x_C+x_A\ge b .
$$

Add them. A necessary condition is $2V\ge3b$. Equal sharing proves sufficiency. For strict inequality each pair strictly prefers the joint sum. The [companion calculation](FallbackClaims.md) gives the general balancedness condition and the role of transferable output.

The winning physical plan in each row of the table has a stable equal division. The other has none. In either losing case, **any two pair claims can be met together**. Give the town they share half the output and the others one quarter each. Both pairs then receive $3V/4>b$. Satisfying the third claim as well is impossible. This is a second hollow triangle. Its vertices are claims on a single agreement, even when all three towns can physically operate.

These examples require little divisibility. Actual production is always 24, 60 or 96. Equal thirds and the half-and-quarters split use integer positions. In a losing case some pair falls short by at least $b-2V/3$, which is 5 or 2 respectively. If each member must strictly improve, a shortfall of exactly 2 may require care with indivisible rights. A common retained fair bit drawn only after agreements lock permits each departing member a share in steps of half a trial. With one spare the pair earns 24 or 60 with probabilities 1/4 and 3/4. Assigning integer positions in those two cases already attains every quarter-step from 0 to 51. With two spares it earns a constant 60. The bit allows half-steps. In either case each can be rounded up strictly by at most half. The bit is available and counted under all policies, so it cancels. It cannot be used to condition an earlier withdrawal.

### How much was built into the numbers?

Let $W$ be jobs per working station and $F$ the fixed charge. At one spare the stability margins $V-3b/2$ are $F/2-W/8$ for A and $F/2-3W/8$ for B. At two they are $F/2-W/4$ for A and $F/2$ for B. Both reversals therefore hold with strict margins throughout

$$
\boxed{W/4<F<W/2.}
$$

The output reversal itself is independent of $F$. Agreement depends on the division of the gain. At smaller or larger charges the institutions can agree on both settings or neither for a given stock.

## 5. Give them the right to reconsider

Keep the opportunity to depart until after the station readings, before the plant locks. Allow complete renegotiation. Each pair now knows what its own two stations can do.

| Spares | Ready among three | Joint trials | Three separate pair claims, sorted | Extra joint trials needed to prevent a block |
|---:|---:|---:|---|---:|
| 1 | 0 | 24 | 24, 24, 24 | 12 |
| 1 | 1 | 60 | 24, 60, 60 | 12 |
| 2 | 0 | 60 | 60, 60, 60 | 30 |
| Either | All failures covered | 96 | 60, 60, 60 | 0 |

The last column holds the alternatives fixed. Half the sum of claims is a lower bound. It is attained in the three shortage cases by the divisions $(12,12,12)$, $(48,12,12)$ with the ready town first, and $(30,30,30)$. The extra positions would have to come from a real source available to the three together. The table is a shortfall calculation, not a grant of free resources.

**A stable division after the readings exists exactly when the spares cover every failure.** On a shortage no amount of rewriting the shares can keep all three pairwise alternatives covered. If there is no shortage, $32$ positions each suffice. Early agreement and the ability to sustain that agreement after the facts arrive are separate properties.

Thus A with one spare can attract all three towns in advance but no division survives late withdrawal one quarter of the time. B with two spares can do both on every possible reading. This result is specific to the fallback rights, technology and timing. A lower chance of exit is not itself a gain in lushness. In all the shortage cases some pair can produce as much as the full plant. No loss from an actual breakup has been charged without specifying its consequences.

## 6. One early reading restores a common policy

Now start from one present with two installed spares, the second of which passes its availability test with probability one half. The result is always recorded. The controller must set the probability $p$ of even failure count before the station readings. The towns agree to their shares after learning the stock but before seeing any failures. The available settings preserve every pair's uniform law. As shown in [the general proof](TriangleLaw.md), varying $p$ covers every three-bit law with these marginals.

| Available spares | Joint expected trials | Condition for a stable offer |
|---|---:|---|
| One | $78-9p$ | $p\le1/6$ |
| Two | $87+9p$ | $p\ge1/3$ |

Either stock admits a solution, yet the intervals are disjoint. **No single setting secures agreement for both contingencies**, even allowing arbitrary mixtures and fresh negotiation of shares after the stock is known. The original policy atlas has covering number two on this interface. A lottery over settings revealed before negotiations cannot guarantee success either. If its result stays hidden until after commitment, apply the same test to the resulting mean $p$.

Even making the towns commit to a division before anyone learns the stock fails under the same right of a pair to leave at that earlier time. For any fixed $p$ the joint expectation is $82.5$. Each pair can secure $55.5$ on average. Covering all three claims requires $83.25$. These are expected shares, so the failure includes contingent divisions of the later proceeds.

Send the availability reading to the switch **before** the setting locks. Use A on one spare and B on two. Equal sharing now survives every pair's alternative at negotiation in both cases. A single conditional policy attains 87 expected trials. The wire carries a fact that was always going to enter the history. It produces no extra random bit of its own.

For precision there are two different comparisons.

* **Production if all three always operate.** Ignoring participation, even the best blind setting has 82.5 expected trials. The timely policy gains 4.5. For whole breadth a blind controller could earn one extra input bit by using $p=1/2$ if the source has adjustable intrinsic randomness. The pure conditional policy still leads by 3.5 bits against that ceiling, before any cost of the wire. This is a comparison of plant operation without the agreement constraint.
* **Production conditional on securing agreement.** Suppose three-town operation requires a stable offer. Grant the blind controller the best pair production in a stock where no such offer exists, even if selecting that pair is itself difficult. If the one-spare offer is stable, expected production is at most $(78+60)/2=69$. If the two-spare offer is stable, the bound is $(51+96)/2=73.5$. If neither is stable the bound is $55.5$. Timely control therefore gains **at least 13.5 expected trials** under this rule. At most one extra input bit is available to the blind setting. With no other differing sources, deterministic contract choices, common retained scheduling registers and equal operating overhead this gives a **12.5-bit lower bound** on the whole-history advantage. It is a bound for this agreement procedure, not a forecast of what bargaining without it would produce.

All of these claims concern a wire costing no extra work within the scheduled apparatus. A known extra cost can be deducted when it displaces only independent output elsewhere. If it consumes the plant's own positions, the participation inequalities must be recalculated. A signal that arrives after configuration but before negotiations can still change the division. It cannot fix the gap between the two intervals.

## 7. Scope

Both the [full-support version and the arbitrary-size result](TriangleLaw.md) concern a finite driven system with retained records. The institutional conclusion requires transferable trial rights, a real common fallback available to each pair, and the stated opportunities to depart. An agreement passing the test need never be chosen. An agreement failing it is vulnerable to an improving departure. The argument supplies no moral authority to remove that departure.
