# Does consequence forbid the sealed room from reversing a choice?

*Omega Cosmology · research note 9 · 13 December 2026*

**No.** A choice can change the chance that the *last* possibility closes, even when it has no effect on the room. The room can change which possibility is the last. This remains true when we compare the entire duration of a process and retain every history.

## 1. What follows from causal separation

Book I §1.3 locates a stake in the dependence of a participant's course on an arrangement. Sections 3.2–3.5 extend the account to joint capacities and relations. These commitments license two different questions.

- Can the placement of a device outside the room change anything inside it?
- Can that placement change the probability that the whole field has only one possible continuation?

Let $C$ be a recorded prior condition. Let $X$ be the local record under placement $a$ and $Z$ the room record. Assume the causal separation specified in research note 8. Under either intervention,

$$
P_a(c,x,z)=P(c)P_a(x\mid c)K(z\mid c).
$$

The room receives the same signal and uses the same mechanism under either placement. Neither output feeds the other. All costs and later uses of the outputs are included. Factorisation observed at a single date would be insufficient to establish those causal facts.

**A consequence we can prove.** Given $C,X$, the room adds no evidence for distinguishing the placements. Any procedure that attempts to identify the placement using $C,X,Z$ can be reproduced by a randomised procedure using $C,X$ alone. Draw a fresh $Z$ from $K(\cdot\mid C)$ and use the original procedure. The joint law is exactly reproduced under either placement. Conversely one can ignore $Z$.

This settles a question about inference. The simulated record cannot replace the actual room in an account of everything that happens. In particular a common conditional law for $Z$ leaves room for a change in the relation between $X$ and $Z$.

## 2. The last open possibility

A fair switch selects left or right. An existing device runs on the right. A new device can be set to run on the left (A) or on the right (B). In the second comparison, a sealed room runs two more devices on the left under both placements. Each active device uses fresh independent randomness.

1. The switch is recorded and the appropriate devices start.
2. Each active device independently fails with probability $1/3$. Failure leaves it inert.
3. Each survivor produces one of two equally likely final results. The process ends.

These are all the events of the finite model. Each active device has three equiprobable complete histories. The inactive slots have a single deterministic record. Both placements have the same cost. No device has a further use.

Call a prefix **open** if it has at least two distinct continuations of positive probability through the end. Let $S(t)$ be the probability of an open prefix at date $t$. Before the switch it is one in all four cases.

| Placement | Active devices on left, right | After switch | After failures | At end |
|---|---:|---:|---:|---:|
| A | 1, 1 | 1 | 2/3 | 0 |
| B | 0, 2 | 1/2 | 4/9 | 0 |
| A with room | 3, 1 | 1 | 22/27 | 0 |
| B with room | 2, 2 | 1 | 8/9 | 0 |

Without the room A has at least as high a chance of remaining open at every date and a higher chance at two. With the room B has at least as high a chance at every date and a higher chance after failures. The ordering of the time to complete closure reverses without selecting a preferred date.

For survival probability $p$ and failure probability $q=1-p$, the chance that at least one of $n$ active devices survives is $1-q^n$. Averaging over the switch gives

$$
S_A(2)-S_B(2)=p^2/2,\qquad
S_{A'}(2)-S_{B'}(2)=-qp^2/2.
$$

Both signs are strict throughout $0<p<1$. Write $x_a(c)$ for the conditional chance that the local process remains open and $z(c)$ for the corresponding chance in the room. Conditional independence gives

$$
S_A-S_B=\sum_c P(c)[1-z(c)] [x_A(c)-x_B(c)].
$$

The local opportunity prevents complete closure precisely when the room has no remaining opportunity. No observer needs to find out whether that condition holds. It is a fact about the joint record and its continuation law. The indicator constructed from them adds no new physical branch.

## 3. What the lushness profile retains

The entire joint probability law determines $S$. Its sequence of Shannon entropies alone does not. With $h_2$ the binary entropy and $\bar n$ the mean number of active devices, the entropies of the successive full records are

$$
0,\quad 1,\quad 1+\bar n h_2(1/3),\quad 1+\bar n\log_2 3.
$$

The mean is one under either placement without the room and two under either placement with it. Hence both pairs tie at **every** date under lushness. The count includes failure itself and every final result.

Change only the new device's final output probabilities when installed on the left to 60/40. The openness table is unchanged. The final entropy advantage of B in both comparisons is now

$$
\tfrac12\cdot\tfrac23[1-h_2(0.6)]\simeq 0.0096831\ \text{bits}.
$$

The unaugmented comparison now gives strictly opposite verdicts. Any interior bias away from a fair split has this effect. The changed installations supply different lotteries, so this is a stress test of the disagreement, outside the exact equal-placement test.

Openness is a diagnostic. It ignores how much remains open and can jump when a probability reaches zero. A permanently branching common background would mask all differences in this statistic. Nor does a unique continuation imply the end of every bearer or interest. A continuous rival that respects independent products also reverses here. For the original fair outputs the inverse collision count $1/\sum_i p_i^2$ of the full final law gives A and B respectively $6$ and $18/5$ without the room, then $54/5$ and $18$ with it.

## 4. The missing judgement in a restricted model

Suppose a rule takes the expected score $g(i,j)$ of two binary indicators of remaining opportunity, local and remote. Write

$$
d_0=g(1,0)-g(0,0)>0,\qquad d_1=g(1,1)-g(0,1).
$$

**Proposition.** In this class, forbidding every strict reversal on adding any common, conditionally independent room is equivalent to $d_0=d_1$.

**Proof.** The difference in expected scores is

$$
\sum_c P(c)[x_A(c)-x_B(c)] [d_0+(d_1-d_0)z(c)].
$$

Equality of the two marginal scores suffices. Otherwise take two cases of probabilities $r$ and $1-r$. A alone is locally open in the first and B alone in the second. With no room A leads by $(2r-1)d_0$ for $r>1/2$. Arrange the room deterministically to give the smaller marginal score in the first case and the larger in the second. The new difference is

$$
r\min(d_0,d_1)-(1-r)\max(d_0,d_1).
$$

At $r=1/2$ it is strictly negative, so it remains negative for some $r>1/2$. ∎

For the event that anything remains open, $d_0=1$ and $d_1=0$. Counting the two live indicators additively gives $d_0=d_1=1$. The proposition diagnoses the extra judgement in this class. It does not assume that all rankings of Omega are expected scores of binary indicators.

The second foundation gives a reason to take complete closure seriously. It leaves a further question. **After accounting for everything an opportunity makes possible, does it deserve an additional premium for being the last one anywhere?** Causal separation cannot settle that question. The exchange proof in research note 8 remains conditional on the prohibition of reversals.

The [verification script](verify.py) enumerates labelled histories and counts completions of each prefix. It checks the conditional laws and survival gaps with fractions, the entropy calculations numerically, and the reversal construction for 200 pairs of unequal marginal scores. See the [results](checks.txt).
