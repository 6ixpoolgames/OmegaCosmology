# What could the verifier have built?

*Gradient Ethics · Study 2, continued · 25 December 2026*

**Letting workshops build further workshops can reverse the whole-field ranking of truth and selective false reporting in either direction.** We can get both reversals with the same crews, workshops, spare equipment, reports, preferences and deadline. Change only which piece of equipment can verify the report. The recipient knows the exact reporting rule in every case.

[The reporting experiment](Deception.md) · [How the sender gets another chance](PrivateRecords.md) · [One irreversible mistake](Commissioning.md) · [Checks](generativity-checks.txt) · [Code](verify_generativity.py)

## 1. The comparison

Start from the workshop in Book I, chapter 9. One founder has $K$ kits and $T$ shifts. In each shift each bench can run one fresh fair trial or use one kit to make a bench that starts next shift. Every unused kit supports one fair trial at the end. A founder has depth zero. If the depth limit is $d$, benches at depth $d$ can work but cannot build.

Let $W_d(T,K)$ be the **maximum extra history bits** made possible by starting the founder, over leaving the same stock unused and collecting its $K$ trials. If a bench builds in shift $t$, it loses one current trial and one kit trial, and its child has $T-t$ shifts. Counting each new build in turn gives

$$
W_d(T,K)=T+\max\sum_{t=1}^T b_t(T-t-2).
$$

Here $b_t$ is the number of builds in shift $t$. Every feasible schedule obeys this accounting, including schedules responding to past trial results. Those results convey no advantage for scheduling because the feasible actions depend only on the equipment, stock and time.

For every depth limit the maximum takes the earliest positive slots until stock runs out. With unlimited stock and $j$ shifts, the largest number of benches of depth $i\le d$ is $\binom ji$. Each bench at that depth persists. Each bench one level above it can add one child every shift. Starting with the founder, Pascal's identity gives the bound, attained simultaneously at every depth by making every possible build. Put

$$
S_d(j)=\sum_{i=0}^{\min(d,j)}\binom ji .
$$

With finite stock the cumulative number of builds after $j$ shifts is at most $\min(K,S_d(j)-1)$. Make every build until stock runs out, taking any available subset on the last partial shift. This attains each cumulative bound up to the last profitable shift. Each build in shift $t$ contributes one unit for every $j$ from $t$ through $T-3$. Therefore, for $T\ge3$,

$$
W_d(T,K)=T+\sum_{j=1}^{T-3}\min(K,S_d(j)-1).
$$

This proves optimality even against a rival allowed to rearrange the entire schedule. Both sides have the same drive, sites, blank records, kit stock and time in every comparison. Trial results are independent fair bits conditional on the work performed. Schedules and transmissions use already counted inputs. Baseline kit trials and other work that is identical under both rules cancel from the differences.

## 2. One check for everybody

A fair condition $X$ says which site has power. Several crews need the same answer before any of them dispatches. The sender sees $X$. Compare a truthful report with a sender who always reports site 1. Everyone now knows both rules. A dispatcher can check the condition once and share the answer in time. All physical inputs, including the eventual record of $X$, are retained under both rules. Repeating the answer adds no entropy.

There are $N\ge1$ crews. Each correct deployment starts a separate workshop worth $W$ to the recipient. A wrong deployment leaves that stock available for its other use. Route 1 may also do additional work for a different party. The recipient maximises its own total production through the deadline. The whole-field comparison includes that other party.

At posterior $q$ for site 1, a direct dispatch puts every crew on the more likely route. Even dividing the crews cannot improve the expected private result, since their contributions add. The expected private loss against certain knowledge is $NW\min(q,1-q)$. A single shared check costs the recipient $C$ opportunities. It checks if

$$
C\le NW\min(q,1-q).
$$

Take checking at equality. When it checks, every crew follows the same route it would have taken under truth. The other party therefore gets exactly the same output too. **The entire field loses precisely $C$ bits on this report, once.** At $q=1/2$ the inequality holds for all the constant-report comparisons below.

If the reader would otherwise have run one trial, the loss is one bit, however many users rely on the report. Now allow the instrument to be the founder of a separate workshop with the same stock and rules. Its opening shift can inspect the site instead of working or building. The crews launch after this inspection window and still have their full production season. Reading the report, sharing the answer and travel use the same reserved facilities on both paths. This timing and the absence of a cheaper independent reading are explicit features of the apparatus.

With the check this founder has $T-1$ productive shifts left. Without it the founder has $T$. The dispatcher's other workshops have the same $T,K,d$ as the spare. Optimise both schedules anew. The exact cost is

$$
\boxed{C_d(T,K)=W_d(T,K)-W_d(T-1,K).}
$$

### The lost generation

Subtracting the shorter season from the longer one leaves just the last term of the sum and the founder's own shift. For every $T\ge4$,

$$
\boxed{C_d(T,K)=\min\left(K+1,\sum_{i=0}^{\min(d,T-3)}\binom{T-3}{i}\right).}
$$

At fixed deadline and stock the lost production grows by $\binom{T-3}{d}$ when depth $d$ is first enabled, up to the stock limit. With $T=6,K=7$, the cost climbs through **1, 4, 7 and 8 bits** as we admit each successive generation. When only the founder can build $C_1=\min(K+1,T-2)$. With unrestricted descent $C=\min(K+1,2^{T-3})$.

With plentiful kits the two unrestricted values are $2^{T-2}+1$ and $2^{T-3}+1$. Thus even one crew prefers a check to guessing. The same preference holds at every smaller stock.

| Shifts available | Only founder builds | Successors can build | Successors can build with just 7 kits |
|---:|---:|---:|---:|
| 4 | 2 | 2 | 2 |
| 5 | 3 | 4 | 4 |
| 6 | 4 | 8 | 8 |
| 7 | 5 | 16 | 8 |
| 10 | 8 | 128 | 8 |

Entries are whole-history bits lost to one check. The first two columns assume sufficient stock. To prove the dispatcher checks even with one crew, note that $C_d(3,K)=1$, $W_d(3,K)=3$, and $C_d(T,K)\le2C_d(T-1,K)$ since the number of benches can at most double in a shift. From $W_d(T-1,K)>2C_d(T-1,K)$ we get $W_d(T,K)=W_d(T-1,K)+C_d(T,K)>2C_d(T,K)$. Induction proves the strict preference at $q=1/2$.

The comparison is between finite seasons. At fixed $K$ the loss stops growing at $K+1$. The doubling is in the optimum loss as a function of the available depth and time with sufficient kits. It does not describe a perpetually accelerating rate in one closed apparatus. A second reader able to do the same check for one displaced trial would cap the cost at one.

## 3. A selective false report that really wins

Return to the [selective sender](Deception.md). A private uniform ticket has eight values. The sender reports high on every high condition and on a low condition only on ticket zero. A high report has probability $9/16$ and gives $q=8/9$. A low report is certain. The rule is fully understood. A sender seeking traffic to site 1 benefits whenever the extra trip occurs.

Use one crew, six shifts and seven kits. A separate checking instrument would otherwise run **two** trials. Route 1 also supports $B=16$ fresh trials for the other party, even on a wrong deployment. The two-trial cost differs from the original one-trial study to keep the dispatcher willing to act directly at every depth. On the high report the cost of guessing is at most $17/9<2$. The dispatcher fully accounts for the work of all descendants and still takes that risk.

| Deepest bench allowed | Builds in the first three shifts | $W_d$ | Truth minus selective reporting, bits per dispatch |
|---|---|---:|---:|
| Founder only, no construction | 0, 0, 0 | 6 | $-10/16$ |
| Children | 1, 1, 1 | 12 | $-4/16$ |
| Grandchildren | 1, 2, 3 | 16 | $0$ |
| Great-grandchildren | 1, 2, 4 | 17 | $+1/16$ |

The build weights are 3, 2 and 1. At depth two only the founder and its first two direct children can build in shift three. Each row attains the simultaneous upper bounds for its depth. On the one input in sixteen where the routes differ, truthful dispatch gains $W_d$ and forgoes 16. On every other input the whole histories have the same production law.

**The last bit earned by a builder made by another builder changes the ranking.** At the preceding depth the two policies tie on entropy. The productive arrangements remain different. With the original one-trial reader, the dispatcher would check on high reports as soon as $W_d\ge9$. The difference would then be $+9/16$ at each of those depths. This is why the available checks belong in the calculation.

## 4. Does this privilege the recipient's growth?

The preceding example holds $B$ fixed. Give the other installation two workshops identical to the recipient's, including the right to build, so $B=2W$. Give them their own kits and count their unused kits in both histories. Every unchecked false high now benefits the whole by $W$.

Keep the two-trial check, use seven shifts and seven kits, and allow eight private ticket values. With only the founder building, $W=17$. The selective report still wins by $17/16$ bits. With unrestricted descent $W=25$. Even the most selective possible ambiguous message induces a check. The same selective report loses by $9/8$ bits. This time the **recipient changes its action**.

More generally let $R$ equally likely tickets be the entire hidden input besides the fair condition. A known deterministic reporting table can be arbitrary. At a message compatible with both conditions the rarer condition has at least one ticket and the other has at most $R$. Its posterior probability is at least $1/(R+1)$. Thus

$$
\boxed{W\ge (R+1)C}
$$

forces a check on every ambiguous message. Every perfectly informative code ties truth. Every lossy code loses $C$ times its probability of ambiguity, independently of the other installation's productivity. Conversely if $B>W$ and $W<(R+1)C$, a high recommendation on all high inputs and a single low ticket gains $(B-W)/(2R)$. This gives the exact boundary for this apparatus. With $C=0$ free checks erase the loss as well.

This argument assumes a known table and no effect of the current action on the subsequent reporting opportunities. It covers independent repetitions. [Let the sender use the records it produces](PrivateRecords.md) and the hidden input need no longer stay fixed. Even a recipient optimising over the entire interaction can then rationally accept some misdirection.

## 5. Reverse the reversal by moving one connection

Put both readers on the board. One device can conduct eight independent trials during the inspection window. The other is a spare workshop founder. Only one has a connection to the site that can determine $X$. Its work in that window can be given up to check. The unwired device continues to work. Under truth both devices work and the choice of connection makes no difference.

Use eight shifts and 31 kits **per workshop**, one crew and a single fair ticket bit. Both the private installation and the two external installations use the same construction rules. Each unused kit still earns one bit. The sender claims high on every high condition and half the low conditions. The recipient knows this. A high report occurs three quarters of the time and is wrong one time in three. The recipient buys the check exactly when $C\le W/3$.

| Instrument with the connection | Only the founders can build | All descendants can build |
|---|---:|---:|
| Eight-trial device | Take the risk. Truth loses $23/4$ | Check. Truth wins $6$ |
| Spare workshop founder | Check. Truth wins $9/2$ | Take the risk. Truth loses $65/4$ |

With only the founders building, $W=23$ and the first shift of the spare founder costs 6. With unrestricted construction, $W=65$ and that shift costs 32. The device always costs 8. All four choices have strict margins. A check loses $3C/4$ in expectation under selective reporting. A gamble gains the other party $2W$ at a cost of $W$ to the recipient on one quarter of all dispatches. Total gain from the gamble is $W/4$.

In fact for this reporting rule, **any** pair of regimes with values $W_1<W_2$ gives this double reversal whenever the fixed reader costs between $W_1/3$ and $W_2/3$ and the other reader's costs cross that same threshold in the opposite direction. The examples lie inside those ranges. If both connections are available, the recipient uses the cheaper one. Here truth wins at both depths.

This also shows why the public installation matters. If the extra visit produced less than $W$, the willingness to gamble could remain identical while the whole-field ranking changed. The gains above arise from the work the extra trip enables. An openly coarse recommendation with the same effect would do as well.

## 6. What propagates

There are three different ways a report can matter after it has been understood. A check can consume the working time of a builder. A wrong deployment can forgo the output of its descendants. The work enabled by the alternative deployment can give the sender new options in the next encounter. The comparison must trace all three, including cheap ways to recover the missing fact.

The [one-shot supplement](Commissioning.md) isolates a fourth issue. If an opportunity cannot be repeated, the cost of one mistaken belief can keep growing after the belief itself is corrected. The earlier bound on the number of learning errors applied to a world in which successive rounds started with the same productive equipment. It cannot, by itself, bound their consequences here.

[The cost of interrupted trust](Trust.md) holds the equipment fixed and lets the recipient learn how often a check is needed. One error caught before dispatch makes eight later truthful reports costly to use.
